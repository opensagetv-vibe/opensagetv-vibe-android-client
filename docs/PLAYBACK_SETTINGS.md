# Shared startup and playback settings

TRANSPORT-032 candidate1232: with Player Deinterlace Auto, the separate Fixed
Server Deinterlace Auto/On/Off value is honored. Explicit Player, Player GPU
or Off still suppress server field filtering to preserve the existing
processing-location priority. Transcoded Push does not expose that separate
server selector; its existing automatic server pipeline is unchanged. These
choices cannot force a vendor MediaCodec decoder's internal deinterlacer off.
Physical qualification of the candidate is recorded separately in TASKS.md.

SETTINGS-006 shares Buffer Profile, Startup Segments (HLS) and Buffer Target
between startup Transport Settings and the long-press transport panel. New
target defaults30s, with30/50/60/90/180/300/600 choices; startup defaults Auto.
Profiles retain their existing key/values (Balanced, Low latency, Resilient).
An explicit1–10 startup count applies only to negotiated responsive1s HLS;
Auto retains short startup, with three-segment reserve for Resilient. It never
waits for the full steady target. Saved target/count apply on next playback,
not by mutating the current decoder. Source Buffering is now titled Buffer
Profile without migrating its saved value. Media3/legacy Exo and GSY delegates
honor the target on ordinary Push/Pull/SMB/Fixed/continuous/HLS. DVD retains
its interactive policy, native IJK is unavailable, and source/provider/byte or
device-memory limits can prevent a full reserve; large choices use more RAM.
Existing Unified Graphics On default remains; explicit saved Off survives.
MIM's existing completed-source startup-ahead negotiation remains capped20s:
the target does not assert that the server has published that much playable data.

Startup settings retain the six light-blue collapsible headings. The added
long-press gear opens a playback hub with Playback Settings, Transport Settings,
Diagnostics and Recovery. Video, Audio, Captions and diagnostics icons remain
shortcuts; they enter the same panels, not independent copies of each setting.

## Menu organization

Audio source selection uses SageTV's source state, not an independent decoder
override: otherwise the STV can still show Spanish while English actually
plays, and a repeated STV choice is a stock no-op. Native Push uses its supplied
source-format inventory, including IJK. The client sends bounded acknowledged
stock Audio Change commands; Core supplies the one following seek/FLUSH.
If stock Pull omitted its initial selector, the first real server reply seeds
the bounded selection cycle; the client does not assume its decoder equals
Core's language. IJK now exposes its native audio inventory as audio ordinals
(excluding video/subtitle indices), so its native Pull menu can use this route.
For owned MIM output, a newer stock selector supersedes an older pending source
choice. Replacement completion clears only its matching revision, not a later
choice. Core still supplies every Seek; no extra client Seek or retry is added.
IJK pauses its old owned Copy output during replacement. EOF from that output
cannot stop a pending owned seek; ordinary EOF and native Push/Pull retain
their existing handling. A rejected replacement resumes only requested Play,
not a paused recording.
True DVD retains its physical stream controls. Owned MIM source choices remain
distinct from its one output decoder track.

For Transcoded Push, the optional FFmpeg/MIM audio-menu capability plus Client
Extension's **STV Audio Selection for Transcoded Push** and selected-UI TS hook
are required to expose omitted source tracks. The long-press menu queries only
on opening, applies an exact load-scoped source choice and keeps one encoded
audio track. Missing/old/disabled providers report unavailable and retain stock
playback; they do not guess an output index or silently enable server hooks.

TRANSPORT-005 development1197 automatically negotiates the existing optional
caption tap for explicit Transcoded Push, without changing its saved opt-in.
A supporting provider advertises `pushPipelineRevision=1` independently of
bitrate adaptation. Its public named-quality profile permits a bounded native
wait for the next tap reservation during stock-owned encoder replacement;
stock creates that encoder before Android receives FLUSH. No source/PID guess,
new Core command, HLS producer or shared INI edit is used. Old providers and
missing taps retain the caption-safe conservative path; Linux completed-file
hardware processing does not imply Windows/live/all-vendor qualification.

