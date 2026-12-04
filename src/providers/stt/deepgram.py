"""Adaptateur Deepgram (Nova-3) en flux par WebSocket.

Documentation vérifiée le 2026-12-04 :
https://developers.deepgram.com/reference/speech-to-text/listen-streaming

- URL : ``wss://api.deepgram.com/v1/listen`` avec les paramètres en requête (``model``,
  ``language``, ``encoding``, ``sample_rate``, ``channels``, ``interim_results``,
  ``endpointing``…) ; en-tête ``Authorization: Token <clé>``.
- Client : audio brut en trames binaires, puis ``{"type": "CloseStream"}``.
- Serveur : ``Results`` (``is_final``, ``speech_final``,
  ``channel.alternatives[0].transcript``, ``start``, ``duration``), ``Metadata``,
  ``UtteranceEnd``, ``SpeechStarted``, ``Error``.
"""

from __future__ import annotations

import json
from collections.abc import Mapping
from typing import Any
from urllib.parse import urlencode

from providers.stt.base import (
    AudioFormat,
    ConfigFournisseur,
    ErreurFournisseur,
    KindEvenement,
    TranscriptEvent,
)
from providers.stt.websocket import AdaptateurWebSocket, cle_obligatoire, lire_json

URL_PAR_DEFAUT = "wss://api.deepgram.com/v1/listen"


def _valeur_requete(valeur: Any) -> str:
    if isinstance(valeur, bool):
        return "true" if valeur else "false"
    return str(valeur)


class DeepgramSTT(AdaptateurWebSocket):
    nom = "deepgram"

    async def preparer(self, format_audio: AudioFormat, langue: str) -> tuple[str, dict[str, str]]:
        cle = cle_obligatoire(self._cle_api, self.nom)
        parametres: dict[str, str] = {
            "model": self.modele,
            "language": langue,
            "encoding": "linear16",
            "sample_rate": str(format_audio.sample_rate),
            "channels": str(format_audio.channels),
            "interim_results": "true",
        }
        supplementaires = self.options.get("parametres", {})
        if isinstance(supplementaires, Mapping):
            for nom, valeur in supplementaires.items():
                parametres[str(nom)] = _valeur_requete(valeur)
        url = str(self.options.get("url", URL_PAR_DEFAUT))
        return f"{url}?{urlencode(parametres)}", {"Authorization": f"Token {cle}"}

    def message_fin(self) -> str:
        return json.dumps({"type": "CloseStream"})

    def interpreter(
        self, message: str | bytes, recu_a: float
    ) -> tuple[list[TranscriptEvent], bool]:
        donnees = lire_json(message, self.nom)
        type_message = donnees.get("type")
        if type_message == "Results":
            alternatives = donnees.get("channel", {}).get("alternatives", [])
            texte = str(alternatives[0].get("transcript", "")) if alternatives else ""
            if not texte.strip():
                return [], False
            debut = donnees.get("start")
            duree = donnees.get("duration")
            debut_s = float(debut) if debut is not None else None
            fin_s = debut_s + float(duree) if debut_s is not None and duree is not None else None
            kind: KindEvenement = "final" if donnees.get("is_final") else "partiel"
            return [TranscriptEvent(kind, texte, recu_a, debut_s, fin_s)], False
        if type_message == "Error":
            detail = donnees.get("description") or donnees.get("message") or ""
            raise ErreurFournisseur(f"{self.nom} : {detail}")
        # Metadata, UtteranceEnd, SpeechStarted : sans texte. La session se termine quand le
        # serveur ferme la connexion après CloseStream.
        return [], False


def fabrique(config: ConfigFournisseur, cle_api: str | None) -> DeepgramSTT:
    return DeepgramSTT(config.modele, cle_api, config.options)
