"""Fournisseur STT simulé, sans réseau ni clé.

Il sert aux tests de bout en bout du banc et à la répétition à blanc d'une exécution. Il
détecte les zones de parole du flux reçu par leur énergie et rend, pour chaque énoncé, le
texte suivant de la liste ``options.textes`` (dans l'ordre, en boucle) : un partiel avec le
premier mot après 100 ms de parole, puis un final après ``silence_ms`` de silence.
Ce n'est **pas** une mesure : il prouve seulement que le banc accepte un quatrième
fournisseur déclaré en configuration sans modification de son code.
"""

from __future__ import annotations

import asyncio
import itertools
import time
from collections.abc import AsyncIterable, AsyncIterator, Mapping
from typing import Any

from bench.audio import niveau_dbfs
from providers.stt.base import AudioFormat, ConfigFournisseur, TranscriptEvent


class SimulationSTT:
    nom = "simulation"

    def __init__(self, modele: str, options: Mapping[str, Any]) -> None:
        self.modele = modele
        textes = list(options.get("textes", ["bonjour"]))
        self._textes = itertools.cycle(textes or ["bonjour"])
        self.seuil_dbfs = float(options.get("seuil_dbfs", -40.0))
        self.silence_ms = float(options.get("silence_ms", 300))
        self.latence_s = float(options.get("latence_ms", 0)) / 1000

    async def transcrire(
        self,
        audio: AsyncIterable[bytes],
        format_audio: AudioFormat,
        langue: str,
    ) -> AsyncIterator[TranscriptEvent]:
        parole_ms = silence_ms = 0.0
        partiel_envoye = False
        texte = ""
        async for bloc in audio:
            duree_ms = len(bloc) / format_audio.octets_par_seconde() * 1000
            if niveau_dbfs(bloc) >= self.seuil_dbfs:
                if parole_ms == 0:
                    texte = next(self._textes)
                parole_ms += duree_ms
                silence_ms = 0
                if parole_ms >= 100 and not partiel_envoye:
                    partiel_envoye = True
                    yield await self._evenement("partiel", texte.split()[0] if texte else "")
            elif parole_ms > 0:
                silence_ms += duree_ms
                if silence_ms >= self.silence_ms:
                    yield await self._evenement("final", texte)
                    parole_ms, partiel_envoye = 0.0, False
        if parole_ms > 0:
            yield await self._evenement("final", texte)

    async def _evenement(self, kind: Any, texte: str) -> TranscriptEvent:
        if self.latence_s:
            await asyncio.sleep(self.latence_s)
        return TranscriptEvent(kind, texte, time.monotonic())


def fabrique(config: ConfigFournisseur, cle_api: str | None) -> SimulationSTT:
    return SimulationSTT(config.modele, config.options)
