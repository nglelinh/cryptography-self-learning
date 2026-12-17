"""Offline Vietnamese voiceover builder using VieNeu-TTS (Hải Đăng, 48 kHz) + -22 dB ambient bed."""
from __future__ import annotations

import json
import subprocess
import wave
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np

from ambient_bg import make_ambient_wav

SR = 48000


def _write_wav_mono(path: Path, samples: np.ndarray, sr: int = SR) -> None:
    arr = np.asarray(samples, dtype=np.float64)
    peak = max(1e-6, float(np.max(np.abs(arr))))
    if peak > 0.92:
        arr = arr * (0.92 / peak)
    pcm = np.clip(arr * 32767.0, -32767, 32767).astype(np.int16)
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(sr)
        wf.writeframes(pcm.tobytes())


def _read_wav_float(path: Path) -> Tuple[np.ndarray, int, int]:
    with wave.open(str(path), "rb") as wf:
        nch = wf.getnchannels()
        sr = wf.getframerate()
        frames = wf.readframes(wf.getnframes())
    data = np.frombuffer(frames, dtype=np.int16).astype(np.float64) / 32767.0
    if nch == 2:
        data = data.reshape(-1, 2)
    return data, sr, nch


def _trim_edges(samples: np.ndarray, sr: int = SR, thresh: float = 0.008) -> np.ndarray:
    arr = np.asarray(samples, dtype=np.float64)
    idx = np.where(np.abs(arr) > thresh)[0]
    if len(idx) == 0:
        return arr
    pad = int(0.06 * sr)
    i0 = max(0, int(idx[0]) - pad)
    i1 = min(len(arr), int(idx[-1]) + pad)
    return arr[i0:i1]


def synthesize_segments(
    reel_name: str,
    segments: List[Tuple[str, str]],
    timeline_path: Path,
    cache_dir: Path,
    voice_name: str = "Hải Đăng",
) -> Dict[str, float]:
    """Synthesize all (seg_id, text) pairs with VieNeu-TTS and save durations JSON."""
    from vieneu import Vieneu

    cache_dir.mkdir(parents=True, exist_ok=True)
    timeline_path.parent.mkdir(parents=True, exist_ok=True)

    tts = None
    voice = None
    durations: Dict[str, float] = {}

    for seg_id, text in segments:
        wav_path = cache_dir / f"{seg_id}.wav"
        if not wav_path.exists():
            if tts is None:
                tts = Vieneu(mode="v3turbo")
                voice = tts.get_preset_voice(voice_name)
            audio = tts.infer(text=text, voice=voice)
            audio = _trim_edges(audio, sr=SR)
            _write_wav_mono(wav_path, audio, sr=SR)
        data, sr, _ = _read_wav_float(wav_path)
        durations[seg_id] = round(len(data) / sr, 3)

    timeline_path.write_text(
        json.dumps({"reel": reel_name, "voice": voice_name, "durations": durations}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return durations


def mux_voice_and_ambient(
    video_silent_mp4: Path,
    cues: List[Tuple[str, float]],
    cache_dir: Path,
    output_mp4: Path,
    ambient_db: float = -22.0,
) -> float:
    """Build 48 kHz stereo mix (voice cues + -22 dB ambient bed) and mux with silent H.264 video."""
    probe = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(video_silent_mp4),
        ],
        text=True,
    ).strip()
    vid_dur = float(probe)

    n_samples = int(round((vid_dur + 0.1) * SR))
    voice_mix = np.zeros(n_samples, dtype=np.float64)

    for seg_id, start_sec in cues:
        wav_path = cache_dir / f"{seg_id}.wav"
        data, sr, _ = _read_wav_float(wav_path)
        if sr != SR:
            raise ValueError(f"Expected {SR} Hz, got {sr} Hz for {wav_path}")
        i0 = int(round(start_sec * SR))
        i1 = min(n_samples, i0 + len(data))
        if i1 > i0:
            voice_mix[i0:i1] += data[: i1 - i0]

    # Normalize voice track gently to -3 dBFS peak (clean, natural, no loudnorm distortion)
    v_peak = max(1e-6, float(np.max(np.abs(voice_mix))))
    voice_mix = voice_mix * (0.72 / v_peak)

    # Generate ambient bed at 48 kHz and attenuate to ambient_db (default -22 dB)
    amb_wav = cache_dir / "_ambient_bed.wav"
    make_ambient_wav(str(amb_wav), vid_dur + 0.2, sr=SR)
    amb_data, _, _ = _read_wav_float(amb_wav)
    amb_data = amb_data[:n_samples]
    if len(amb_data) < n_samples:
        pad = np.zeros((n_samples - len(amb_data), 2), dtype=np.float64)
        amb_data = np.vstack([amb_data, pad])

    # ambient_bg.py outputs ~0.18 peak (-15 dBFS); scale down so bed sits quietly at ~ -22 dB below voice
    amb_gain = 10.0 ** (ambient_db / 20.0) / 0.18 * 0.72
    stereo = np.stack([voice_mix, voice_mix], axis=1) + amb_data * amb_gain

    peak = max(1e-6, float(np.max(np.abs(stereo))))
    if peak > 0.95:
        stereo = stereo * (0.95 / peak)

    mix_wav = cache_dir / "_final_mix.wav"
    pcm = np.clip(stereo * 32767.0, -32767, 32767).astype(np.int16)
    with wave.open(str(mix_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm.tobytes())

    output_mp4.parent.mkdir(parents=True, exist_ok=True)
    subprocess.check_call(
        [
            "ffmpeg", "-y", "-v", "error",
            "-i", str(video_silent_mp4),
            "-i", str(mix_wav),
            "-map", "0:v:0", "-map", "1:a:0",
            "-c:v", "copy",
            "-c:a", "aac", "-b:a", "192k", "-ar", str(SR),
            "-shortest", "-movflags", "+faststart",
            str(output_mp4),
        ]
    )
    return vid_dur
