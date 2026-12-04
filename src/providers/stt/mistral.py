"""Adaptateur Mistral Voxtral Realtime (transcription en flux par WebSocket).

Documentation vérifiée le 2026-12-04 :
https://docs.mistral.ai/studio/audio/speech-to-text/transcribe-in-realtime

- URL : ``wss://api.mistral.ai/v1/audio/transcriptions/realtime?model=<modèle>`` ;
  en-tête ``Authorization: Bearer <clé>``.
- Client : ``session.update`` (avant tout audio), ``input_audio.append`` (audio en base64),
  ``input_audio.end``.
- Serveur : ``transcription.text.delta`` (texte ajouté, jamais corrigé ensuite),
  ``transcription.done`` (transcription de référence), ``error``.
- ``target_streaming_delay_ms`` : multiple de 80 entre 80 et 1200, ou 2400 (480 conseillé).
"""

from __future__ import annotations

import base64
import json
from collections.abc import Mapping, Sequence
from typing import Any
from urllib.parse import urlencode

from providers.stt.base import AudioFormat, ConfigFournisseur, ErreurFournisseur, TranscriptEvent
from providers.stt.websocket import AdaptateurWebSocket, cle_obligatoire, lire_json

URL_PAR_DEFAUT = "wss://api.mistral.ai/v1/audio/transcriptions/realtime"


class MistralRealtimeSTT(AdaptateurWebSocket):
    nom = "mistral"

    async def preparer(self, format_audio: AudioFormat, langue: str) -> tuple[str, dict[str, str]]:
        cle = cle_obligatoire(self._cle_api, self.nom)
        url = str(self.options.get("url", URL_PAR_DEFAUT))
        return f"{url}?{urlencode({'model': self.modele})}", {"Authorization": f"Bearer {cle}"}

    def messages_ouverture(self, format_audio: AudioFormat, langue: str) -> Sequence[str | bytes]:
        session: dict[str, Any] = {
            "audio_format": {
                "encoding": format_audio.encoding,
                "sample_rate": format_audio.sample_rate,
            },
            "language": langue,
        }
        if "target_streaming_delay_ms" in self.options:
            session["target_streaming_delay_ms"] = int(self.options["target_streaming_delay_ms"])
        if self.options.get("context_bias"):
            session["context_bias"] = list(self.options["context_bias"])
        return (json.dumps({"type": "session.update", "session": session}),)

    def encoder_audio(self, bloc: bytes) -> str:
        return json.dumps(
            {"type": "input_audio.append", "audio": base64.b64encode(bloc).decode("ascii")}
        )

    def message_fin(self) -> str:
        return json.dumps({"type": "input_audio.end"})

    def interpreter(
        self, message: str | bytes, recu_a: float
    ) -> tuple[list[TranscriptEvent], bool]:
        donnees = lire_json(message, self.nom)
        type_message = donnees.get("type")
        if type_message == "transcription.text.delta":
            texte = str(donnees.get("text", ""))
            if not texte.strip():
                return [], False
            # Les deltas ne sont jamais corrigés : ce sont des segments définitifs.
            return [TranscriptEvent("final", texte, recu_a)], False
        if type_message == "transcription.done":
            return [TranscriptEvent("complet", str(donnees.get("text", "")), recu_a)], True
        if type_message == "error":
            erreur = donnees.get("error")
            detail = erreur.get("message", "") if isinstance(erreur, Mapping) else str(erreur)
            raise ErreurFournisseur(f"{self.nom} : {detail}")
        return [], False


def fabrique(config: ConfigFournisseur, cle_api: str | None) -> MistralRealtimeSTT:
    return MistralRealtimeSTT(config.modele, cle_api, config.options)
