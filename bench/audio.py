"""Lecture audio, choix du canal, rééchantillonnage contrôlé à 8 kHz et détection de parole.

- Lecture : WAV PCM entier (8, 16, 24 ou 32 bits) par le module standard ``wave``. Un autre
  codage (µ-law, A-law, flottant) est refusé avec un message : convertir au poste n'est pas
  prévu (voir la procédure d'enregistrement de P0-03), le banc ne devine pas.
- Rééchantillonnage : seulement si la fréquence n'est pas celle visée, par filtre polyphasé
  (``scipy.signal.resample_poly``, fenêtre de Kaiser par défaut), et la fréquence d'origine est
  reportée dans les sorties.
- Détection de parole : énergie par trame de 20 ms (seuil en dBFS), pour dater le début et la
  fin de chaque énoncé de l'appelant. C'est une mesure côté banc, identique pour tous les
  fournisseurs : elle sert de base aux latences.
"""

from __future__ import annotations

import math
import wave
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path

import numpy as np
import numpy.typing as npt

Signal = npt.NDArray[np.float64]


class AudioInvalide(ValueError):
    pass


@dataclass(frozen=True)
class AudioPrepare:
    pcm: bytes  # PCM 16 bits signé petit-boutiste, mono, à ``frequence_hz``
    frequence_hz: int
    frequence_source_hz: int
    nb_canaux_source: int
    reechantillonne: bool

    @property
    def duree_s(self) -> float:
        return len(self.pcm) / 2 / self.frequence_hz


def lire_wav(chemin: Path | str) -> tuple[npt.NDArray[np.float64], int]:
    """Rend (échantillons en flottants dans [-1, 1], forme (n, canaux)) et la fréquence."""
    try:
        with wave.open(str(chemin), "rb") as w:
            canaux = w.getnchannels()
            largeur = w.getsampwidth()
            frequence = w.getframerate()
            brut = w.readframes(w.getnframes())
    except (wave.Error, EOFError) as exc:
        raise AudioInvalide(f"{chemin} : WAV PCM entier attendu ({exc})") from None
    if largeur == 1:
        donnees = (np.frombuffer(brut, dtype=np.uint8).astype(np.float64) - 128.0) / 128.0
    elif largeur == 2:
        donnees = np.frombuffer(brut, dtype="<i2").astype(np.float64) / 32768.0
    elif largeur == 3:
        octets = np.frombuffer(brut, dtype=np.uint8).reshape(-1, 3).astype(np.int32)
        entiers = octets[:, 0] | (octets[:, 1] << 8) | (octets[:, 2] << 16)
        entiers = np.where(entiers >= 1 << 23, entiers - (1 << 24), entiers)
        donnees = entiers.astype(np.float64) / float(1 << 23)
    elif largeur == 4:
        donnees = np.frombuffer(brut, dtype="<i4").astype(np.float64) / float(1 << 31)
    else:
        message = f"largeur d'échantillon {largeur} octets non prise en charge"
        raise AudioInvalide(f"{chemin} : {message}")
    return donnees.reshape(-1, canaux), frequence


def reechantillonner(signal: Signal, source_hz: int, cible_hz: int) -> Signal:
    if source_hz == cible_hz:
        return signal
    from scipy.signal import resample_poly  # type: ignore[import-untyped]

    rapport = Fraction(cible_hz, source_hz)
    resultat: Signal = resample_poly(signal, rapport.numerator, rapport.denominator)
    return resultat


def vers_pcm16(signal: Signal) -> bytes:
    borne = np.clip(np.round(signal * 32767.0), -32768, 32767).astype("<i2")
    return borne.tobytes()


def preparer_audio(chemin: Path | str, canal: int, frequence_hz: int = 8000) -> AudioPrepare:
    """Extrait le canal ``canal`` (numéroté à partir de 1) et le ramène à ``frequence_hz``."""
    donnees, source_hz = lire_wav(chemin)
    nb_canaux = donnees.shape[1]
    if not 1 <= canal <= nb_canaux:
        raise AudioInvalide(f"{chemin} : canal {canal} demandé, {nb_canaux} canal(aux) présent(s)")
    mono = donnees[:, canal - 1]
    sortie = reechantillonner(mono, source_hz, frequence_hz)
    return AudioPrepare(
        vers_pcm16(sortie), frequence_hz, source_hz, nb_canaux, source_hz != frequence_hz
    )


def decouper(pcm: bytes, frequence_hz: int, duree_ms: int = 20) -> list[bytes]:
    """Blocs de ``duree_ms`` ; le dernier, s'il est incomplet, est complété par du silence."""
    taille = frequence_hz * duree_ms // 1000 * 2
    blocs = [pcm[i : i + taille] for i in range(0, len(pcm), taille)]
    if blocs and len(blocs[-1]) < taille:
        blocs[-1] = blocs[-1] + b"\x00" * (taille - len(blocs[-1]))
    return blocs


@dataclass(frozen=True)
class Enonce:
    """Énoncé détecté, en indices de trames (fin exclue)."""

    debut: int
    fin: int


def niveau_dbfs(bloc: bytes) -> float:
    echantillons = np.frombuffer(bloc, dtype="<i2").astype(np.float64) / 32768.0
    if echantillons.size == 0:
        return -math.inf
    rms = float(np.sqrt(np.mean(echantillons**2)))
    return 20 * math.log10(rms) if rms > 0 else -math.inf


def detecter_enonces(
    blocs: list[bytes],
    duree_bloc_ms: int = 20,
    seuil_dbfs: float = -40.0,
    silence_min_ms: int = 500,
    parole_min_ms: int = 100,
) -> list[Enonce]:
    """Regroupe les trames au-dessus du seuil en énoncés.

    Deux zones de parole séparées par moins de ``silence_min_ms`` de silence forment un même
    énoncé ; un énoncé plus court que ``parole_min_ms`` est ignoré (clic, bruit bref).
    """
    actives = [niveau_dbfs(b) >= seuil_dbfs for b in blocs]
    silence_max = max(1, silence_min_ms // duree_bloc_ms)
    parole_min = max(1, parole_min_ms // duree_bloc_ms)
    enonces: list[Enonce] = []
    debut: int | None = None
    derniere_active = -1
    for i, active in enumerate(actives):
        if active:
            if debut is None:
                debut = i
            elif i - derniere_active - 1 >= silence_max:
                enonces.append(Enonce(debut, derniere_active + 1))
                debut = i
            derniere_active = i
    if debut is not None:
        enonces.append(Enonce(debut, derniere_active + 1))
    return [e for e in enonces if e.fin - e.debut >= parole_min]
