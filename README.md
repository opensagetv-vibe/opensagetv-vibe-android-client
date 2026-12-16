# OpenSageTV Vibe Android Client

## Current local storage

Run this project's `python workspace.py` from any directory to recreate
`../../workspace/opensagetv-vibe-android-client/tmp`, `output` and `persistent`.
Build/test/run entrypoints use these external folders; source stays here.
`tmp` holds caches/staging/active captures; `output` holds packages, fixtures
and compact results; `persistent` holds local settings, credentials and keys.
Do not delete the whole workspace without backing up persistent data and
private email. Missing folders are recreated; missing unique contents are not.
Retire obsolete owned data to `workspace/_deleteme/opensagetv-vibe-android-client/` with its
original relative path. Never empty it automatically. Emails belong only in
`workspace/_EMAIL/` and never in Git/packages. Older artifact paths below are
historical; see `workspace/shared/output/STOCK-CLEANUP-001/LAYOUT_MOVES.jsonl`
for the hash-verified relocation map. Shared scripts now live in
`projects/shared/scripts/`, but this project's initializer is self-contained.

Development1251 makes generated font atlases connection-local rather than
reusing unversioned rasterizer pixels from disk. Stock glyphmap IDs cannot
distinguish a server JVM/font change; artwork, font streams and user settings
retain their caches. GFX-003 physical caption/graphics acceptance passes actual
OpenGL/GDX on Non-Pro/native185 with settings preserved; see results/GFX-003.

Development1231 corrects the lifetime two-switch limit in adaptive HLS custody.
Successful exact-frame/provider commits replenish only the consecutive-failure
budget, retaining cooldown and one pending replacement. Requires matching
shared ADAPT-006 provider support; saved min/max stay unchanged. Non-Pro Media3
actually reaches8000 from2000 in seven automatic steps; other affected rows
and precise qualification are recorded in results/TRANSPORT-030/RESULT.md.

Development1230 adds shared Transport settings for Buffer Profile, Startup
Segments (responsive HLS only), and Buffer Target (30s default). Larger targets
and saved profile choices remain selectable; startup is not the full reserve.
Media3/legacy Exo/GSY use captured settings; native IJK/DVD retain their own
buffering. New choices do not mutate current playback. Unified Graphics stays
On by default, preserving explicitly saved Off. See docs/PLAYBACK_SETTINGS.md.

Current audio-selection follow-up synchronizes long-press choices with stock
SageTV's language state instead of applying an independent decoder override.
Native Pull can learn its omitted initial selector from a real stock reply;
IJK exposes its existing audio inventory. Optional Transcoded Push source
choices use the negotiated Client Extension/FFmpeg menu while encoding only
the selected track. Non-Pro/stock232 qualification passes to its recorded
per-build scope, including final129 Copy/normal EOF; see
artifacts/results/AUDIO-009/FIELD_FOLLOWUP.md. Pro124/175 remains unchanged.
No stock Core replacement or normal-playback MCP dependency is required.

Development1219 removes an unnecessary750ms source-classification wait from
ordinary Pull and SMB using the stock MediaServer's existing available/total
size reply. Unknown/old replies keep the established probe; buffering, clocks
and seek flushing are unchanged. Non-Pro/stock232 affected Exo/GSY checks pass;
repeated Media3 Pull starts are0.70–0.78s versus a1.56s clean baseline, with a
1.32s first-candidate outlier retained. SMB still has file-access/preparation
costs. No Pro or server update/publication; exact scope and other-path comparison
are in artifacts/results/TRANSPORT-027/RESULT.md.

Current unreleased development includes optional native continuous HTTP/WS TS,
shared conservative adaptive startup/short-underrun feedback and selected-only
audio encoding through a negotiated FFmpeg/MIM provider. Android/source-track
IDs are kept separate from the single encoded output track. Selected-only
audio is qualified on affected Non-Pro HLS/HTTP/WS delegates and independent
host Web engines, including seek and in-place retention. Requested native
transport/cache/feedback/remote-parity batch007-016 is now scoped complete on
Non-Pro1213/f09e302d and stock232 Linux:869 Core/shared tests, actual affected
Exo/GSY/negative/tail/seek/EOF rows and two QSV comparison rounds pass. See
artifacts/results/TRANSPORT-009/RESULT.md for exact evidence, intrinsic buffer
differences, rejected terminal reconnect and platform/network limits. HLS stays
the delivery default; supported stock playback remains with old/missing plugins.
No Pro operation, public release or physical-VPN/all-vendor claim.

Development1197 adds caption-safe Linux GPU processing to continuous
Transcoded Push, including stock-owned seek replacement, using an optional
negotiated pipeline lease. No HLS transport, Core/stock FFmpeg change or global
hardware override. Graphs show bitrate and compact Health; info Buffer Rate
is signed net reserve change, negative while draining. Three affected Non-Pro
Push rows and HLS control pass; requested Pro APK is installed. Its full settings
checksum comparison is unqualified during overlapping activity, not a claimed
preservation pass. See artifacts/results/TRANSPORT-005/RESULT.md for exact
measurements, stock/fallback boundaries and deployment limits. Unreleased.

Development1195 qualifies optional **Transcoded Push** in-place bitrate control
for Linux H.264 QSV completed-file playback. This remains continuous MPEG-TS,
not HLS: stock SageTV owns the socket/clock/seeks, while the optional provider
uses an exact-generation control profile. Off or unavailable control retains
fixed-rate Push. Six affected Non-Pro/stock232 rows pass, including both GSY
delegates and disabled-provider fallback; settings/natives/power restore.
Fresh Push seek frames606–1097ms after FLUSH, measured same-process output
changes, captions/HDMI and51.268s reserve pass. No live/WAN/all-vendor/Pro claim
or publication. See artifacts/results/TRANSPORT-003/RESULT.md for exact limits.

