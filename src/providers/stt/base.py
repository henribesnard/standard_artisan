"""Interface commune des fournisseurs de transcription en flux (STT).

Un fournisseur reçoit un flux audio (PCM 16 bits signé, petit-boutiste, mono) et renvoie
un flux d'événements de transcription horodatés côté client. Le banc d'essai (``bench/``)
et, plus tard, l'agent vocal (P1-04) n'utilisent que cette interface : ajouter un
fournisseur revient à écrire un adaptateur qui la respecte et à le déclarer en
configuration, sans toucher au code appelant.
"""

from __future__ import annotations

import time
from collections.abc import AsyncIterable, AsyncIterator, Callable, Mapping
from dataclasses import dataclass, field
from typing import Any, Literal, Protocol, runtime_checkable

KindEvenement = Literal["partiel", "final", "complet"]
"""Nature d'un événement de transcription.

- ``partiel`` : hypothèse provisoire, susceptible d'être remplacée (texte de l'énoncé en cours).
- ``final`` : segment définitif ; la transcription d'un appel est la suite des segments finals.
- ``complet`` : transcription complète de référence donnée par le fournisseur en fin de flux
  (Mistral ``transcription.done``) ; quand elle existe, elle remplace la suite des finals.
"""

Horloge = Callable[[], float]


@dataclass(frozen=True)
class AudioFormat:
    """Format du flux envoyé : PCM 16 bits signé petit-boutiste (``pcm_s16le``)."""

    sample_rate: int = 8000
    channels: int = 1
    sample_width: int = 2

    @property
    def encoding(self) -> str:
        return "pcm_s16le"

    def octets_par_seconde(self) -> int:
        return self.sample_rate * self.channels * self.sample_width


@dataclass(frozen=True)
class TranscriptEvent:
    """Événement reçu d'un fournisseur.

    ``recu_a`` est l'instant de réception **côté client** (horloge monotone du processus,
    en secondes), mesuré dès la lecture du message sur la connexion : c'est la base de la
    mesure de latence de bout en bout. ``debut_s`` et ``fin_s`` sont les horodatages dans
    l'audio quand le fournisseur les donne (sinon ``None``).
    """

    kind: KindEvenement
    texte: str
    recu_a: float
    debut_s: float | None = None
    fin_s: float | None = None


class ErreurFournisseur(RuntimeError):
    """Erreur renvoyée par un fournisseur ou par la connexion (message sans secret)."""


class CleManquante(ErreurFournisseur):
    """La variable d'environnement de la clé n'est pas définie (son nom seul est cité)."""

    def __init__(self, variable: str) -> None:
        super().__init__(f"variable d'environnement {variable} absente ou vide")
        self.variable = variable


@runtime_checkable
class StreamingSTT(Protocol):
    """Contrat commun des adaptateurs STT en flux."""

    nom: str
    modele: str

    def transcrire(
        self,
        audio: AsyncIterable[bytes],
        format_audio: AudioFormat,
        langue: str,
    ) -> AsyncIterator[TranscriptEvent]:
        """Transcrit le flux ``audio`` au fil de l'eau.

        L'adaptateur envoie chaque bloc dès qu'il le reçoit (le rythme est imposé par
        l'appelant), signale la fin du flux au fournisseur quand ``audio`` est épuisé, puis
        rend les événements restants jusqu'à la fin de session.
        """
        ...


@dataclass(frozen=True)
class ConfigFournisseur:
    """Paramètres d'un fournisseur, lus en configuration (jamais en dur dans le code)."""

    nom: str
    modele: str
    options: Mapping[str, Any] = field(default_factory=dict)


FabriqueSTT = Callable[[ConfigFournisseur, str | None], StreamingSTT]
"""Signature commune de construction : ``fabrique(config, cle_api)``."""


def horloge_par_defaut() -> float:
    return time.monotonic()
