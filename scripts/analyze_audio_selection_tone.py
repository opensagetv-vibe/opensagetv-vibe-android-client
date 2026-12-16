#!/usr/bin/env python3
"""Check actual captured audio, not track labels/renderer counters (AUDIO-009)."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def measure(samples, expected, sample_rate=48000):
    if expected not in (440, 1000) or not sample_rate <= len(samples) <= 7 * sample_rate:
        raise ValueError('Expected tone and one-to-seven second sample required')
    centered = samples - np.mean(samples)
    spectrum = np.abs(np.fft.rfft(centered * np.hanning(len(centered)))) ** 2
    frequencies = np.fft.rfftfreq(len(centered), 1 / sample_rate)
    bands = {tone: float(spectrum[np.abs(frequencies - tone) < 5].sum())
             for tone in (440, 1000)}
    audible = (frequencies >= 300) & (frequencies <= 1200)
    peak = float(frequencies[audible][np.argmax(spectrum[audible])])
    rms = float(np.sqrt(np.mean(centered ** 2)))
    other = 440 if expected == 1000 else 1000
    ratio = bands[expected] / max(bands[other], 1e-30)
    return dict(expectedHz=expected, peakHz=round(peak, 3), rms=rms,
                expectedOverOther=ratio, samples=len(samples),
                passed=abs(peak - expected) <= 5 and rms >= .0001 and ratio >= 10)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--expected', type=int, choices=(440, 1000), required=True)
    parser.add_argument('--ffmpeg', type=Path, default=ROOT.parent /
                        '../workspace/opensagetv-vibe-ffmpeg-mim/output/windows-x64/ffmpeg.real.exe')
    args = parser.parse_args()
    source = args.input.resolve()
    if not source.is_relative_to(((ROOT.parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active/AUDIO-009')).resolve()):
        raise ValueError('Use an owned AUDIO-009 capture')
    if not source.is_file() or source.stat().st_size > 100 * 1024 * 1024:
        raise ValueError('Bounded capture required')
    for path in (source, *source.parents):
        if path == ROOT.parent:
            break
        if path.is_symlink() or (hasattr(path, 'is_junction') and path.is_junction()):
            raise ValueError('Reparse capture rejected')
    result = subprocess.run([str(args.ffmpeg.resolve()), '-hide_banner', '-nostdin',
                             '-v', 'error', '-i', str(source), '-t', '6', '-vn',
                             '-ac', '1', '-ar', '48000', '-f', 'f32le', 'pipe:1'],
                            capture_output=True, timeout=20, check=True)
    measured = measure(np.frombuffer(result.stdout, dtype='<f4'), args.expected)
    measured.update(capture=source.name,
                    sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                    evidence='Actual HDMI audio; not acoustic/passthrough certification')
    print(json.dumps(measured))
    return 0 if measured['passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
