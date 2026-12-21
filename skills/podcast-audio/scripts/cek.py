"""Cek mutu: dengarkan ulang audio dengan Whisper lokal, bandingkan dengan naskah.

Pakai: python cek.py dialog.txt podcast.wav
Lolos bila bahasa terdeteksi Indonesia dan WER (kata yang salah) di bawah 5 persen.
"""
import re
import sys


def kata(teks):
    teks = re.sub(r"\[[^\]]*\]", " ", teks.lower())
    return re.findall(r"[a-z0-9]+", teks)


def naskah_kata(path):
    hasil = []
    for baris in open(path, encoding="utf-8"):
        m = re.match(r"\s*[AB]\s*:\s*(.+)", baris)
        if m:
            hasil += kata(m.group(1))
    return hasil


def wer(acuan, dengar):
    """Jarak edit per kata dibagi jumlah kata acuan."""
    d = list(range(len(dengar) + 1))
    for i, a in enumerate(acuan, 1):
        lama, d[0] = d[0], i
        for j, b in enumerate(dengar, 1):
            lama, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, lama + (a != b))
    return d[-1] / max(len(acuan), 1)


def audio_16k(path):
    """Baca WAV, jadikan mono 16 kHz (format masukan Whisper)."""
    import numpy as np
    import soundfile as sf
    data, sr = sf.read(path, dtype="float32", always_2d=True)
    data = data.mean(axis=1)
    n = int(len(data) * 16000 / sr)
    return np.interp(np.linspace(0, len(data) - 1, n), np.arange(len(data)), data).astype(np.float32)


def main():
    naskah, audio = sys.argv[1], sys.argv[2]
    from faster_whisper import WhisperModel
    model = WhisperModel("large-v3", device="cuda", compute_type="float16")
    segmen, info = model.transcribe(audio_16k(audio), beam_size=5, language=None)
    dengar = kata(" ".join(s.text for s in segmen))
    nilai = wer(naskah_kata(naskah), dengar)
    print(f"Bahasa terdeteksi: {info.language} ({info.language_probability:.2f})")
    print(f"WER: {nilai * 100:.1f} persen")
    lolos = info.language == "id" and nilai < 0.05
    print("LOLOS" if lolos else "BELUM LOLOS: dengarkan bagian yang salah, perbaiki naskah, render ulang")
    sys.exit(0 if lolos else 1)


if __name__ == "__main__":
    main()
