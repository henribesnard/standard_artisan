"""Adaptateurs STT testés avec un double de WebSocket : ni clé réelle, ni réseau."""

from __future__ import annotations

import asyncio
import base64
import json
from collections.abc import AsyncIterator, Mapping
from contextlib import asynccontextmanager
from typing import Any

import pytest

from providers.stt import AudioFormat, CleManquante, ConfigFournisseur, StreamingSTT, construire
from providers.stt.base import ErreurFournisseur, TranscriptEvent
from providers.stt.deepgram import DeepgramSTT
from providers.stt.gladia import GladiaLiveSTT
from providers.stt.mistral import MistralRealtimeSTT
from providers.stt.websocket import ConnexionFermee

CLE = "cle-factice-de-test-0000"
FORMAT = AudioFormat(sample_rate=8000)


class FauxServeur:
    """Joue un scénario : à chaque message reçu du client, répond selon ``reponses``."""

    def __init__(self, reponses: Any, fermer_apres_fin: bool = True) -> None:
        self.reponses = reponses
        self.recus: list[str | bytes] = []
        self.url = ""
        self.entetes: dict[str, str] = {}
        self.file: asyncio.Queue[str | bytes | None] = asyncio.Queue()
        self.fermer_apres_fin = fermer_apres_fin

    @asynccontextmanager
    async def __call__(self, url: str, entetes: Mapping[str, str]) -> AsyncIterator[FauxServeur]:
        self.url, self.entetes = url, dict(entetes)
        yield self

    async def send(self, message: str | bytes) -> None:
        self.recus.append(message)
        for reponse in self.reponses(message, len(self.recus)):
            await self.file.put(reponse)

    async def recv(self) -> str | bytes:
        message = await self.file.get()
        if message is None:
            raise ConnexionFermee("fin")
        return message


async def audio(n: int = 3) -> AsyncIterator[bytes]:
    for i in range(n):
        yield bytes([i]) * 320


async def collecter(stt: StreamingSTT, n: int = 3) -> list[TranscriptEvent]:
    return [e async for e in stt.transcrire(audio(n), FORMAT, "fr")]


def test_mistral_protocole() -> None:
    def reponses(message: str | bytes, rang: int) -> list[str | None]:
        donnees = json.loads(message)
        if donnees["type"] == "input_audio.append" and rang == 3:
            return [json.dumps({"type": "transcription.text.delta", "text": "bonjour "})]
        if donnees["type"] == "input_audio.end":
            return [
                json.dumps({"type": "transcription.text.delta", "text": "madame"}),
                json.dumps({"type": "transcription.done", "text": "bonjour madame"}),
            ]
        return []

    serveur = FauxServeur(reponses)
    stt = MistralRealtimeSTT(
        "voxtral-mini-transcribe-realtime-3",
        CLE,
        {"target_streaming_delay_ms": 480},
        connecteur=serveur,
    )
    evenements = asyncio.run(collecter(stt))
    assert [(e.kind, e.texte) for e in evenements] == [
        ("final", "bonjour "),
        ("final", "madame"),
        ("complet", "bonjour madame"),
    ]
    assert serveur.url.endswith("?model=voxtral-mini-transcribe-realtime-3")
    assert serveur.entetes == {"Authorization": f"Bearer {CLE}"}
    envoyes = [json.loads(m) for m in serveur.recus]
    assert envoyes[0] == {
        "type": "session.update",
        "session": {
            "audio_format": {"encoding": "pcm_s16le", "sample_rate": 8000},
            "language": "fr",
            "target_streaming_delay_ms": 480,
        },
    }
    assert [m["type"] for m in envoyes[1:]] == ["input_audio.append"] * 3 + ["input_audio.end"]
    assert base64.b64decode(envoyes[2]["audio"]) == b"\x01" * 320
    assert CLE not in repr(stt)


def test_mistral_erreur() -> None:
    def reponses(message: str | bytes, rang: int) -> list[str]:
        if rang == 1:
            return [json.dumps({"type": "error", "error": {"message": "délai invalide"}})]
        return []

    stt = MistralRealtimeSTT("m", CLE, {}, connecteur=FauxServeur(reponses))
    with pytest.raises(ErreurFournisseur, match="délai invalide"):
        asyncio.run(collecter(stt))