Development1190 improves transcoded startup and completed-HLS forward skipping.
Both Exo families/GSY delegates retain a buffered forward target without
restarting its encoder; backward/far/live/unknown/raw-Teletext cases keep the
established replacement path. Explicit Transcoded Push starts with a shorter
reserve while retaining its50s buffer ceiling. Non-Pro/stock232 actual-frame
HLS seeks199–275ms, Push FLUSH-to-frame587–648ms, captions/HDMI/pause pass.
The measured eight-second HTTP wait was our retired external test proxy, not
an HLS requirement: its modern Android fields survived old cleanup. Exact
restoration is fixed; no reduced timeout or network-stack replacement is used.
Settings/natives preserved, Pro untouched, no release or universal WAN claim.
See artifacts/results/TRANSPORT-002/RESULT.md for measurements and limits.

Development1184 adds an independent **Transcoded Push (Experimental)** transport.
It requests stock Fixed/Always continuous MPEG-TS/basic Push, rather than an HLS
playlist. Existing Push and Fixed/HLS choices/defaults are unchanged; settings
are not migrated. It uses the shared maximum bitrate/output defaults where the
stock protocol supports them. The server launcher chooses its encoder; owned
MIM hardware pins and adaptive controls were unqualified at this initial stage;
TRANSPORT-003 above supersedes only its optional QSV control boundary.
Non-Pro/stock232 qualification confirms
actual VAAPI/MPEG-TS continuous Push,45.169s reserve, stock-owned seeks, pause/
resume, menus and HDMI. This is not adaptive Push or all-device certification.
See artifacts/results/TRANSPORT-001/RESULT.md for exact scope and limitations.

The same build fixes the reproduced HLS backward-Comskip marker bounce by
holding requested/accepted pending intent separately from real frame evidence.
Initial/seek buffer warmup no longer counts as adaptive pressure. The bitrate
graph uses accepted target/ceiling, e.g. `Bitrate: 3750/4000kbps`, with no
`(presented)` suffix. Scoped Non-Pro checks hold4000kbps over actual seek/recovery;
this does not certify every historical LAN downshift or initial-startup delay.

Development1182 corrects the ordinary-Push buffer-health graph: Media3/legacy
Exo and GSY delegates report their existing load-control ceiling rather than
an unavailable target. Free labels protocol capacity separately from
buffered duration. The original three graph rows use short Network, Buffer and
CPU labels, monospace rows and four-character padded values with anchored units.
Vibe: label/value is blue and Other: orange; space-bullet-space separators,
time s through99.9s then minutes/m and decimal KB/MB/GB Free capacity. Graphs
fit their reserved-column text plus24dp breathing room, stable across readings.
No playback buffering policy or server change is involved.
DIAG-017 was qualified/installed on Pro29 with stock175;270preferences preserved,
advancing A/V and all six captured CPU/Free column anchors verified. See TASKS.md
and artifacts/results/DIAG-017/PADDING_RESULT.md; no broad matrix/public release.

Development0.5.117 adds default-off **Automatically upload abnormal playback
reports** in Diagnostics. Existing detected Push stalls and reported player
errors/timeouts/fatal events produce redacted AUTO reports through the optional
Client Extension0.1.30 receiver. A bounded durable outbox retries only to the
original server. This is independent of periodic/manual/SMB export; it neither
changes playback nor detects every possible fault. See docs/PLAYBACK_DIAGNOSTICS.md.
Earlier development1172/b4436623 qualified the automatic uploads on Pro; healthy
timeout-relaxed startup policy notices are excluded from incident reports.
Optional paired server evidence is separate Client Extension0.1.31 work,
requiring its own enabled setting. It is installed/enabled on stock175 and
qualified with Pro uploads; see artifacts/results/DIAG-016/RESULT.md for scope.

Development0.5.116 adds bounded automatic Push-freeze evidence (STALL-003):
incident-time socket queues/TCP_INFO on safely supported devices, network/power
state and thread/output progress. Capture is diagnostic-only; buffering,
seeking and recovery behavior are unchanged. No Core changes or normal-playback
MCP dependency. Qualified development116 is installed on Pro; optional server
correlation uses MCP0.1.23 on stock175. See docs/PLAYBACK_DIAGNOSTICS.md for limits.

Development HLS-007 aligns graph/information icons and refills confirmed
completed HLS near80% of the existing maximum without increasing memory or
startup/rebuffer requirements. Owned HLS recording/caption clocks now account
for the player's observed sliding-window offset. Live/unknown refill policy,
other transports and saved settings remain unchanged. Qualification status is
authoritative in TASKS.md; this is not a public release or a steady-network
guarantee. Web Client WEB-132 uses the corresponding browser-supported layout
and refill policy, not Android-only transports or decoder assumptions.

Development SETTINGS-005 adds **Hardware Encoder** to main Fixed Playback
Settings and long-press Transport Settings: Auto, QSV, NVENC, VAAPI, AMF and
VideoToolbox, matching the Web Client's named accelerators. Video Codec remains
H.264/HEVC and Software Only remains the Video Encoder policy. Auto preserves
existing behavior; explicit backend pins require a compatible optional MIM
provider, apply next playback and refuse unsupported execution. Copy/Stock and
Software Only do not use a hardware pin. No shared server INI or stock Core
changes. Platform/GPU availability is not implied by a menu choice; see
docs/PLAYBACK_SETTINGS.md and SETTINGS-005's scoped qualification.

Current GitHub sideload release: **v0.5.114**. Use the APK on the
[release page](https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.114).

The unreleased0.5.115 development build also releases stale Direct/HLS caption
reservations during a stopped/superseded request. Focused tests and Windows
Non-Pro HLS checks pass; see HLS-004 in TASKS.md. This is not a new public release.

Version0.5.114 adds stale Push-clock handoff correction, supported Media3/legacy
forward-buffer seeking, classic Fixed timing and caption fixes. It retains
112's seek/restart recovery and server-selected initial/bookmarked positions.
Affected stock-server/non-Pro playback qualification and exact Pro installation
are recorded; Community356's unsupplied recording remains unconfirmed.
Hardware IJK frame stepping remains an experimental default-off trial, not an
all-device release feature. See the release limitations and HANDOFF.md.
It keeps the existing Dev sideload package/signing identity; an update install
preserves settings. This is not a production Appstore/Play release. Stock
SageTV remains supported, optional MIM enhancements are capability-negotiated,
and hardware limitations are listed in the release notes and device matrix.

This repository contains the actively maintained Android/Fire TV SageTV
MiniClient, its Docker build workflow, host tests, and guarded MCP/ADB tooling.
It is self-contained and can be developed independently from Codex or any
other AI tool.

