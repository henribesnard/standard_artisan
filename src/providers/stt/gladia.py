"""Adaptateur Gladia (API Live v2) en flux par WebSocket.

Documentation vérifiée le 2026-12-04 :
https://docs.gladia.io/api-reference/v2/live/init et
https://docs.gladia.io/api-reference/v2/live/websocket

- Ouverture : ``POST https://api.gladia.io/v2/live`` (en-tête ``x-gladia-key``, paramètre
  de requête facultatif ``region`` = ``eu-west`` ou ``us-west``), corps JSON (``encoding``
  ``wav/pcm``, ``bit_depth``, ``sample_rate``, ``channels``, ``model``, ``endpointing``,
  ``language_config``, ``messages_config``). La réponse donne ``url``, l'adresse WebSocket
  qui porte un jeton temporaire : elle n'est jamais journalisée.
- Client : audio brut en trames binaires, puis ``{"type": "stop_recording"}``.
- Serveur : ``transcript`` (``data.is_final``, ``data.utterance.text``, ``start``, ``end``),
  ``post_final_transcript`` (fin de session), ``speech_start``, ``speech_end``…
- Modèles (page « Models », même date) : seul ``solaria-1`` est indiqué pour le temps réel ;
  ``solaria-3`` y est donné pour l'audio préenregistré, alors que la page des tarifs affiche
  un prix temps réel pour Solaria-3. Le modèle est donc en configuration, à confirmer en P0-05.
"""

from __future__ import annotations

import asyncio
import json
import urllib.error
import urllib.request
from collections.abc import Awaitable, Callable, Mapping
from typing import Any
from urllib.parse import urlencode

from providers.stt.base import (
    AudioFormat,
    ConfigFournisseur,
    ErreurFournisseur,
    Horloge,
    KindEvenement,
    TranscriptEvent,
)
from providers.stt.websocket import AdaptateurWebSocket, Connecteur, cle_obligatoire, lire_json

URL_INIT_PAR_DEFAUT = "https://api.gladia.io/v2/live"

PosteurJSON = Callable[[str, Mapping[str, str], Mapping[str, Any]], Awaitable[dict[str, Any]]]


def _poster_urllib_sync(
    url: str, entetes: Mapping[str, str], corps: Mapping[str, Any]
) -> dict[str, Any]:
    requete = urllib.request.Request(
        url,
        data=json.dumps(corps).encode("utf-8"),
        headers={**entetes, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(requete, timeout=30) as reponse:
            donnees = json.loads(reponse.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        motif = f"ouverture de session refusée (HTTP {exc.code})"
        raise ErreurFournisseur(f"gladia : {motif}") from None
    except urllib.error.URLError as exc:
        motif = f"ouverture de session impossible ({exc.reason})"
        raise ErreurFournisseur(f"gladia : {motif}") from None
    if not isinstance(donnees, dict):
        raise ErreurFournisseur("gladia : réponse d'ouverture inattendue")
    return donnees


async def poster_urllib(
    url: str, entetes: Mapping[str, str], corps: Mapping[str, Any]
) -> dict[str, Any]:
    return await asyncio.to_thread(_poster_urllib_sync, url, entetes, corps)


class GladiaLiveSTT(AdaptateurWebSocket):
    nom = "gladia"

    def __init__(
        self,
        modele: str,
        cle_api: str | None,
        options: Mapping[str, Any],
        *,
        connecteur: Connecteur | None = None,
        horloge: Horloge | None = None,
        posteur: PosteurJSON | None = None,
    ) -> None:
        super().__init__(modele, cle_api, options, connecteur=connecteur, horloge=horloge)
        self._posteur: PosteurJSON = posteur or poster_urllib

    def corps_init(self, format_audio: AudioFormat, langue: str) -> dict[str, Any]:
        corps: dict[str, Any] = {
            "encoding": "wav/pcm",
            "bit_depth": format_audio.sample_width * 8,
            "sample_rate": format_audio.sample_rate,
            "channels": format_audio.channels,
            "model": self.modele,
            "language_config": {"languages": [langue], "code_switching": False},
            "messages_config": {
                "receive_partial_transcripts": True,
                "receive_final_transcripts": True,
            },
        }
        if "endpointing" in self.options:
            corps["endpointing"] = float(self.options["endpointing"])
        if "maximum_duration_without_endpointing" in self.options:
            corps["maximum_duration_without_endpointing"] = float(
                self.options["maximum_duration_without_endpointing"]
            )
        return corps

    async def preparer(self, format_audio: AudioFormat, langue: str) -> tuple[str, dict[str, str]]:
        cle = cle_obligatoire(self._cle_api, self.nom)
        url = str(self.options.get("url_init", URL_INIT_PAR_DEFAUT))
        region = self.options.get("region")
        if region:
            url = f"{url}?{urlencode({'region': region})}"
        reponse = await self._posteur(
            url, {"x-gladia-key": cle}, self.corps_init(format_audio, langue)
        )
        url_ws = reponse.get("url")
        if not isinstance(url_ws, str) or not url_ws:
            raise ErreurFournisseur("gladia : la réponse d'ouverture ne donne pas d'URL WebSocket")
        return url_ws, {}

    def message_fin(self) -> str:
        return json.dumps({"type": "stop_recording"})

    def interpreter(
        self, message: str | bytes, recu_a: float
    ) -> tuple[list[TranscriptEvent], bool]:
        donnees = lire_json(message, self.nom)
        type_message = donnees.get("type")
        if type_message == "transcript":
            data = donnees.get("data") or {}
            enonce = data.get("utterance") or {}
            texte = str(enonce.get("text", ""))
            if not texte.strip():
                return [], False
            debut, fin = enonce.get("start"), enonce.get("end")
            kind: KindEvenement = "final" if data.get("is_final") else "partiel"
            return [
                TranscriptEvent(
                    kind,
                    texte.strip(),
                    recu_a,
                    float(debut) if debut is not None else None,
                    float(fin) if fin is not None else None,
                )
            ], False
        if type_message == "error":
            detail = donnees.get("error") or donnees.get("message")
            raise ErreurFournisseur(f"{self.nom} : {detail}")
        return [], type_message in ("post_final_transcript", "end_session")


def fabrique(config: ConfigFournisseur, cle_api: str | None) -> GladiaLiveSTT:
    return GladiaLiveSTT(config.modele, cle_api, config.options)