def test_deepgram_protocole() -> None:
    def resultat(texte: str, final: bool, debut: float) -> str:
        return json.dumps(
            {
                "type": "Results",
                "is_final": final,
                "start": debut,
                "duration": 0.5,
                "channel": {"alternatives": [{"transcript": texte}]},
            }
        )

    def reponses(message: str | bytes, rang: int) -> list[str | None]:
        if rang == 2:
            return [resultat("bonj", False, 0.0), resultat("", False, 0.0)]
        if isinstance(message, str) and json.loads(message)["type"] == "CloseStream":
            return [resultat("bonjour", True, 0.0), json.dumps({"type": "Metadata"}), None]
        return []

    serveur = FauxServeur(reponses)
    stt = DeepgramSTT(
        "nova-3", CLE, {"parametres": {"endpointing": 300, "punctuate": True}}, connecteur=serveur
    )
    evenements = asyncio.run(collecter(stt))
    assert [(e.kind, e.texte, e.debut_s, e.fin_s) for e in evenements] == [
        ("partiel", "bonj", 0.0, 0.5),
        ("final", "bonjour", 0.0, 0.5),
    ]
    assert serveur.entetes == {"Authorization": f"Token {CLE}"}
    assert serveur.url.startswith("wss://api.deepgram.com/v1/listen?")
    for parametre in (
        "model=nova-3",
        "language=fr",
        "encoding=linear16",
        "sample_rate=8000",
        "interim_results=true",
        "endpointing=300",
        "punctuate=true",
    ):
        assert parametre in serveur.url
    assert serveur.recus[:3] == [b"\x00" * 320, b"\x01" * 320, b"\x02" * 320]
    assert json.loads(serveur.recus[3]) == {"type": "CloseStream"}


def test_gladia_protocole() -> None:
    appels_init: list[tuple[str, dict[str, str], dict[str, Any]]] = []

    async def posteur(
        url: str, entetes: Mapping[str, str], corps: Mapping[str, Any]
    ) -> dict[str, Any]:
        appels_init.append((url, dict(entetes), dict(corps)))
        return {"id": "x", "url": "wss://api.gladia.io/v2/live?token=jeton-temporaire"}

    def transcript(texte: str, final: bool) -> str:
        return json.dumps(
            {
                "type": "transcript",
                "data": {
                    "is_final": final,
                    "utterance": {"text": texte, "start": 0.2, "end": 0.9},
                },
            }
        )

    def reponses(message: str | bytes, rang: int) -> list[str | None]:
        if rang == 1:
            return [transcript("bon", False)]
        if isinstance(message, str):
            return [transcript(" bonjour ", True), json.dumps({"type": "post_final_transcript"})]
        return []

    serveur = FauxServeur(reponses)
    stt = GladiaLiveSTT(
        "solaria-1",
        CLE,
        {"region": "eu-west", "endpointing": 0.3},
        connecteur=serveur,
        posteur=posteur,
    )
    evenements = asyncio.run(collecter(stt))
    assert [(e.kind, e.texte, e.debut_s, e.fin_s) for e in evenements] == [
        ("partiel", "bon", 0.2, 0.9),
        ("final", "bonjour", 0.2, 0.9),
    ]
    url, entetes, corps = appels_init[0]
    assert url == "https://api.gladia.io/v2/live?region=eu-west"
    assert entetes == {"x-gladia-key": CLE}
    assert corps["encoding"] == "wav/pcm" and corps["bit_depth"] == 16
    assert corps["sample_rate"] == 8000 and corps["channels"] == 1
    assert corps["model"] == "solaria-1" and corps["endpointing"] == 0.3
    assert corps["language_config"]["languages"] == ["fr"]
    assert corps["messages_config"]["receive_partial_transcripts"] is True
    assert serveur.url.endswith("token=jeton-temporaire") and serveur.entetes == {}
    assert json.loads(serveur.recus[-1]) == {"type": "stop_recording"}


def test_attente_bornee_apres_la_fin_de_l_audio() -> None:
    serveur = FauxServeur(lambda message, rang: [])  # le serveur ne répond jamais
    stt = DeepgramSTT("nova-3", CLE, {"delai_fin_s": 0.2}, connecteur=serveur)
    with pytest.raises(ErreurFournisseur, match="pas de fin de session"):
        asyncio.run(collecter(stt))


def test_les_trois_adaptateurs_respectent_l_interface() -> None:
    for classe in (MistralRealtimeSTT, GladiaLiveSTT, DeepgramSTT):
        assert isinstance(classe("m", CLE, {}), StreamingSTT)


def test_construction_par_configuration_et_cle() -> None:
    config = ConfigFournisseur("deepgram", "nova-3", {})
    stt = construire(
        "providers.stt.deepgram:fabrique", config, "DEEPGRAM_API_KEY", {"DEEPGRAM_API_KEY": CLE}
    )
    assert isinstance(stt, DeepgramSTT) and stt.modele == "nova-3"
    with pytest.raises(CleManquante) as exc:
        construire("providers.stt.deepgram:fabrique", config, "DEEPGRAM_API_KEY", {})
    assert "DEEPGRAM_API_KEY" in str(exc.value)
    with pytest.raises(ValueError, match="module:fabrique"):
        construire("providers.stt.deepgram", config, None, {})


def test_cle_absente_des_erreurs_de_connexion() -> None:
    """Un refus HTTP du connecteur réel ne cite ni l'URL ni les en-têtes."""
    from providers.stt.websocket import connecteur_websockets

    async def essai() -> None:
        async with connecteur_websockets("ws://127.0.0.1:9/", {"Authorization": CLE}):
            pass

    with pytest.raises(Exception) as exc:
        asyncio.run(essai())
    assert CLE not in str(exc.value)
