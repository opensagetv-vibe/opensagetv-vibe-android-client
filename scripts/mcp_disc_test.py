#!/usr/bin/env python3
"""Run bounded remote-DVD startup/STOP/crash gates through the real MCP path."""
from __future__ import annotations

from sagetv_dev_mcp.config import (
    default_fixture_cases,
    default_server_address,
    default_server_value,
    default_test_value,
    load_test_environment,
)

import argparse
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

from mcp_lifecycle_test import MCPProcess, call_dict, initialize, require, wait_automation_ready
from media_warm_cache import mark_recent, media_identity, recent_entry


def safe_label(path: str) -> str:
    label = re.sub(r"[^A-Za-z0-9._-]+", "-", path.rstrip("/\\").split("/")[-1])
    return label.strip("-")[:64] or "dvd"


def parse_dvd_wire_selector(value: str) -> int:
    """Accept old decimal values or explicit hexadecimal DVD wire selectors."""
    try:
        return int(value, 0)
    except ValueError:
        return int(value, 10)


def configured_disc_targets(cases: list[dict], selection_mode: str) -> list[tuple[str, str, str]]:
    """Translate generic fixture records into the server's supported launch path.

    Stock SageTV cannot consume Vibe's exact-path debug event. For stock Web
    control, resolve the final DVD directory name through the normal MediaFile
    index and Watch command. Updated Vibe servers retain exact-path selection.
    Fixture IDs label evidence only and never select a hard-coded path.
    """
    targets: list[tuple[str, str, str]] = []
    for case in cases:
        case_id = str(case.get("id") or "").strip()
        path_type = str(case.get("path_type") or "").strip()
        value = str(case.get("path") or "").strip()
        if not case_id or not value:
            continue
        if path_type == "search":
            targets.append(("name", value, case_id))
        elif path_type == "server_path":
            if selection_mode == "stock_web":
                media_name = re.split(r"[/\\]+", value.rstrip("/\\"))[-1]
                targets.append(("name", media_name, case_id))
            else:
                targets.append(("path", value, case_id))
        elif path_type == "server_root":
            raise ValueError(
                f"DISC fixture {case_id} is a server_root collection; configure one DVD directory"
            )
        else:
            raise ValueError(f"DISC fixture {case_id} has unsupported path_type={path_type!r}")
    return targets


def wait_stopped(client: MCPProcess, timeout_s: float = 20.0) -> dict:
    deadline = time.monotonic() + timeout_s
    last: dict = {}
    while time.monotonic() < deadline:
        last = call_dict(client, "dev_player_state", timeout=30.0)
        if not bool(last.get("playerActive")):
            return last
        # Some STVs intentionally retain the MiniPlayer object after STOP and
        # transformed DVD EOF can reach the same state before the UI tears it
        # down.  The object being present is not evidence that playback work is
        # still active.  Accept it only when the MiniPlayer reports its formal
        # STOPPED_STATE (4), Media3/Exo is idle (1), neither play signal is set,
        # and no load or seek remains in flight.
        retained_stopped_player = (
            int(last.get("state", -1)) == 4
            and int(last.get("health_playbackState", -1)) == 1
            and last.get("health_isPlaying") is False
            and last.get("health_playWhenReady") is False
            and last.get("health_isLoading") is False
            and last.get("health_seekPending") is False
        )
        if retained_stopped_player and not str(last.get("popupName") or "").strip():
            last["retainedStoppedPlayer"] = True
            return last
        # SageMC retains a quiescent MiniPlayer behind StopPopup. Treat that as
        # stopped only when both backend playback signals agree. Dismiss the
        # popup with HOME, then require either full player teardown or the same
        # quiescent backend with the popup gone. SageMC can intentionally keep
        # that stopped player object, so automationReady remains false even
        # though no playback work survives. This is UI cleanup, not a
        # relaxation of the physical playback gate.
        retained_stop_popup = (
            str(last.get("popupName") or "").strip().lower() == "stoppopup"
            and last.get("health_isPlaying") is False
            and last.get("health_playWhenReady") is False
        )
        if retained_stop_popup:
            call_dict(client, "dev_sage_command", {"command": "home"}, timeout=30.0)
            normalize_deadline = min(deadline, time.monotonic() + 10.0)
            while time.monotonic() < normalize_deadline:
                normalized = call_dict(client, "dev_player_state", timeout=30.0)
                if not bool(normalized.get("playerActive")):
                    return normalized
                popup_gone = not str(normalized.get("popupName") or "").strip()
                backend_quiescent = (
                    normalized.get("health_isPlaying") is False
                    and normalized.get("health_playWhenReady") is False
                )
                if popup_gone and backend_quiescent:
                    normalized["retainedStoppedPlayer"] = True
                    return normalized
                last = normalized
                time.sleep(0.1)
        time.sleep(0.25)
    raise RuntimeError(f"DVD did not stop within {timeout_s:.1f}s: {last}")


def wait_player_state(client: MCPProcess, expected_state: int,
                      timeout_s: float = 15.0) -> tuple[dict, int]:
    """Wait for an asynchronous SageTV control command to reach Android."""
    started = time.monotonic()
    deadline = started + timeout_s
    last: dict = {}
    while time.monotonic() < deadline:
        last = call_dict(client, "dev_player_state", timeout=30.0)
        if int(last.get("state", -1)) == expected_state:
            return last, int((time.monotonic() - started) * 1000)
        if not bool(last.get("playerActive")) or str(last.get("playerError", "")).strip():
            break
        time.sleep(0.1)
    raise RuntimeError(
        f"DVD did not enter player state {expected_state} within {timeout_s:.1f}s: {last}"
    )


def cadence_window(before: dict, after: dict, host_elapsed_ms: int) -> tuple[int, str]:
    """Use the health samples' device clock, not delayed ADB reply delivery.

    Both output counters and player position are captured on the device. The
    second broadcast can finish several seconds after that sample. Counting
    that delivery latency as playback time creates a false slow-DVD result.
    Keep the host measurement as a diagnostic and retain it for older APKs
    which do not publish the existing health timestamp.
    """
    first = int(before.get("health_capturedMonotonicMs", -1))
    last = int(after.get("health_capturedMonotonicMs", -1))
    if first >= 0 and last > first:
        return last - first, "device_health_monotonic"
    return max(1, host_elapsed_ms), "host_delivery_clock_legacy_fallback"


def cadence_subject_ready(state: dict) -> bool:
    """Only real title output, never a looping menu or decoder transition."""
    return (bool(state.get("playerActive"))
            and bool(state.get("health_isPlaying"))
            and not bool(state.get("dvdHighlightVisible"))
            and int(state.get("health_videoRendered", -1)) > 0
            and int(state.get("health_audioRendered", -1)) > 0)


