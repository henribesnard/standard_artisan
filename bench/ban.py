"""Post-traitement BAN : géocodage de l'adresse extraite par l'API de la Géoplateforme.

L'API Adresse (api-adresse.data.gouv.fr) a été transférée à l'IGN : l'adresse actuelle est
``https://data.geopf.fr/geocodage/search`` (annonce data.gouv.fr du 3 avril 2025, consultée le
2026-12-04). Requête : ``q`` (texte libre), ``index=address``, ``limit=1`` ; réponse GeoJSON,
libellé dans ``features[0].properties.label`` et score dans ``properties.score``.

Les réponses sont gardées dans un cache JSON du dossier de sortie : un rapport recalculé
interroge l'API au plus une fois par requête, et reste identique d'une fois à l'autre.
"""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Protocol


@dataclass(frozen=True)
class ResultatBAN:
    libelle: str
    score: float


class Geocodeur(Protocol):
    def __call__(self, requete: str) -> ResultatBAN | None: ...


class ErreurBAN(RuntimeError):
    pass


class GeocodeurBAN:
    def __init__(
        self,
        url: str,
        index: str = "address",
        cache: Path | None = None,
        pause_s: float = 0.05,
    ) -> None:
        self.url = url
        self.index = index
        self.cache_chemin = cache
        self.pause_s = pause_s
        self._cache: dict[str, dict[str, object] | None] = {}
        if cache is not None and cache.exists():
            self._cache = json.loads(cache.read_text(encoding="utf-8"))

    def _interroger(self, requete: str) -> dict[str, object] | None:
        parametres = urllib.parse.urlencode({"q": requete, "index": self.index, "limit": 1})
        try:
            with urllib.request.urlopen(f"{self.url}?{parametres}", timeout=20) as reponse:
                donnees = json.loads(reponse.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            raise ErreurBAN(f"géocodage BAN refusé (HTTP {exc.code})") from None
        except urllib.error.URLError as exc:
            raise ErreurBAN(f"géocodage BAN impossible ({exc.reason})") from None
        finally:
            time.sleep(self.pause_s)
        features = donnees.get("features") or []
        if not features:
            return None
        proprietes = features[0].get("properties", {})
        return {
            "label": str(proprietes.get("label", "")),
            "score": float(proprietes.get("score", 0)),
        }

    def __call__(self, requete: str) -> ResultatBAN | None:
        if requete not in self._cache:
            self._cache[requete] = self._interroger(requete)
            if self.cache_chemin is not None:
                self.cache_chemin.write_text(
                    json.dumps(self._cache, ensure_ascii=False, indent=1, sort_keys=True),
                    encoding="utf-8",
                )
        brut = self._cache[requete]
        if brut is None:
            return None
        return ResultatBAN(str(brut["label"]), float(str(brut["score"])))