Transport Method also includes **Transcoded Push (Experimental)** as a separate
saved value (`transcoded_push`). Unlike Fixed/HLS, it uses stock continuous
Push with forced encoded MPEG-TS and basic Fixed seek replies. Maximum bitrate,
resolution/frame rate and explicit audio settings use the stock format contract;
the shared server launcher owns actual encoding. It does not create an owned
HLS session, use HLS adaptation or reserve a Direct producer. Main and long-press
share transport-specific Off / In-place Bitrate (QSV) controls and min/max.
With a supporting provider/runtime and enabled site policy, optional exact-
generation control is qualified for Linux H.264 QSV completed files. Disabled,
missing or unsupported capability honestly retains fixed-rate Push. Other saved
Fixed/HLS encoder/backend/remux choices remain retained and inactive here; they
do not secretly select this encoder. Use explicit audio codec/bitrate, not Source;
blank/Source channels retain stock stereo default. No live/raw-pipe/all-vendor
control qualification or WAN performance guarantee is implied. Actual Pull is
reported as Pull, not counted as a successful requested Push transport.

The explicit Transcoded Push route uses a short250ms start/1000ms rebuffer
reserve in Media3/legacy Exo and their delegates; its50s ceiling remains intact.
This does not alter ordinary Push or increase storage. Completed responsive HLS
can reuse an already-buffered forward target without restarting its producer;
other seeks and discovered raw Teletext retain ordinary replacement. These are client policies, not another
saved transport or a promise of instantaneous startup on every encoder/device.

```text
Playback Settings
  Video
    Player / Decoding Method / Player Deinterlace / Video Filters
    Display Settings / DVD Settings / Decoder Queueing Mode
    DVD Settings includes Timestamp Repair and HDMI Settle
  Audio
    Audio Stream / Audio Output / Passthrough Offset / Audio Offset
    A/V Sync Test / Restart Audio Output / Save as Device Defaults
  Captions / Subtitles
    Broadcast CC / Subtitle Stream / Subtitle Appearance / Subtitle Offset
  Display Settings
    Refresh-rate Matching / Aspect Ratio shortcut note
  DVD Settings
    Optional DVD companion controls
Transport Settings
  Selected / Actual Transport
  Source Buffering
  Processing Method / Automatic Bitrate Adjustment
  Minimum / Maximum Video Bitrate
  Video Encoder / Hardware Encoder / Video Codec / Resolution / Frame Rate
  Audio Codec / Audio Bitrate / Audio Channels
  Container / Remuxing / Reset Transcoding Settings Only
  Current-session Bitrate / Reduce Current Session / Recover Current Session
Diagnostics
  Playback Statistics / Export Diagnostics / Server Playback Snapshot
  Source Previews
Recovery
  Restart Video Decoder / Restart Audio Output
  Restore Saved Playback Defaults
```

The long-press statistics graph and information icons are adjacent in the same
row, with information on the right, in both TV and touch layouts. They remain
independent toggles and keep the menu open. The graphs panel is labelled Playback
Stats, not Graphs only.

Network activity measures media bytes actually delivered over the sampling
interval, not the video's encoded bitrate or a speed test. Segmented requests
and buffer refills naturally produce bursts and quiet intervals. A quiet network
bar alone is not a playback stall; compare actual buffer reserve and progress.

Development HLS-007 refills server-confirmed completed responsive HLS at80% of
the existing maximum (or a higher configured minimum), rather than waiting for
the ordinary Pull minimum. With5s/20s settings the effective refill threshold is
16s; maximum remains20s, with normal segment-sized variation. Startup/rebuffer
reserves and saved settings remain unchanged. Both Exo delegates and their GSY
wrappers share this policy. Live/growing/unknown or older unconfirmed sources
retain their existing policy. This cannot maintain a full reserve on a connection
that persistently delivers less than the encoded bitrate; shared MIM adaptation
remains responsible for reducing demand when enabled. No new parallel encoder,
network polling, prefetch worker or server change is introduced.

