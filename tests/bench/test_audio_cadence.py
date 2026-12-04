"""Audio (canal, rééchantillonnage 8 kHz, énoncés) et envoi cadencé en temps réel."""

from __future__ import annotations

import asyncio
import time
import wave
from pathlib import Path

import numpy as np
from bench.audio import decouper, detecter_enonces, preparer_audio, vers_pcm16
from bench.cadence import EnvoiCadence


def ecrire_wav(chemin: Path, canaux: list[np.ndarray], frequence: int) -> None:
    donnees = np.stack(canaux, axis=1)
    with wave.open(str(chemin), "wb") as w:
        w.setnchannels(len(canaux))
        w.setsampwidth(2)
        w.setframerate(frequence)
        w.writeframes(np.round(donnees * 32767).astype("<i2").tobytes())


def sinus(
    frequence_signal: float, duree: float, frequence: int, amplitude: float = 0.5
) -> np.ndarray:
    t = np.arange(int(duree * frequence)) / frequence
    return np.asarray(amplitude * np.sin(2 * np.pi * frequence_signal * t))


def test_canal_et_reechantillonnage(tmp_path: Path) -> None:
    chemin = tmp_path / "a.wav"
    gauche = sinus(440, 1.0, 16000)
    droite = np.zeros_like(gauche)
    ecrire_wav(chemin, [droite, gauche], 16000)  # la voix est sur le canal 2
    audio = preparer_audio(chemin, canal=2, frequence_hz=8000)
    assert audio.reechantillonne and audio.frequence_source_hz == 16000
    assert audio.nb_canaux_source == 2
    assert audio.duree_s == 1.0
    signal = np.frombuffer(audio.pcm, dtype="<i2").astype(float) / 32768
    # le 440 Hz est conservé (pic du spectre), à amplitude voisine de 0,5
    spectre = np.abs(np.fft.rfft(signal))
    assert abs(np.argmax(spectre) * 8000 / len(signal) - 440) < 2
    assert 0.45 < np.max(np.abs(signal[100:-100])) < 0.55
    silence = preparer_audio(chemin, canal=1, frequence_hz=8000)
    assert not any(np.frombuffer(silence.pcm, dtype="<i2"))


def test_pas_de_reechantillonnage_a_8_khz(tmp_path: Path) -> None:
    chemin = tmp_path / "a.wav"
    signal = sinus(300, 0.5, 8000)
    ecrire_wav(chemin, [signal], 8000)
    audio = preparer_audio(chemin, canal=1)
    assert not audio.reechantillonne
    assert audio.pcm == vers_pcm16(np.round(signal * 32767) / 32767)


def test_decoupage_et_enonces() -> None:
    f = 8000
    signal = np.concatenate(
        [np.zeros(f // 2), sinus(200, 1.0, f), np.zeros(f // 5), sinus(200, 0.5, f), np.zeros(f)]
    )
    blocs = decouper(vers_pcm16(signal), f, 20)
    assert all(len(b) == 320 for b in blocs)
    assert len(blocs) == 160  # 3,2 s / 20 ms
    # 200 ms de silence < 500 ms : un seul énoncé, de 0,5 s à 2,2 s
    assert [(e.debut, e.fin) for e in detecter_enonces(blocs)] == [(25, 110)]
    # avec un silence minimal de 100 ms : deux énoncés
    enonces = detecter_enonces(blocs, silence_min_ms=100)
    assert [(e.debut, e.fin) for e in enonces] == [(25, 75), (85, 110)]


def test_dernier_bloc_complete() -> None:
    assert decouper(b"\x01\x00" * 170, 8000, 20)[-1] == b"\x01\x00" * 10 + b"\x00" * 300


class HorlogeFictive:
    def __init__(self) -> None:
        self.t = 100.0
        self.attentes: list[float] = []

    def __call__(self) -> float:
        return self.t

    async def attendre(self, duree: float) -> None:
        self.attentes.append(duree)
        self.t += duree + 0.003  # le système réveille toujours un peu en retard


def test_cadence_echeances_absolues_sans_derive() -> None:
    horloge = HorlogeFictive()
    envoi = EnvoiCadence([b"x"] * 50, 0.02, horloge=horloge, attendre=horloge.attendre)

    async def consommer() -> None:
        async for _ in envoi:
            pass

    asyncio.run(consommer())
    # le bloc i part à t0 + (i + 1) x 20 ms (+ le retard de réveil), sans retard cumulé
    for i, instant in enumerate(envoi.instants_envoi):
        assert abs(instant - (100.0 + (i + 1) * 0.02)) < 0.0035
    assert envoi.instants_envoi[-1] - 100.0 < 1.0 + 0.0035


def test_cadence_reelle_mesuree() -> None:
    """Horloge réelle : aucun bloc ne part avant son échéance t0 + (i + 1) x 20 ms.

    Les bornes hautes sont larges : un retard de l'ordonnanceur ne doit pas faire échouer le
    test (recette 1, m3), seule une avance trahirait un envoi plus rapide que le temps réel.
    """
    envoi = EnvoiCadence([b"x"] * 25, 0.02)

    async def consommer() -> float:
        debut = time.monotonic()
        async for _ in envoi:
            pass
        return time.monotonic() - debut

    duree = asyncio.run(consommer())
    assert envoi.t0 is not None
    for i, instant in enumerate(envoi.instants_envoi):
        assert instant >= envoi.t0 + (i + 1) * 0.02 - 1e-6
    assert 0.5 <= duree < 2.0