The old nested `SageTV-MiniClient-Dev` snapshot (v0.5.75) was explicitly retired
by the user on2026-12-09; it was not a build dependency. Its old ADB/signing
identities and settings are preserved privately under workspace
`state/identities/opensagetv-vibe-android-client/legacy-v0.5.75/`. Current ADB
keys, Git history and frozen `source/existing` remain unchanged.

The sibling `opensagetv-vibe-logo` repository is the authoritative branding
source. Android test, validation, build, and bundle commands regenerate its
assets in the unified container, copy 34 validated resources into this source
tree, and update `config/logo-assets.sha256`. Do not hand-edit those PNG/XML
resources.

## Project status

Development115/92df378a restores Fixed transcoding after isolated TS-discovery
and AAC-configuration failures.18Non-Pro/stock232 processing routes, actual
QSV/software controls, failure/fallback and inline-blue-menu checks pass;
all210preferences are restored. Original audio libraries and stock server files
remain unchanged. See artifacts/results/FIXED-001/RESULT.md for exact scope and
limitations. This is installed development work, not a new public release.

Development115 adds a long-press **Playback Settings** gear while keeping the
Video, Audio, Captions and diagnostics shortcuts. Startup and playback menus
share setting definitions and choices. Playback changes are session-only unless
explicitly saved; next-playback Fixed defaults do not change the active stream.
Gray controls explain missing capabilities. See
[Playback settings](docs/PLAYBACK_SETTINGS.md) and the editable
[default choices](docs/SETTINGS_MENU_DEFAULTS.txt). No server change is required.
Earlier menu-only Non-Pro/stock232 qualification22763ef7 passed menu, session/
default, reset and Pull/HLS gates with189preferences restored. It is superseded
by the current development build and qualification scope above; neither is a
new published release.

Current development reorganizes startup settings into six independently
collapsible light-blue sections. Transport Method has Push, Pull, Fixed and
SMB choices; **Fixed Playback Settings > Automatic Bitrate Adjustment** is the
single Off / Stream Switching / Prefer In-place selector. Stock remux options
remain inside that screen, and Selected Player Settings follows the chosen
engine. Existing saved values survive updates; legacy fixed_adjusted migrates
to Fixed plus its adjustment flags. Missing settings use current defaults:
OpenGL UI and Unified HD Graphics now default On. Confirmed Reset restores
displayed settings but preserves identity, server entries, credentials, SMB
profiles/mappings, files and authorization keys. Review/edit proposed defaults
in [SETTINGS_MENU_DEFAULTS.txt](docs/SETTINGS_MENU_DEFAULTS.txt). SETTINGS-001
owns affected menu/build/device qualification; no new public release is implied.

Plain Fixed uses **Maximum video bitrate**. Automatic adjustment starts at that
same maximum and sends Minimum/Maximum to the optional MIM provider at source start;
subsequent reports contain buffer state, not bandwidth estimates. Shared MIM
decides conservative reductions/recovery within the range. The existing in-place
or bounded frame-confirmed handoff executes that decision. Missing capability
retains ordinary stock Fixed; no Web Client or MCP dependency is introduced.
Minimum/Maximum are adjacent in Fixed Transcoding Settings. HLS-005 tracks
affected qualification; do not infer a new public release or physical WAN pass.

Development115 also adds **Fixed Transcoding Settings -> MIM transport ->
HLS Transcode (MIM)**. Enable **Fixed (Adjusted)** to
let MIM reduce/recover bitrate using buffer fill, between the saved limits.
Earlier measured-delivery qualification below records the previous policy, not
the current shared controller. Resolution remains fixed. This reuses the optional FFmpeg/MIM
plugin's HLS and bounded producer handoff, not a multi-rendition ladder, and
does not require the Web Client or MCP plugin. Defaults stay unchanged; absent
HLS support or an unsupported backend retains ordinary SageTV Fixed playback.
Media3, legacy Exo and their supported GSY delegates use this path; IJK
Transcode remains unavailable and falls back safely. Active stats say HLS only
for an actually owned HLS session. A newer FFmpeg0.1.28/MIM0.4.15 provider
negotiates the responsive profile: one-second segments, bounded completed-file
read burst, QSV IDR handling and a shorter native start reserve. Older providers
retain legacy HLS. Burst buffering cannot move the start to the library's
default live edge. Physical qualification was reauthorized on 2026-11-24:
Non-Pro `.25` / stock `.232` now pass responsive HLS in Media3, legacy Exo
and both supported GSY delegates, including quality handoff, seek,
pause/resume and cleanup. Actual Media3 decoder EOF also passes; live-stage
HDMI shows readable captions. HLS-003 also qualifies default-off in-place
Linux-QSV bitrate control with FFmpeg0.1.30/MIM0.4.16: all four supported
delegates pass actual reduction without source/player replacement; Media3
and legacy Exo pass measured shaped-delivery4000→2200→2750kbps recovery.
The site's separate opt-in and eligible QSV file profile are required.
The provider's synthetic bitrate test remains a commissioning tool; its two
old startup-menu buttons are removed in the reorganized settings. Existing
buffered segments keep their old rate; resolution does not change. Ambiguous
results hold adaptation, without blindly replaying a relative mutation.
Native/older-provider fallback, physical WAN and vendor scope remain explicit
in the compact reports. Packages are local development builds only.

Development115 adds optional **Video -> Source previews** when a compatible
FFmpeg/MIM Direct provider advertises it. Preview images are requested only
when this tool is used, in10-second buckets; browsing does not seek or change
playback. Use SageTV's normal Time Scroll/Comskip/chapter controls to navigate.
Missing previews do not disable playback or network-quality controls. Current
device qualification and limitations are in TASKS.md; this is not yet released.

- Current checkout version: see `VERSION`.
- The current APK requires Android 6.0 / API 23 or newer and packages both
  `armeabi-v7a` and `arm64-v8a`. Android 5 / API 21-22 rejects this APK at
  manifest compatibility checking; that is an explicit platform boundary, not
  a media-playback failure.
- Release history: `CHANGELOG.md`.
- Active work: `TASKS.md` (the only task backlog in this repository).

