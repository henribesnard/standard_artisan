"""Transcription en flux (STT) : interface commune et adaptateurs.

Les adaptateurs sont désignés en configuration par un chemin ``module:fabrique`` et chargés
par :func:`providers.stt.registre.charger_fabrique` : le code appelant ne les importe pas.
"""

from providers.stt.base import (
    AudioFormat,
    CleManquante,
    ConfigFournisseur,
    ErreurFournisseur,
    FabriqueSTT,
    StreamingSTT,
    TranscriptEvent,
)
from providers.stt.registre import charger_fabrique, construire

__all__ = [
    "AudioFormat",
    "CleManquante",
    "ConfigFournisseur",
    "ErreurFournisseur",
    "FabriqueSTT",
    "StreamingSTT",
    "TranscriptEvent",
    "charger_fabrique",
    "construire",
]