For owned responsive HLS, the player maps its observed sliding-window position
through Timeline.Window's position-in-period before publishing recording and
caption clocks. A moving180s playlist is not the recording duration or a clock
reset. Buffer edges use the same coordinate; the Direct controller still owns
the separate seek/start epoch. Ordinary transports/DVD and unknown metadata
remain unchanged. No wall-clock progress or guessed recording anchor is used.

The long-press hub expands Transport, Diagnostics and Recovery directly beneath
their blue headings. There is no navigation-only wrapper panel beneath them.
Direct icon shortcuts reuse those same entry builders; choice dialogs and
Cancel-first confirmations remain. Startup settings retain their established
Fixed Playback Settings page. Existing keys, defaults and saved values survive.

Unavailable rows stay gray with a reason, preserving saved choices. For example,
IJK software and supported GPU filters are not interchangeable; buffering and
queueing require their supported Exo delegates. Fixed-only settings are not
offered as active controls on Pull. `dynamic` always means selected **Push**;
the actual negotiated transport is displayed separately.
Bounded subtitle offsets require ahead-decoded native DVD subpictures. Ordinary
CEA/text delivery must not pretend it can present cues before they arrive;
its offset row remains disabled while supported text appearance stays usable.

## Saving and apply timing

### SETTINGS-003 development implementation and boundaries

SETTINGS-003 adds the same Video Encoder setting to main and long-press Fixed
Playback Settings: **Use Server Default** (new-key default), **Prefer Hardware**
(allow software fallback), **Software Only**, **Hardware Only**. It applies to
Transcode and Transcode HLS only. Hardware Only must fail clearly rather than
fall back to software or stock processing. Policies are per session, never
global INI changes; DIAG-014 displays actual execution separately.

SETTINGS-005 adds **Hardware Encoder** to both shared menus: Auto (Server
Default), Intel Quick Sync (QSV), NVIDIA NVENC, VAAPI (Linux), AMD AMF (Windows)
and Apple VideoToolbox (macOS), matching Web's named accelerators. Software Only
is the existing Video Encoder policy, not a hardware backend; it disables and
ignores the retained hardware choice. Copy/Stock likewise do not request an
encoder. Video Codec still means H.264/HEVC, not Android's decoding backend.
Explicit backend selection applies next playback and requires separately
negotiated hardwareBackendRevision1 plus observed matching hardware output.
An explicit backend pin is strict even with Prefer Hardware selected; use Auto
to permit the policy's normal fallback. Seek/quality retain the session's pin,
and changing a future default never changes the active encoder or global INI.
Web retains its existing explicit Allow Fallback profile control; disabling it
provides the same strict selection. Existing Auto priority is path-specific and
unchanged: it is not a universal hardware guarantee. The shipped MIM runtime
targets Linux/Windows, so VideoToolbox refuses there rather than claiming macOS
support. Missing/older plugins retain Auto stock compatibility; unavailable
explicit choices fail clearly, never masquerading as a successful hardware run.

True per-client routing to original stock FFmpeg remains pending. The user
explicitly chose to preserve existing legacy clients rather than change the
shared launcher globally. Stock SageTV Pipeline currently preserves the stock
protocol path; an installed legacy MIM launcher may still select its modern
engine. Do not label that engine original stock FFmpeg.
Copy permits MPEG-TS remux without re-encoding. Copy with Remuxing Off uses
native original-source Pull, without allocating a MIM producer.
Legacy Transcode exposes output controls with Maximum, not Minimum. HLS exposes
applicable output controls and Minimum for automatic adjustment, restricted to
genuinely compatible packaging/caption formats. Audio Bitrate gains Use Source
when measurable and valid for the chosen codec, otherwise an explicit Auto
fallback; it is not audio stream-copy. Audio Codec also gains Use Source:
retain the detected codec when encoder/container/player-compatible, permitting
re-encoding for bitrate/channel changes. Unknown or unsupported codecs require
an explained compatible fallback or refusal, not a guessed value. Existing
AAC/128kbps and other saved defaults
remain. Video Codec offers Auto (H.264), H.264 and HEVC; actual encoder and player
support are required. Explicit unavailable encoder policies fail without a
silent Stock/software fallback. Scaling preserves aspect ratio without automatic
upscaling. Encoder/output options are immutable within a source and retained by
seek/quality replacement; saved changes apply at the next original OPENURL.