For MPEG-2 combing, inspect the actual decoder rather than the Hardware
preference alone. The non-Pro IJK/Media3 interlaced/progressive comparison and
its limitations are documented in [playback diagnostics](docs/PLAYBACK_DIAGNOSTICS.md).
Version0.5.102 has one Video settings Deinterlace row: Auto, Off,
Client, Client GPU and Fixed-only MIM, with actual path/implementation in parentheses.
Client GPU is explicit and opt-in; its non-Pro performance/fallback qualification
is still open. Client retains the existing software/device-controlled behavior.
The stats panel reports the same path and IJK's actual software/hardware
decoder plus native FPS; device-controlled output is not a universal Android
deinterlace on/off switch. Independent picture checks remain required.
The long-press Video icon also has a compact Video filters child. IJK offers
Auto (fast HD/YADIF SD), Fast (lower vertical detail), and YADIF (temporal;
HD may be slow), with Session/Device scope. Other backends' algorithms remain
device/server-controlled read-only; no unsupported effect is silently enabled.
Stats name the actual filter, transport (Pull/Push/Fixed/Direct) and processing
type (Software/Hardware, Unknown where not provable).

Version0.5.102 adds **Send diagnostic logs to server** to
main startup Settings. It is persistent and default off; requires the optional
Client Extension receiver, not SMB or Core MCP for normal uploads. Its separate
upload port defaults8272, and Upload now shows a receipt/error. Reports are bounded
and redacted, with existing logs/traces/tests and a lightweight client snapshot.
This trusted-LAN HTTP option has no login/encryption and must not be exposed
publicly. Local logging settings are unchanged; enable file logging separately
if logs are needed. Periodic/checkpoint/background sends are best effort, not
guaranteed after force-stop/power loss. Missing service never changes playback.
The receiver is not yet released or fully physically qualified.

The browser web server runs **inside Android Vibe**, not Client Extension.
Main Settings > **Diagnostic web server** is persistent and default off.
The read-only **Diagnostic web address** shows the device URL (default port
8272). Open it from a LAN browser for client statistics, redacted logs and ZIP
download. No SageTV/SMB/mail plugin is needed. It stops on Home/exit/disable;
trusted LAN only, without login/encryption. This is separate from server
uploads. See `docs/CLIENT_DIAGNOSTIC_WEB.md`; non-Pro HTTP/lifecycle and actual
main-settings toggle/persistence/address pass. The seven dashboard/timeline/log/
history/caption/settings/manual-issue enhancements now pass actual Chromium,
non-Pro232 Media3 generated CEA playback/seek and legacy UK captions/Home/return.
Unsupported metrics remain unavailable; extractor declarations are not observed
CEA evidence. This is separate from server-upload qualification and needs no
server plugin.

Configured SageTV/MIM HTTP endpoints are supported on current Android versions
through an explicit shared-manifest cleartext opt-in. Use plain HTTP only on
a trusted network; HTTPS certificate verification remains enabled. Optional
MIM Direct playback still requires its setting and negotiated server support.
MPEG-2-less devices additionally require the FFmpeg plugin's bounded stock-API
watch-recovery capability and a MIM runtime advertising owned Direct support;
otherwise the client keeps ordinary Fixed playback and the saved preference.
GSY negotiates its selected delegate's capabilities, not assumed IJK support.
Core MCP is commissioning tooling, not a normal playback dependency.
Development115 adds an optional **Video > Direct quality** session action
and a default-off automatic-reduction setting under Fixed settings. It requires
negotiated MIM Direct Transcode handoff/atomic-seek support (FFmpeg Plugin20),
not Web Client or MCP. Unsupported providers retain existing playback. One
temporary candidate is prepared ahead while old playback continues; old is
retired only after an exact new-renderer frame. Failure retains old playback.
That initial milestone did not establish physical handoff parity. Later scoped
Non-Pro qualification is recorded in the current results/TRANSPORT-009 and
earlier owning results; no released all-device/all-vendor claim follows.
Copy/ordinary Push/Pull remain separate paths.
The Tab S6 Lite/API33 qualification is complete with explicit limitations:
its original UK IJK hardware picture and CPU175500ms CEA stress readability
remain NOT_WORKING; native MPEG-2 DVD is safely unsupported. Selected owned
Transcode recovery/controls and slower captions pass, including both GSY
delegates and fresh232 VAAPI decode/encode. Physical speaker A/V sync is
unmeasured; see docs/PLAYER_SERVER_COMPATIBILITY.md for per-row provenance.
- Current takeover state: `HANDOFF.md`.
- Contributor/AI rules: `AGENTS.md`.
- Common takeover/update commands: `WORKFLOW.md`.
- Legacy ExoPlayer remains the default player until physical-device gates pass.
- Android boxes whose firmware omits TV/Leanback features open the phone-style
  server browser. Enable **Use TV server browser** in Settings for the
  remote-oriented startup layout; it applies when returning from Settings.
  This explicit user choice does not clear saved servers or player settings.
- Production package identities under `jvl.sage.miniclient` are protected.
- The selected application IDs are `opensagetv.vibe.miniclient` for production
  and `opensagetv.vibe.miniclient.debug` for development; both display as
  `OpenSageTV Vibe`.
- Media3, legacy ExoPlayer, and GSY's extractor-backed delegates implement the
  standard hardware-extender subtitle callback. They return raw CEA packets to
  SageTV through event 225, so an unmodified server/STV owns CC On/Off and
  CC1/CC2/DTVCC selection and renders the result. The optional Vibe
  `VIDEO_CC_STATE` extension remains backward compatible but is no longer
  required for these players. IJK cannot expose raw extractor packets; its
  long-press CC menu retains explicit `Off`, `CC1`, and `CC2` fallback choices.
- `Settings > Playback Settings > Audio and Caption Track Settings` optionally
  selects preferred BCP-47 audio/subtitle languages and a CEA-608 channel or
  CEA-708 service. These preferences select among tracks only after the STV
  enables captions; the standard event-225 path works with an unmodified
  SageTV server. The same page also stores the legacy server fallback used by
  the long-press overlay.

Completing a task includes updating task tracking immediately: remove the
finished item from `TASKS.md`, synchronize the parent workspace `task.md` when
it mirrors that work, and record evidence in `CHANGELOG.md`/`HANDOFF.md`.

