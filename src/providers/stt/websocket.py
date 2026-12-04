"""Socle commun des adaptateurs STT qui parlent à leur fournisseur par WebSocket.

La connexion passe par un *connecteur* injectable : en production, la bibliothèque
``websockets`` ; dans les tests, un double qui joue un scénario de messages, sans réseau.
"""

from __future__ import annotations

import asyncio
import contextlib
import json
from collections.abc import AsyncIterable, AsyncIterator, Mapping, Sequence
from contextlib import AbstractAsyncContextManager, asynccontextmanager
from typing import Any, Protocol

from providers.stt.base import (
    AudioFormat,
    ErreurFournisseur,
    Horloge,
    TranscriptEvent,
    horloge_par_defaut,
)


class ConnexionFermee(Exception):
    """La connexion a été fermée (normalement ou non) par le serveur."""


class ConnexionWS(Protocol):
    async def send(self, message: str | bytes) -> None: ...

    async def recv(self) -> str | bytes: ...


class Connecteur(Protocol):
    def __call__(
        self, url: str, entetes: Mapping[str, str]
    ) -> AbstractAsyncContextManager[ConnexionWS]: ...


class _ConnexionWebsockets:
    def __init__(self, ws: Any) -> None:
        self._ws = ws

    async def send(self, message: str | bytes) -> None:
        from websockets.exceptions import ConnectionClosed

        try:
            await self._ws.send(message)
        except ConnectionClosed as exc:
            raise ConnexionFermee(_motif_fermeture(exc)) from None

    async def recv(self) -> str | bytes:
        from websockets.exceptions import ConnectionClosed

        try:
            message: str | bytes = await self._ws.recv()
        except ConnectionClosed as exc:
            raise ConnexionFermee(_motif_fermeture(exc)) from None
        return message


def _motif_fermeture(exc: Any) -> str:
    rcvd = getattr(exc, "rcvd", None)
    if rcvd is None:
        return "connexion fermée sans trame de fermeture"
    return f"code {rcvd.code} {rcvd.reason}".strip()


@asynccontextmanager
async def connecteur_websockets(url: str, entetes: Mapping[str, str]) -> AsyncIterator[ConnexionWS]:
    """Connecteur réel. Les en-têtes (qui portent la clé) ne sont jamais journalisés."""
    from websockets.asyncio.client import connect
    from websockets.exceptions import InvalidStatus

    try:
        async with connect(url, additional_headers=dict(entetes), max_size=None) as ws:
            yield _ConnexionWebsockets(ws)
    except InvalidStatus as exc:
        # On ne cite que le code HTTP : ni l'URL (jeton temporaire de Gladia) ni les en-têtes.
        raise ErreurFournisseur(
            f"connexion WebSocket refusée (HTTP {exc.response.status_code})"
        ) from None


class _Fin:
    pass


_FIN = _Fin()


class AdaptateurWebSocket:
    """Envoie l'audio et lit les réponses en parallèle, puis rend les événements dans l'ordre.

    Les sous-classes décrivent le protocole du fournisseur : URL et en-têtes, messages
    d'ouverture, encodage d'un bloc audio, message de fin, lecture d'un message reçu.
    """

    nom: str = "abstrait"

    def __init__(
        self,
        modele: str,
        cle_api: str | None,
        options: Mapping[str, Any],
        *,
        connecteur: Connecteur | None = None,
        horloge: Horloge | None = None,
    ) -> None:
        self.modele = modele
        self._cle_api = cle_api
        self.options = dict(options)
        self._connecteur: Connecteur = connecteur or connecteur_websockets
        self._horloge: Horloge = horloge or horloge_par_defaut
        self.delai_fin_s = float(self.options.get("delai_fin_s", 15.0))

    def __repr__(self) -> str:  # la clé n'apparaît jamais
        return f"{type(self).__name__}(nom={self.nom!r}, modele={self.modele!r})"

    # --- À fournir par les sous-classes -------------------------------------------------
    async def preparer(self, format_audio: AudioFormat, langue: str) -> tuple[str, dict[str, str]]:
        raise NotImplementedError

    def messages_ouverture(self, format_audio: AudioFormat, langue: str) -> Sequence[str | bytes]:
        return ()

    def encoder_audio(self, bloc: bytes) -> str | bytes:
        return bloc

    def message_fin(self) -> str | bytes | None:
        raise NotImplementedError

    def interpreter(
        self, message: str | bytes, recu_a: float
    ) -> tuple[list[TranscriptEvent], bool]:
        """Rend les événements du message et ``True`` si la session est terminée."""
        raise NotImplementedError

    # --- Moteur commun ------------------------------------------------------------------
    async def transcrire(
        self,
        audio: AsyncIterable[bytes],
        format_audio: AudioFormat,
        langue: str,
    ) -> AsyncIterator[TranscriptEvent]:
        url, entetes = await self.preparer(format_audio, langue)
        file: asyncio.Queue[TranscriptEvent | _Fin | BaseException] = asyncio.Queue()
        envoi_termine = asyncio.Event()

        async with self._connecteur(url, entetes) as ws:
            for message in self.messages_ouverture(format_audio, langue):
                await ws.send(message)

            async def envoyer() -> None:
                try:
                    async for bloc in audio:
                        await ws.send(self.encoder_audio(bloc))
                    fin = self.message_fin()
                    if fin is not None:
                        await ws.send(fin)
                except ConnexionFermee:
                    pass  # la lecture signalera la fermeture
                except BaseException as exc:
                    await file.put(exc)
                finally:
                    envoi_termine.set()

            async def recevoir() -> None:
                try:
                    while True:
                        try:
                            message = await ws.recv()
                        except ConnexionFermee:
                            break
                        evenements, termine = self.interpreter(message, self._horloge())
                        for evenement in evenements:
                            await file.put(evenement)
                        if termine:
                            break
                except BaseException as exc:
                    await file.put(exc)
                finally:
                    await file.put(_FIN)

            taches = [asyncio.create_task(envoyer()), asyncio.create_task(recevoir())]
            boucle = asyncio.get_running_loop()
            echeance: float | None = None  # fin d'attente, armée une fois l'audio envoyé
            try:
                while True:
                    if envoi_termine.is_set() and echeance is None:
                        echeance = boucle.time() + self.delai_fin_s
                    attente = 0.05 if echeance is None else max(0.0, echeance - boucle.time())
                    try:
                        element = await asyncio.wait_for(file.get(), attente)
                    except TimeoutError:
                        if echeance is not None and boucle.time() >= echeance:
                            raise ErreurFournisseur(
                                f"{self.nom} : aucun message pendant {self.delai_fin_s:g} s "
                                "après la fin de l'audio, pas de fin de session"
                            ) from None
                        continue
                    if isinstance(element, _Fin):
                        break
                    if isinstance(element, BaseException):
                        raise element
                    echeance = None  # chaque message relance l'attente
                    yield element
            finally:
                for tache in taches:
                    tache.cancel()
                for tache in taches:
                    with contextlib.suppress(asyncio.CancelledError, Exception):
                        await tache


def lire_json(message: str | bytes, fournisseur: str) -> dict[str, Any]:
    try:
        donnees = json.loads(message)
    except (ValueError, TypeError):
        raise ErreurFournisseur(f"{fournisseur} : message non JSON reçu") from None
    if not isinstance(donnees, dict):
        raise ErreurFournisseur(f"{fournisseur} : message JSON inattendu")
    return donnees


def cle_obligatoire(cle: str | None, fournisseur: str) -> str:
    if not cle:
        raise ErreurFournisseur(f"{fournisseur} : clé API absente")
    return cle