Ordinary MIM delivery is segmented MPEG-TS for both Legacy and HLS. The optional
Native Delivery setting also offers continuous HTTP TS and experimental
WebSocket TS for Media3, legacy Exo and their explicit GSY delegates. It feeds
the existing native players, not a WebView. HLS remains the default. An explicit
unsupported player, unavailable provider or unavailable adjustment capability
is refused with an actionable explanation, never silently called native TS
while playing a different transport. Ordinary HLS retains its established
stock Fixed fallback. Native TS requires the optional FFmpeg provider; normal
stock playback does not. A consumed WS failure can use only its exact next
byte in the same producer's bounded HTTP window, not a second encode or a
guessed source position. Requested and actual delivery remain distinct.

MKV/DVD
choices remain saved but are explicitly refused on this transport, not silently
converted to TS. Source audio codec/rate need the negotiated MIM output API;
the original stock Fixed handshake cannot resolve them safely and requires an
explicit audio codec/rate. Source does not mean audio stream-copy. Unknown
bitrate uses the encoder default and is reported as such; unknown codec refuses.
No Core/stock FFmpeg or shared live INI modification is allowed.

After an explicit Transcode/HLS producer startup fails, playback stops with a
bounded explanation instead of silently opening the original file through
Pull. Absent/older provider negotiation still retains the ordinary HLS/stock
Fixed compatibility path; explicit native TS instead refuses. Non-strict Copy retains its existing Pull fallback; Copy
with Remuxing Off deliberately opens the original source without encoding.

Effective Transcoding Output and statistics/export distinguish server encoding,
server decoding and client decoding. Only owned observed metadata is displayed;
unknown bitrate is not replaced by its requested target. An explicit diagnostic
refresh and source-commit callbacks use bounded reads, never polling timers.
The same closed cached observation is included in text/JSON diagnostics, the
shared ZIP's server-output.txt, web statistics, server uploads and session logs.
Export generation itself never refreshes the provider or polls the player.
Reset Transcoding Settings Only is confirmed/Cancel-first and resets only its
allowlisted keys, preserving credentials, identity and unrelated preferences.

Main settings edit saved device defaults. Playback changes use current-session
overrides unless the user explicitly chooses Save as Device Defaults. Restart-
dependent choices say so; the existing safe reload path is reused. Scope choices
always begin with This playback session, never a remembered Save selection.

Fixed output, adjustment and bitrate limits explicitly edit **next-playback
defaults**, with a Cancel-first confirmation. Processing Method instead says
**Reconnect required**, because it changes protocol negotiation. Saving must not replace or
reconfigure the active producer. Current-session Bitrate is a separate,
capability-negotiated action using the existing owned MIM quality interface.
No new adaptation policy is implemented by these menus.

Restore Saved Playback Defaults clears session overrides, not stored defaults,
credentials, profiles or files. The startup Reset Settings to Defaults remains
a separate, confirmed, allowlisted operation. Existing saved keys and values
survive APK updates; only missing keys use the code defaults.

## Shared ownership

`PlaybackSettingCatalog` owns setting keys, labels, resource choices, defaults,
numeric bounds, capabilities and timing. `PlaybackSettingPreferences` handles
typed startup persistence; it never rewrites a value just because a page opens.
`PlaybackSettingsPanel` renders collapsible, bounded runtime panels and persists
only namespaced focus/expansion state. `ActivePlayerAdjustmentsDialog` retains
the existing player actions and routes. Avoid adding parallel preference keys
or hard-coded choice lists for these settings.