## Required workspace layout

Normal development uses the sibling unified build environment:

```text
projects/
  opensagetv-vibe-build-env/
  opensagetv-vibe-android-client/
```

The unified image is `opensagetv-vibe-build-env:u26-j11`; the reusable
container is `opensagetv-vibe-dev`. Android commands select JDK 17 inside that
container. Source edits do not require an image rebuild.

## Quick start

Linux or WSL Bash:

```bash
./dev.sh test
./dev.sh validate
./dev.sh build
./dev.sh bundle
```

Windows Command Prompt or PowerShell:

```bat
dev.cmd test
dev.cmd validate
dev.cmd build
dev.cmd bundle
```

The PowerShell wrapper passes the real sibling build-environment path into WSL,
avoiding Docker Desktop temporary bind paths that can hide sibling projects.

Common commands:

```text
image                 build/update the unified development image
test                  run host/unit/static tests
validate              validate structure, frozen baseline, and manifests
build                 build the Dev APK
bundle                build/validate debug and release-candidate AABs plus debug APK set
bundle-install        guarded install of the package-verified debug AAB APK set
shell                 open a shell in the reusable container
stop-dev              stop the development container
remove-dev            remove only the development container
install               guarded Dev APK install
launch                launch Dev with deterministic DEV001 test identity
client-id              inspect or explicitly manage the test client identity
mcp-test              exercise the MCP protocol
mcp-player-matrix     run device-backed playback cases
mcp-stock-mkv-matrix run strict all-player stock-SageTV MKV compatibility cases
```

For a new machine or AI handoff, run `commission_test_environment.cmd` on
Windows or `./commission_test_environment.sh` on Linux/WSL. The first run
creates the ignored local TOML; after it is edited, the same command validates
Docker/ADB, creates or reuses every canonical test fixture, runs all local
gates, and builds the APK. See `docs/COMMISSIONING.md`.

`bundle` uses the checksum-pinned bundletool in the unified image. It produces
a debug AAB, a package-installable debug `.apks` set, and a clearly named
development-signed release candidate under `artifacts/firetv`. The release
candidate proves the pipeline only; it is not publishable until the approved
Play upload/signing key and remaining store requirements are configured.

### Fire TV sideload launcher artwork

The project builds and installs one Android client APK. It owns both the
standard `LAUNCHER` entry and the TV `LEANBACK_LAUNCHER` entry; there is no
separate launcher package. The generated mask-safe square/adaptive Vibe icon is
the APK and inherited activity icon, while the generated 16:9 image is assigned
only to the Leanback activity's banner and logo.

Current Fire OS represents a newly sideloaded package with its square APK icon
inside a gray tile. It does not use an embedded APK banner as Amazon catalog
art. Fire OS can retain stale or empty artwork across update installs; the
physical device gate therefore removes the Vibe package before validating a
new launcher-artwork revision. Clean API-25 and API-30 tests also proved that
forcing the 16:9 banner into `android:icon` omits Vibe from the launcher. The
logo pipeline therefore keeps all wordmark pixels inside the square/adaptive
mask and also prepares the opaque,
safe-area-compliant
1280x720 submission asset at
`source/dev/android-tv/store-assets/amazon-fire-tv-app-icon-1280x720.png`.
The same directory contains the 114x114/512x512 tablet icons and title-free
opaque 1920x1080 Fire TV background. These files are for an eventual Amazon
Appstore listing and are not packaged into the APK. Three to ten real,
non-private 1920x1080 app screenshots remain a publication gate.

Run `./dev.sh help` or `dev.cmd help` for the complete command set. `dev.cmd`
uses the repository's `dev.ps1` with an execution-policy override limited to
that process; it does not change the machine policy.

## Incremental update workflow

Place a changed-files ZIP in `artifacts/downloads`, then run:

```bash
./update.sh
```

or on Windows:

```bat
update.cmd
```

The workflow selects only a newer semantic version, validates safe and unique
archive paths, verifies the complete checkout manifest before extraction,
resumes after a failed test/build/install step, and launches with the scripted
DEV001 identity after preparation. This final guarded Dev launch is the
Android-specific install/commission action; the four preparation gates remain
the same as the other repositories.

An update ZIP must contain:

- `VERSION`;
- stable machine metadata `release.properties`;
- stable, validated removal metadata `release-deletions.lst` (empty when no
  tracked files are removed);
- the complete updated `PROJECT_MANIFEST.sha256`;
- `CHANGELOG.md` and any durable documentation affected by the change;
- every changed payload file.

`release.properties` contains exactly one `VERSION=x.y.z` and one
`REQUIRES_BUILD=true|false`. Release history belongs only in `CHANGELOG.md`.
Markdown inside the frozen or active imported source trees remains upstream
application/source documentation and must not be used for Vibe release notes.
Do not create `UPDATE_v*.txt`, version-named Markdown notes, AI prompt files, or
separate task lists for future releases.

`release-deletions.lst` contains explicit repository-relative file paths only.
The runner rejects unsafe paths, directories, symlink escapes, control-file
deletion, and paths still present in the new full manifest.

## Device safety and first-time setup

Automation may install, launch, stop, clear, or uninstall only the configured
development package, normally `opensagetv.vibe.miniclient.debug`. It must
refuse any `jvl.sage.miniclient*` target.

After a fresh install or Clear Data, complete first-time setup before any automated MCP/player test.
Manually launch the Dev app, select the SageTV server, and reach the normal
MiniClient UI. Scripted tests default to client ID
`44:45:56:30:30:31` (`DEV001`); normal interactive use retains the app's
generated/persisted ID unless explicitly changed.

## MCP and playback testing

The MCP server and ADB tools run in the same unified container. Configure
`config/firetv.toml`, then use `./dev.sh mcp-test` and the relevant playback
command. Read `mcp/README.md` for tool usage and
`docs/PLAYBACK_DIAGNOSTICS.md` before diagnosing playback.

Every MCP `adb_connect` writes Android's global
`adb_allowed_connection_time` setting to `0` and reads it back before exposing
the device shell. This prevents inactivity expiry of the already-approved,
workspace-persisted ADB key. It does not bypass the initial confirmation dialog;
if a vendor build rejects or ignores the setting, the MCP connection fails with
the observed value instead of claiming that authorization is persistent.

