#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
python3 "$ROOT/workspace.py" >/dev/null
PROVIDER="$ROOT/../opensagetv-vibe-FFmpeg-Plugin"
if [[ ! -d "$PROVIDER" && -d /workspace/ffmpeg-plugin ]]; then PROVIDER=/workspace/ffmpeg-plugin; fi
OUTPUT="$ROOT/source/dev/android-shared/build/buffer-feedback-integration"
mkdir -p "$OUTPUT"
javac --release 8 -d "$OUTPUT" \
  "$ROOT/source/dev/android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/BufferPressureWindow.java" \
  "$PROVIDER/src/main/java/org/opensagetv/vibe/ffmpeg/BufferAdaptiveController.java" \
  "$ROOT/tests/java/BufferPressureIntegration.java"
java -cp "$OUTPUT" opensagetv.vibe.miniclient.android.video.BufferPressureIntegration