The Android-only debug route accepts a closed panel enum and opens these same
production dialogs; it does not replace them with test-only menus. Run
`scripts/mcp_playback_settings_gate.py` in the reusable dev container for the
commissioned Non-Pro/stock232 main, runtime and HLS affected gates. It verifies
the installed candidate bytes, owns only its fixture/client context, and
restores preferences, captions, power and test sessions in `finally`.
The `recovery` phase verifies confirmed session restoration, paused intent and
caption/diagnostic return routes. The `reset` phase verifies the newly exposed
typed startup defaults and protected-value preservation. Test only affected
phases; do not replay unrelated completed player matrices.
`--phase final` combines only reset/recovery acceptance under one private
checkpoint, without replaying completed main-menu or HLS rows.
`--phase transcoding --task-id SETTINGS-003` checks the shared output choices,
mode applicability, typed Source/policy persistence, and confirmed reset under
an exact Non-Pro/stock232 checkpoint.
Use the reusable container's `/opt/opensagetv-vibe/android-python/bin/python3`;
the Web Python environment does not include the Android MCP server. `--phase
output --task-id SETTINGS-003` checks actual software/QSV playback, shared
runtime controls, cached text/JSON diagnostics and clearing on native Pull.

For FIXED-001 use `--phase fixed-routes --task-id FIXED-001`: Stock/Copy/Legacy/
HLS across supported Exo delegates, plus IJK Stock/Copy. Require actual producer
ownership/codec and advancing A/V, Pause/Play, and exactly one verified public
file-relative seek. `--route` reruns only an affected row; `--policy` isolates
an encoder choice. `--capture-hold` requires that exact route and writes a live
identity/expiry marker for independent HDMI capture. `fixed-failure` injects a
one-shot client startup failure and checks that explicit encoding never becomes
original Pull. `fixed-edges` distinguishes no-remux Copy, unavailable provider,
unsupported IJK encoded-mode compatibility, and adjusted HLS startup. Neither a
compatibility fallback nor an in-place preference proves native rate control.
`--phase inline --task-id SETTINGS-004` checks the three direct blue hub
sections, confirmation/return and unchanged playback/defaults.
IJK Stock/Copy use native first-frame/output-FPS/playing/clock evidence plus
post-seek HDMI motion/audio, not nonexistent Exo buffer counters. Its row
report explicitly requires that independent review; native clocks alone are
not audio/video output proof. The single hls phase also accepts --capture-hold.

The menus require neither a modified server nor MCP for normal playback.
Optional provider actions remain unavailable when their capability is absent.

Owned MIM playlists start at producer-local zero; the producer already applies
the requested file/live offset. Do not apply a second default HLS live-edge
jump, including Legacy Transcode. Explicit quality joins remain authoritative.
Multichannel AAC with ADTS config0 needs its actual in-band PCE. Both client
HLS extractor adapters complete ASC before sample metadata reaches the queue,
so negative-time preroll cannot discard the only channel configuration. Pure
bounded playback-owned state survives extractor rebuilds, not a new OPENURL.
Original complete pinned audio AARs and native libraries remain unchanged.
The debug-only output-channel witness is
separate from the extractor's incomplete channel0 input metadata. Audio decode
errors must not quarantine the working video MediaCodec. Verify these paths
with actual A/V and public file-relative seeking, not optimistic server clocks.

Stock SageTV FFmpeg is software-only with legacy feature limits; MIM's
Transcode (Legacy) is a different provider path and may use modern encoders.
Requested Hardware Only or a hardware Android decoder is not server-encoding
proof. Read Effective Transcoding Output for the current owned MIM session.
Stock-protocol Fixed without that observation stays Unknown; do not infer the
original stock binary when a shared MIM launcher is installed.