Physical-test scripts use the one ignored `config/firetv.toml` for named and
aliased Android clients, SageTV servers/Web credentials, per-server SMB
shares/mappings, fixtures, HDMI capture, identities, safety policy, and test
defaults. Run `dev.cmd config-check` before commissioning. Command-line and
supported environment overrides still win. The checked-in complete example
contains only documentation addresses and blank credentials; see
`docs/TEST_ENVIRONMENT.md`.

For a stock server with the optional Vibe Core MCP plugin, set the per-server
`core_mcp_enabled`, `core_mcp_base_url`, and ignored `core_mcp_token` values.
The commissioning MCP then prefers the authenticated stock-API bridge for
exact-path playback, seek, channel, caption, scan, and watched-state controls.
If it is not enabled, existing Sagex/Web and property-gated Vibe compatibility
paths remain unchanged. `SAGETV_CORE_MCP_BASE` and
`SAGETV_CORE_MCP_TOKEN` are supported local overrides and are forwarded by the
Windows, WSL, and container wrappers without being written to tracked files.

Physical tests must record the APK hash, device/API, server build, backend,
streaming mode, decoder, media state, visible A/V result, and correlated
Android/server evidence. Watchdog expiration is an observation, not automatic
fault attribution.

File-backed player matrices use an adaptive, per-server/per-file storage gate.
The first use receives an extended allowance. A normally fast first start is
the measured result; only a slow first start is allowed to reach healthy
playback, discarded, and retried under the normal gate. Every successful use
refreshes that file's short sliding warm-cache interval, so nearby tests do not
repeat a warm-up and different files remain independent. This prevents HDD
spin-up from being misreported as a decoder failure without hiding normal
startup performance. Use `--skip-storage-warmup` only for an intentional cold
start.

Run the strict stock-server MKV gate with the selected non-production device
and the `stock=true` server from `config/firetv.toml`:

```powershell
dev.cmd mcp-stock-mkv-matrix
```

The command reads enabled fixture records whose `modes.stock_mkv` value is true,
or repeatable `--text` MediaFile-name arguments, and runs Media3, legacy
ExoPlayer, IJK, and every GSY engine over hardware Pull.
It requires healthy startup plus absolute seek, forward/backward seek, and
pause/resume recovery for every file/backend. It starts the selected file with
the stock Sagex `Watch` API rather than navigating an STV-specific Search UI.
Unlike the exploratory player matrix, any missing/rejected playback operation
makes this strict gate fail.

The commissioned Vibe server supports an opt-in debug-only exact-path start;
stock servers can provide the same deterministic commissioning action through
the optional Vibe Core MCP plugin. Both avoid Search UI navigation:

```bat
dev.cmd mcp-session-test --server-address 192.168.10.232 --no-save-server --player media3 --streaming push --decoding hardware --server-path "/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts" --exit none
```

Run the repeatable completed-file background/return/replay/teardown gate with:

```powershell
dev.cmd mcp-lifecycle-test --server-address 192.168.10.232 --player media3 --streaming dynamic --decoding hardware --server-path "/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts"
dev.cmd mcp-eof-test --server-address 192.168.10.232 --player media3 --decoding hardware --server-path "/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts"
dev.cmd mcp-caption-test --server-address 192.168.10.232 --player media3 --streaming dynamic --decoding hardware --server-path "/var/media/tv/MeetthePress-65149351-0.ts"
dev.cmd mcp-frame-step-test --server-address 192.168.10.232 --player media3 --streaming pull --server-path "/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts"
dev.cmd mcp-fast-switch-test --initial-path "/var/media/OpenSageTV_Vibe_Tests/OpenSageTV-Vibe-Hardware-Codec-Test/mpeg2-interlaced-bframes.ts" --switch-path "/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts" --streaming pull
dev.cmd mcp-fast-switch-test --initial-path "/var/media/OpenSageTV_Vibe_Tests/OpenSageTV-Vibe-Hardware-Codec-Test/mpeg2-interlaced-bframes.ts" --switch-path "/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts" --streaming smb_direct
dev.cmd mcp-playback-rate-test --server-path "/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts" --player media3 --streaming pull --server-negotiation
dev.cmd mcp-playback-rate-test --server-path "/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts" --player exoplayer --streaming smb_direct
dev.cmd mcp-codec-capability-test --player media3 --streaming pull
dev.cmd mcp-codec-capability-test --player exoplayer --streaming pull
```

The Android Options screen has a **Home and background recovery** submenu.
Session preservation is opt-in. Its separate resume switch only resumes media
that Home interrupted while actively playing; a user-paused or idle session is
left alone. The MCP gate can prove the opt-out path with
`--no-resume-background-playback`, and can prove timeout cleanup with
`--session-timeout-seconds 2 --background-seconds 4 --expect-session-timeout`.

The capability tests take one bounded decoder inventory/snapshot, verify both
hardware and software MPEG-2 candidates exist, and record the decoder actually
selected. They do not enable continuous player telemetry.

`mcp-fast-switch-test` is a debug-only physical diagnostic for Media3's
compatible completed-file replacement. It starts the first exact server path,
replaces it with the second path below the SageTV navigation layer, and requires
a rendered first frame, advancing hardware playback, the requested datasource,
the exact target URL, no process crash, and zero fallback. Production SageTV
loads still decide eligibility conservatively and use the normal full-load path
whenever compatibility is not proven.

`mcp-playback-rate-test` is the hardware-only completed-file gate for native
0.5x-2x forward playback and seek-based +/-4x-256x scan. The optional
`--server-negotiation` flag also requires SageTV Smooth FF/REW to negotiate and
send MiniPlayer command 30. Push, Fixed/MIM, DVD, live/growing, circular,
external-link, and GSY/System paths deliberately keep their established
fallback behavior.

`mcp-caption-test` defaults to `--authority stv`: it does not invoke the
Android debug track selector and fails unless the SageTV STV's caption state
selects and renders a real cue. Use `--authority debug` only for isolated
decoder diagnostics.

