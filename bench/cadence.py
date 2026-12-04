"""Envoi de l'audio à cadence réelle.

Le bloc ``i`` (de ``i x 20 ms`` à ``(i + 1) x 20 ms`` dans l'audio) n'est remis au fournisseur
qu'à l'instant ``t0 + (i + 1) x 20 ms``, comme s'il sortait d'un micro : la latence mesurée
est donc celle d'un vrai appel. Les échéances sont absolues (pas de dérive cumulée), et
l'instant réel de remise de chaque bloc est noté.
"""

from __future__ import annotations

import asyncio
import time
from collections.abc import AsyncIterator, Awaitable, Callable, Sequence

Horloge = Callable[[], float]
Attente = Callable[[float], Awaitable[None]]


class EnvoiCadence:
    def __init__(
        self,
        blocs: Sequence[bytes],
        duree_bloc_s: float = 0.02,
        *,
        horloge: Horloge = time.monotonic,
        attendre: Attente = asyncio.sleep,
        acceleration: float = 1.0,
    ) -> None:
        if acceleration <= 0:
            raise ValueError("acceleration > 0 attendue")
        self.blocs = blocs
        self.duree_bloc_s = duree_bloc_s
        self._horloge = horloge
        self._attendre = attendre
        self.acceleration = acceleration
        self.t0: float | None = None
        self.instants_envoi: list[float] = []

    def echeance(self, i: int) -> float:
        assert self.t0 is not None
        return self.t0 + (i + 1) * self.duree_bloc_s / self.acceleration

    async def __aiter__(self) -> AsyncIterator[bytes]:
        self.t0 = self._horloge()
        for i, bloc in enumerate(self.blocs):
            reste = self.echeance(i) - self._horloge()
            if reste > 0:
                await self._attendre(reste)
            self.instants_envoi.append(self._horloge())
            yield bloc

    def instant_audio(self, indice_bloc_fin: int) -> float:
        """Instant où la trame ``indice_bloc_fin - 1`` (et tout l'audio avant) est partie."""
        if indice_bloc_fin <= 0:
            assert self.t0 is not None
            return self.t0
        return self.instants_envoi[indice_bloc_fin - 1]
