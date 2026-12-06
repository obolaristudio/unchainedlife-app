#!/usr/bin/env python3
"""tx.py - transcricao palavra a palavra para legendas de Reels.

Usado pelas skills video-falando, video-effects e obolari-instagram.

Regras da operacao:
  - faster-whisper, modelo "small" por padrao (bom custo/beneficio em CPU).
  - audio decodificado com ffmpeg em 16 kHz mono para numpy; NUNCA passar
    caminho de arquivo para o modelo (evita o resample interno dele).
  - word_timestamps ligado, SEM initial_prompt (initial prompt enviesa o texto).
  - --snap ajusta o inicio de cada palavra para o ataque real do audio
    (o whisper costuma adiantar ~0,1 s; legenda adiantada incomoda mais
    que atrasada).

Uso:
  python3 scripts/tx.py video.mp4                      # JSON no stdout
  python3 scripts/tx.py video.mp4 --srt legenda.srt    # SRT por palavra
  python3 scripts/tx.py video.mp4 --model medium --snap
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys

import numpy as np

SR = 16000


def decode(path: str) -> np.ndarray:
    """Decodifica qualquer midia para float32 mono 16 kHz via ffmpeg."""
    cmd = [
        "ffmpeg", "-nostdin", "-threads", "0", "-i", path,
        "-f", "f32le", "-ac", "1", "-ar", str(SR), "-acodec", "pcm_f32le",
        "-loglevel", "error", "-",
    ]
    out = subprocess.run(cmd, capture_output=True, check=True).stdout
    audio = np.frombuffer(out, dtype=np.float32)
    if audio.size == 0:
        raise SystemExit(f"tx.py: sem faixa de audio em {path}")
    return audio


def envelope(audio: np.ndarray, hop: int = 160) -> np.ndarray:
    """Envelope de energia, 1 valor por 10 ms."""
    n = audio.size // hop
    frames = audio[: n * hop].reshape(n, hop)
    return np.sqrt((frames.astype(np.float64) ** 2).mean(axis=1))


def snap_start(env: np.ndarray, start: float, floor: float, ceil: float,
               back: float = 0.08, fwd: float = 0.22) -> float:
    """Move o inicio da palavra para o ataque real do audio.

    O whisper costuma adiantar o inicio ~0,1 s. Aqui procuramos, numa janela
    com vies para frente (-back / +fwd), o quadro de MAIOR subida de energia
    (onset) e usamos esse ponto. O resultado e limitado a [floor, ceil] para
    nunca invadir a palavra anterior nem passar do fim da propria palavra.
    """
    hop_s = 0.01
    if ceil <= floor:
        return start
    db = 20.0 * np.log10(env + 1e-9)
    flux = np.diff(db)                      # subida de energia por quadro
    if flux.size < 3:
        return start
    i = int(round(start / hop_s))
    lo = max(0, i - int(back / hop_s))
    hi = min(flux.size, i + int(fwd / hop_s) + 1)
    if hi - lo < 3:
        return start
    win = flux[lo:hi]
    if float(win.max()) < 1.5:              # sem ataque claro: nao mexe
        return start
    onset = (lo + int(win.argmax()) + 1) * hop_s
    return round(min(max(onset, floor), ceil), 3)


def ts(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main() -> None:
    ap = argparse.ArgumentParser(description="Transcricao palavra a palavra (faster-whisper).")
    ap.add_argument("media", help="video ou audio de entrada")
    ap.add_argument("--model", default="small", help="tiny|base|small|medium|large-v3|large-v3-turbo (padrao: small)")
    ap.add_argument("--language", default="pt", help="idioma (padrao: pt). 'auto' para detectar")
    ap.add_argument("--compute-type", default="int8", help="int8 (CPU, padrao) | float32 | float16")
    ap.add_argument("--snap", action="store_true", help="alinhar inicio das palavras ao ataque do audio")
    ap.add_argument("--vad", action="store_true", help="filtro VAD (corta silencios, reduz alucinacao)")
    ap.add_argument("--srt", metavar="ARQUIVO", help="tambem gravar SRT palavra a palavra")
    ap.add_argument("--json", metavar="ARQUIVO", help="gravar JSON em arquivo em vez do stdout")
    args = ap.parse_args()

    from faster_whisper import WhisperModel

    audio = decode(args.media)
    print(f"tx.py: {audio.size / SR:.1f}s de audio, modelo {args.model}", file=sys.stderr)

    model = WhisperModel(args.model, device="cpu", compute_type=args.compute_type)
    segments, info = model.transcribe(
        audio,
        language=None if args.language == "auto" else args.language,
        word_timestamps=True,
        vad_filter=args.vad,
    )

    env = envelope(audio) if args.snap else None
    words: list[dict] = []
    texto: list[str] = []

    for seg in segments:
        texto.append(seg.text.strip())
        for w in (seg.words or []):
            start = float(w.start)
            if env is not None:
                prev_end = words[-1]["end"] if words else 0.0
                start = snap_start(env, start,
                                   floor=max(prev_end, start - 0.08),
                                   ceil=float(w.end) - 0.02)
            words.append({
                "word": w.word.strip(),
                "start": round(start, 3),
                "end": round(float(w.end), 3),
                "prob": round(float(w.probability), 3),
            })

    out = {
        "media": args.media,
        "language": info.language,
        "duration": round(float(info.duration), 3),
        "model": args.model,
        "snap": args.snap,
        "text": " ".join(texto).strip(),
        "words": words,
    }

    payload = json.dumps(out, ensure_ascii=False, indent=2)
    if args.json:
        with open(args.json, "w", encoding="utf-8") as fh:
            fh.write(payload + "\n")
        print(f"tx.py: JSON -> {args.json}", file=sys.stderr)
    else:
        print(payload)

    if args.srt:
        with open(args.srt, "w", encoding="utf-8") as fh:
            for i, w in enumerate(words, 1):
                fh.write(f"{i}\n{ts(w['start'])} --> {ts(w['end'])}\n{w['word']}\n\n")
        print(f"tx.py: SRT -> {args.srt} ({len(words)} palavras)", file=sys.stderr)


if __name__ == "__main__":
    main()