One-finger touch hold on a tablet opens this client navigation panel when
its touch mapping is unset. A saved mapping (including SageTV Options or
None) remains unchanged; use Touch Mappings to select Show OSD Navigation.

The playback long-press row keeps Aspect ratio and places **Video**,
**Audio**, and **Subtitles/CC** beside it. Video settings directly exposes the
active Player, Decoding mode, Codec Queueing, Source buffering, Display, DVD
playback, decoder restart, and reset controls. GSY selections name their
delegate in parentheses. Audio and caption choices remain in their dedicated
panels, while the triangle opens the combined SageTV Video Information and
Vibe Diagnostics screen directly.

Long-press the remote's navigation key during playback and select the bar-chart
icon to toggle narrow playback graphs. The separate information icon toggles
text details; enable both for full Playback Stats. Neither closes the long-press
menu. Alternatively open **Active Player
Adjustments > Playback Stats overlay** for compact or detailed live
troubleshooting. The overlay supports persistent and bounded 30-second views
plus a redacted export. The first submenu row shows a checked/unchecked icon
and toggles the detailed view directly. MCP can perform the same operation with
`dev_set_active_player_overlay(mode="toggle")`; deterministic `off`, `graphs`, `info`, `compact`,
`detailed`, and `detailed_30s` modes are also available, while the older `visible`
Boolean remains compatible. It always shows only available common playback data and
adds Pull, SMB Direct, Push/Fixed, caption, error/recovery, or DVD rows only for
the active mode. Its three live bars show actual media-byte activity, buffered
playback time, and CPU. The CPU bar uses a fixed 0-100% scale with the Vibe
process and the remainder of total device usage in separate colors; the `Vibe`
and `Other` label values use those matching colors and `Total` remains neutral.
The values are shown once above the bar. Duplicate text rows and the unhelpful estimated
link-capacity bar are omitted. Sampling starts with the visible overlay and is
cancelled when it is hidden or the playback Activity leaves the foreground.

For a support report, open **Settings > Diagnostics Settings**, configure and
test the independent SMB destination when needed, then use **Export diagnostic
bundle** or long-press Select/OK and use
the bug icon beside the triangular Video Info icon. **On request** uploads one
redacted ZIP; **Always** atomically refreshes one bounded session log and
retries protected pending data after a restart. Settings reports the exact
filename, byte count, SHA-256, time, and SMB stage result so the file can be
retrieved from another computer without email on the TV. See
`docs/PLAYBACK_DIAGNOSTICS.md` and the GitHub playback issue form.

The unreleased bug-icon chooser now offers local sharing, SMB, one confirmed
server upload, and Web download. Web is gray unless enabled and actually
listening; its subdialog shows the current device IP/URL and locally generated
QR code. Server export is gray without a connected, enabled Client Extension
receiver. Neither choice silently enables a service or automatic uploads.
Back/cancel returns to the chooser. See `docs/CLIENT_DIAGNOSTIC_WEB.md`.

SMB setup is server-first. Open **Settings > SMB Direct Settings > Manage SMB
servers**, add a friendly server/share connection, and optionally enable
authentication. A plain host uses SMB port 445; use `host:port` only for a
custom port. Media mappings and configuration/diagnostic destinations each
open their own saved-server chooser and folder browser. The normal UI does not
require users to construct SMB URLs or edit credentials repeatedly. See
`docs/SMB_SERVER_SETUP.md`.

Exercise an explicit service without bypassing STV authority:

```powershell
dev.cmd mcp-caption-test --server-address 192.168.10.232 --player media3 --streaming pull --decoding hardware --authority stv --preferred-caption-standard cea708 --preferred-caption-service 1 --server-path "/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts"
```

This requires `VIBE_TEST_CONTROL=true` in the isolated test server container.
Keep it false for normal installations. Success requires advancing video and
audio output and entry into the normal full-screen playback UI.

### Deterministic prerecorded/live transport fixture

Generate the canonical MPEG-TS fixture entirely in the unified development
container:

```powershell
dev.cmd seek-fixture artifacts/test-media/VibeSeekTest-1080i-MPEG2-AC3-CC.ts 900
```

It contains 1080i MPEG-2, 5.1 and stereo AC-3, real in-band ATSC A/53 CEA-608
CC1 and CEA-708 Service 1, a burned PTS/frame clock, and deterministic Comskip
EDL intervals. A synchronized white visual flash and louder audio pulse occur
for 120 ms at every whole second, making A/V and caption offset visible in the
same HDMI capture. The MCP `generate_seek_fixture` tool can recreate and
publish the same fixture to the configured SMB test share without returning
credentials.

### Built-in bouncing-ball A/V synchronization test

During playback, long-press the remote, select the speaker icon, and choose
**A/V sync test**. The client loops a redistributable 12-second 1280x720 H.264
pattern through a real Media3 video/audio pipeline. The ball reaches the line
once every two seconds while a 25 ms, 48 kHz stereo AC-3 click uses the same authored
clock. At correct synchronization, impact and click occur together. The lower-
luminance outlined ball moves every output frame and holds at impact for 200 ms,
giving a 30 fps validation camera stable impact frames without choppy motion.

Left/Right changes the test by `25 ms`, Center resets to zero, and Back applies
the value to the active playback session and returns to Audio settings. The
test uses the current decoded-PCM or encoded-passthrough output selection,
mutes only the underlying program, and restores its prior mute state on exit.
The saved device default is unchanged until **Set as default for all media** is
chosen separately.

The deterministic embedded asset can be regenerated in the unified build
environment:

```powershell
dev.cmd av-sync-fixture
```

The generator validates H.264, 59.94 fps, 1280x720 video and 48 kHz stereo
AC-3 audio before the asset is packaged into the APK. This calibration isolates
the Android display/audio/HDMI/receiver route. Generate the matching 1080i
MPEG-2/AC-3 server fixture for stock Push testing with:

```powershell
dev.cmd server-av-sync-fixture `
  --duration 120 `
  --output artifacts/temp/OpenSageTV-Vibe-PBS-1080i-MPEG2-AC3-AVSync.ts
```

The physical C920 capture and automated offset-measurement workflow is
documented in `docs/AV_SYNC_PHYSICAL_GATE.md`. The server fixture remains a
separate transport, seek, live-transition, and lifecycle test.