def observe_playback_cadence(client: MCPProcess, duration_s: float) -> dict:
    """Measure sustained DVD clock/output progress against monotonic wall time."""
    before = call_dict(client, "dev_player_state", timeout=30.0)
    require(cadence_subject_ready(before),
            "DVD cadence requires verified main-title output, not menu/startup; "
            "requested skip-menus is not proof the server skipped the menu: "
            + str(compact_state(before)))
    started_ns = time.monotonic_ns()
    time.sleep(duration_s)
    after = call_dict(client, "dev_player_state", timeout=30.0)
    require(cadence_subject_ready(after),
            "DVD cadence observation ended in menu/startup; not a slow-playback verdict: "
            + str(compact_state(after)))
    host_elapsed_ms = max(1, (time.monotonic_ns() - started_ns) // 1_000_000)
    elapsed_ms, clock_source = cadence_window(before, after, host_elapsed_ms)

    def delta(key: str) -> int:
        return int(after.get(key, 0)) - int(before.get(key, 0))

    media_delta_ms = delta("mediaTimeMs")
    return {
        "requestedObserveMs": int(duration_s * 1000),
        "wallElapsedMs": elapsed_ms,
        "clockSource": clock_source,
        "hostDeliveryElapsedMs": host_elapsed_ms,
        "mediaTimeDeltaMs": media_delta_ms,
        "playerPositionDeltaMs": delta("health_playerPositionMs"),
        "realtimeRatio": media_delta_ms / elapsed_ms,
        "videoOutputDelta": delta("health_videoRendered"),
        "videoDroppedDelta": delta("health_videoDropped"),
        "videoSkippedDelta": delta("health_videoSkipped"),
        "audioOutputDelta": delta("health_audioRendered"),
        "audioDroppedDelta": delta("health_audioDropped"),
        "frameMetadataDelta": delta("dvdFrameMetadataCount"),
        "frameReleaseGapDelta": delta("dvdFrameReleaseGapCount"),
        "frameReleaseNonPositiveDelta": delta("dvdFrameReleaseNonPositiveCount"),
        "frameReleaseUnder10MsDelta": delta("dvdFrameReleaseUnder10MsCount"),
        "frameRelease10To25MsDelta": delta("dvdFrameRelease10To25MsCount"),
        "frameRelease25To45MsDelta": delta("dvdFrameRelease25To45MsCount"),
        "frameRelease45To75MsDelta": delta("dvdFrameRelease45To75MsCount"),
        "frameRelease75To100MsDelta": delta("dvdFrameRelease75To100MsCount"),
        "timestampCorrectionDelta": delta("dvdVideoTimestampCorrectionCount"),
        "before": compact_state(before),
        "after": compact_state(after),
    }


def compact_state(state: dict) -> dict:
    keys = (
        "connected", "automationReady", "playerActive", "state", "menuName",
        "player", "videoDecoder", "audioDecoder", "videoOutputCount",
        "audioOutputCount", "renderedFirstFrameCount", "playerError",
        "mediaTimeMs", "sageTimelineMs", "health_playerPositionMs",
        "health_capturedMonotonicMs",
        "health_playWhenReady", "health_isPlaying", "health_isLoading",
        "health_videoRendered", "health_audioRendered",
        "health_videoDropped", "health_videoSkipped", "health_audioDropped",
        "health_videoMime", "health_videoDecoder", "health_videoDecoderKind",
        "health_mpeg2InterlaceObservation", "health_mpeg2SequenceExtensionSeen",
        "health_mpeg2ProgressiveFrameCount", "health_mpeg2InterlacedFrameCount",
        "health_mpeg2FieldPictureCount",
        "dvdSessionPending", "dvdPushedBytes", "dvdInitCount",
        "dvdPushCommandCount", "dvdNewCellCount", "dvdClutCount",
        "dvdSpuControlCount", "dvdStreamCount", "dvdLastStreamType",
        "dvdLastStreamPosition", "dvdLastAudioStreamPosition",
        "dvdLastSubtitleStreamPosition", "dvdSpuFragments",
        "dvdRequestedAudioStream", "dvdAppliedAudioStream",
        "dvdSelectedAudioFormatId", "dvdAvailableAudioFormatIds",
        "dvdCompletedSpuPackets", "dvdMalformedSpuPackets",
        "dvdDecodedSpuEvents", "dvdDroppedSpuEvents",
        "dvdOverlaysPresented", "dvdOverlaysCleared",
        "dvdOverlayEventsScheduled", "dvdOverlayEventsApplied",
        "dvdOverlayEventsStale", "dvdLastOverlayEventUs",
        "dvdLastOverlayClockUs", "dvdLastOverlayOpaquePixels",
        "dvdLatestVideoSampleUs", "dvdLatestAudioSampleUs",
        "dvdAvSampleDeltaUs", "dvdVideoTimestampCorrectionCount",
        "dvdMpeg2TimestampRepairEnabled", "dvdMpeg2ReportedFrameRateHz",
        "dvdMpeg2SequenceFrameRateHz", "dvdMpeg2EffectiveFieldDurationUs",
        "dvdMpeg2TelecineCadenceSeen", "dvdMpeg2SoftTelecineConfirmed",
        "dvdMpeg2SoftTelecinePictureRewriteCount", "dvdDiscontinuityRebaseCount",
        "dvdPtsTrace", "dvdFrameMetadataCount", "dvdStc45Khz",
        "dvdLogicalClockBaseMs", "dvdRenderedVideoClockDeltaUs",
        "dvdLastFramePresentationDeltaUs", "dvdLastFrameReleaseDeltaUs",
        "dvdMaxFrameReleaseDeltaUs", "dvdFrameReleaseGapCount",
        "dvdFrameReleaseNonPositiveCount", "dvdFrameReleaseUnder10MsCount",
        "dvdFrameRelease10To25MsCount", "dvdFrameRelease25To45MsCount",
        "dvdFrameRelease45To75MsCount", "dvdFrameRelease75To100MsCount",
        "dvdFrameCadenceTrace",
        "dvdHighlightVisible", "dvdHighlightX1", "dvdHighlightY1",
        "dvdHighlightX2", "dvdHighlightY2", "dvdHighlightPaletteWord",
        "discPlaybackPolicy", "discCompatibilityFallback",
        "discTransformedTransport",
        "discOldServerNativeFallback", "discTransformRuntimeFallback",
        "discCompatibilityReason",
        "mimDirectRequestedMode", "mimDirectNegotiatedMode",
        "mimDirectSessionState", "mimDvdOwnedState",
        "mimDvdOwnedExecutionPath", "mimDvdOwnedBytesRelayed",
    )
    return {key: state.get(key) for key in keys if key in state}


def dvd_mim_status(server: str, port: int, mode: str) -> dict:
    host = server.strip()
    if ":" in host and not host.startswith("["):
        host = "[" + host + "]"
    url = "http://{}:{}/v1/dvd/status?mode={}".format(
        host, port, urllib.parse.quote(mode, safe=""))
    request = urllib.request.Request(url, headers={"Accept": "application/json"})
    with urllib.request.urlopen(request, timeout=5.0) as response:
        require(response.status == 200,
                f"DVD MIM status returned HTTP {response.status}")
        payload = response.read(256 * 1024)
    result = json.loads(payload.decode("utf-8"))
    require(isinstance(result, dict), "DVD MIM status was not a JSON object")
    return result


def main() -> int:
    # Docker/CI runs this without a TTY. Line-buffer progress so a long private
    # disc sweep never looks stalled while a drive spins up or a title starts.
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(line_buffering=True)
    parser = argparse.ArgumentParser(
        description="Commission one or more indexed remote DVD paths on a real device"
    )
    parser.add_argument("--server-address", default=default_server_address())
    parser.add_argument("--server-port", type=int, default=int(default_server_value("miniclient_port", 31099)))
    parser.add_argument("--server-path", action="append", default=[],
                        help="Exact indexed DVD directory; repeat for multiple discs")
    parser.add_argument("--media-name", action="append", default=[],
                        help=("Stock-server-compatible Sagex/STV MediaFile name; repeat for "
                              "multiple discs. This avoids the optional Vibe exact-path event."))
    parser.add_argument("--expect-startup-failure-path", action="append", default=[],
                        help="Exact invalid/empty DVD path that must fail safely; repeat as needed")
    parser.add_argument("--expect-unsupported-native-video", action="store_true",
                        help=("For a valid native DVD on a device with no selected MPEG-2 "
                              "decoder, require the explicit client refusal and no audio-only "
                              "playback. This is not a successful DVD playback gate."))
    parser.add_argument("--paths-file", default="",
                        help="UTF-8 file containing one exact indexed DVD directory per line")
    parser.add_argument("--fixture-mode", default="",
                        help=("Add every enabled TOML fixture for this mode; fixture IDs label "
                              "evidence and do not hard-code selection"))
    parser.add_argument("--fixture-id", action="append", default=[],
                        help="Limit --fixture-mode to one configured fixture ID; repeat as needed")
    parser.add_argument("--player", choices=("media3", "exoplayer"), default="media3")
    parser.add_argument("--streaming", choices=("dynamic", "fixed"), default="dynamic",
                        help="SageTV transport selection used for this DVD gate")
    parser.add_argument("--mim-direct-mode", choices=("off", "copy", "transcode"),
                        default="off",
                        help=("Require FFmpeg/MIM ownership for the DVD stream; copy/transcode "
                              "must be proven by runtime diagnostics and cannot pass as Native"))
    parser.add_argument("--mim-api-port", type=int,
                        default=int(default_server_value("ffmpeg_plugin_api_port", 31910)),
                        help="LAN-scoped FFmpeg plugin API used for DVD ownership proof")
    parser.add_argument("--expect-mim-fallback", action="store_true",
                        help=("Request Copy/Transcode but require a healthy native DVD fallback "
                              "instead of plugin ownership (failure-injection gate)"))
    parser.add_argument("--decoding", choices=("hardware", "hardware_preferred"),
                        default="hardware")
    parser.add_argument("--video-deinterlace-mode",
                        choices=("auto", "off", "client", "client_gpu"), default="")
    parser.add_argument("--video-gpu-filter", choices=("fast", "motion", "inspect"), default="fast")
    parser.add_argument("--video-gpu-output-rate", choices=("frame", "field"), default="frame")
    parser.add_argument("--require-client-gpu", action="store_true",
                        help="Require actual Client GPU output during the native DVD title")
    parser.add_argument("--codec-mode", choices=("auto", "async", "sync"),
                        help="Dev-only Media3 codec adapter override for this run")
    parser.add_argument("--disc-policy",
                        choices=("auto", "native", "hybrid", "transformed_main_feature"),
                        default="native")
    parser.add_argument("--mpeg2-timestamp-repair",
                        choices=("auto", "on", "off"), default="auto")
    parser.add_argument("--skip-menus", action="store_true")
    parser.add_argument("--skip-previews", action="store_true")
    parser.add_argument("--no-native-fallback", action="store_true")
    parser.add_argument("--timeout-s", type=float, default=90.0,
                        help="Per-disc startup timeout, including possible HDD spin-up")
    parser.add_argument("--storage-warmup-timeout-s", type=float,
                        default=float(default_test_value("storage_warmup_timeout_seconds", 120)),
                        help="Extended first-use allowance for a cold server/disc")
    parser.add_argument("--slow-startup-ms", type=int,
                        default=int(default_test_value("storage_slow_startup_ms", 10000)),
                        help="Discard/retry only a successful first start slower than this")
    parser.add_argument("--storage-warm-cache-s", type=float,
                        default=float(default_test_value("storage_warm_cache_seconds", 600)),
                        help="Sliding recent-use interval for each server/disc")
    parser.add_argument("--skip-storage-warmup", action="store_true",
                        help="Disable adaptive storage handling for intentional cold-start tests")
    parser.add_argument("--verify-ms", type=int, default=2000)
    parser.add_argument("--settle-s", type=float, default=3.0)
    parser.add_argument("--start-ms", type=int, default=-1,
                        help=("Seek the main title to this exact media time before "
                              "settling, cadence measurement, commands, or screenshots"))
    parser.add_argument("--seek-tolerance-ms", type=int, default=2000,
                        help="Maximum permitted difference from --start-ms")
    parser.add_argument("--seek-timeout-s", type=float, default=30.0,
                        help="Maximum time for the initial positioning seek and A/V recovery")
    parser.add_argument("--seek-attempts", type=int, default=1,
                        help=("Server-owned positioning attempts (default 1 prevents a "
                              "visual comparison scene from replaying; maximum 3)"))
    parser.add_argument("--cadence-observe-s", type=float, default=0.0,
                        help=("Measure sustained main-feature media-clock/output progress "
                              "for this many seconds"))
    parser.add_argument("--capture-datasource", action="store_true",
                        help=("Capture at most 32 MiB of the next DVD Push byte stream "
                              "in the debug app external-files directory"))
    parser.add_argument("--min-realtime-ratio", type=float, default=0.90,
                        help=("Minimum media-time/wall-time ratio required during the "
                              "cadence window"))
    parser.add_argument("--command", action="append", default=[],
                        help=("Optional command sent after startup; repeat in order. "
                              "Prefix one command with sage: or firetv: to override "
                              "--command-input for mixed menu/transport sequences"))
    parser.add_argument("--command-input", choices=("sage", "firetv"), default="sage",
                        help="Route --command through SageCommand or physical Android remote keys")
    parser.add_argument("--command-delay-s", type=float, default=3.0)
    parser.add_argument("--continue-on-failure", action="store_true")
    parser.add_argument("--leave-playing", action="store_true",
                        help="Single-disc diagnostic only: leave the session active")
    parser.add_argument("--visual-title-hold-s", type=float, default=0.0,
                        help="Bounded 0..60s test-only active-title window for external HDMI capture")
    parser.add_argument("--screenshot", action="store_true")
    parser.add_argument("--screenshot-each-command", action="store_true",
                        help="Capture physical-state evidence after every command")
    parser.add_argument("--verify-command-recovery", action="store_true",
                        help="Require healthy A/V recovery after transport/track commands")
    parser.add_argument("--expect-audio-selector", type=parse_dvd_wire_selector,
                        help="Expected packed DVD wire audio code, e.g. 0xBD81 for AC3 track1; not logical index1")
    parser.add_argument("--expect-subtitle-selector", type=parse_dvd_wire_selector,
                        help="Expected DVD wire subpicture flags/index, e.g. 0x40 for enabled track0; not logical index0")
    parser.add_argument("--expect-media-time-min-ms", type=int,
                        help="Fail unless final SageTV DVD media time is at least this value")
    parser.add_argument("--expect-media-time-max-ms", type=int,
                        help="Fail unless final SageTV DVD media time is at most this value")
    parser.add_argument("--output", default="",
                        help="Optional JSON evidence path inside the project")
    parser.add_argument("--capture-ready-file", type=Path,
                        help="New active-task marker during a verified single-disc title hold")
    args = parser.parse_args()
    if not 0.0 <= args.visual_title_hold_s <= 60.0:
        parser.error("--visual-title-hold-s must be 0..60 seconds")

    expected_failures = {
        value.strip() for value in args.expect_startup_failure_path if value.strip()
    }
    paths = [value.strip() for value in args.server_path if value.strip()]
    media_names = [value.strip() for value in args.media_name if value.strip()]
    paths.extend(value for value in expected_failures if value not in paths)
    if args.paths_file:
        paths_file = Path(args.paths_file)
        if not paths_file.is_absolute():
            paths_file = Path(__file__).resolve().parents[1] / paths_file
        for line in paths_file.read_text(encoding="utf-8").splitlines():
            value = line.strip()
            if value and not value.startswith("#"):
                paths.append(value)
    targets = [("path", value, "") for value in paths]
    targets.extend(("name", value, "") for value in media_names)
    fixture_cases: list[dict] = []
    selection_mode = str(default_server_value("media_selection_mode", "auto"))
    if args.fixture_mode:
        fixture_cases = default_fixture_cases(mode=args.fixture_mode, enabled_only=True)
        wanted = {value.strip() for value in args.fixture_id if value.strip()}
        if wanted:
            known = {str(case.get("id") or "") for case in fixture_cases}
            missing = sorted(wanted - known)
            require(not missing,
                    f"enabled --fixture-mode {args.fixture_mode!r} has no fixture(s): {', '.join(missing)}")
            fixture_cases = [case for case in fixture_cases
                             if str(case.get("id") or "") in wanted]
        environment = load_test_environment()
        server = environment.server_for_address(args.server_address) or environment.server()
        selection_mode = str(server.get("media_selection_mode") or selection_mode)
        targets.extend(configured_disc_targets(fixture_cases, selection_mode))
    require(bool(targets),
            "at least one --server-path, --paths-file, --media-name, or enabled --fixture-mode entry is required")
    require(not args.leave_playing or len(targets) == 1,
            "--leave-playing is valid only for a single disc")
    if args.capture_ready_file:
        ready = args.capture_ready_file.resolve()
        require(ready.is_relative_to(((ROOT.parents[1] if ROOT.parent.name=='projects' else ROOT.parent)/'workspace/opensagetv-vibe-android-client/tmp/active').resolve())
                and not ready.exists() and len(targets) == 1 and args.visual_title_hold_s >= 15,
                'New owned active capture marker and single title hold >=15s required')
    args.timeout_s = max(15.0, min(float(args.timeout_s), 180.0))
    require(15.0 <= args.storage_warmup_timeout_s <= 300.0,
            "--storage-warmup-timeout-s must be between 15 and 300 seconds")
    require(1000 <= args.slow_startup_ms <= 120000,
            "--slow-startup-ms must be between 1000 and 120000")
    require(0.0 <= args.storage_warm_cache_s <= 3600.0,
            "--storage-warm-cache-s must be between 0 and 3600 seconds")
    args.verify_ms = max(500, min(int(args.verify_ms), 10_000))
    require(1024 <= args.mim_api_port <= 65535,
            "--mim-api-port must be between 1024 and 65535")
    require(not args.expect_mim_fallback
            or args.mim_direct_mode in ("copy", "transcode"),
            "--expect-mim-fallback requires --mim-direct-mode copy or transcode")
    args.settle_s = max(0.0, min(float(args.settle_s), 30.0))
    require(args.start_ms >= -1, "--start-ms must be -1 (disabled) or non-negative")
    args.seek_tolerance_ms = max(0, min(int(args.seek_tolerance_ms), 30_000))
    args.seek_timeout_s = max(1.0, min(float(args.seek_timeout_s), 180.0))
    args.seek_attempts = max(1, min(int(args.seek_attempts), 3))
    # Long-duration cadence faults on physical TV devices may appear only after
    # several minutes. Keep the run bounded, but do not silently turn an
    # explicitly requested ten-minute commissioning gate into three minutes.
    args.cadence_observe_s = max(0.0, min(float(args.cadence_observe_s), 900.0))
    args.min_realtime_ratio = max(0.0, min(float(args.min_realtime_ratio), 1.25))
    args.command_delay_s = max(0.0, min(float(args.command_delay_s), 30.0))
    require(args.cadence_observe_s == 0.0 or args.skip_menus,
            "--cadence-observe-s requires --skip-menus so a looping/still menu cannot "
            "be mistaken for main-feature playback")
    if args.expect_media_time_min_ms is not None:
        require(args.expect_media_time_min_ms >= 0,
                "--expect-media-time-min-ms must be non-negative")
    if args.expect_media_time_max_ms is not None:
        require(args.expect_media_time_max_ms >= 0,
                "--expect-media-time-max-ms must be non-negative")
    if (args.expect_media_time_min_ms is not None
            and args.expect_media_time_max_ms is not None):
        require(args.expect_media_time_min_ms <= args.expect_media_time_max_ms,
                "DVD media-time minimum cannot exceed maximum")

    client = MCPProcess()
    settings_checkpoint_active = False
    results: list[dict] = []
    warm_cache_path = Path(
        os.environ.get("SAGETV_ARTIFACT_DIR", str((Path(__file__).resolve().parents[1].parent.parent / 'workspace/opensagetv-vibe-android-client/tmp/active') / 'legacy-captures'))
    ) / ".media-warm-cache.json"
    try:
        negotiated, _ = initialize(client)
        print(f"PASS: MCP initialize handshake ({negotiated})")
        call_dict(client, "adb_connect", timeout=30.0)
        settings_checkpoint = call_dict(client, "dev_checkpoint_settings", timeout=30.0)
        require(bool(settings_checkpoint.get("captured")),
                f"Settings checkpoint failed: {settings_checkpoint}")
        settings_checkpoint_active = True
        clean = call_dict(client, "dev_prepare_clean_start", {
            "wake": True, "graceful_timeout_s": 2.0,
        }, timeout=30.0)
        require(bool(clean.get("readyToLaunch")), f"Dev clean start failed: {clean}")
        if args.codec_mode:
            tuning = call_dict(client, "dev_set_player_tuning", {
                "media3_codec_mode": args.codec_mode,
            })
            require(str(tuning.get("tuningMedia3CodecMode", "")) == args.codec_mode,
                    f"Media3 codec-mode override was not applied: {tuning}")
        call_dict(client, "dev_set_player_config", {
            "player": args.player,
            "streaming": args.streaming,
            "decoding": args.decoding,
            "mim_direct_mode": args.mim_direct_mode,
            "disc_playback_policy": args.disc_policy,
            "disc_skip_menus": args.skip_menus,
            "disc_skip_previews": args.skip_previews,
            "disc_compatibility_fallback": not args.no_native_fallback,
            "disc_mpeg2_timestamp_repair": args.mpeg2_timestamp_repair,
            "video_deinterlace_mode": args.video_deinterlace_mode,
            "video_gpu_filter": args.video_gpu_filter,
            "video_gpu_output_rate": args.video_gpu_output_rate,
        })
        call_dict(client, "dev_connect_server", {
            "address": args.server_address,
            "port": args.server_port,
            "save": False,
        })
        wait_automation_ready(client, timeout_s=60.0)

        fixture_by_id = {
            str(case.get("id") or ""): case for case in fixture_cases
            if str(case.get("id") or "")
        }
        for index, (target_kind, target_value, fixture_id) in enumerate(targets, 1):
            label = safe_label(target_value)
            result: dict = {
                "index": index,
                "launchMethod": "vibe_exact_path" if target_kind == "path" else "stock_sagex_watch",
                "label": label,
            }
            if fixture_id:
                fixture = fixture_by_id.get(fixture_id, {})
                result["fixtureId"] = fixture_id
                result["enabledModes"] = sorted(
                    name for name, enabled in fixture.get("modes", {}).items()
                    if enabled is True
                )
                result["expected"] = {
                    key: value for key, value in fixture.items()
                    if key.startswith("expected_") or key == "minimum_duration_seconds"
                }
            if target_kind == "path":
                result["serverPath"] = target_value
            else:
                result["mediaName"] = target_value
            try:
                baseline = call_dict(client, "dev_crash_probe", timeout=30.0)
                if args.capture_datasource:
                    capture = call_dict(client, "dev_set_datasource_capture", {
                        "enabled": True,
                    }, timeout=30.0)
                    require(bool(capture.get("enabled")),
                            f"DVD datasource capture did not enable: {capture}")
                    result["datasourceCapture"] = capture
                warm_identity = media_identity(
                    server=args.server_address,
                    port=args.server_port,
                    server_path=target_value if target_kind == "path" else "",
                    video_name=target_value if target_kind == "name" else "",
                )
                recent_warm = None if args.skip_storage_warmup else recent_entry(
                    warm_cache_path, warm_identity, args.storage_warm_cache_s
                )
                adaptive_probe = bool(
                    not args.skip_storage_warmup
                    and recent_warm is None
                    and not (target_kind == "path" and target_value in expected_failures)
                )
                storage_warmup = {
                    "enabled": not args.skip_storage_warmup,
                    "timeoutSeconds": args.storage_warmup_timeout_s,
                    "slowStartupThresholdMs": args.slow_startup_ms,
                    "recentWarmTtlSeconds": args.storage_warm_cache_s,
                    "recentWarmHit": recent_warm is not None,
                    "recentWarmAgeSeconds": recent_warm.get("ageSeconds") if recent_warm else None,
                    "outcome": "disabled_for_intentional_cold_start_test"
                               if args.skip_storage_warmup else
                               "recent_media_uses_normal_gate" if recent_warm else
                               "pending_first_start",
                    "slidingTtlRefreshCount": 0,
                }

                def start_target(timeout_s: float) -> tuple[dict, int]:
                    began = time.monotonic()
                    if target_kind == "path":
                        reply = call_dict(client, "dev_play_server_path", {
                            "server_path": target_value,
                            "timeout_s": timeout_s,
                            "verify_ms": args.verify_ms,
                            "restart_from_beginning": True,
                        }, timeout=timeout_s + 45.0)
                    else:
                        reply = call_dict(client, "dev_play_video", {
                            "video_name": target_value,
                            "timeout_s": timeout_s,
                            "verify_ms": args.verify_ms,
                        }, timeout=timeout_s + 45.0)
                    return reply, int((time.monotonic() - began) * 1000)

                first_timeout_s = max(args.timeout_s, args.storage_warmup_timeout_s) \
                    if adaptive_probe else args.timeout_s
                started, startup_ms = start_target(first_timeout_s)
                storage_warmup["firstStartupMs"] = startup_ms
                storage_warmup["firstStartupPassed"] = bool(started.get("passed"))
                if bool(started.get("passed")) and not args.skip_storage_warmup:
                    storage_warmup["cacheEntry"] = mark_recent(
                        warm_cache_path, warm_identity, startup_ms=startup_ms
                    )
                    storage_warmup["slidingTtlRefreshCount"] = 1
                    if adaptive_probe and startup_ms > args.slow_startup_ms:
                        storage_warmup["outcome"] = "slow_start_discarded_and_retried"
                        storage_warmup["discardedStartupMs"] = startup_ms
                        call_dict(client, "dev_sage_command", {"command": "stop"}, timeout=30.0)
                        wait_stopped(client)
                        cleanup = call_dict(client, "dev_prepare_clean_start", {
                            "wake": False, "graceful_timeout_s": 3.0,
                        }, timeout=30.0)
                        storage_warmup["cleanupReadyToLaunch"] = bool(cleanup.get("readyToLaunch"))
                        # dev_prepare_clean_start deliberately tears down the
                        # entire MiniClient session so the slow first start
                        # cannot contaminate the measured retry.  Recreate the
                        # server connection before asking start_target() to
                        # invoke an exact-path/Watch control.  Previously the
                        # retry called dev_play_server_path while disconnected,
                        # turning a successful cold DVD start into a misleading
                        # infrastructure failure.
                        require(
                            bool(cleanup.get("readyToLaunch")),
                            f"DVD cold-start cleanup did not become ready: {cleanup}",
                        )
                        reconnected = call_dict(client, "dev_connect_server", {
                            "address": args.server_address,
                            "port": args.server_port,
                            "save": False,
                        }, timeout=30.0)
                        storage_warmup["retryReconnect"] = reconnected
                        wait_automation_ready(client, timeout_s=60.0)
                        started, retry_ms = start_target(args.timeout_s)
                        storage_warmup["measuredRetryStartupMs"] = retry_ms
                        storage_warmup["measuredRetryPassed"] = bool(started.get("passed"))
                        if bool(started.get("passed")):
                            storage_warmup["cacheEntry"] = mark_recent(
                                warm_cache_path, warm_identity, startup_ms=retry_ms
                            )
                            storage_warmup["slidingTtlRefreshCount"] = 2
                    elif adaptive_probe:
                        storage_warmup["outcome"] = "normal_start_used_as_measured_result"
                    else:
                        storage_warmup["outcome"] = "recent_media_uses_normal_gate"
                result["storageWarmup"] = storage_warmup
                result["startup"] = started
                if args.expect_unsupported_native_video:
                    require(args.disc_policy == "native" and args.mim_direct_mode == "off",
                            "Unsupported native-video oracle requires Native, Direct off")
                    require(not bool(started.get("passed")),
                            "Unsupported native DVD unexpectedly passed video startup")
                    rejected = call_dict(client, "dev_player_state", timeout=30.0)
                    require("native_dvd_video_decoder_unavailable"
                            in str(rejected.get("trapRecent", "")),
                            "Native DVD failed without the explicit missing-decoder refusal")
                    require(not bool(rejected.get("playerActive"))
                            or int(rejected.get("state", -1)) in (4, 5),
                            "Unsupported native DVD left a playing/loaded session")
                    require(not bool(rejected.get("health_isPlaying", False))
                            and int(rejected.get("health_audioRendered", -1)) <= 0,
                            "Unsupported native DVD started an audio-only renderer")
                    after = call_dict(client, "dev_crash_probe", timeout=30.0)
                    require(not bool(after.get("signatureDetected"))
                            and baseline.get("signatureFingerprint", "")
                            == after.get("signatureFingerprint", ""),
                            "Unsupported native DVD changed the crash signature")
                    result.update({"passed": True, "expectedUnsupportedNativeVideo": True,
                                   "playbackPassed": False, "state": compact_state(rejected),
                                   "refusalEvidence": "native_dvd_video_decoder_unavailable"})
                    if args.screenshot:
                        result["screenshot"] = call_dict(client, "take_screenshot", {
                            "label": "dvd-unsupported-native-video"}, timeout=30.0)
                    results.append(result)
                    print(f"PASS safe-unsupported-native-video [{index}/{len(targets)}]: {target_value}")
                    continue
                if target_kind == "path" and target_value in expected_failures:
                    require(not bool(started.get("passed")),
                            f"Invalid DVD unexpectedly started: {started}")
                    state = call_dict(client, "dev_player_state", timeout=30.0)
                    require(not bool(state.get("playerActive")),
                            f"Invalid DVD left an active player: {state}")
                    after = call_dict(client, "dev_crash_probe", timeout=30.0)
                    require(not bool(after.get("signatureDetected")),
                            f"Invalid DVD produced a crash signature: {after}")
                    require(baseline.get("signatureFingerprint", "")
                            == after.get("signatureFingerprint", ""),
                            f"Invalid DVD changed the crash signature: {after}")
                    result.update({
                        "passed": True,
                        "expectedStartupFailure": True,
                        "failureReason": started.get("reason", "startup rejected"),
                        "state": compact_state(state),
                    })
                    results.append(result)
                    print(f"PASS expected-safe-failure [{index}/{len(targets)}]: {target_value}")
                    continue
                require(bool(started.get("passed")), f"DVD startup failed: {started}")
                if args.settle_s:
                    # A DVD start can report healthy A/V while the server VM is
                    # still crossing previews/menu commands into the selected
                    # title.  Let that server-owned timeline settle before an
                    # exact positioning seek; delaying only after the seek can
                    # make stock SageTV accept Seek(long) yet continue from the
                    # pre-title clock.
                    time.sleep(args.settle_s)
                if args.start_ms >= 0:
                    # DVD is a server-owned Push session.  Reposition SageTV's
                    # VideoFrame/MiniDVDPlayer so the server reader and emitted
                    # byte stream move together; a client-local seek cannot do
                    # that and can appear healthy while remaining near 0:00.
                    positioned = call_dict(client, "dev_server_seek_time", {
                        "target_ms": args.start_ms,
                        "tolerance_ms": args.seek_tolerance_ms,
                        "timeout_s": args.seek_timeout_s,
                        "stable_ms": args.verify_ms,
                        "max_attempts": args.seek_attempts,
                    }, timeout=args.seek_timeout_s + 30.0)
                    require(bool(positioned.get("passed")),
                            f"DVD positioning seek did not recover A/V: {positioned}")
                    # dev_seek_time deliberately judges transport recovery rather
                    # than landing precision.  A repeatable cadence comparison
                    # additionally requires the requested scene, so enforce the
                    # coordinate here before collecting any evidence.
                    reached_ms = int(positioned.get("reached_ms", -1))
                    require(reached_ms >= 0 and
                            abs(reached_ms - args.start_ms) <= args.seek_tolerance_ms,
                            "DVD positioning seek missed the requested scene: "
                            f"target={args.start_ms}, reached={reached_ms}, "
                            f"tolerance={args.seek_tolerance_ms}")
                    result["startSeek"] = {
                        "passed": True,
                        "targetMs": args.start_ms,
                        "reachedMs": reached_ms,
                        "toleranceMs": args.seek_tolerance_ms,
                        "recoveryMs": positioned.get("recoveryMs"),
                        "attemptCount": positioned.get("seekAttemptCount"),
                        "finalRequestedMs": positioned.get("finalRequestedMs"),
                        "transport": positioned.get("seekTransport"),
                        "measurement": positioned.get("measurement"),
                    }
                    print(f"PASS: positioned {target_value} at {reached_ms} ms "
                          f"(target {args.start_ms} ms)")
                if args.cadence_observe_s:
                    cadence = observe_playback_cadence(client, args.cadence_observe_s)
                    result["cadence"] = cadence
                    require(bool(cadence["after"].get("playerActive")),
                            f"DVD became inactive during cadence observation: {cadence}")
                    require(not str(cadence["after"].get("playerError", "")).strip(),
                            f"DVD player error during cadence observation: {cadence}")
                    require(int(cadence["videoOutputDelta"]) > 0,
                            f"DVD video did not advance during cadence observation: {cadence}")
                    require(int(cadence["audioOutputDelta"]) > 0,
                            f"DVD audio did not advance during cadence observation: {cadence}")
                    require(float(cadence["realtimeRatio"]) >= args.min_realtime_ratio,
                            "DVD playback is slower than real time: "
                            f"required >= {args.min_realtime_ratio:.3f}, cadence={cadence}")
                commands = []
                # Keep command evidence in the result as it is produced.  A
                # recovery assertion can fail after the Sage command was sent;
                # retaining the preceding state/screenshot is essential for
                # diagnosing the exact transition instead of only preserving
                # the final failure snapshot.
                result["commands"] = commands
                for command in args.command:
                    command_started = time.monotonic()
                    input_mode = args.command_input
                    command_value = command
                    if ":" in command:
                        possible_mode, possible_command = command.split(":", 1)
                        if possible_mode.lower() in ("sage", "firetv"):
                            input_mode = possible_mode.lower()
                            command_value = possible_command
                    command_key = command_value.strip().lower()
                    if input_mode == "firetv":
                        response = call_dict(client, "firetv_key", {
                            "key": command_value,
                        }, timeout=30.0)
                    else:
                        response = call_dict(client, "dev_sage_command", {
                            "command": command_value,
                        }, timeout=30.0)
                    if args.command_delay_s:
                        time.sleep(args.command_delay_s)
                    state_transition_ms = None
                    if command_key == "pause":
                        command_state, state_transition_ms = wait_player_state(client, 3)
                    elif command_key == "play":
                        command_state, state_transition_ms = wait_player_state(client, 2)
                    else:
                        command_state = call_dict(client, "dev_player_state", timeout=30.0)
                    require(bool(command_state.get("playerActive")),
                            f"DVD became inactive after {command}: {command_state}")
                    require(not str(command_state.get("playerError", "")).strip(),
                            f"DVD player error after {command}: "
                            f"{command_state.get('playerError')}")
                    dvd_menu_commands = {
                        "up", "down", "left", "right", "select", "center", "enter",
                        "dpad_up", "dpad_down", "dpad_left", "dpad_right",
                        "dpad_center", "back", "dvd_return", "dvd_menu",
                        "dvd_title_menu",
                    }
                    escaped_menu_names = {"main menu", "browser - videos"}
                    if command_key in dvd_menu_commands:
                        menu_name = str(command_state.get("menuName", "")).strip().lower()
                        require(menu_name not in escaped_menu_names,
                                f"DVD navigation escaped to SageTV UI after {command}: "
                                f"{command_state}")
                    if command_key == "pause":
                        # MiniPlayerPlugin.PAUSE_STATE is 3.  LOADED_STATE is 1;
                        # accepting it here produced a false PASS for a player
                        # that had not actually entered the paused state.
                        require(int(command_state.get("state", -1)) == 3,
                                f"DVD did not enter PAUSE after {command}: {command_state}")
                    elif command_key == "play":
                        require(int(command_state.get("state", -1)) == 2,
                                f"DVD did not enter PLAY after {command}: {command_state}")
                    recovery = None
                    command_shot = None
                    if args.screenshot_each_command:
                        command_shot = call_dict(client, "take_screenshot", {
                            "name": f"dvd-{index:02d}-{label}-{len(commands) + 1:02d}-{safe_label(command_value)}",
                        }, timeout=30.0)
                    command_record = {
                        "command": command_value,
                        "inputMode": input_mode,
                        "response": response,
                        "recovery": recovery,
                        "state": compact_state(command_state),
                        "commandElapsedMs": int((time.monotonic() - command_started) * 1000),
                        "stateTransitionMs": state_transition_ms,
                        "screenshot": command_shot,
                    }
                    commands.append(command_record)
                    recovery_commands = {
                        "play", "ff_2", "rew_2", "dvd_chapter_up", "dvd_chapter_down",
                        "dvd_audio_change", "dvd_subtitle_change", "dvd_subtitle_toggle",
                        # DVD Menu leaves an owned title for the native menu
                        # transport; DVD Return performs the inverse transition.
                        # Both must prove actual A/V output, not merely that the
                        # Sage command was accepted while the replacement
                        # extractor remained loaded at a black frame.
                        "dvd_menu", "dvd_title_menu", "dvd_return",
                        # Physical SELECT/ENTER is the critical menu-to-title
                        # transition.  Omitting it allowed an empty MIM title
                        # source to error immediately after the command while
                        # the DVD test still reported PASS.
                        "select", "enter", "center", "dpad_center",
                    }
                    if args.verify_command_recovery and command_key in recovery_commands:
                        recovery = call_dict(client, "dev_wait_for_playback_started", {
                            "timeout_s": 25.0,
                            "verify_ms": args.verify_ms,
                        }, timeout=35.0)
                        command_record["recovery"] = recovery
                        require(bool(recovery.get("passed")),
                                f"DVD A/V did not recover after {command}: {recovery}")
                        command_state = call_dict(client, "dev_player_state", timeout=30.0)
                        command_record["stateAfterRecovery"] = compact_state(command_state)
                state = call_dict(client, "dev_player_state", timeout=30.0)
                if args.require_client_gpu:
                    require(state.get("videoDeinterlaceState") == "Client GPU"
                            and int(state.get("videoGpuFilteredFrames", 0)) > 0,
                            f"Native DVD did not activate Client GPU output: {state}")
                require(bool(state.get("playerActive")), f"DVD player became inactive: {state}")
                require(int(state.get("dvdInitCount", 0)) > 0,
                        f"No MiniDVDPlayer INIT was observed: {state}")
                require(int(state.get("dvdPushedBytes", 0)) > 0,
                        f"No remote DVD media bytes were pushed: {state}")
                require(not str(state.get("playerError", "")).strip(),
                        f"DVD player error: {state.get('playerError')}")
                if (args.mim_direct_mode in ("copy", "transcode")
                        and args.expect_mim_fallback):
                    require(args.streaming == "fixed",
                            "DVD MIM fallback gates require --streaming fixed")
                    try:
                        result["mimDvdStatus"] = dvd_mim_status(
                            args.server_address, args.mim_api_port,
                            args.mim_direct_mode)
                    except Exception as status_exc:
                        # Plugin absence is one of the intended injected
                        # conditions. Preserve a bounded diagnostic without
                        # converting the expected unavailable API into a test
                        # failure or leaking connection details.
                        result["mimDvdStatusError"] = type(status_exc).__name__
                    fallback_signaled = (
                        state.get("discOldServerNativeFallback") in (True, "true")
                        or state.get("discTransformRuntimeFallback") in (True, "true")
                        or str(state.get("mimDirectNegotiatedMode", ""))
                        != args.mim_direct_mode
                        or "fallback" in str(
                            state.get("mimDirectSessionState", "")).lower()
                    )
                    require(fallback_signaled,
                            "DVD did not expose a MIM/native fallback state: "
                            f"requested={args.mim_direct_mode}, state={state}")
                    require(state.get("discTransformedTransport") not in (True, "true"),
                            f"DVD failure gate stayed on transformed transport: {state}")
                    require(str(state.get("health_videoMime", "")).lower()
                            == "video/mpeg2",
                            f"DVD native fallback did not expose MPEG-2 video: {state}")
                    result["mimFallbackStatus"] = {
                        "requestedMode": args.mim_direct_mode,
                        "negotiatedMode": str(
                            state.get("mimDirectNegotiatedMode", "")),
                        "sessionState": str(state.get("mimDirectSessionState", "")),
                        "compatibilityReason": str(
                            state.get("discCompatibilityReason", "")),
                    }
                elif args.mim_direct_mode in ("copy", "transcode"):
                    plugin_status = dvd_mim_status(args.server_address,
                                                   args.mim_api_port,
                                                   args.mim_direct_mode)
                    result["mimDvdStatus"] = plugin_status
                    state["mimDvdOwnedExecutionPath"] = str(
                        plugin_status.get("executionPath") or
                        state.get("mimDvdOwnedExecutionPath") or "")
                    state["mimDvdOwnedBytesRelayed"] = max(
                        int(state.get("mimDvdOwnedBytesRelayed", 0)),
                        int(plugin_status.get("bytesOut", 0)))
                    expected_transport_id = (
                        "dvd_mim_copy_v1" if args.mim_direct_mode == "copy"
                        else "dvd_mim_transcode_v1"
                    )
                    require(args.streaming == "fixed",
                            "DVD MIM ownership gates require --streaming fixed")
                    require(str(state.get("mimDirectNegotiatedMode", ""))
                            == args.mim_direct_mode,
                            "DVD MIM ownership was not negotiated: "
                            f"requested={args.mim_direct_mode}, state={state}")
                    plugin_state = str(plugin_status.get("state") or "")
                    relay_bytes_in = int(plugin_status.get("bytesIn", 0))
                    relay_bytes_out = int(plugin_status.get("bytesOut", 0))
                    # A short authored title can finish its finite transform
                    # segment between the first rendered frame and this status
                    # sample. In that case the plugin correctly reports
                    # released and Android may already have accepted the next
                    # native menu OPENURL. Exact transport/mode plus non-zero
                    # bidirectional bytes and a client-observed segment EOS are
                    # durable proof that the owned relay was active. Do not
                    # weaken this for failed/empty sessions.
                    completed_owned_segment = (
                        plugin_state in ("released", "complete")
                        and relay_bytes_in > 0
                        and relay_bytes_out > 0
                        and int(state.get("dvdTransientEosCount", 0)) > 0
                        and int(state.get("dvdPushedBytes", 0)) > 0
                        and int(state.get("health_videoRendered", 0)) > 0
                    )
                    require(plugin_state == "active" or completed_owned_segment,
                            "DVD MIM-owned relay was neither active nor a proven "
                            "completed segment during playback: "
                            f"plugin={plugin_status}, state={state}")
                    require(plugin_status.get("mode") == args.mim_direct_mode,
                            "DVD MIM-owned relay mode did not match the request: "
                            f"plugin={plugin_status}, state={state}")
                    require(plugin_status.get("transportId") == expected_transport_id,
                            "DVD MIM-owned relay transport contract did not match: "
                            f"expected={expected_transport_id}, plugin={plugin_status}, "
                            f"state={state}")
                    require(state.get("discTransformedTransport") in (True, "true")
                            or completed_owned_segment,
                            "DVD remained Native/ordinary Push without proof of a "
                            f"completed MIM-owned segment: {state}")
                    # The Core's provider-neutral URL marker proves transformed
                    # transport, while the plugin API proves its exact owned
                    # mode and transport ID. Preserve that combined result in
                    # the compact client evidence even when an older URL shape
                    # does not expose disc_transport to Android directly.
                    state["mimDvdOwnedState"] = "active_" + args.mim_direct_mode
                    expected_path = "copy" if args.mim_direct_mode == "copy" else None
                    actual_path = str(state.get("mimDvdOwnedExecutionPath", ""))
                    if expected_path is not None:
                        require(actual_path == expected_path,
                                f"DVD Direct Copy executed a non-copy path: {state}")
                    else:
                        require(actual_path in ("full_gpu", "mixed", "software"),
                                "DVD Direct Transcode did not report a proven execution path: "
                                f"{state}")
                    require(int(state.get("mimDvdOwnedBytesRelayed", 0)) > 0,
                            f"No DVD bytes reached the MIM-owned relay: {state}")
                if args.player in ("media3", "exoplayer"):
                    transformed_transport = state.get("discTransformedTransport") in (True, "true")
                    owned_state = str(state.get("mimDvdOwnedState", ""))
                    if owned_state == "active_copy":
                        require(str(state.get("health_videoMime", "")).lower() == "video/mpeg2",
                                f"DVD Direct Copy did not preserve the MPEG-2 track: {state}")
                        require(state.get("health_mpeg2SequenceExtensionSeen") in (True, "true"),
                                f"DVD Direct Copy lost the MPEG-2 sequence extension: {state}")
                        require(str(state.get("health_mpeg2InterlaceObservation", "unknown"))
                                != "unknown",
                                f"DVD Direct Copy MPEG-2 interlace state remained unknown: {state}")
                    elif transformed_transport:
                        require(str(state.get("health_videoMime", "")).lower() == "video/avc",
                                f"DVD transform did not resolve the negotiated AVC track: {state}")
                        require(state.get("discTransformRuntimeFallback") not in (True, "true"),
                                f"DVD transform unexpectedly fell back to Native: {state}")
                    else:
                        require(str(state.get("health_videoMime", "")).lower() == "video/mpeg2",
                                f"DVD did not resolve an MPEG-2 video track: {state}")
                        require(state.get("health_mpeg2SequenceExtensionSeen") in (True, "true"),
                                f"DVD MPEG-2 sequence extension was not observed: {state}")
                        require(str(state.get("health_mpeg2InterlaceObservation", "unknown"))
                                != "unknown",
                                f"DVD MPEG-2 interlace state remained unknown: {state}")
                if args.expect_audio_selector is not None:
                    require(int(state.get("dvdRequestedAudioStream", -1))
                            == args.expect_audio_selector,
                            "DVD requested audio selector mismatch: "
                            f"expected {args.expect_audio_selector}, state={state}")
                    require(int(state.get("dvdAppliedAudioStream", -1))
                            == args.expect_audio_selector,
                            "DVD applied audio selector mismatch: "
                            f"expected {args.expect_audio_selector}, state={state}")
                if args.expect_subtitle_selector is not None:
                    require(int(state.get("dvdLastSubtitleStreamPosition", -1))
                            == args.expect_subtitle_selector,
                            "DVD subtitle selector mismatch: "
                            f"expected {args.expect_subtitle_selector}, state={state}")
                final_media_time_ms = int(state.get("mediaTimeMs", -1))
                if args.expect_media_time_min_ms is not None:
                    require(final_media_time_ms >= args.expect_media_time_min_ms,
                            "DVD media time below expected minimum: "
                            f"expected >= {args.expect_media_time_min_ms}, state={state}")
                if args.expect_media_time_max_ms is not None:
                    require(final_media_time_ms <= args.expect_media_time_max_ms,
                            "DVD media time above expected maximum: "
                            f"expected <= {args.expect_media_time_max_ms}, state={state}")
                if args.visual_title_hold_s > 0:
                    require(state.get("dvdHighlightVisible") is False,
                            "Title visual hold cannot use a looping authored menu")
                    result["visualTitleHold"] = {
                        "seconds": args.visual_title_hold_s,
                        "before": compact_state(state),
                    }
                    print(f"VISUAL TITLE HOLD: {args.visual_title_hold_s:.1f}s", flush=True)
                    if args.capture_ready_file:
                        environment = load_test_environment()
                        witness = call_dict(client, "dev_player_state")
                        require(witness.get('clientId') == environment.device()['client_id']
                                and witness.get('serverAddress') == args.server_address
                                and witness.get('dvdSessionPending') is True
                                and witness.get('dvdHighlightVisible') is False,
                                'Exact client/server and actual DVD title required for HDMI marker')
                        ready.parent.mkdir(parents=True, exist_ok=True)
                        ready.write_text(json.dumps({'scopeVerified': True,
                            'serial': environment.device_serial(), 'clientId': witness['clientId'],
                            'server': args.server_address, 'disc': target_value,
                            'expiresAtMs': int((time.time()+args.visual_title_hold_s)*1000)})+'\n')
                    hold_deadline = time.monotonic() + args.visual_title_hold_s
                    while time.monotonic() < hold_deadline:
                        time.sleep(min(1.0, hold_deadline - time.monotonic()))
                    result["visualTitleHold"]["after"] = compact_state(
                        call_dict(client, "dev_player_state", timeout=30.0))
                after = call_dict(client, "dev_crash_probe", timeout=30.0)
                require(not bool(after.get("signatureDetected")),
                        f"Crash signature detected: {after}")
                require(baseline.get("signatureFingerprint", "")
                        == after.get("signatureFingerprint", ""),
                        f"Crash signature changed: {after}")
                shot = None
                if args.screenshot:
                    shot = call_dict(client, "take_screenshot", {
                        "name": f"dvd-{index:02d}-{label}",
                    }, timeout=30.0)
                stopped = {}
                if not args.leave_playing:
                    call_dict(client, "dev_sage_command", {"command": "stop"}, timeout=30.0)
                    stopped = wait_stopped(client)
                result.update({
                    "passed": True,
                    "state": compact_state(state),
                    "commands": commands,
                    "stoppedState": compact_state(stopped),
                    "screenshot": shot,
                })
                print(f"PASS [{index}/{len(targets)}]: {target_value}")
            except Exception as exc:
                result.update({"passed": False, "error": str(exc)})
                print(f"FAIL [{index}/{len(targets)}]: {target_value}: {exc}", file=sys.stderr)
                try:
                    result["diagnostics"] = call_dict(
                        client, "collect_playback_diagnostics",
                        {"label": f"dvd-{index:02d}-{label}-failure"}, timeout=90.0,
                    )
                except Exception as diagnostic_exc:
                    result["diagnosticError"] = str(diagnostic_exc)
                if not args.leave_playing:
                    try:
                        call_dict(client, "dev_sage_command", {"command": "stop"}, timeout=30.0)
                        wait_stopped(client)
                    except Exception:
                        pass
                results.append(result)
                if not args.continue_on_failure:
                    break
                continue
            results.append(result)

        settings_restore = call_dict(client, "dev_restore_settings", timeout=100.0)
        require(bool(settings_restore.get("restored")),
                f"Settings restoration failed: {settings_restore}")
        settings_checkpoint_active = False
        evidence = {
            "passed": len(results) == len(targets) and all(item["passed"] for item in results),
            "serverAddress": args.server_address,
            "mediaSelectionMode": selection_mode,
            "fixtureMode": args.fixture_mode or None,
            "player": args.player,
            "streaming": args.streaming,
            "mimDirectMode": args.mim_direct_mode,
            "mimApiPort": args.mim_api_port,
            "decoding": args.decoding,
            "discPolicy": args.disc_policy,
            "skipMenus": args.skip_menus,
            "skipPreviews": args.skip_previews,
            "startMs": args.start_ms,
            "seekToleranceMs": args.seek_tolerance_ms,
            "seekTimeoutSeconds": args.seek_timeout_s,
            "seekAttempts": args.seek_attempts,
            "cadenceObserveSeconds": args.cadence_observe_s,
            "storageWarmupTimeoutSeconds": args.storage_warmup_timeout_s,
            "slowStartupThresholdMs": args.slow_startup_ms,
            "storageWarmCacheSeconds": args.storage_warm_cache_s,
            "storageWarmupEnabled": not args.skip_storage_warmup,
            "datasourceCaptureRequested": args.capture_datasource,
            "minimumRealtimeRatio": args.min_realtime_ratio,
            "nativeFallback": not args.no_native_fallback,
            "expectedAudioSelector": args.expect_audio_selector,
            "expectedSubtitleSelector": args.expect_subtitle_selector,
            "expectedMediaTimeMinMs": args.expect_media_time_min_ms,
            "expectedMediaTimeMaxMs": args.expect_media_time_max_ms,
            "requested": len(targets),
            "completed": len(results),
            "results": results,
            "settingsCheckpoint": settings_checkpoint,
            "settingsRestore": settings_restore,
        }
        if args.output:
            output = Path(args.output)
            if not output.is_absolute():
                output = Path(__file__).resolve().parents[1] / output
            output.parent.mkdir(parents=True, exist_ok=True)
            output.write_text(json.dumps(evidence, indent=2, sort_keys=True) + "\n",
                              encoding="utf-8")
            print(f"Evidence: {output}")
        print("ANDROID REMOTE DVD MATRIX: " + ("PASS" if evidence["passed"] else "FAIL"))
        return 0 if evidence["passed"] else 1
    except Exception as exc:
        print(f"ANDROID REMOTE DVD MATRIX: FAIL\n{exc}", file=sys.stderr)
        return 1
    finally:
        restore_failure = None
        if not args.leave_playing:
            try:
                call_dict(client, "dev_exit_session", {"stop_app": True}, timeout=30.0)
            except Exception:
                pass
        if settings_checkpoint_active:
            try:
                call_dict(client, "dev_restore_settings", timeout=100.0)
            except Exception as restore_exc:
                restore_failure = restore_exc
                print(f"FAIL: settings restoration failed: {restore_exc}", file=sys.stderr)
        client.close()
        if restore_failure is not None:
            raise RuntimeError('DVD settings restoration failed; gate cannot PASS') from restore_failure


if __name__ == "__main__":
    raise SystemExit(main())