Generate the short Kodi-derived codec/profile/bitstream matrix with the same
unified container:

```powershell
dev.cmd codec-fixtures --duration 6 --output-dir artifacts/test-media/hardware-codec
```

The resulting `fixture-manifest.json` records SHA-256 and `ffprobe` metadata.
Cases that cannot be created honestly from FFmpeg are recorded as unsupported
or fault-injection-only rather than reported as passes. VC-1 is not an Android
client completion gate because neither commissioned Fire TV advertises VC-1
hardware support.

### Deterministic authored DVD fixture

DVD Playback key mappings include **DVD arrow navigation** (default on).
Main Settings' key-mapping screen also exposes **DVD FF/RW tap and hold**
(default on). Existing disabled choices and custom mappings are preserved;
disable the corresponding preset to use those saved mappings instead.
During a title, Left/Right enters stock STV Time Scroll and adjusts the selected
position. Center accepts; Back or Play cancels without seeking. Dedicated FF/RW
keys cancel an open cursor first. Tap FF/RW to change one scan rate and leave
it active. Hold to increase the rate about once per second, capped at 256x;
release after a hold to resume Play. Opposite taps reduce the current scan
speed; its logical zero/off state resumes normal 1x, not a wire rate of zero.
Play cancels scanning. Hold Up/Down for one
second to start repeating next/previous chapter changes; short taps do not
change chapters. Authored DVD-menu arrows still navigate immediately. Turn the
preset off to retain saved arrow mappings; existing preference keys are preserved.
The STV displays the selected timeline; the client position display remains
available only during chapter navigation, not FF/RW. Above 16x the stock STV
may retain its independent 16x label even though Core acknowledges a higher
rate; do not treat that label as measured scan throughput. Actual scan
throughput depends on the disc/server; a rate label is not a measurement.

The long-press icon menu prefers the same column on Up/Down and the same row
on Left/Right, skipping empty cells. If no next icon exists on that line,
focus moves to the closest icon in the requested direction in any row/column.
At the outer edge, focus stays put. Last (Previous Channel) sits between
Page Up and Page Down and sends SageTV's existing Previous Channel command.

DVD shortcuts are restricted to the full-screen playback context, using the
STV hint and server-requested video bounds. Windowed previews and explicit
popups retain ordinary menu navigation. Final SageMC inline-menu behavior is
still being physically verified under DVD-002; a missing popup hint is not
proof that no OSD control panel is visible.

Create the complete DVD-Video fixture with the unified build environment:

```powershell
dev.cmd dvd-fixture
```

The default output is `artifacts/test-media/VIBE_AUTHORED_DVD`. It contains a
root menu plus language, chapter, and special-feature submenus; four main-title
chapters; English and Spanish-tagged AC-3 streams; English and Spanish
timestamped DVD SPU streams; and a burned PTS/frame counter for visual sync and
seek verification. Its `VIBE_DVD_TEST_MANIFEST.json` records every authored
file's size and SHA-256. Publish the directory to the commissioned media share
and test the indexed server path with `dev.cmd mcp-disc-test`.

Each visible English/Spanish subtitle includes `CUE`, `PTS`, nearest `FRAME`,
and `CHAPTER`. Compare that printed subtitle PTS/frame with the simultaneously
burned video PTS/frame in a screenshot; both are generated from the fixture's
shared cue clock.

The currently commissioned copy is:

```text
SMB:    \\192.168.10.175\sagemedia\OpenSageTV_Vibe_Tests\OpenSageTV_Vibe_Test_DVD
SageTV: /var/media/OpenSageTV_Vibe_Tests/OpenSageTV_Vibe_Test_DVD
```

DVD authoring uses FFmpeg/FFprobe, dvdauthor/spumux, ImageMagick, and DejaVu
fonts supplied by `opensagetv-vibe-build-env`; no host media tools are needed.

## Artifacts

Generated APKs, logs, test results, screenshots, and update-runner state live
under `artifacts/` and other ignored runtime directories. The expected debug
APK name is:

```text
OpenSageTV-Vibe-Android-Client-debug.apk
```

### Permanent latest-APK URL

GitHub Pages serves a stable download entry point at:

<https://opensagetv-vibe.github.io/opensagetv-vibe-android-client/>

The page queries this repository's public `releases/latest` API, selects the
versioned `OpenSageTV-Vibe-Android-Client-v*.apk` asset, and starts the
download. It also leaves visible **Download latest APK** and **View latest
release** links for embedded TV browsers that block automatic navigation or
when the unauthenticated GitHub API is temporarily unavailable. GitHub Pages
is configured to deploy the `/docs` folder from the `main` branch with HTTPS
enforced.

## Documentation map

- `CHANGELOG.md` — all version history.
- `TASKS.md` — sole active Android backlog.
- `HANDOFF.md` — current state and exact resume point.
- `AGENTS.md` — mandatory rules for humans and AI tools.
- `DOCKER_WORKFLOW.md` — build/container/update operations.
- `MIGRATION_TO_OPENSAGETV_VIBE.md` — source provenance and migration boundary.
- `PLAYER_ARCHITECTURE.md` — current backend and transport architecture.
- `PLAYER_TELEMETRY.md` — safe diagnostic instrumentation policy.
- `docs/PLAYER_SERVER_COMPATIBILITY.md` — tested player, transport, Android
  decoder, SageTV/Core, FFmpeg/MIM, server-GPU, and fallback boundaries.
- `docs/PLAYBACK_DIAGNOSTICS.md` — evidence and experiment standard.
- `docs/CONNECTION_PROTOCOL_LIFECYCLE.md` — characterized connection,
  command-order, reconnect, and teardown contract for safe class splitting.
- `docs/TEST_ENVIRONMENT.md` — single local TOML schema, client/server aliases,
  per-server SMB, validation, overrides, and release-secret boundary.
- `docs/COMMISSIONING.md` — one-command environment, fixture, validation, and
  optional guarded-install workflow for humans and AI tools.
- `docs/BASELINE_VALIDATION.md` — migration/copy equivalence evidence.
- `mcp/README.md` — MCP setup, safety, and current commands.

The project is licensed under Apache License 2.0; see `LICENSE`.
