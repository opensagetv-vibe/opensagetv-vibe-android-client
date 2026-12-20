# OpenSageTV Vibe Android Client handoff

## 2026-12-19 release candidate 0.5.118

RELEASE-118 owns the negotiated short-HLS-segment and confirmed completed-file
reserve change. Older providers and growing sources retain prior behavior.
The affected JVM/source/APK checks pass; host Python ran 1,269 tests (nine
skips), container MCP ran 196 tests, and exact candidate source CI 50558329420
passed. The exact 2101260 APK installed on the Non-Pro with settings preserved.
On stock `.232`, a completed-recording HLS playback/seek/pause gate passed
while one unrelated NFL recording remained active: MIM Direct transcoding,
advancing A/V, a recovered 30 s seek, unchanged preferences and restored power.
Its timings are not isolated performance results. The first trial without an
explicit from-beginning selection failed provider startup with HTTP 502;
the corrected owned watch passed. Retain that failed trace for later diagnosis.
See `workspace/opensagetv-vibe-android-client/output/results/RELEASE-118/RESULT.md`.
The final test-harness source passed GitHub CI 50559765999. Public APK and
source ZIP independently matched SHA256SUMS, and stable debug-sideload
[v0.5.118](https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.118)
is published from `1b33789a741f3fdb9fd5586c937cf69770dab58c`. The
physical iPhone/Safari waiver is Web-only; no store-signing claim is made.

## 2026-12-16 source/workspace synchronization

Build and test outputs now use the project's external workspace directories.
The source validator accepts the clean Gradle command with its external
project-cache argument. Validation, the host Python suite (1267 tests, 9
expected skips, UTF-8 mode), task-order check and clean debug APK build pass.
The container's full test wrapper could not fetch pinned test-only NumPy/SciPy
because its PyPI TLS chain was rejected; this is not an APK/runtime test pass.
The first source CI run exposed an extracted-checkout test that did not create
the new external workspace parent; that test now creates the parent and its
focused five-test manifest suite passes. Re-run exact-head CI before release.
No new Android playback behavior or binary release is claimed here.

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

## Stock-only cleanup and central raw storage (2026-12-09)

Raw captures/logs formerly under this project now resolve through workspace
`artifacts/results/STOCK-CLEANUP-001/CAPTURE_RELOCATIONS.jsonl` plus `PROJECT_FIRST_RELOCATIONS.jsonl`, or exact
retirement receipts. Ongoing evidence is under workspace
`artifacts/opensagetv-vibe-android-client/active/`; retired data is in root `deleteme/`.
Written task/results retain their original build, device, settings and scope;
relocation does not establish a new PASS. Source/settings/current interfaces
and canonical fixtures remain. Follow workspace `artifacts/README.md` and use
`scripts/workspace-artifacts.py`; older project-local capture paths below are
historical. Mesa/WSL investigations remain paused; no publication in cleanup.


## TRANSPORT-045 — scoped complete2026-12-09

Scoped complete2026-12-09: native Windows172 first, then dedicated NVIDIA
WSL113; supported Non-Pro1259/Chromium/WebKit recorded/growing/source/audio/
caption/seek/pause and same-process packet-rate gates pass. Final native37/
Linux20 stock, current215 preferences, settings, exact tuner and exclusive WSL
ownership verify. Old unused image and finite awake lease retired; permanent
plan/WSL keeper preserved. D3D12/VAAPI failures and unexplained host/browser
observations remain non-PASS. No Core/Pro175/232/publication change.

Normal-manager42/provider41/MIM40/current Web were loaded through required
separate manager restarts; no accepted job replay. Retained9.2.17 enrollment,
not baked9.2.18 defaults, owns Linux protected hashes. Hardware profile uses
public CAS after installation. Actual NVDEC/filter/NVENC/CC and selected audio
are verified separately from encoder rate-control acknowledgements.
Native5988/1988/2499kbps and WSL growing5985/2014/5966kbps retain encoder PID/
start identity, continuous clocks and clean decode. All four Non-Pro and six
browser growing rows cross prior write heads with correct source/preroll.

The180s mirrored-port guard/240s service allowance passes the final idle
native-to-WSL handoff with zero automatic retries. Native SageTV stays Stopped/
Disabled; one healthy review004-gpucheck113 NVIDIA container remains. Permanent
CPU-idle workaround and authenticated SSH are unchanged. Tuner3 is restored;
owned disposable recording82214 is stopped/deleted through public APIs.

Source-frame A/V reference, explicit fresh-start clock, adaptive-test setup
and exact public-UI control binding corrections are test-oracle/tooling changes,
not new player fixes. Docker uses runc plus an exact NVIDIA DeviceRequest;
the runtime name alone is not the GPU-allocation oracle. Earlier host/discovery/
controller failures retain minimum evidence; successful independent rows are
not proof of their repair. GPU-check
CUDA14PASS/1UNSUPPORTED and D3D12 VAAPI6PASS/4FAIL/3UNSUPPORTED remain separate.
No physical iPhone or other-card/platform qualification is inferred.

See artifacts/results/TRANSPORT-045/RESULT.md; parent STOCK-015 retains exact builds,
QUALIFICATION.json, UNRESOLVED_OBSERVATIONS.json and recoverable RETIREMENT.json.
Android FRAME_TIMINGS.json and workspace PLAYBACK_TIMINGS.md preserve distinct
timing boundaries. No new APK/application code or publication in this batch.

## TRANSPORT-044 — scoped complete2026-12-08

Non-Pro1259/native225 RX5500: four transcoding routes, five filters, full
legacy HLS/Push and focused GSY delegates, six ordinary transports, site-Off,
source/EOF, both audio selectors12 physical HDMI tones, actual800kbps switching
and native complete PID/start recovery pass. Fresh MIM40 growing four routes
prove aligned byte-window/equal primary-caption preroll and new decoded A/V
beyond the previous write head, not just advancing clocks. Four physical HDMI
captures show actual different scenes/captions; no60Hz/acoustic certification.
Exact213 preferences/siteOff/power, stock40/INI/engine and final zero owners
restore; tuner3 restored and both owned disposable recordings deleted via API.
No new APK/app-code change in this native batch; Web's auxiliary-pipe pacing
was not blindly copied. Checklist/order mirrors674 remove completed batch.
See artifacts/results/TRANSPORT-044/RESULT.md and parent STOCK-013 compact
evidence/retirement. Explicit browser observations remain non-PASS; no Pro,
other-card/platform or publication inference.

### Historical native225 commissioning notes (superseded by final result)

Separate ubuntu_amd/Linux-native/profile registration preserves historical
ubuntu_gpu NVIDIA and Windows/WSL aliases. The exact044/225/Non-Pro scope now
requires actual h264_vaapi/renderD129, independent encoder PID/start identity,
hardware decode and captions; source-audio/filter/rate/EOF ownership remains
explicit. Three new scope/18 affected WSL/30 evidence tests pass. Installed
Non-Pro1259 baseline Media3 HLS/Transcoded Push/HTTP/WS passes against normal-
manager provider41/MIM39. First frames1965/1040/1092/1251ms;12 ordered seeks,
pause/A-V and exact213-preference/power/idle restoration pass. HTTP/WS startup
resumes the prior test bookmark; harness now clears after exact context
registration to make future beginning-of-recording measurements repeatable.
Paused by user ~13:15UTC. Native-rate run131444Z was deliberately cancelled
during launch, before playback: not a product failure or rate PASS. All213
preferences, site controlfalse, power and zero sessions/UI/recordings restore;
no remaining actor at that pause. Resumed133543Z native Media3 HLS/Push/HTTP/WS
passes750->900 native control with unchanged encoder identity,12 seeks, A-V/
CC/pause/paused owned seeks and exact213 settings/siteOff/power/idle restoration.
Fresh-context first frames1846/957/1198/1265ms (adaptive initial1000kbps).
Actual HDMI shows fixture/captions,1000Hz audio energy fraction0.99997; no
60Hz cadence/acoustic certification. Five filter rows152127Z now pass HLSOn/Off
and legacyAuto/On/Off,15 ordered seeks, actual filter/processing witnesses,
same213 preference and power/idle restoration. Delegates153154Z now pass full
legacy Exo HLS/Push (six normal seeks) and focused GSY Media3/legacy HLS/Push
start/rate/pause/paused-HLS scope, not a repeated full GSY seek matrix.
Ordinary154648Z passes Push/Pull/basicFixed/Copy/Direct/SMB,18 ordered seeks and
exact settings/power/idle restoration. SiteOff155616Z passes HLS/Push/six seeks
without enabling native control. Source-switch155938Z and EOF160547Z pass all
four routes,24 ordered seeks, actual source retirement and four natural decoder
end states/no replay; exact settings/power/idle restore. Slow-link is running.
Remaining source-audio/growing/slow-link and final
preservation are pending, including native800kbps automatic recovery (not just
switching or manual rate acceptance). Web168's bounded old-rate lead correction
is specific to its auxiliary pipe; do not assume it applies to MIM Direct.
Initial161217Z remote failure was test setup:31911 was selected without a reverse
shaper, so capability ConnectException correctly refused playback. No negotiated
stream/crash, exact213/power/idle restored. Canonical reverse-gate now has exact
044/AMD225/800 scope, ready-before-child and separate native-runtime selection;
24 scope/proxy tests pass. Fresh switching run161804Z passes400/stable20s/seek/
upward recovery, actual16MB at800 plus7.8MB restored, listener/network/stock20
and settings restored. Native counterpart passes real800kbps/150ms,
stable20s, constrained seek/upward recovery and post-seek encoder PID/start
identity. Its subprocess loaded before the pre-seek pressure recheck was added;
that missing measurement requires one focused native-only rerun. Do not infer
the missing identity from zero handoffs. Native proxy has zero prepare
requests,11.98MB at800 and4.44MB restored; both listener/network/stock20 and213
settings/power/siteOff/idle restore. See161759Z-qualified-network-orchestrator.
Canonical reproduction: direct_network_reverse_gate.py
--run-non-pro-amd-linux225 --task TRANSPORT-044 --remote-parity800 (space before
800), with --native-runtime for the separate same-process row. Focused164309Z
reverse gate/164312Z native report now completes the missing proof: pressure
PID16780/start1211400 unchanged, post-seek recoveryPID17055/start1227344 unchanged,
safe250/recovered300, actual14.34MB at800 and4.48MB restored, zero prepares;
listener/network/stock20/213 settings/siteOff/power/idle restore. The partial
earlier report remains explicitly superseded only for that missing measurement.
Both selected-audio routes now pass12 actual HDMI tones: six per selector,
EN1000/ES440 on HLS/HTTP/WS including ES after ordered seeks. Recorded master
passes; true growing/final preservation remain.
No
production Android code change yet, no Pro.

## TRANSPORT-043 — scoped complete2026-12-08

Non-Pro1259/1ef9f131 passes41 focused JVM/build, full Media3/legacy HLS/Push
12 normal seeks, focused GSY Media3/legacy rate/pause rows, actual same-encoder
rates/fresh A/V/CC/HDMI, final portable3774 smoke and site-Off. Manager110534,
JAR928993f9, unchanged engine0e7015a6. Final112035Z Linux20/112046Z native38,
213 preferences/settings/capture/zero owners and112100Z finite awake release
verify. Permanent power plan/WSL keeper remain; native is Stopped/Disabled.
Both orders reviewed669 remove this completed batch. No Pro175/232/publication.
See artifacts/results/TRANSPORT-043/RESULT.md/EVIDENCE.json and parent WSL002
for exact compiler/build scope, corrected failures and unsupported GPU limits.
No executable gate remains in this batch; raw reviewed captures retire recoverably.

### Historical043 investigation (superseded by final result above)

Latest1259/1ef9f1316d5131d2adc6b2f0b4b57374d20671e2fc79d733cd2fe2b5de70508c
is installed on Non-Pro; all213 settings preserved.41 focused JDK17 tests pass.
The metadata-only retry allows12000ms after its initial900ms timeout; one Push
reservation waits4000ms, without replay. Push exception logs identify only phase
and class. Final manager0.1.40.20261208.103415 is loaded on172, JAR928993f9,
wrapper9497d4c2, unchanged engine0e7015a6. It gives capability subprocesses15s
instead of7s; the actual8s regression and full plugin suite pass.1258's three
seek runs were fixed-rate fallback and do NOT qualify runtime bitrate control.
The failure remains recorded. Final1259 Media3 HLS/Push is running, followed by
delegates, Chrome/WebKit and preservation. No active Pro or other-server actor.

Current candidate1258 shares the bounded capability GET retry with
ContinuousPushClient;34 focused JDK17 tests pass, including a real delayed
HTTP response and exactly-one Push reservation. Build/physical qualification
is running.1257 HLS has connected and passed three seeks; its first subsequent
failure was an SSH test adapter still pinned to176, not an encoder failure.
The adapter now accepts only the commissioned AMD176/172 addresses and retains
the original SSH fingerprint; five focused adapter tests pass. Earlier timed
out connection observations remain recorded, not a universal recovery claim.

User2026-12-08 reports DHCP change176→172. Pinned SSH key, hostname
DESKTOP-7JTN88T/RX5500/driver/native Disabled are verified; new host boot is
08:46:59Z (not an unchanged-boot claim). Both ignored commissioned aliases now
use172. Only043's exact WSL test scope accepts that address; old native/040
guards stay exact.1256/77971b04 is installed on Non-Pro,213 preferences unchanged;
33 JVM/build gates pass.1256 actual093726Z still rejects the cold provider;
app logs show the4.4s read budgets exhausted before the rejection. Device HTTP
GET subsequently returns200.1257 allows8000ms only on that single timeout
retry and adds safe exception-class diagnostics; actual retest remains open.

The final cached-wrapper run022350Z failed before Watch: explicit-provider
configuration rejected a timed-out capability GET (900ms read budget; measured
cold WSL metadata probe2.182s). Server activity/ports were healthy, no playback
was submitted and checkpoint/site/power restored. Candidate client correction
retries only this read-only GET once with8000ms after SocketTimeoutException;
warm requests, HTTP refusal and all ordered playback commands keep their path.
Focused JVM/build and affected Non-Pro consumers remain pending. No Pro change.

## TRANSPORT-042 — scoped complete2026-12-08

Four delegates × HLS/Push, actual same-encoder750→900, A/V/CC/24 ordered seeks,
real800kbps250→300 recovery and site-Off pass on existing1255. Parent final
011802Z stock38/INI/boot/plan/zero Windows workers and exclusive WSL ownership
verify. No Android production change needed. Both orders reviewed665; separate
Docker002 cannot inherit native proof. See artifacts/results/TRANSPORT-042/RESULT.md.

### Historical042 checkpoint (superseded above)

Parent MIM-AMD-WIN-002/FFMPEG-AMD-WIN-002 has normal-manager Windows176
provider39/MIM37/engineEFA3F7F1, measured native rate self-test and both Web
engines passing in-place. Existing Non-Pro1255 is under affected HLS/Push
qualification; no Android production change yet. Exact host/backend/child
identity guards extend the existing test runner only. Both order reviews664
prioritize this after provider proof; final settings/power/WSL restoration
remains. No Pro175/232, Core or publication change.

## Current qualification - SCOPED COMPLETE2026-12-07

TRANSPORT-040/041 and parent STOCK-012 are complete to their actual RX5500
native-first/WSL scope. Final Non-Pro1255/764295e2 is installed/hash-pulled,
all213 preferences preserved. Exact caption owner/bridge/pause survive quality
replacement; source-token validation is atomic and the new tap waits for the
actual new clock.70 JVM/build/package and all four automatic1000-to1250 caption
delegates pass. Real800kbps captions/seek/recovery and final D1 growing HLS/
three seeks/HDMI/new write-head A-V pass. Existing recorded/ordinary/audio/EOF/
fallback and native consumers retain their exact builds/metrics, not a repeated
whole-device matrix. Final213141Z stock20/native38/runtime/INI/WAR/tuner/zero
owners and213308Z temporary awake release verify. Permanent plan remains;
native Disabled, AMD-only Docker service enabled, WSL keeper Running. No Pro/
175/232/Core/publication change. Both task orders663 remove completed scope.
See artifacts/results/TRANSPORT-040/RESULT.md, TRANSPORT-041/RESULT.md and parent
STOCK-012/CONSUMER_SUMMARY.json/RETIREMENT.json. Unresolved driver/host/field
limits remain separate; next action requires new scope/input, not another matrix.

## Historical TRANSPORT-041 diagnosis (superseded by completion above)

MIM36 CPU-resize/real800kbps and scaled Fixed/Direct/HLS now pass on WSL176.
Physical reduced-rate HDMI195217Z proves CC1 absent despite advancing video;
tap state active/count0/lastPollClock-1 while Base emits clock updates.
Quality startClaimed calls stop(), which clears playbackOwner/bridge without
clearing Base's attached flag. Candidate/rollback now transfer only the exact
attached owner, clock and pause under the lifecycle lock. Focused caption and
quality JVM tests pass;1252 build/install/actual constrained CC and delegate
checks pending. No Core/plugin workaround or Pro change for this defect.
Owned tuner3 Dateline27499/media75250 is recording for the remaining growing
tests. Browser200523Z sought120s when only67.2s existed: preserve that failed
oracle, use a bounded actual file-edge target rather than changing playback.

## Historical TRANSPORT-040 diagnosis (superseded by completion above)

Native sub-scope is complete independently. Current Docker AMD/runc image112
is stock, native service Disabled. First Push starts4.790s/three verified seeks
then runner hits its unsupported Push EOF assertion; settings/idle restore.
Split owned-stream EOF cases retain that original runner failure. First HLS
fails502 because existing separate Owned Stream GPU Decode was still On:
actual WSL driver has no MPEG2 profile and VPP crashes. Public MCP CAS Off
161739Z keeps VAAPI encoding/Software decoding, no APK/runtime/Core patch.
Fresh actual HLS A/V/first4.526s seek works; remaining Docker acceptance active.
Exact native/WSL aliases, fixture paths, selected-tone and HLS-switch test
guards now avoid Windows/NVIDIA observers;9 AMD/15 WSL unit tests pass.

Same enrolled former226 Windows machine is now176 with RX5500/USB NIC.
No APK/Pro update; Non-Pro1251 remains the tested client. Manager-loaded
MIM.35 fixes native AMF probe geometry/system-frame filtering/quality setting.
Final four HLS delegates and Media3 Push/HTTP/WS pass startup/three seeks/
pause/CC/terminal evidence. Stock terminal Pause is not decoderEOF; candidate
and witness now share200ms with current-file/generation checks (28 unit PASS).
Actual HDMI HLS1000Hz→440Hz selection passes after seeks. HTTP starts/switches,
passes two seeks, then third125s request becomes uncertain while Windows loses
SSH/Web/MCP around10:43Z. No Seek replay or invented client/GPU crash cause.
The first WOL gives no recovery. Read-only124320Z now proves a desktop-initiated
12:35Z reboot, no new dump; earlier network-loss cause remains unknown. Stop
only the empty dedicated WSL keeper/distro, resume native, verify MCP idle and
all38 baseline protected files. New124639Z HTTP/WS audio gate passes all six
seeks, stock STV selection and actual HDMI1000/440Hz on both routes. Four
captures124627Z tones PASS; preferences/power/exit and final idle verify.
Only owned capture observer23212 is stopped; three preserved tone captures
are remeasured in104924Z partial report, not whole-audio PASS. Seven ordinary
routes125214Z, absent-provider130320Z, healthy HLS switching130855Z and exact
source replacement131218Z/131846Z pass. Real native800kbps/+150ms reverse proxy
150139Z and consumer150149Z pass stable400/seek4.191s/recovery500; actual bytes
are15769436 at800 and6970316 at12000. Initial firewall-path and runpy-import
failures occur before playback; exact cleanup and corrected runner are verified.
No network fallback is relabelled physical VPN.213 preferences/power restore.
Real owned tuner3 CBS81236/media122214 grows with MPEG2 1080i/twoAC3 tracks.
Four-route150930Z growing gate passes12 seeks, actual AMF encode/active-file,
Push caption traffic and213-setting/power restoration. HLS HDMI150927Z has
180 decoded frames/281 AAC frames over6.000s and readable captions; no generic
deinterlace quality claim from this capture. Conservative native MIM decode
remains Software, not falsely full-GPU; browser D3D11VA proof is separate.
Native browser growing/final preservation now pass (six actual write-head
rows and152535Z stock38/runtime/INI/zero owners/exact tuner release). No AMD
Docker output yet, Pro mutation or new APK build; checklist/order660 now
targets STOCK-012's separate Linux WSL consumer proof after guarded cutover.
Prepared exact AMD WSL alias/VAAPI oracle preserves native Windows observers,
rejects unqualified in-place/CUDA filter paths, and passes7 AMD/15 WSL guards.
Exact progress/restoration/retirement mapping:
[parent evidence](../opensagetv-vibe-ffmpeg-mim/artifacts/active/MIM-AMD-WIN-001/PROGRESS.md).

## Current GFX-003 - complete; continue039 on1251

Actual039 HDMI+ADB shows clipped/substituted caption glyphs after185's Java11
switch; GDX reproduces the same defect, normal UI/video remain intact. Existing
stock glyphmap key includes font/server/Core version, NOT JVM/font rasterizer.
Client disk cache contains old LucidaConsole45 atlas pages for WIN11_VM.
Client-only policy now excludes generated glyphmap atlases from offline
advertise/read/write; memory textures/artwork/font streams/old files remain.
Focused JVM/graphics tests,26 protocol contracts/9 custody tests,1251 build and
Non-Pro preserved-settings visual A/B PASS. OpenGL014022Z/GDX014228Z actual
activity witnesses show clear PTS captions, normal initial UI, HLS A/V/pause/
resume and final idle;213 preferences/power restored. No server font cache/Core
modification, Pro or publication. APK SHA a64ed73f6beeb18270ad18ec2fd7fbbf47db2b71d720bb59682cecaa4bab9af0.
Checklist/order654 removes this prerequisite before remaining039 delegate rows;
native GPU/provider evidence is unaffected. Use existing unified Gradle cache
(/work/.gradle/android with /opt/java/jdk17); an unnecessary override produced
a wrapper DNS failure, not
a source/test failure. Never overlap clean APK build with JVM tests. Keep
source/dev/build.gradle AND config/dev-root-build.gradle.canonical version
codes synchronized; preparation repaired an older canonical value before1251
was rebuilt/strictly inspected/installed. Compact result in results/GFX-003.

## Current TRANSPORT-039 - native Windows185 Intel SCOPED COMPLETE

Non-Pro25/AFTMM exact client444556303031, stock native185/MCP1700, signed
Intel drivers, provider.38/MIM.33 and actual Java11 are verified. Stock36/INI/
engines stay protected. Final035708Z stock/engine audit passes; one absent/
default-false INI setting materializes without other byte/value changes.
Initial Java8 public Process.pid and provider pipe-drain failures are corrected
at their owning boundaries, not Android decoder failures.1251 GFX-003 fixes
the later actual stale-atlas caption failure client-side (see result above).
Media3 four routes/HLS switching pass. Exo014445Z and GSY/Media3015746Z both
pass HLS/Transcoded Push/HTTP/WS starts,3seeks each,pause/resume; GSY adds actual
source changes on every route.213 settings/power restore, independent final
idle. Legacy Exo HTTP/WS startups contain a legitimate resumed-file SEEK;
the fixture harness now clears its bookmark after exact new-context readiness,
not prematurely before the preceding connection can save its final position.
Do not call those old timings cold starts or change production resume logic.
Full core511 total/510 executed/one existing skip passes;28 evidence and12
current custody tests pass. GSY legacy021427Z also passes all4 routes/12 seeks/
pause/4 source changes. Media3 normal Push/Pull/Fixed/Copy/Direct/HLS/SMB
023152Z passes21 seeks/pause and settings/power restoration.025020Z native
audio passes three owned routes with actual six HDMI tone captures proving
1000Hz first/440Hz second after seeking and one stereo output track.032425Z
STV selection adds two actual HDMI tone proofs. HLS/HTTP/WS decoder EOF holds;
the first HTTP terminal Pause stays a distinct observation, not a fixed defect.
Provider-disabled Push/Pull/Copy actual A/V/seeks restore provider/preferences/
power; transient read-only teardown unknown is followed by independent idle.
Real approved tuner3 recording129697 adds074211Z actual Media3 growing HLS/
Transcoded Push/HTTP/WS,12 ordered seeks/pause/resume and213 preference/power
restoration. All verify activeFile/QSV encode; caption-safe Software decoding
is not called full-GPU. Final080108Z source/storage/tuner/zero owners,
080112Z stock36/runtime and080238Z owned-task/power-plan release pass.
Recovery confirms sleep/hibernation, unchanged00:57:24Z boot, no new crash.
Only the disposable new recording is removed; original media/fixtures remain.
Both orders657 remove completed039 and its qualified native parent; no next
executable gate, repeated matrix, Pro update, WSL inference or publication.
[Native GPU evidence](../opensagetv-vibe-ffmpeg-mim/artifacts/active/MIM-INTEL-WIN-001/PROGRESS.md).

## Current Windows226 disposition — scoped complete2026-12-06

FIXED-AAC-001, TRANSPORT-038, TRANSPORT-037 are complete to the available native/WSL RTX2060 scope.
Final WSL `review004-gpucheck111` is healthy; native service is preserved
Stopped/Disabled. Non-Pro1250 and actual Chrome/WebKit affected acceptance,
stock fallback and restoration pass. Checker1.1.1 records14P/1U NVENC and
6P/4F/3U WSL VAAPI; these failures/unsupported features are NOT fixed or PASS.
Native D3D12VA MPEG2 hardware frames do not imply WSL Mesa profile support.
Host network cause remains unknown; no Core/Pro175/232/release change.
[Final result](../opensagetv-vibe-container/artifacts/results/STOCK-011/RESULT.md)
owns final state, consumer metrics and recoverable raw-evidence retirement.

Earlier dated pending/checkpoint notes below are historical observations;
the final result and task ledger supersede their current-status wording.

Current2026-12-06 **TRANSPORT-038 ACTIVE / revision648**. Explicit windows_wsl
alias binds .226/linux-wsl2 and a separate MCP enrollment, not the native
Windows token/process oracle. Same-address profile resolution honors only an
explicit matching one-command alias; ambiguous unselected duplicates still
refuse. Configuration11/CoreMCP17/Sagex16 tests and scope/evidence regressions
pass. Non-Pro AFTMM ADB readback succeeds; baseline Media3 HLS/Transcoded Push
and scoped HDMI capture pass against manager1320/MIM0.4.29/provider1256;
same-encoder down/up also passes. Actual growing HLS4796ms/three seeks pass.
Growing Push first proves NVENC/software decode despite opt-in. Owning MIM
0.4.30 fixes only explicit Linux growing opt-in plus actual caption-tap claim:
151103Z Non-Pro NVDEC/NVENC/CC/three seeks/verified HDMI PASS,213 parsed prefs/
power restore. First post-fix cleanup fails because its oracle prematurely
breaks while one owned recording exists; updated predicate waits for UI exit,
never fabricates restart idle. MCP subsequently stops the owned recording and
releases tuner3, final0/0/0. Native deliveries/delegates/VAAPI matrix remains
active; no production APK/Pro change or whole-parent completion claim.

Recovery174501Z: unchanged1249 Non-Pro, installed MIM32 and exact VAAPI
WebSocket path pass start4295ms and three seeks6084/5847/7463ms.213 parsed
preferences, borrowed power and final idle restore. Earlier whole-host-loss
receipt remains NOT PASS and cause UNKNOWN. This repeat completes that affected
playback row, not a proven NIC/crash correction. Remaining filter/current
NVENC/STVI/fallback and borrowed server-setting restoration continue.

1249/2154d9c5 now adds only a bounded debug MCP encoder-selection control;
compiled/strict installed update preserves settings. MIM32/.37 normal-manager
1800 plus public owned-decode=false qualifies VAAPI Software decode/filter +
GPU encode: HLS6082ms/7275,9021,7192ms seeks/readable HDMI captions; pinned stock
Push4204ms/10687,10624,10634ms seeks; HTTP4242ms/4334,7367,5778ms seeks pass.
Push uses MIM global backend, not owned-Direct client preference: its first
backend assertion correctly detected NVENC; corrected explicit MCP VAAPI pin
passes and restoresNVENC. WebSocket4177ms/firstseek4333ms then135s seek cannot
open bytes as the entire226 host loses ping/SSH/MCP. Not PASS; actual cause
unknown.213 preference/power restore passes, server cleanup UNKNOWN. Parent
must recover host, finish remaining physical rows and restore overlay/owned
decode; current local Web probe correction is not yet installed. Raw failure
trace and host recovery evidence remain active, not retired as corrected.

Current2026-12-06 **TRANSPORT-037 ACTIVE / revision647**. User reopened Windows
coverage. Both1246 Legacy Exo and1247 Media3 reproduce HLS HTTP409 after forced
Push/EOF transition; the prior source ends with legacy caption state `reserved`.
1248/94b81bd4 is installed on Non-Pro only: private pending-reservation journal,
exact same-server cancellation after process death, claimed/newer/foreign guards
and closed startup diagnostics. Unit/compile/strict APK pass; actual forced-stop
transition034713Z recovers the owned pending lease and starts HLS3996ms.
Legacy Exo and GSY/Media3 two-route focused controls also pass; final GSY/legacy
and live-source qualification continue. Windows MIM0.4.27 is
manager-installed; native growing input/rates/startup policy pass separately.
Web161 strict both-browser controls remain under test after its bounded retry;
the earlier run used HTTP during Chromium Pause/Play, not strict WS throughout.
Keep original preferences/site/power/stock protected. No Pro/publication.

Current2026-12-06 TRANSPORT-036/revision646 scoped COMPLETE. Existing1246
Non-Pro/Media3 works on stock Windows226021627/MIM0.4.26 with real H264 NVENC
HLS and stock continuous Transcoded Push: same encoder1000->750->900, A/V/CC,
forward/back, Pause/source/EOF and scoped HDMI pass. Fixed-rate Push and a
controlled transition to HLS automatic1000->1250 same-process recovery pass.
Basic Fixed uses one ordered FLUSH/stock file-clock verifier, not a guessed
decoder offset. All214 preferences/site false/power restore; stock36/original
fallback/engines/INI and zero owners verify. No APK/client production change,
Pro install or publication needed. Results/TRANSPORT-036 retains exact scope,
clock-oracle correction and one earlier unclassified forced-stop HLS startup
observation; do not call that a proven fix. Both orders646 remove this batch.

Scoped COMPLETE TRANSPORT-035/revision644, parent STOCK-010 Windows226 commissioning.
Non-Pro1245 exhibits actual7-8s HLS first-frame overshoot: requested120s,
provider seg0 burned-in120.120s, client initial position0/ownedtrue, decoder
first frame7028ms. Diagnostic-only1245 rebuild confirms it. Upstream
MaskingMediaSource explicitly replaces placeholder zero with the live-default
position. Exact installed1246/5cf3ef76 disambiguates only owned-HLS zero initialization at1ms;
server/file anchor and nonzero joins remain unchanged, HTTP/WS retain zero.
Both Media3/legacy Exo use shared HlsPlaybackPolicy.9 policy/18 source/compile/
strict APK and actual automatic handoff plus120s/45s seeks/CC/A-V pass on both;
Media3 first-frame traces now1ms, readable burned-in/HDMI picture confirms.
214 preferences/power restore. Results/TRANSPORT-035 retains exact boundaries.
Continue parent Windows guide/live/restoration gates. No Core
or server-plugin correction, Pro update or publication authorized here.

Scoped COMPLETE TRANSPORT-034/revision642: final Non-Pro1245/08ae505e, with
earlier1244/d5c8384f behavioral/concurrent proof, on stock225.
RTX2060 passes actual HLS/Push concurrent browser ownership/rates/seeks and
both Media3/legacy Exo40s outage recovery. Finite current-owned-HLS loader
retries fix1243's two-rebuild exhaustion; other paths/permanent failures stay
unchanged. Exact encoder and decoded A/V continue;8s HDMI shows fixture/CC/
audio.912 JVM/strict APK/15 proxy/24 evidence gates pass.213 preferences/site/
power restore; final independent stock20/engines/INI/healthy/zero jobs-clients-
recordings pass. See results/TRANSPORT-034 and MIM003 FINAL_STATE; raw corrected
files retire via RETIREMENT/RETIREMENT_1245.1245 replaces an API24 Predicate
reference with an app-owned interface; compiled signatures/strict package,
both actual HLS faults/seeks and stock/prefs/power/idle repeat pass. Retry
logic and earlier load/Push/concurrency scope are unchanged. No physical
Android6 certification. No Pro175/232/Windows/phone/tuner/HEVC/release claim.

Scoped COMPLETE TRANSPORT-033, revision638: Non-Pro Media3 actual Linux225
H264 NVENC HLS/Transcoded Push1000→750→900 preserves real encoder PID/startTicks
and native confirmation/output; A/V/captions/three seeks per mode/Pause/Play pass
1242. Settings-label-only1243/153574c7 installed/hash-pulled, both routes rerun
with strict child identity. Compile/strict APK/24 evidence/16 settings/9 layout
gates pass.213 preferences/site/power restore; separate final idle/stock20/INI/
engines verify. No Pro/175/232/Windows/live/new-player/publication claim.
See artifacts/results/TRANSPORT-033/RESULT.md and QUALIFICATION. Every new GPU
must qualify active bitrate changes; prior exclusions superseded only here.

Scoped COMPLETE TRANSPORT-032 / STOCK-009: user explicitly requests every
selectable deinterlacing/filter path and combined Intel/NVIDIA timings.
Revision636: WEB-156's54 strict rows and direct-provider24 output cases pass;
Android server Auto/On/Off × HLS/HTTP/WS nine/27 seeks pass on1234. Legacy
Direct three/nine seeks pass on1235, plus all six IJK choices with truthful
software fallback/Unavailable boundaries. Compact timing/IJK reports are under
artifacts/results/TRANSPORT-032 and combined workspace PLAYBACK_TIMINGS.md. The timing
extractor now uses an exact append checkpoint because persisted traces survive
reboot; no user trace deletion or guessed wall-clock mapping.20 evidence tests
pass (now24). Earlier observer failures are retained, not production failures.

Original1231 client matrix completed25 functional rows,17 passing. HDMI reveals
additional Motion/Frame repeats despite passing submission counts: Top changed
only72.8% of30fps samples. Fixed-ROI IDs correctly distinguish Auto/Top even
and Bottom odd fields on the TFF source only. PAL BFF reverses chronological
parity; its bottom-first chronological IDs are even. Native720p60 control resolves235 distinct pictures in
236 frames. Do not equate counters/encoded rate with full field quality.

Candidates1232/1233's bounded startup grace/unused duplicate return did NOT
solve all physical failures. Finite profiles show607–615ms updateTexImage versus
5–8ms draw/preparation. Non-Pro-only reboot restores an unprofiled335-input/
656-output field run before a109ms late guard, not complete field acceptance.
Raw unresolved failures stay under active/TRANSPORT-032. No weak-GPU claim.

Candidate1242 is installed only Non-Pro; SHA256
e6bd7004e6959fd332200708e017c8d89866e2907aba939efd8c516e5307127a.
47 GPU source checks, core/shared JVM tests and strict1156-entry inspection pass.
It honors server policy, keeps bounded startup grace, returns unused duplicate
images, and tests a fixed10s cumulative healthy-cadence lateness budget (<=1.5s,
>=1.5s worth of real outputs, sustained budget unchanged).1240 measures actual
completed output intervals from the first real swap when the first budget
window has not published, not pre-first-output queue age. Frame mode now skips the
proven MTK duplicate picture through the existing backend hook instead of
running identical parity/shader work twice. These local-original-MPEG2 changes
do not affect NVIDIA H264 playback.1235 Motion/Top Frame and GSY/Media3 Motion
Frame pass actual118 original pictures/4s60Hz captures.1236 field probe passes
once; repeat stalls after11inputs/16outputs, then new MediaCodec creation hangs
before decoder initialization (actual native_setup thread witness0342). That
earlier batch was stopped; five finished rows plus sixth child retain failures
and214 restored settings. Non-Pro-only reboot restores the codec; no server or
Pro reboot. Preserve minimum unique failure evidence until lifecycle corrected.

1237 remaining-GPU driver040212Z completed14/14, including Fast/Motion,
Top/Bottom/Auto, Frame/Field and supported delegates. Compact GPU_FILTERS.json
retains28 before/after-control picture metrics and restoration. PAL uses its
explicit842px TV ROI, not the incorrect NTSC1010px crop.1238 completed offscreen
warming in149878us but still failed input69/output129/95ms late; withdrawn
without weakening deadlines or calling it a fix. All16 native libraries in
1240 match canonical1231. Cold1240 probe044946Z passes58.74fps over15.985s,
seek/pause/resume and original-field HDMI228/234 unique pictures over4s, no
woven band contrast.1241's five cold/legacy/GSY/actual-Push functional rows pass;
GPU_FIELD_QUALIFICATION.json retains all10 physical windows. Nine pass, one
GSY/Media3 window208/236 distinct/86.5% consecutive fields is DEGRADED despite
58.35fps in the longer window. Do not call it a physical PASS.1242 tests
display priority only on the qualified MTK split input GL looper, matching the
existing presenter's priority; native/Frame/other devices remain unchanged.
Both affected GSY/Media3 repeats pass59.96fps and four original-field HDMI
windows234–236 distinct pictures, unchanged physical thresholds, actual input/
presenter nice-4 and seek/pause/resume. GPU_PRIORITY_QUALIFICATION.json retains
the exact correction; prior degraded GPU_FIELD_QUALIFICATION stays false.
Final audit passes225stock20/232stockJar/both idle/no encoders/213 preference
SHA714349bb/power restored/free tuner3. No active owned test or next executable
row remains in this batch. Earlier native
allocation failure remains historical/unproven, not a universal cure claim.
Updated225 MIM0.4.24 recorded Transcoded Push passes actual NVDEC/NVENC,
startup1.282s/seeks0.656–0.732s and213 settings restored; exact phases and
slower public verifier totals are retained in NVIDIA_PUSH_TIMINGS.json.
Stock legacy Core sends -deinterlace correctly; MIM0.4.23 consumed it without
CPU-decode/NVENC filtering (16/16 woven versus0/16 explicit YADIF). Normal-manager
225034317 loads wrapper0.4.24/69bac27c; protected20/engines/INI/Java unchanged.
Installed eight actual pixels and Non-Pro classic consumer retest pass:
startup1.336s/seeks0.406–0.508/HDMI/CEA/audio, exact settings/power restoration.
Runtime scope is COMPLETE in results/MIM-DEINT-001; prior third-seek static
landing-window failure stays unproven, no verifier widening or replay.
Installed actual growing active-file CPU/YADIF/NVENC output also passes88
appended chunks/0 woven/finite cleanup, without a tuner or image package.
Core/protected original FFmpeg untouched; original1231 canonical APK remains.
No Pro/175/232 server update, tuner use or publication in this follow-up.

## Current2026-12-04 - TRANSPORT-031 / container STOCK-008

Non-Pro25 remains APK1231/fb98b95f; no production Android change/install. Isolated
stock225/RTX2060 MIM0.4.23 passes Media3 Push/HLS/HTTP/WS and legacy Push/HLS
startup/ordered seek/pause/source transitions. Actual12s HDMI has360 frames,
readable CC and -25.759dB audio RMS. Actual HLS1000->1250, learned-rate seek
retention/EOF and shaped800kbps down550/seek/recover650 pass, with settings/power
restored. Early test sought before real healthy-rate qualification, so its reset
to startup seed was intended safety, not an Android bug. Native Push verifier
wall time includes sustained observation; do not call it first-frame latency.
TRANSPORT-031 is scoped COMPLETE2026-12-05UTC/revision628. Actual live HLS
NVDEC/NVENC and Push caption-safe software decode/NVENC pass growing captures,
absolute stock-clock seek and advancing A/V. Stock setup then removes only
borrowed225 tuner3; physical3 released and original175/232 assignments match.
Both GUI leases/preferences/power restored, no lease remains; final stock20/
healthy service/zero encoders/recordings/clients pass. See
artifacts/results/TRANSPORT-031/RESULT.md and parent STOCK-008 compact evidence.
No .175 mutation, Pro operation, new APK or publication; no executable batch row.

## Current2026-12-03 - TRANSPORT-030 / shared ADAPT-006

Android Direct custody also had a lifetime two-attempt cap. Reset only after
an exact current frame and confirmed commit reply; preserve the60s timestamp
cooldown and two consecutive unconfirmed attempts across seek. Provider and
Web bridges need corresponding changes, not false client buffer reports.
403 shared JVM/19 custody/14 Python tests and61-task JDK17 build pass.1231/
fb98b95f is installed and independently pulled/hash-matched on idle Non-Pro.
Strict1156-entry inspection/four upgrade/settings UI rows pass. Shared provider
normal manager063925/JAR39f7299c is installed with stock20/native/INI unchanged.
Actual1231 Non-Pro Media3 confirms all seven2000-to8000 automatic steps with
advancing A/V, pause/resume/42s seek and214 preferences/power/final0activity
restoration. Legacy Exo third-change/pause/seek and Media3 aggregate2Mbps
safe-seek/1000-to1250 recovery pass; TRANSPORT-030 is scoped complete at625.
Old UI helper's mismatched
power scope falsely accepted a refusal; corrected matching scope requires
restored=true/readback. Old checkpoint values already matched the overrides;
current real receipt proves restoration, not the old boolean. See
artifacts/results/TRANSPORT-030/RESULT.md. No Pro/175/Core/publication operation.

## Current2026-12-02 - SETTINGS-006 buffer controls

Build2101230/APKaf87495a is compiled and installed only on idle Non-Pro25.
402 shared JVM tests,70 affected Python tests and65-task compile/APK build
pass; strict1156-entry inspection passes. New settings share typed catalog/
resources across main and long-press, retain the existing profile key and
default target30s/startup Auto. Explicit saved values survive; DVD/native IJK
stay outside the ordinary time-target policy. No provider/Core/Pro changes.
Final four physical UI rows prove target/profile choices, HLS3-segment saved
selection,60s surviving process restart, explicit30s selection and original
settings/power restoration. See artifacts/results/SETTINGS-006/RESULT.md.
Initial helper failures were missing explicit config and unhandled collapsible
heading prefixes, not production failures; both restored/no state changed.
Current1231 actual Push/Pull/explicit3-segment responsive HLS start/six seeks/
pause/resume/A-V/settings/power pass. Scoped SETTINGS-006 complete at626;
see its compact result for actual first-frame versus verifier/reserve limits
and the corrected historical power receipt. Shared WEB-150 defaults are
installed; WEB-151's historical two-switch
cap is corrected by shared ADAPT-006 and corresponding client custody changes.

## Current2026-12-02 - field audio follow-up

Checklist/both orders621. AUDIO-008/009 field follow-up and optional
PUSH-AUDIO-002/VCE-028/MCP-AUDIO-002 are scoped complete. Final2101229
APK336b9557 is installed/pulled exactly only on Non-Pro25/AFTMM.899 discovered
JVM tests, zero failures/errors/one existing skip,113 affected Python tests,
clean66-task build and strict1156-entry APK inspection pass. Per-build84 actual
HDMI1000/440Hz checks retain125–129 identities, including final129 Copy's seven
stages and one225s seek/normal EOF/state5. No inherited all-row129 PASS.

Pro124 local-menu EN while public STV stays ES was reproduced. Native/owned
menus now use acknowledged stock Audio Change; Core supplies each Seek/FLUSH.
Pull learns omitted initial selectors from actual replies; IJK exposes bounded
audio ordinals. Latest-choice revision fencing fixes the reproduced126 HLS
multi-step race. Suspended-old-output-only EOF handling fixes127 Copy/IJK
canceling its replacement, without swallowing fresh-output normal EOF.

Provider124920/aa4b09c5, Extension125414/9c00d9c2 and MCP131032/7cd12db0 are
normal-manager installed on stock232. Optional exact lease/load source menu
keeps one encoded output; default-off/missing/old/disabled behavior is retained.
MCP's audio-only commissioning guard stays test-only. Initial self-bootstrap
activity UNKNOWN and no installer replay remain recorded, not invented idle.
Final20stock files, engines/Web/INI,210 typed preferences/rawa5ac22b9 and power
restore; no owned power lease, current activity/encoders/provider sessions0.

The earlier raw-XML-order and preparation-snapshot oracles remain false original
receipts; typed settings/fresh public state independently qualify restoration
and source reset. Fire OS lacks sha256sum; SDK pull verifies exact installed
bytes without reinstalling. Actual NBC ES sample20–32s is independently silent,
not a claim that all language content works. Fixture20751bbc reuses the existing
encoded1000/440 tracks via stream-copy and explicit EN/ES labels.

No Pro operation after the initial read-only field snapshot; Pro/stock175 stays
124 with old optional plugins/hooks unchanged. No publication, Windows/iPhone/
VPN matrix or IJK encoded Direct/HLS certification. No further executable audio
gate remains; TRANSPORT-028 needs fresh field evidence, not another blind replay.
Compact evidence/retirement: artifacts/results/AUDIO-009/FIELD_FOLLOWUP.* and
FIELD_RETIREMENT.json. Cross-client startup/seek/actual-transport export:
../../artifacts/results/PLAYBACK_TIMINGS.md. Preserve independent prerequisites.

## Previous2026-12-02 - requested streaming/audio/Web batch scoped complete

Checklist and both orders618. Playback qualification is Non-Pro. Final client
2101224/c5f758bf is installed/pulled exactly; canonical/generated versions match.
Original raw preference signaturea5ac22b9 and normalized210-user-setting
signature8f5726f6 match; checkpoint empty and power/ADB restored. No publication.
Exact before/after/failed-gate/build evidence: artifacts/results/AUDIO-009/.

Subsequent user-requested Pro29/AFTKRT update1217->124/c5f758bf is installed/
pulled exactly and opens the normal server-list UI.270 preferences match
byte-for-byte immediately after install; same clientID32 and selected Push
remain. Full-store signature changes after launch are unqualified, not assumed
runtime-only; original strict audit retained in PRO_UPDATE.json. No reset,
reinstall, playback interruption, server mutation, Pro matrix or publication.

AUDIO-009 qualifies16 focused native/encoded/Copy rows and six actual IJK
440/1000Hz HDMI selection/reset comparisons. Stock Push PID257/258 maps to
ordinals0/1. Legacy Exo clears competing overrides without touching subtitle
state. STV source selection queues for Core's one subsequent Seek. Copy's HLS
extractor exposed only one audio group despite copied tracks:1223 decoder
fallback alone was insufficient.1224 negotiates the provider's existing source-
selection revision for Copy too, preserving copy-only video/audio and older-
provider decoder fallback.29 focused JVM/149 Python/clean66-task build/strict
APK pass. Earlier shared885-executed JVM/one existing Teletext skip retain scope.
IJK encoded Direct/HLS remains deliberately disabled, not newly certified.

Last IJK Copy read-only ui.list retirement poll had a TCP-connect timeout after
playback/physical/cleanup gates; raw overall report remains false. Fresh final
independent audit proves0recordings/UI/clients/encoders/Web sockets/writers/
provider sessions and20protected stock files. The unlocalized TCP observation
is not fixed; no ordered control was replayed. Earlier named-power-scope cleanup
recovery and MCP bootstrap immediate activity UNKNOWN remain in compact receipts,
never converted into immediate success or zero-idle proof.

AUDIO-008/VCE-027/PUSH-AUDIO-001/MIM-PUSH-AUDIO-001/MCP-AUDIO-001 scoped gates
pass actual STV/one output/HDMI440Hz/picture/CC/seek/reset/disabled fallback.
Provider registration was undone by refresh; native selector rejected its own
optional0:s? map. Both bounded owning-plugin fixes and regressions are qualified.
No stock Core/engine replacement or normal-playback MCP dependency.

Current stock232 Web094153/WARf3c7857d, provider092800/JAR959ad3af/native1780876e,
Extension090000 and MCP081800/595868dd are normal-manager installed. Engines/
authoritative INI/backup remain unchanged; disabled template matches package.
WEB-142 host24seeks/eight source changes/800-2000kbps recovery/same-PID encoded
down-up and WEB-143 six Chrome-WebKit HLS-HTTP-WS stats/seek/hide-show/eight
layouts pass independently. No physical iPhone/native-Safari/VPN claim.

DIAG-018 physical live/recorded ACT/AVG/PEAK and029/ADAPT-005 native HLS2Mbps/
100ms auto1000->1250/retained seek plus Push800kbps down550/up600/safe seek pass.
Existing callbacks3500ms over provider3000ms minimum, same policy/cooldowns/
guards, no new poller. Exact18served/protected20/idle/settings audits pass.
TRANSPORT-028 current fixed/adaptive250-4000 rounds pass with fresh FLUSH,
independent QSV producer PIDs and actual A/V/HDMI. Original field failure remains
unproven, awaiting evidence, not blind passing replays. A controller lease is
not source/producer identity.

No executable gate remains in this requested batch. Independent unavailable
phone/receiver, field, optional research and publication/account rows remain.
Closed raw captures/verification APK copies retire recoverably to root deleteme
with compact proof and per-file receipts; canonical fixtures/APK/source/settings/
ADB identities and unique open-failure evidence stay. Root CLEANUP_REPORT.md
and owning results retain provenance and limitations.

## Previous2026-12-02 - TRANSPORT-027 scoped complete

Checklist/both orders606. Final Non-Pro1219/e67aa0e0 uses matching stock SIZE
available/total pairs for native Pull and existing SMB shadow metadata, avoiding
the750ms probe without changing buffers, clocks or seek flushing. Old/unknown/
malformed/mismatched declarations retain the probe; explicit metadata wins.
Clean0 Media3 baseline1561ms, repeated starts702/767/final777ms; first candidate
1322ms retained. All four Pull and final four SMB Exo/GSY delegates, basic Fixed/
Copy/Direct/HLS comparison and pause/forward/back/output gates pass their scoped
rows. SMB still1.62–2.46s/start and1.79–3.30s/seeks, not a claimed seek speedup.
One Direct409 caption reservation rejection remains an unlocalized observation;
isolated three-seek retest passes, not a fixed-bug claim. Minimum evidence stays
active027; other closed/corrected raw retires to deleteme via027RETIREMENT.
877executed JVM/1existing skip,133Python, clean66task build/strict APK pass.
Exact APK/16natives/210preferences/ADBtimeout0/power restore; protected stock20
and final0clients/UI/recordings/jobs verify. Pro and server untouched; no
publication or external GPU promotion. Results/TRANSPORT-027 owns exact data.

## Previous2026-12-02 - TRANSPORT-024/025/026 scoped complete

User-requested Pro installation completed2026-12-02T04:14Z: AFTKRT `.29`
updated1197->1217, exact APK07fb96f7 verified by installed-package pull.
All16 native libraries and the original preference SHA104bf885 are unchanged;
ADB authorization timeout0 verified. App launch/debug snapshot succeeds; left
at disconnected startup, without starting playback or touching any server.
External persistent GPU worker remains uninstalled/disabled. This installation
does not claim new Pro playback timings or a Pro playback matrix. Compact
receipt: artifacts/results/TRANSPORT-024/INSTALL_PRO_1217.json.

Checklist/both orders604. Installed Non-Pro1217 APK07fb96f7 preserves16natives
and210preferences. Positive same trace-clock startup/seek fences, initial stock
FLUSH/create/load/audio callback events pass four Exo/GSY starts and focused
production seeks. Picture1.243-1.527s/audio callback1.352-2.025s are NOT the
3.219-4.286s sustained verifier wall. Earlier unfenced023539 timing is invalid.
Current ordinary Transcoded Push seeks646/683/825ms FLUSH->frame; no decoder
init callback during seeks. Native producer phases demonstrate no further safe
serial wait to remove, so no speculative buffer/probe change was made.

Native003 keyframe queue passes GOP15/60/120, exact0/8/3 content, selected tones/
AAC/A53/clock, negatives/parent-loss/concurrency/cancel/EOF. Same-source QSV
CPU-decode warm bytes248-275ms vs1051-1096ms3s baseline. Native004 full QSV
decode/VPP/encode warm bytes161-175ms, zero software video; explicit source rate
and exact rational caption mapping fix discovered filter timing/metadata issues.
360 original caption tuples, field-motion MAE oracle, exact28-frame source EOF,
20-31ms blocked cancel and two independent GPU owners/5008ms overlap pass.

Actual four Non-Pro stock Pull/Hardware consumers play two generated30s GPU
outputs, seek forward/back, Pause/Play; HDMI shows advancing video/readable
rolling captions. Exact owned server test copies removed, original captions/
settings/power/ADBtimeout0 restored. Final read-only stock232/provider013600/
wrapperfd30c2cf/engines/INI/idle audit passes.871executed JVM/one optional skip,
clean build/strict APK and12phase tests pass. No Pro/restart/publication.

Important: these are external worker experiments, NOT a production persistent
transport. Negotiated plugin custody/profile/adaptation and actual session
transitions remain unqualified. One CPU/QSV comparison exit before ACK remains
unproven, not fixed; next8+24epochs pass, minimal failure evidence stays active
in native003. Do not erase that observation or promote it to PASS. Keep current
004worker/shared pinned002 libraries/baseline002 as build inputs. Other raw
closed/corrected gates are retired recoverably under root deleteme via owning024
RETIREMENT.json. Exact compact results: artifacts/results/TRANSPORT-024/025/026.

### Previous follow-up qualification (602)

Checklist602 reconciles the authorized follow-ups and both execution orders.
021/022 implementation and affected consumer gates complete on Non-Pro/stock232.
023/MIM-SEEK-002 external readiness study is complete with explicit production
NO_GO, not production integration or actual persistent-consumer PASS. No Pro,
publication, Core/stock-engine/INI change. Previous017-020 remains scoped complete.

Previously qualified Non-Pro1215 SHA256
`67294506f65f2c4627fcf67850fa571cad3842516ae1eced12c83a0e1c66a24b`.
Same-worker ONE legacy404 reservation removes another250ms scheduling wait;
Direct-owned EOF returns false/no renewal and stale/backoff guards unchanged.
New deterministic fail-before test,17caption JVM, clean66task build,871executed
JVM (872discovered/1existing skip), strict package and exact install/16natives/
raw preferences pass. Both Exo/GSY, full GPU/CEA/audio/seek/pause, real90sEOF/
public Stop/new Watch and HLS controls pass. Final long-fixture seeks658-918ms;
Media3 post-provider707/796/797ms. Independent HDMI advances picture/CEA.
210preferences/ADBtimeout0/power preserved; final stock20/engines/INI/sitefalse/
recording/client/UI/producer/job/session0 audits pass. Exact compact records:
artifacts/results/TRANSPORT-021/ and TRANSPORT-022/. Raw retired recoverably.

Provider30s positive capability expiry reproduces385/403ms and4native launches
across a31.1s comparison. Identity-bound/single-flight cache preserves sparse
older capability objects, forces refresh on INI/reload/tool/failure-marker
changes, retries errors after1s. Full provider suite passes after correcting an
over-strict new schema check (older sparse mocks are valid). Normal-manager
stock2320.1.36.20261202.013600/JAR835f5ab0 installed with stock20/engine/INI
unchanged; same comparison49-95ms/0relaunches. Native wrapper remainsfd30c2cf.
Actual affected Non-Pro and independent host Chromium/WebKit HLS controls pass.
Startup3291->2962ms is one pair, not universal: host Chromium10.431s outlier
retained. Browser source unchanged, no physical iPhone claim. Native metadata
reuse declined without public completed-writer truth (MIM-START-002).

Native pinned9.0.1 libraries build in MIM-SEEK-002 active scratch with reusable
captured cross-toolchain, no installed engine replacement. New continuous TCP
worker keeps video encoder/decoder across active seeks, selected AAC per epoch,
A53/keyframe/epoch discard and bounded backpressure cancellation. Local selected-
tone/negative/concurrent-source/parent-loss/EOF tests, CPU field-motion pixel
oracle and actual232QSV eight TCP epochs pass. Natural EOF drains/releases,
not false post-drain reuse. Filtered warm bytes1.04-1.31s are not a win over
current full-GPU consumer frames~0.7-0.9s; full GPU/policy/plugin custody and
persistent consumers remain absent/unqualified. No conditional production
integration/advertisement/install. Source is native code/mim/experiments;
compact decision/evidence native artifacts/results/MIM-SEEK-002/. Current
pinned libraries/worker remain build inputs, redundant raw runs retire.

### Previous017-020 batch (superseded installed1214 details)

Checklist599 closes the authorized Non-Pro/stock232 batch. Exact current APK1214
SHA256 `a2ffeb2933e9c45eb21f19805f505d1cb2c8a2267dbbdb71bc2ebdf7899796bf`
is installed on Non-Pro only;16native libraries and original install preferences
are unchanged. It removes only the artificial500ms ordinary legacy caption EOF
renewal cooldown; Direct-owned tail/stale generation/backoff remain intact.
Clean66task APK/strict inspection/870executed JVM (1existing optional skip),
15phase/harness and26caption Python checks pass. No Pro/publication authority.

Baseline already retained the video decoder: payload-to-frame44-94ms, most
latency upstream. Six matched primary FLUSH-to-frame samples median2101.5->
1035.5ms, final long-fixture Exo/GSY range914-1490ms. Initial starts1598-4262ms
remain variable, not a universal/cold-cache speedup. A prior provider-only GSY
3216ms outlier is retained. Never substitute6-12s verifier wall time for frames.
All four current Exo/GSY delegates, full QSV decode+encode, audio/CEA, forward/
back/pause/resume, HLS control and real EOF/public close/new Watch pass.
Independent HDMI shows advancing PTS/frame/CEA, not acoustic calibration.

Current stock232 normal-manager0.1.36.20261202.003523/JARaae2c90d, MIM Linux
fd30c2cf/Windows-compile92cc805d. Optional exact Linux fast-stop hint affects
only abandoned isolated completed-regular-file Push encoding output; eight
process-boundary negatives, full native/real-media/provider/package suites pass.
Normal EOF/STOP/Direct/DVD/raw/growing/conversion and old/missing capability
remain graceful. Bounded native phase logs expose reservation/rewrite/input/
output header observations, not bytes/frames. Four engines/authoritative INI/
stock20 unchanged. Final independent210preferences, ADBtimeout0, original power
settings, sitefalse and0recordings/clients/UI/jobs/sessions/processes verify.

External libav8 persistent seek uses one opened decoder/encoder, software input
decode/copied AC3 and new independent TS epochs. QSV first-packet median357.818
versus504.720ms; twelve epoch decodes and seven refusal cases pass. **Production
NO_GO**: pinned9, streaming mux/socket, selected AAC, caption presentation clock,
concurrency/backpressure are not qualified. No orphan encoder/Core change or
new production route. This completes the conditional external experiment, not
persistent playback integration. Host Chrome/WebKit HLS controls pass against
the unchanged Web195033; not physical iPhone or Android-inherited Web timing.

Durable evidence: artifacts/results/TRANSPORT-017/RESULT.md, QUALIFICATION.json,
DEVICE_AUDIT.json and RETIREMENT.json; native MIM-SEEK-001 and provider
PUSH-STOP-001 compact results. Owned raw experiments/captures/logs/verification
APK copies retire recoverably to root deleteme with hashes, not permanent
deletion. Current APK, fixtures, source, native outputs, keys/caches/settings
stay in place. Independent field/platform/account tasks remain distinct.

## Current2026-12-01 - requested native streaming batch scoped complete

User requests the complete authorized Android/Web streaming batch and affected
Non-Pro qualification. Checklist595 closes requested007-016 to the exact Linux/
Non-Pro scope in artifacts/results/TRANSPORT-009/RESULT.md and QUALIFICATION.json.
Independent field/device/store and physical-VPN rows remain, not false PASS.
Current exact Non-Pro APK1213 SHA256
`f09e302dbc422d454a3211d5cf3a2ca206bfab473fcdbf28743a9169d2a9d140`;
all16 native libraries and the original preference-file SHA are preserved.
869 Core/shared JVM tests and before/after Push EOF wiring contracts pass.
Both Exo families/GSY delegates pass native caption-tail/backward seek; actual
EOF/no-replay, ordinary Push terminal close/new Watch and two QSV-matched timing
rounds pass. Independent final server/device audits verify210settings,16natives,
20stock bytes, sitefalse,0recordings/clients/UI/producers/sessions and free caption
reservation. No active actor remains. No Pro or publication; preserve dirty work,
stock Core/FFmpeg, settings and keys. Independent field/device/account rows
remain distinct, not PASS.

015: a Direct-owned caption404 incorrectly reserved a legacy slot, causing the
next HTTP seek409. The client now keeps its queued tail, stops network polls,
fences stale replies and reconnects only through a new owned generation.
1210 real HLS/HTTP/WS buffered-picture/tail/backward seek and native EOF pass;
HDMI confirms readable advancing CEA/PTS. Ordinary Push renewal remains.
016:1211 clears ordinary Push's old EOF capacity on stock FLUSH, with actual
new bytes/frame, preserving pause intent and excluding Pull/DVD/error terminals.
The30s short-fixture hold also overran natural EOF: stock/SageMC completes
the file, so terminal Seek/Play is not a normal active seek.1212's attempted
reconnect fails real ReloadMF(file=null) and is NOT adopted.1213 restores the
original dynamic-only reconnect, with negative tests. Terminal close/new Watch
is distinct from Seek; no guessed position or hidden replay. See compact016.

Current stock232 installed provider manager0.1.36.20261201.210427/JAR05d665f4,
MIM0.4.22/Linux0ccb7e68; Web195033/WARe21f05de. Four engine bytes/shared INI
remain unchanged. Final read-only222718Z verifies exact provider/WAR/wrapper/
engine/INI hashes, stock20 and independently0recordings/clients/UI. No producer
remained before the next owned gate. Constrained HLS Source800/150ms and Push
800/2000kbps real automatic reduction/recovery/safe seek pass. Push014 proves
actual SDK1000 start,250 seek retention,300 recovery and new-source1000 reset.
Compact011-016 results separate native cache custody, pressure feedback,
Web applicability and qualified limits. Final009 retains exact receipts,
component timings, audits and recoverable raw retirement; failed/rejected
intermediates remain false. Current APK/fixtures/settings/keys/caches stay put.

### Earlier audio/native sub-gates (1206), superseded installed candidate

Previously installed candidate1206/e924ac16 (full SHA in AUDIO-007 compact
QUALIFICATION.json),16natives unchanged,211prefs preserved. It corrects the missing
audioSelectionRevision allowlist entry; exact positive/negative JVM tests pass.
HLS1205 Non-Pro source2 selection,three seeks/paused seek/resume and independent
HDMI440Hz/advancing picture/CEA pass. Native HTTP1205 failed before first frame:
valid AAC5.1 PCE was not completed by its progressive extractor.1206 reuses the
existing bounded HLS PCE wrapper in both progressive paths. Real-reader/lifecycle
tests, clean build/exact install and actual Media3 HTTP+WS first5.1 A/V,
second-track selection,three seeks/paused seek/resume pass. Legacy Exo all-three
delivery rows also pass on1206. Both GSY delegates now pass all-three delivery
paths, source2 and three seeks/paused seek. Its first menu test assumed the
audio row was already visible; actual
saved focus had scrolled it above the viewport. The test now uses observed
panel bounds to reveal the row before selection, not a playback-code change.
The corrected real-menu selection passes. Media3 HLS/WS in-place750/900 requests
retain source2 with advancing A/V; WS independently retains its MIM PID. Final
audit185820 passes exact preference checksum,20stock/provider/runtime/INI,
sitefalse and0recordings/clients/UI. No device actor remains. Do not force
stereo or change a server to hide a missing client boundary.
Provider normal-manager0.1.36.20261201.175507/0313bb11. Twenty stock
files, native engines/shared INI and211 preferences remain unchanged. Native
continuous HTTP/WS uses optional exact-byte bounded producer custody and existing
Exo backends, never WebView/MCP playback. Four1198 HLS seed delegates pass;
1199 HTTP Media3 passes;1201 WS Media3 seeks/pause/in-place1000->750->900 passes
with same MIM PID.1202 only additionally corrects closed diagnostic URI identity.
Stop-cancellation/EOF fixes and affected JVM/provider/source/build gates pass.
These are sub-gates, not completion of007..012 or inherited all-backend proof.

TRANSPORT-010 final1202 D1/2Mbps/100ms Media3 HLS passes stable playback, safe
1000kbps seek, pause/resume and recovery1250, with exact restoration/stock20.
The first SOURCE/1080p run failed: independent packet measurements and verbose
QSV output prove SDK BitrateLimit clamps requested550 to2146kbps; two audio
tracks add~262kbps. MIM-QSV-002 owns the new bounded dependency investigation,
not a client buffer attribution or silent resolution change. Old two-track
800kbps/in-place run failed stable-tail acceptance and fully restored its
owned state; it is not an active actor or a PASS. Provider selected-only real
output passes first1000Hz, explicit second440Hz and seek-retained440Hz with
one encoded audio stream. Same550kbps target/D1 drops mux~930 to790-800kbps.
Selected-source/delegate/adaptation acceptance is scoped complete. Web
WEB-140 is host-scoped complete: Chrome/WebKit HLS/WS all16 phases one AAC,
selection retained and real pictures. No physical Safari claim. No active
device actor remains. Reviewed raw Audio receipts/captures/verification copies
retire recoverably to root deleteme; compact AUDIO-007 results retain provenance.
Raw exact run receipts remain under artifacts/active/TRANSPORT-007/008/010;
retire completed raw evidence only after compact results reconcile each scope.
Next: cache011, shared feedback012, constrained/native affected rows and
parity013, then other safe Non-Pro backlog. No publication or Pro
changes. Focused provider selection/lifecycle and Web command-policy tests pass;
the first added fake-FFprobe case needed separate JSON/CSV responses (test-only
correction). Android1206 clean build/package and focused26JVM/19Python tests
pass. Both orders585 remove completed audio work; independent transport/cache/
remote and QSV rate-floor acceptance remains open, not inherited PASS.

## Historical task-only plan2026-12-01 - superseded by revision580

TRANSPORT-010/011/012 are PLANNED_USER_HOLD / NOT_STARTED: existing HLS/Push
remote-first startup/seek reuse, connection-scoped hardware capability caching
with hardware-setting invalidation/bounded fresh-probe retry, and auditing
short-underrun feedback/shared MIM pressure compatibility. Revision579 and both
conditional orders cover these before the separate007->008->009 proposal.
No Android code/build/device/Pro or publication work. Web/MIM host evidence
does not certify native Android; TASKS.md owns all acceptance criteria.

## Historical plan2026-12-01 - TRANSPORT-007/008/009 hold superseded

The user requested adding the optional native continuous HTTP/WS TS proposal
as tasks **but not starting**. All are PLANNED_USER_HOLD/NOT_STARTED:007 native
ownership/DataSource prototype,008 shared MIM adaptation/exact-byte recovery,
009 matched affected Non-Pro comparison versus HLS/Transcoded Push. Both
orders577 are conditional on a future explicit start. No implementation,
prototype, build, device/server change, test or publication was performed for
these tasks. Do not auto-resume them from the standing continue rule. Existing
1197 playback and earlier TRANSPORT-006 review remain unchanged.

## Cross-client review2026-12-01 - TRANSPORT-006 complete

F01-F08 from Web Client WEB-136/137 have separate dispositions in Web
docs/STREAMING_LATENCY.md and artifacts/results/TRANSPORT-006/RESULT.md.
Android startup/IDR/burst/read-ahead and guarded buffered HLS forward seek
already have TRANSPORT-002/003/005 evidence. New WebSocket exact-byte HTTP
BaseLoader recovery and MP4/MSE initialization do not apply to native Android
Push/TS/HLS; no unsafe probe/reserve/default change is justified. No Android
binary/device/Pro mutation or inherited browser PASS. Both task orders576
remove this completed review from next actions; existing optional work stays.

## Current2026-12-01 UTC - TRANSPORT-005 affected scope complete

Final1197/code2101197/d4e0d5c4 passes three Non-Pro Push GPU/caption/seek rows
(Media3/VAAPI, legacy Exo/QSV control, GSY Auto/Media3), HLS control, independent
HDMI/audio,24JVM/33host/clean66task APK/strict package/full native/provider gates.
211preferences/16natives/CC/power/sitefalse restored;20stock files unchanged.
First1196 comparison proved GPU start but software/no tap after stock-owned
seek: replacement precedes FLUSH. Optional public-quality pipeline lease plus
negotiated at-most2s native caption wait correct that boundary, independent of
runtime bitrate opt-in. Manager232 provider0.1.36.20261201.012642/JAR68d59fdb
and Linux wrapper3c199975 are read back. Four engines unchanged. Actual Push
FLUSH-to-frame1244..2832ms, not verifier wall totals; detailed rows own limits.

Graphs now show honest accepted/set bitrate, Health99.9/99.9s without Free;
information Buffer Rate is signed net reserve change, reset on discontinuity.
Pro29 now has exact1197/16unchanged natives and270preference entries. Original
full preference checksum differs during overlapping activity: full preservation
UNQUALIFIED, not proven loss/PASS. Minimal original comparison/final witness
remain active. Newer175 Push(dynamic)/GSY system playback advances A/V; final
read-only check sent0controls. Never replay old232 checkpoint or force old
settings over the current session. No175 server update, release/publication,
Pro GPU matrix or universal vendor/live/Windows claim. Compact result at
artifacts/results/TRANSPORT-005/RESULT.md; both orders573 reconciled.

## Current2026-11-28 UTC - TRANSPORT-004 Pro installation complete

User explicitly requested Pro installation after Non-Pro qualification. Exact
1195/code2101195/61c02d21 installed/read back on AFTKRT29/API30 from1184/22c26f2a.
All270 saved settings and16 native libraries unchanged; no new preference keys.
Foreground MainActivity startup passes, original stayOn0/timeout300000 retained,
ADB authorization0. Pro was disconnected before update and remains at startup;
no new Watch/Seek/transport/server preference or server/plugin/restart mutation.
No additional playback matrix, commit or publication. Compact TRANSPORT-004
result/validation and recoverable retirement own evidence. This supersedes
earlier Non-Pro-only deployment instructions for this installation only.

## Current 2026-11-28 UTC - TRANSPORT-003 scoped complete

Non-Pro only: development1195/code2101195 is installed, SHA256
61c02d2170270a895a968b7a26bdb4732735cf828a73373a7962543966185653;
211 preferences and16 native libraries preserved. Canonical local APK promoted
to these verified bytes. Six affected rows pass: Media3, legacy Exo, both GSY
delegates, disabled-provider Push fallback and unaffected HLS. Final manager
provider20dbbfc5/nativec388c208;20 protected stock files unchanged. First AAC PCE
failure was corrected by restoring stock stereo -ac2. Nine current-epoch Push
seeks return fresh rendered frames606–1097ms after FLUSH; same encoder generation
510-2732344891 produces muxed4357/3310/4081kbps for4000/3000/3750 targets.
These include audio/TS overhead, not pure video. Independent HDMI captions/
source advance, nonsilent audio and51.268s reserve pass.211prefs/sitefalse/
power restored; final device disconnected and activity/producer/auth0.38 JVM,
27host/build/package plus owning full provider/native gates pass. See compact
artifacts/results/TRANSPORT-003/{RESULT.md,VALIDATION.json}. Optional control
is Linux H.264 QSV completed-file only; no live/WAN/vendor/Windows/Pro claim,
commit or publication. Independent STALL-001 remains separate, not fixed here.
MCP-PLUGIN-INSTALL-001 now qualifies general local/repository installation:
manager/runtime26/JAR942fadf8 on stock232, actual358-entry catalog, direct
self/FFmpeg/library install/status/refusal/duplicate/readback gates pass.
Use its new tools, not STV navigation, for the next plugin update. See owning
MCP compact result for local catalog/stock guards and bootstrap UNKNOWN limits.

## Current2026-11-28 UTC — TRANSPORT-002 scoped complete

1190/code2101190/d6f93cc7 is installed/hash-verified with211prefs/16natives
preserved: shorter explicit Transcoded Push
startup reserve, buffered-forward completed-HLS seeks with current frame/caption
custody, and bounded HTTP/provider/decoder timing. Discovered raw Teletext keeps
ordinary replacement because Exo cannot replay its independent cue/framing queue.
Non-Pro only; stock232/Core/provider and Pro untouched. Both Exo families pass
HLS initial-frame3210/2972ms, buffered-forward199–275ms,4000kbps retained,
replacement/paused controls/A-V/captions. Continuous Push observed A/V1732/
2331ms; actual stock-owned seek FLUSH-to-frame587/648/592ms. Independent final
HDMI shows advancing source/captions and nonsilent audio; prior GSY delegated
functional gates remain applicable.91JVM/78host/43SDK/build/strict APK pass.
Both orders565 close this scope; compact result/retirement is in artifacts/
results/TRANSPORT-002. No commit/publication/all-device/WAN certification.

Eight-second HTTP wait diagnosed as our retired PC66:31911 external test proxy:
legacy http_proxy absent but modern host/port remained active. TCP SYN_SENT to
that PC and eight idle server HTTP workers contradict encoder congestion.
Exact owned repair clears the cached route, no unfamiliar/user proxy mutation.
Same1188 APK three initial frames3165/3295/3432ms after provider begin, playlist
open21/21/42ms. Proxy-lease failure/restore now physically proves exact modern/
legacy restoration. JSON-only Connection-close hypothesis failed and was removed;
normal keep-alive/timeouts retained. A late test snapshot missed a302ms actual
buffered target frame; the revised oracle requires exact trace/callback evidence,
not a widening position tolerance alone. Preserve this distinction in reporting.

## Previously qualified HLS-008 / TRANSPORT-001 scope

Development1184/code2101184/APK22c26f2a is installed/hash-verified on exact
Non-Pro25 and separately approved Pro29;210/270original preferences preserved.
Non-Pro/stock232 GSY System/Media3 passes real backward-Comskip pending marker,
post-frame adaptive warmup/4000kbps over45s and accepted bitrate/ceiling graph.
Independent experimental Transcoded Push proves actual continuous basic Push,
VAAPI hardware/MPEG-TS output,45.169s reserve, two single ordered stock-owned
forward/backward seeks with decoded A/V, pause/resume, main menu and HDMI.
44JVM/161host/193MCP/clean66tasks/strict1156-entry APK pass. Pro16native libraries
unchanged; Non-Pro14unchanged plus two already-qualified diagnostic natives.
No Core/stock FFmpeg/global INI/provider update, restart or publication.

Approved Pro resume verified exact original115893/relative1042665ms and actual
A/V. The user subsequently confirmed changing/stopping it and explicitly said
**Use only Non-Pro**. Leave Pro alone; DO NOT replay historical
active/HLS-008/pro-resume-checkpoint.json. Non-Pro is restored/disconnected.
Both task orders563 close affected work; compact results in artifacts/results/
HLS-008 and TRANSPORT-001. Completed raw/helper retirement is recoverable.

Limits: continuous Push does NOT have in-session bitrate changes or per-client
hardware pins. Safe producer identity/custody is required; shared/PID/filename
guesses could change another viewer. Qualified existing in-place path is owned
Linux H.264 QSV file input with both opt-ins, not every GPU or this VAAPI Push
route. HLS's two-handoff-per-load budget is unchanged. Source comparison finds
Web180s default maximum vs Android20s; Android starts at250ms/rebuffers at1s,
so a larger startup threshold does not explain slower perceived recovery.
Historical1184 trace ordinary seeks3–5s, initial bookmark replacements~15s:
TRANSPORT-002 later isolates/corrects the controlled8s test-proxy wait, but that
does not prove every earlier failed-start cause. Minimum trace/initial failed-start
JSON remain active; original Pro Push-stall evidence remains under SEEK-002.
Candidate409 refusal test was invalidated when the user freed Pro's slot;
actual successful seek is NOT a negative-gate PASS. No universal latency/LAN
or all-device matrix claim. Latest Pro disconnect is user intent, not a crash.

Latest live-switch diagnosis2026-11-27: Pro1182/stock175 The Doctors/66.6 waits
before any new client-player load. OpenDCT receives no usable video/zero packets;
actual tuner programme list lacks66.6 although cached HDHR lineup listsRetroTV.
Suspect unavailable/stale service, not a demonstrated Android/statistics defect.
Read-only only; no Watch/tune/restart/config change. Minimum unique evidence and
results/STALL-001/LIVE_SWITCH_REVIEW.md retained. Original STALL-001 cause remains
open; both orders560 reviewed without dependency change. Current APK still1182.

DIAG-017 COMPLETE/current Pro1182/code2101182/3b148cb5 installed/hash-verified on
Pro29/AFTKRT/API30, stock175/owned UI444556303032. User accepted "Looks good".
All three graph rows monospace; four-character right-aligned numbers/anchored
units, exact space-bullet-space, Vibe blue/Other orange, decimal KB/MB/GB Free.
Graphs fit text plus24dp breathing room, stable across fixed-column readings;
information width unchanged. This supersedes1180's unpadded fields.105host/
8formatter JVM/clean66tasks/strict1156entries/16unchanged natives PASS.
270preferences preserved/no new keys. First resume gate refused before mutation
because Pro had explicitly exited; actual update succeeded, initial oracle
flagged only generated client_diagnostics_web/status. Exact status exemption
corrected/tested, read-only installed verification passes. No invented Watch:
normal/user playback was already running NBC66613871 when display gate began.
Visual video2106→3784/audio1150→2026, final50.959s reserve, same connection/zero
reconnects; six frames keep CPU unit/following-label anchors263/305/458px and
Free unit627px identical, including32.4KB→3.8KB. Both orders559 close follow-up.
See artifacts/results/DIAG-017/PADDING_RESULT.md/PADDING_CLEANUP.json;
historical1178/1180qualification remains in RESULT.md/COLOR_RESULT.md.
No server restart, playback-policy/publication change or STALL-001 cause fix.

Remaining two stock175 AUTO-push-stall ZIPs inspected/deleted on explicit user
request2026-11-27; exact SHA-verified recoverable copies in root deleteme,
server report folder empty at readback, normal SageTV logs untouched. Compact
results/STALL-001/AUTOMATIC_REPORT_REVIEW.md records five deduplicated incidents:
three newer schema3 stalls show TCP retransmission/backoff with stopped same-
socket receive/ack progress, then recovery, not full client buffer/blocked write.
Exact faulty hop/cause remains unproven. These pre-pairing reports have no
historical server snapshot; automatic paired capture stays enabled for future
reports. STALL-001 remains open, original separate failure evidence preserved.
Both orders553 reviewed without dependency change; no restart or playback fix.

## Current2026-11-27 - DIAG-016 / VCE-025 COMPLETE

User's paired-server evidence request is implemented, physically qualified and
enabled on stock175 with exact Pro29. Extension31/a4cb4711 normal-manager loaded;
MCP24/e9d28efb adds only fixed capture Boolean CAS/confirm/readback. User renewed
175 restart approval ("you can restart .175"); actual pre1recording/1UI,
immediate UNKNOWN after MCP self-update, exact container restarted once,
26 protected stock hashes identical. Approval consumed; no further175 restart
authority. Capture false->true readback and unconfirmed/stale write refusals PASS.
Ten Extension Java/three binary API checks, seven MCP Java/fifteen Python,
Java8 builds/packages/source/local HTTP/privacy/lifecycle gates PASS.

Related client classifier correction is already physically qualified/installed:
final development117/code2101172/b4436623, Pro29, own UI444556303032/stock175,
265 keys, zero changed user preferences, video1->345/audio26->232, three native
probes. Healthy timeout-relaxed startup messages are policy notices, NOT actual
timeouts. Initial automatic report164925Z was a FALSE POSITIVE, superseding the
untriaged wording below. Unit filter includes both Push/growing-Pull exclusions
while genuine timeout/error/stall routes remain eligible.21 focused JVM tests,
build66tasks/3m56/strict1156entries PASS. Repeated actual six upload/off/retry/A-V
rows on1172 PASS, video3870->6363/audio2069->3370; automatic/file capture remain
ON and periodic server export false. No automatic_status change during normal
startup; no inferred timeout failure. New local evidence is active/DIAG-016.

Post-restart source66628421 was resumed from the exact current checkpoint, not
the older handoff's66628419. Three probes advance video1->367/audio44->244.
Final six real new-stack upload/off/retry/A-V rows PASS, video2984->5463/
audio1608->2900,265preferences unchanged. Actual173237Z/173312Z pairs share
parent SHA/base timestamp/incident ID, separate intact clocks, real119101/
119176-byte log tails, actual Pusher threads/public CPU/memory/disk/activity,
CRC/internal SHA/privacy and immutable duplicate receipt. The initial privacy
oracle matched a short configured value inside a literal public Java namespace;
only those exact public identifiers are excluded. Stale CAS already returns
500/exact checkpoint error, not assumed409; readback remains true. No production
privacy weakening or server-code change for either corrected oracle.

Automatic uploads, Push capture/file logging and server capture stay ON;
periodic server false, other SMB/web/player/user settings preserved. Bounded
async capture does not make client receipt depend on server success; queued
upload capture is not historical CPU/thread proof. Both task orders552 remove
this completed priority. See artifacts/results/DIAG-016/RESULT.md; original
catalog retained in Extension VCE-025 results, completed/corrected raw retired
recoverably per root CLEANUP_REPORT. No Core/stock FFmpeg/native change,
commit/push/publication or original-freeze fix; STALL-001 stays open.

## Current2026-11-27 - DIAG-015 / VCE-024 COMPLETE

Final development117/code2101171/fd22e27b independently hash-verified on exact
Pro29/AFTKRT/API30, own UI444556303032, stock175. Automatic incident uploads,
Push-stall capture and file logging are ON; existing periodic server upload
remains false, SMB/web settings preserved.265 preference keys retained, zero
unexpected user-setting changes. Six real off/upload/unavailable/retention/
reenable/A-V rows and stored ZIP bounds/CRC/internal hashes/privacy/idempotent
receipt PASS. Video5699->8235/audio3006->4328, final native probes continue A/V.
Build/strict1156-entry APK/20focused JVM/59host(4unrelated explicit skips)/191MCP
pass; Extension stock-JAR nine Java/three Python/package gates also pass.

Normal manager0.1.30/JAR2be38b04 enabled on175; user explicitly authorized the
actual1recording/1UI restart, consumed once.26 protected stock hashes identical;
no further175 restart authority. Final-entry UTF-8 cap fixes demonstrated
redaction expansion beyond512KiB without changing receiver safety limits.
The corrected harness excludes eight exact generated receipt/status keys,
never user configuration. Initial1170/4a55e123 and false oracle failures are
superseded, not rewritten as PASS. No playback policy/Core/publication change.

An AUTO-playback-timeout report caught the existing
playback-server_push_stale_duration_timeout_relaxed checkpoint just after
reconnection. Final review proves this is a normal startup policy notice,
not a timeout.1172 excludes it; previous genuine/untriaged attribution is
superseded, not evidence of the original13s freeze or a newly fixed cause.
Full server CPU/disk/tuner/thread snapshots are NOT automatically attached;
optional PC observer correlation remains separate. Parent STALL-001 stays open.
Compact result artifacts/results/DIAG-015/RESULT.md records exact hashes,
filenames, limits and cleanup; completed/corrected raw retired per root report.
Both task orders are reviewed at550. No commit, push or public release here.

## Current2026-11-27 - STALL-003 complete; original freeze cause remains open

Development116/code2101160/bfae25f6 installed on exact Pro29/AFTKRT/API30.
Bounded schema3 incident/recovery TCP_INFO/queues use safely duplicated own
sockets on API29+, explicit old-API fallback, generation/privacy fences and
network/power/main/media/output progress. No healthy-playback timer or changed
buffer/credit/decoder/reconnect policy. Build/source/strict1156-entry APK,
17focused JVM/8native-helper/191MCP and affected transport/export/stats gates
pass. Actual live probes preserve playback and user settings.263keys retained;
exact post-update checks find zero changed user settings, excluding only the
three naturally advancing export receipts. See results/STALL-003/RESULT.md.

User explicitly approved175 restart now even when not idle for this MCP update.
Pre1recording/1UI; manager self-update disables old bridge so immediate activity
UNKNOWN, not zero. Public manager InstallPlugin stages released0.1.23/RESTART;
only sagetvopen-sagetv-server-java11 restarted. Runtime/manager23 enabled/healthy,
diagnostics.threads includes actual Pusher/PusherReply,26stock hashes identical.
Pro original programme resumes and three post-restart probes pass: video1->588,
audio34->354,6/11/41ms capture, no socket/connection change. This one-use restart
approval is consumed; ask again for any future175 restart. No Core/FFmpeg edits.

Optional finite PC observer preflights thread capability and reports explicit
old-plugin fallback;10.3s real SSH/TCP/source-growth smoke sends zero playback
commands. It is not continuously running, and no real post-update freeze was
induced/observed. Local automatic capture needs no MCP/SSH or running PC.
STALL-001 remains open; do not infer its cause or claim correction. Both orders548
remove completed instrumentation priority. No commit/push/release this task.

## Current2026-11-27 - Pro freeze captured, STALL-001 remains open

Read-only Pro29/AFTKRT installed115/code2101151 still PID14403, actual Push
from stock175, GSY/System delegates Media3/hardware MPEG-2/AC-3. At06:52 CST
automatic incident records13.611s BUFFERING and at least16.172s without a
completed media payload. Empty pipe/free capacity/last reply complete; media
worker waits for next header, no seek/FLUSH/decoder restart in this interval.
Delivery resumes and playback recovers without intervention. Existing sparse
server file-growth/OpenDCT/WLAN logs cannot establish producer/server/network
cause. Preserve raw active/PRO-FREEZE-001 and compact results/PRO-FREEZE-001;
parent STALL-001 owns follow-up. No runtime/settings/server changes or claimed
fix. Both execution orders546 reviewed; no dependency change or matrix replay.
Read-only follow-up finds674 cumulative media-TCP retransmissions, continuous
DTS in a bounded estimated-position source excerpt and the current ExoPlayer
CPU/Wi-Fi wake locks. Transport/reply delay is credible, not incident-proven:
the counters were not sampled during the gap. See the compact report's limits;
next evidence must align server stack/TCP deltas/source growth with recurrence.
Second08:47 incident2df8e3ea records13.730s BUFFERING/at least14.449s delivery
gap, same free-pipe/header wait and natural recovery. Source now Today66497039,
not the06:52 programme. User pause08:48:03 follows recovery08:47:42; later
external Play08:48:41 explains snapshot playing. No automation pause/resume.
Post-recovery TCP1250 lifetime retransmissions still cannot localize its cause.

## Current release preparation - user authorized2026-11-26

Publish0.5.115 after exact-head CI. Candidate APK SHA256
e5969a5d4e7ae246b111b120dc15c5b332db256185752a6c695582e420040ec2.
Read-only Non-Pro installed-package comparison proves all DEX, native libraries
and resource-table bytes match previously qualified e8f7ec12. Only navigation.xml
(missing info icon) and signing metadata differ. Full source1107/five skips,
strict package and wrapper/JDK17 build pass. No device settings/install or server
mutation this turn. Actual shared/core JVM results and public URLs are recorded
in the parent Web PUBLISH-001 result. Preserve the original ONN issue4 trigger
and HLS-007 isolated-drain limitations; reply to issue4 without closing it.
Checklist/order revision545 reviewed; unrelated matrices need no replay.

## Current2026-11-26 - HLS-007 earlier completed-HLS refill and adjacent icons

FINAL affected scope complete:115/e8f7ec12 (56,026,832bytes) installed on Non-Pro.
Actual193711Z passes22rows/four HLS delegates,28s near-full reserves, advancing
file clocks/decoded A/V/bytes, Pause/Play, four153090ms seeks and remote FF.
Media3 spans180s rolling playlist with corrected clock.8JVM/22host/strict APK,
all210original preference keys/configuration/CC/power, final activity/provider0
and stock20 verify. Compact RESULT/VALIDATION are authoritative. Minimum active
191506Z report/screenshot retain an isolated actual drain whose cause remains
unproven; do not claim that incident fixed or failed runs passed. Other reviewed
raw/corrected captures/helpers retire recoverably. No Pro install, Core/provider,
175/Windows, WAN/phone or publication change. Both orders544 remove this priority.

Refill eligibility requires positive negotiated provider burst/exact current
owner, not Core's ambiguous timeshifted/Fixed hint. Live/unknown refill policy
and maximum/startup/rebuffer remain unchanged. Owned responsive HLS recording/
caption clocks use observed window-to-period metadata, with matching buffer
coordinates and a separate Direct seek epoch. Information sits right of graphs;
independent toggles retain the menu. Actual network delivery remains bursty.
WORKFLOW.md and docs/PLAYBACK_SETTINGS.md are operational guidance; historical
before/correction details belong only to the owning result/ledger. No unfinished
HLS-007 gate or inferred Pro deployment; preserve unrelated qualified matrices.

## Current2026-11-26 - HLS-006 Non-Pro complete; Pro deployment complete

Installed Non-Pro115/515609fb,55,050,565bytes. Direct control+four HLS delegates,
ten public seeks, pause/resume, independent graphs/info/both icons without menu
dismissal, one remoteFF and five rapid inputs recover; same process/owned
producer, no sampled transient0 or player/PCE error. Final8s HDMI has changing
picture/captions/audio, actual3979/2405kbps and16–17s reserve against20s.
Clean66-task build/strict APK,31JVM/49host/129MCP pass. All210prefs/CC/power
restore, final recording/UI/client/provider0; normal Non-Pro launcher succeeds.
Compact artifacts/results/HLS-006/RESULT.md and VALIDATION.json own exact scope,
evidence reuse and oracle corrections. Raw completed/corrected gates retired.

Client fixes suspend old output, bound background seek work to one active plus
latest pending request, fence callbacks and hold only the last confirmed clock
until replacement first frame. Passive media-body counters share HLS factories;
graphs use active max and label encoding target rather than buffered-frame
bitrate. Loading ahead is not a stall. New optional completed-file reserve
confirmed23s requires exact negotiated request/response; old0/6 behavior remains.
Provider8d380ae5 installed through normal manager232,99entries/stock20 verified,
wrapper1e3eddf6/INI/native engines unchanged. No175/Core/Windows/publication.

The Legacy2.605s first-poll miss was an external-oracle issue: fresh existing
Seek/current-frame events and observed clock translation now provide an audited
bounded witness before actual A/V recovery, without target anchors, tolerance
widening, retry, playback changes or basic Fixed/Push/DVD use. Workflow records
the separate visibility/accessibility/debug-dialog pitfalls; do not repeat them.

User subsequently authorized Pro update: exact29/AFTKRT/API30 now runs the same
115/515609fb. Guarded install Success, all263 preferences identical, full installed
APK digest/bytes verified and normal foreground startup PID14403 pass. See
PRO_INSTALL.md; no Pro playback matrix is inferred. Earlier08:37 mediaEOF/GFX
inflater/reconnect cause remains unproven. Separate10:58 closure is explained by
Screen Saver plus exit_on_standby=true; this preference remains unchanged.
Preserve the on-device spool and retained pro-before.png; PRO_INCIDENT.md owns
both distinct observations. Both orders/checklist540 reconcile, order unchanged.
Use wrapper JDK /opt/java/jdk17 for builds/JVM tests, never defaultJava11 or a
guessed /usr/lib/jvm path. Current canonical APK remains in artifacts/firetv.

## Current2026-11-26 - SETTINGS-005 affected acceptance complete

User requests Hardware Encoder selection and all named Web choices, with
Android's actual paths independently qualified rather than inferred from Web.
Shared main/long-press Auto/QSV/NVENC/VAAPI/AMF/VideoToolbox is implemented;
Software Only remains the existing policy. Auto preserves compatibility,
explicit pins negotiate hardwareBackendRevision1 and fail unavailable.
Next-playback defaults never change the active session's pin. No Core/INI edits.
Clean66-task APK115/e0d85ea1 builds, strict inspection and45focused JVM tests
pass. Host settings/audio/transaction/order checks pass. Normal manager232
FFmpeg122427 loads matching99entries and wrapper1e3eddf6; Web123221 loads
matching75assets/225classes/18served files. Independent zero-activity restart
preserves20stock files. Native mapping/18pin/scope/EOF/duplex/other guards pass;
both wrappers built against unchanged engines, Windows96788bb4 is not a
physical Windows pass. Provider actual QSV/VAAPI Legacy/responsive12output/
seek/quality-prepare rows pass with20stock/INI/engines unchanged, final sessions0.
Non-Pro25/AFTMM main controls/reset and four QSV/VAAPI Direct/HLS routes/eight
seeks/two FF events pass. Saving next-default Auto retains the active pin after
seek. Two AMF-unavailable refusals have no fallback/leak. All210prefs/CC/power
restored, final recording/UI/client/provider0. Both scoped HDMI clips show
changing video/captions and non-silent audio (QSV-36.1/-7.6dB, VAAPI-35.3/-6.6dB).
RESULT/VALIDATION/CLEANUP under artifacts/results/SETTINGS-005 retain exact
scope;87reviewed raw files retired recoverably, both orders/checklist536 updated.
User-requested follow-up: the same115/e0d85ea1 APK is now installed on exact
Pro29/AFTKRT/API30. Guarded update Success, all262 original preferences kept,
full installed55,049,687byte SHA256 match, normal foreground launch and empty
bounded crash-buffer observation pass. See results/SETTINGS-005/PRO_INSTALL.md.
This is deployment/startup evidence, not a Pro playback matrix.
No175/Windows installation or publication. Physical iPhone is not needed
for Web's label-only change; both host DOM engines pass25profile/control rows.

## Current2026-11-26 - FIXED-002 affected scope complete

Reported Pro seek502 independently reproduces VAAPI caption-header overflow,
not Android decoding or exhausted disk. Scoped metadata-only ccrepack correction
is installed by normal manager111501 on stock232, wrapper349452c7; Java/engines/
INI and20protected files are unchanged. Client115/92df378a is unchanged.
Per user direction, Non-Pro25/AFTMM passes11routes/33reported-source seeks plus
real remote FF. HLS HDMI verifies changing captions/motion/non-silent audio;
separate IJK HDMI verifies motion/audio without invented Exo counters or an
IJK caption claim. All210preferences/CC/power restored; final recording/UI/
client/provider0. Recovery5.596–12.623s includes observation overhead, not instant
seeking. Web native HLS preferred QSV; this correction covers mapped VAAPI,
not native Web VAAPI certification. No Pro/Windows physical PASS,175/Core/APK/
publication change. Checklist/order534 removes completed priority. Compact
artifacts/results/FIXED-002 RESULT/VALIDATION/SERVER/CLEANUP retain evidence;
60owned raw files retired recoverably. Source regression supports exact
--reported-source /var/media/tv/FacetheNation-66420956-0.ts and repeated
--seek-target-ms 153090 /419527 /30000; never clear this real file's history.

## Current2026-11-26 - FIXED-001 / SETTINGS-004 complete

User-requested Pro installation follow-up: the same qualified development115
APK is now installed on Pro29/AFTKRT/API30. Guarded update reported Success;
all249 original preferences matched immediately after installation. Independent
installed-byte/ZIP verification matched92df378a exactly and normal launcher
startup passed, retaining the Pro client ID, GSY player and selected Push
(`dynamic`). The app is open, disconnected, ready for the user's playback test.
This is installation/startup evidence, not a Pro playback matrix. No175 server,
plugin, publication or settings reset. See results/FIXED-001/PRO_INSTALL.md
under artifacts for the bounded observation and verification caveat.

Final development115/92df378a09b866087e456a9be0c5ee9cee2677089300269f81b514b499206f34
is installed on exact Non-Pro25/AFTMM/API25 against official stock232.
Clean66-task build3m31s, strict APK/signature,64JVM/42MCP/133host (1expected
skip), original entire audio AAR pins and all4packaged ARM audio JNI bytes pass.
18supported Fixed routes pass startup/Pause/Play/public30sseek and continued
output.16Exo/GSY rows retain strict A/V counters; IJK Stock/Copy use actual
native first-frame/FPS/clock/decoder plus reviewed post-seek HDMI motion/audio.
The full process's IJK Exo-counter oracle failure was corrected, not hidden
or called a playback fix. No replay of its16valid rows; no production change
after92df378a. IJK source telemetry remains UNKNOWN, separately from the
observed owned Copy producer; no fabricated datasource/counter fields.

Actual Source6 legacy Exo QSV Hardware Only and libx264 Software Only controls
pass with0PCE/player errors. Two explicit Transcode/HLS failures stop instead
of silently playing original Pull. Seven compatibility rows pass with
supported Server Default; demanding Hardware Only from an absent provider is
a correctly refused strict request, not a positive fallback test. Non-strict
Copy's injected startup failure still plays original Pull intentionally.
Inline Transport/Diagnostics/Recovery blue entries, Cancel-first confirmations,
focus/return and unchanged defaults/playback pass. HLS4M remains unchanged
when saving next-default3M; actual-frame-confirmed current2.8M continues video
and six-channel audio. All210preferences/CC/power restored, final recording/
UI/client and owned MIM sessions0. No Pro/175/Windows/publication changes.

Client public HLS extractors preserve actual AAC-LC/PCE before negative-time
preroll can be discarded. Playback-owned bounded stores survive extractor
rebuilds, never a new OPENURL. Original decoder libraries/native build recipes
are unchanged; experimental decoder forks were withdrawn and retired. Every
owned producer retains local origin0/explicit quality join. Audio errors
cannot quarantine healthy video; failed-before typed MIME classifier tests pass.

Runtime MIM-PROBE-001 fixes independently reproduced500ms TS discovery/
90kTBR/VAAPI error24 with a5s known-file-TS floor. Normal manager232
0.1.36.20261126.013741 loads Javaec96a781/wrappercc794701:99entries and all20
protected stock files match, INI/qualified engines unchanged.13production API
rows plus real VAAPI29.97/QSV59.94/software29.97 pass. Stock FFmpeg is legacy/
software-only; MIM Legacy Transcode is distinct. Stock-protocol Fixed alone
does not prove original executable routing; MIM-STOCK-001 stays user-deferred.

Compact results: artifacts/results/FIXED-001/RESULT.md, VALIDATION.json,
APK.json and CLEANUP*.json. Completed/corrected raw and obsolete staging moved
recoverably to workspace deleteme; three empty workspace directories remain
because deletion was refused by execution policy (exact paths in cleanup report).
One long-menu screenshot shows caption-label lag versus video burn; steady
HLS control advances captions normally. No timing cause/regression/fix is
claimed; retain only artifacts/active/SETTINGS-004/20261126-inline-live-observation.png
for that unproven observation. This scope is not all-format/caption-timing/
field-cadence/frame-exact-sync/vendor/Windows certification. No commit/release.

## Current2026-11-25 - SETTINGS-003 / DIAG-014 complete

Final development115 APK05697001ab4ca3a047ec31fd31ea1d5206bf308015f9fc6f4578a64ace2a285b
is installed on exact Non-Pro25/AFTMM against stock232. Clean66-task build,
strict APK/signature,40JVM/104host checks pass. Shared35-definition main/runtime
controls, four encoder policies, codec/Source audio/output applicability and
Cancel-first scoped reset pass. Software H.264/libx264, HLS Hardware Only/QSV,
HEVC/libx265 and actual owned text/JSON/export/status/native-Pull clearing pass.
All203original preferences/power/captions restored. No Pro/Windows/Core change.

Initial HEVC HDMI repeat49.783/frame1492 does not recur in no-post-start-UI or
menu-without-Android-screenshot comparisons; actual burned clocks advance.
Preserve the minimal original failure/comparison report: cause remains unproven,
not a claimed decoder fix. Producer TS decodes from segment starts; an invalid
input-side fast-seek caused earlier reference errors. Unchanged native regression
passes, so no speculative GOP change. Initial provider502 also remains unproven.

Normal-manager232 Java230424/wrapper are loaded; stock20/INI/engines unchanged.
User chooses preserving existing legacy clients. True per-client original-stock
routing stays deferred MIM-STOCK-001; TS-only MIM refuses MKV/DVD, and Source
audio requires negotiated provider support. No commit/push/release or broad
matrix replay. Both orders reviewed529; completed acceptance/specification is
in TASKS.md ledger and artifacts/results/SETTINGS-003/RESULT.md. Raw reviewed
successful/corrected runs retire recoverably; unresolved evidence stays active.

## Current2026-11-25 - SETTINGS-001/002 complete

Shared PlaybackSettingCatalog/typed binder and runtime panels implement the
approved gear hub with retained Video/Audio/Captions/diagnostic shortcuts.
Six startup headings remain; saved values survive upgrades. Runtime sections
are collapsible/light blue with focus restoration and explained availability.
Session changes remain session-only unless saved explicitly. Fixed next-
playback defaults do not change the active encoder; manual session bitrate
uses the existing owned MIM interface. Both Exo startup pages now use the same
typed PCM/passthrough choices. Restore applies saved values then clears any
override recreated by backend setters; it does not reset saved preferences.

Final development115 APK SHA256:
22763ef7df37f8bf2c2ca0979e260d022b749f318e71adc79843f8ce523c3f17.
Installed on exact Non-Pro25/AFTMM; normal66-task build3m38s,114host/19JVM/
124Linux MCP checks pass. Affected main/runtime/Pull/HLS/reset/recovery gates
pass across the documented candidate lineage. All189original preferences and
power/CC restored, zero recordings/UI/clients, no remaining MIM session after
HLS. Corrected harness-only IME/offset-oracle issues are not hidden as app fixes.
Caption offsets remain unavailable for ordinary CEA; supported text appearance
scope and diagnostic return are verified. No unrelated device/player replay.

Compact result: artifacts/results/SETTINGS-002/RESULT.md. Menu ownership and
durable test procedure: docs/PLAYBACK_SETTINGS.md and WORKFLOW.md. Editable
starred defaults: docs/SETTINGS_MENU_DEFAULTS.txt. OpenGL/Unified defaults On,
explicit values preserved; startup reset remains allowlisted/Cancel-first.
SETTINGS-001 history remains in its result/ledger. Both orders reviewed522.
Owned completed/corrected raw runs retire recoverably to root deleteme with a
cleanup inventory. No commit, push, release, server/plugin/Core update or Pro
install. Continue only independently authorized work, not completed settings.

## Current2026-11-25 — HLS-005 shared buffer controller

Development115 APKa913c66acb6b0a7fdd4a54db8d669eb2f1350fe343b0599d310ad95a014cbf04
is built and installed on verified Non-Pro25/AFTMM, preserving preferences.
Fixed (Adjusted) negotiates MIM buffer-only policy and startup min/max; ordinary
Fixed uses Maximum and dynamic still means Push. Missing capability holds
ordinary Fixed. Transfer timing is not a policy input. Focused Java/unit/source/
backend58/task-order518 and14focused contracts/11proxy tests pass. Physical controlled-
target gate013705Z passes Non-Pro Media3 responsive HLS/min1000/max4000,
MIM2000/2500 presented handoffs/clear/139prefs/power/zero sessions/idle restore.
Typed debug adaptive/minimum settings and explicit candidate byte witness
make this repeatable. Actual Direct Auto backend is VAAPI, not QSV-only in-place
qualification; no global backend setting changed. HLS-005's available automatic
Non-Pro/stock232 HLS scope is now complete: Media3/Legacy/GSY Media3/GSY Legacy
all pass4000→3000→3750 actual frame handoffs, healthy Maximum,42s seek/Pause/
Play/resumed A/V and139prefs/power/CC/zero-session cleanup. MIM Java023018/
8de98633 corrects two proven recovery defects (segment jitter and8s floor on
paced6s output); no APK/Core/native/burst change. Compact AUTOMATIC_TEST.md
records the non-repeatable GSY startup assertion and strict observed repeat;
do not call it a proven client bug/fix. Web's remaining parent gates continue.
MCP-ADAPT-TEST-001 adds bounded server-owned target override/clear so either
consumer can be tested through the same rate/frame-ACK path. No Pro install,
publication or original ISSUE004 trigger-fix claim. Canonical older42c APK is
retained separately; do not equate it with this newly installed candidate.

## Current2026-11-24 - ISSUE-004 client recovery / Non-Pro qualification

User authorizes fixing issue4 and testing exact Non-Pro25/AFTMM, not publishing
or closing/commenting on the issue. Retain the original diagnostic ZIP under
artifacts/active/ISSUE-004; INVESTIGATION.json records its verified checksums
and the distinct, unproven initial audio timestamp trigger. Client factories
retain only a validated MPEG format during bounded fatal recovery. Non-Pro's
first injected Legacy error restores A/V but exposes decoder-clock zero reset;
that trial is NOT full acceptance. PushRecoveryClock now retains observed
decoder epochs within the same stream, resets on real FLUSH/OPENURL, preserves
stock file-offset ownership and clears pending CEA text. No Core/plugin change.
Final APK0.5.115/42c7e03177249c074de821c36a160c089904f3968979800ae1b50a75e5500b86
is installed only on Non-Pro25 and becomes the canonical development APK.
All four Exo Push delegates pass playing/paused fault recovery, clock, actual
in-buffer seek without FLUSH, subsequent stock seek and pause/resume. Cached
targets translate to the new decoder epoch. Unchanged Legacy/Media3 Pull rows
pass on eacff2fa and carry forward by impact, not a repeat matrix.33 JVM/136
source/83 Linux ADB tests, package/source/build gates pass.139 preferences and
power settings are restored and the selected test client is exited. Task514
closes only the bounded recovery repair; GitHub issue4 remains open with no
comment/release. Compact RESULT.* retains scope, first-trial corrections and
retired raw references. Original ZIP stays active for the unproven field trigger.

## Current2026-11-24 - Windows185 / HLS-004

User corrected Windows account expiry; saved SSH works unchanged. Stock185
manager now loads FFmpeg0.1.35/MIM0.4.20/MCP0.1.22/Web3.3.0 development. Stock
Sage.jar and37 protected files plus the authoritative INI remain unchanged.
Client HLS-004 releases late stale reservation replies outside the generation
lock. Failed-before race test and46 focused JVM tests pass. Canonical signed
APK0.5.115 SHA2569046f04e09f6b8df05a460dad48d22d51915d2ee1bab4d168171b9dbecb78843
is installed only on Non-Pro25/AFTMM. Four supported HLS delegates pass actual
Windows startup/seek/pause/cleanup; Media3 repeated seeks/captions/decoderEOF
pass without the old409 retained-producer state. Other Windows Fixed/Direct/
DVD and stock terminal-pause evidence remain in MIM-WIN-001. Growing HLS,
Copy, Direct Transcode and classic Fixed controls also pass their scoped
rows. Original136 device preferences and awake lease are now restored.
HLS-004 is ledger-complete at checklist512; parent MIM-WIN-001 continues only
Web consumer/final server checks. Windows Portmaster crash is an independently
diagnosed host caveat, not a claimed client/GPU fix.
No unrelated Linux/phone matrix replay or publication; historical291eee40
paragraphs below remain their original Linux evidence, not the installed APK.

## Current2026-11-24 — HLS-001/002/003 qualified Non-Pro scope

MIM-QSV-001 follow-up: ordinary Fixed failure was independently reproduced
inside Intel's asynchronous H.264 encoder worker with no client. Owning runtime
0.4.17/FFmpeg0.1.32 fixes it with a caption-safe one-frame system-memory queue;
no APK/playback code changed. Same installed APK291eee40, Media3/Legacy Exo,
Non-Pro25/stock232 pass sustained42s/repeated10s/70s/tail seeks, pause/resume,
actual EOF/no replay/idle cleanup and readable updating HDMI captions.
The extended test checks seek trace before EOF retires it and synchronizes
HDMI by a scoped ready marker. See sibling runtime MIM-QSV-001 RESULT.md.
Old forced-classic-QSV rc139 wording below is superseded only in this scope.

User now authorizes full affected Non-Pro and Web testing, superseding the
earlier physical HLS-001/002 skip. Non-Pro192.168.10.25:5555 AFTMM/mantis/API25
authorized after user debugging toggle; adb_allowed_connection_time0 verified.
Latest signed isolated debug APK291eee400eed5f949b69cd374703f4d641ebc9a6e7881335d3c96d4d512b2026
installs successfully/settings kept. All four supported responsive HLS delegates
pass startup, production quality,42s seek, pause/resume and cleanup; Media3
actual decoderEOF/no replay and reviewed GSY live HDMI captions pass.
Explicit default-off in-place QSV preference, shared settings diagnostic
start/status, equivalent measured bandwidth/reserve policy and ambiguous-result
hold pass focused JVM/source/build/package gates. Actual in-place reduction
passes all four supported delegates; Media3/legacy controlled-body adaptation
passes4000→2200→2750 without player/source replacement. Passive diagnostics now
select the active advisor, not stale handoff counters; policy unchanged.
Stock232 now has provider0.1.32/MIM0.4.17/MCP22 and Web124.1. Earlier synthetic
settings test PASS measured6091.888/2016.281/2473.861kbps/same QSV/clean60fps.
Web Chromium/WebKit production-policy output/GPU/PID proof passes. Original
Auto backend/sitefalse restored; missing-provider native Fixed retest passes.
Temporary forced classic-QSV fallback hit rc139 on the earlier wrapper, not
an HLS regression; MIM-QSV-001 now qualifies the bounded correction above.
Settings/power/CC restored per run.
Detailed results/limits and bounded outcomes in artifacts/results/HLS-001/002/003.
Physical WAN/Windows/NVENC/IJK HLS Transcode are not certified. Dynamic=Push.
No broad unrelated matrix,3h test, publication or175/Windows modification.

## Historical revision506: implementation-only evidence (superseded above)

HLS-002 transfers applicable Web startup work through optional negotiated
FFmpeg0.1.28/MIM0.4.15. New provider required for responsive1s/QSV IDR/6s
completed-only burst/steady pacing/20ms bounded readiness; missing capability
retains legacy HLS. Native Media3/legacy/GSY delegates cap startup reserve250ms
and explicitly start at representation0 unless an existing quality join is
pending. No guessed stock clock, browser/MCP dependency or Push/Pull change.
Production diagnostic reports now identify accepted HLS profile as well.
60 JVM/105 host tests, provider/runtime regressions, both wrappers/unchanged4
engines and candidate packages PASS. Final APK build1m27s/inspection PASS:
5ec67725e80dae3ea45c5b7bd272d41fb87ba0b3f81dc09276a32737c4fda0a3,
source/dev/android-tv/build/outputs/apk/debug/android-tv-debug.apk. Existing
artifacts/firetv installed baseline retained. Plugin JAR7a4b4443 and both local
runtime packages are NOT installed/published; no server/Core/INI mutation.
Actual local CPU first segment2525→472ms is not a GPU/device/WAN result.
Physical tests remain SKIPPED by user direction; IJK Transcode remains safely
unavailable, adaptive bitrate/resolution/budget policy unchanged. Both task
orders506 reviewed; detailed parity and future focused physical command in
artifacts/results/HLS-002/RESULT.md. Do not claim all Web fixes copied verbatim.

## Revision504: explicit HLS/adaptive implementation/build complete

User requests Android's equivalent to Web HLS/adaptive encoding. The existing
Direct producer already returns HLS; the new `mim_direct/mode=hls` preference
maps to its transcode wire contract after exact scoped HLS negotiation. Fixed
remains the stock connection mode; Push (`dynamic`) and Pull are unchanged.
Adaptive quality remains separately opt-in and bitrate-only. Reuse existing
owner/candidate/first-frame handoff and fallback, not a second implementation.
No Core, server plugin or Web plugin change, release or publication.57 focused
JVM/69 host checks, source validation, final APK build1m41s and debug package/
signature inspection PASS. APK8055560a745cf6e0331875243d49a822d2bf8ad94e65c9d8d77148043df7ece5
is source/dev/android-tv/build/outputs/apk/debug/android-tv-debug.apk. Existing
artifacts/firetv canonical installed baseline is not replaced. Before future
physical tests, use the normal build/package workflow and guarded installer;
the extended quality gate accepts --hls and HLS-001 output scope, validates
actual ownership and preserves existing settings/activity/producer cleanup.
User explicitly chose no device testing after Non-Pro25 ADB offline; physical
selector/adaptation/seek/stop SKIPPED, not certified by prior Direct results.
Read-only stock232 capability confirms HLS/handoff/recovery1,0sessions. No
device install or server mutation; preserve preceding502 qualified baseline.
Both orders504 reviewed. Compact results/HLS-001/RESULT.md and APK.json.

## Revision502: debug health baseline qualified on exact Non-Pro/stock232

2026-11-18 GATE-001 is ledger-complete. Build2m48s and guarded update Success;
installed APK binary stream matches9364be195f6cef4808db77fee95878a5c6a35d40a409a16a98216fa6dbb29b49.
Actual142551Z classic Fixed/Direct-off/Media3 hardware FF/REW/pause recover
in5022/5051/5052ms with78/68/126new frames and sustained A/V; crash-negative.
136prefs and power7/2147483647restored, final stock2320UI/recordings/clients;
20stock/INI/engines/wrapper/JAR hashes pass. No Pro/player/Core/publication
change. Both orders502 return to remaining Web native-iPhone still/teardown
and separate physical remote rows. Exact before/after in results/GATE-001.

## Revision501: GATE-001 required debug-only health baseline correction

2026-11-18 Non-Pro25/stock232 MIM-STDIN-001 classic Fixed gate: actual VAAPI
H.264/video+audio starts and later sustained seek output passes, but immediate
post-command counter=-1 makes every debug video-progress comparison false.
Before FF415→post-1→final718 and REW857→post-1→final694 both report30s timeout;
fresh eventual health succeeds. Corrected debug probe uses last valid real
counter when post is unavailable, preserving decoder-reset/READY/audio/surface/
error and second sustained-output requirements. Six compiled pure-method
before/after/negative cases pass; build/install/physical rerun remains pending.
No production player/decoder/clock/default/server/Core/INI change. Candidate
115 source version unchanged (unreleased); exact APK hash must be reverified.
Both order reviews501 put focused correction first; no full matrix/publication.

## Revision500: shared browser batch finished; no Android runtime change

Web050..055 implementation/affected host-browser acceptance is complete on
stock232 normal manager042532/web055.5. Actual measured network down/up and
six negatives retain earlier proof; Chrome043331Z/WebKit043448Z each pass17
DVD rows with settled caption-after-seek frames/restoration/native fallback.
Web-only Time Scroll/menu-state/SPU corrections do not change Android's typed
commands, native clock or player.003/005 available Linux scope remains complete,
APK115/8f unchanged. Both orders500 move to user-owned iPhone HDMI, distinct
002 physical remote and independent historical work. Do not replay completed
matrices or claim full physical WAN/Windows/all-disc parity. See Web compact
055 acceptance and docs/IPHONE_HDMI_ACCEPTANCE.md; no publication this turn.

## Revision499: available source previews/shared audit closed

EXPERIENCE-003 five Non-Pro/Linux preview scopes plus both Web consumers are
qualified; EXPERIENCE-005043..055 audit records transferred implementations,
measured existing behavior and incompatible boundaries. Direct source0/42s
first segments independently decode/full VAAPI GPU in2219/2437ms; this is not
Direct QSV or a new player-presentation claim. See owning RESULTS and ledger.
No new Android runtime/device mutation; APK115/8f remains installed. Web-only
Time Scroll10/SageMC hint corrections do not change Android's existing typed
SageCommand.TIME_SCROLL10 or fullscreen/popup guard. Web title-SPU timing
correction continues before the user-owned physical iPhone handoff.002 physical
WAN stays distinct; no blanket matrix replay or publication.

## Revision496: Non-Pro/Linux previews and affected Web browser batch pass

Web013345 actual stock232 Chrome153/WebKit batch is now COMPLETE to scoped
compact reports. User-owned iPhone HDMI acceptance is next; no phone control,
blanket re-run or physical WAN/Windows claim. Android runtime8f is unchanged
from its five preview rows; remaining005/002 remote scope remains distinct.

Same installed115/8f3e6c05 passes Media3, legacy Exo, Copy, GSY/Media3 and
native-off optional-preview coexistence/fallback/seek-custody gates.53 focused
JVM and65 source contracts PASS.136prefs/CC/power restore, independent final
0activity/Direct; no stock or shared-engine changes. Compact EXPERIENCE-003
PROGRESS records timestamps and corrected harness assumptions. Remaining Web
Chromium/WebKit gates come before the user's iPhone HDMI testing; no physical
phone/WAN/Windows or all-device claim. Older494 first-row status is historical.

## Revision494: optional previews integrated; affected device checks underway

Installed Non-Pro25 APK115 SHA256
8f3e6c05c4a217839717d7cff9964bb165cda912c79bde694c837096859f4534,
normal3m04 build and guarded actual Success. Nine focused preview custody/HTTP
tests22355 PASS. Stock232 stays FFmpeg24/Web170738, Core/engines unchanged.
Production Video->Source previews uses one finite optional read-only JPEG
request, no timers/polling or second playback stream. The dialog keeps its
opaque source custody; a seek/quality/source replacement cannot reuse it.
192x108 dimensions are checked before bitmap allocation; dismissal retires
the client image. Missing support hides only this tool, not normal controls.
Previews are optional navigation aids, NOT required for faster startup/seek
or network adaptation. Existing SageTV Time Scroll/Comskip/chapters still own
playback; no local MIM seek that could desynchronize stock Core was added.

Actual004915Z Media3 on Non-Pro25/stock232 PASS: preview10s->20s while actual
A/V continues with one playback producer, public42s seek invalidates the old
dialog, reopen gets50s preview (reviewed burn50.050s), captions and playback
continue with pendingfalse.136prefs/CC/power restored; independent final
1794790321188ms UTC0recordings/UI/NetworkClients/Direct.004653Z failure was
test-only uppercase button/heading lookup, corrected before successful rerun.
Legacy fast-caption, Copy/native-off/delegate affected checks remain active;
parent003/002/005 and the shared Web/phone/WAN acceptance are NOT all complete.
Windows deferred, no publication/175/185/Pro change. Continue authorized work.

## Revision491: cache Linux complete; shared contract/diagnostic scope complete

Stock232 now manager23 JAR879c0900, normal install/restart after fresh guard
1794785242747ms UTC0activity;20stock/INI/engines unchanged. REMOTE-002 real
232821Z cache miss/hit/clamp/zero API rows and Non-Pro Media3232910Z/legacy
233115Z actual42s output/pendingfalse/pause/resume/source traces/readable
42/44/46s captions at burned46.813s PASS.136prefs/CC/power restored; final
1794785475627/1794785593048ms UTC0activity/Direct. APK remains115c90 unchanged.
Settled fast recovery captions now PASS on GSY/Media3230959Z/legacy231349Z:
actual4000->2800->3500,42s/5s/pause; cues24/24.5 and23.5/24/24.5 at burned
25.092/25.058s. No repeated network matrix for metadata-only change.
EXPERIENCE-001's bounded diagnostic/unknown-time scope and004's shared optional
contracts are complete to recorded tests; FFmpeg docs/DIRECT_SESSION_CONTRACT.md
is authoritative. Parents002/003/005 remain for preview/remote/other acceptance;
no all-player presentation-PTS, automatic resolution or whole-plugin-uninstall
claim. Continue remaining work, not another provider checkpoint stop.

## Revision490 current: negative/fallback gates PASS; settled captions active

Current c90/stock232 manager22: pending two-producer seek42s and STOP cancel
without late resurrection; prepare503 and exact candidate-media503 retain or
restore real advancing original A/V (Media3 and legacy). Missing capability
API225821Z, native Fixed-Off230205Z and actual Copy230356Z complete playback,
seek and pause/resume, with136prefs/CC/power restored and independent final
zero activity/Direct. Missing API is not a whole-plugin uninstall claim.
For basic Fixed, existing dev_server_seek_time correctly verifies the owned
server-file-relative42s plus new FLUSH and A/V; decoder clock is a separate
zero-based transcode epoch. No client offset, fake trace time or replay added.
Workflow guards now document that distinction. Settled GSY/Media3 and legacy
500ms-caption follow-up runs before manager23 duration-cache deployment.
Candidate23 source/tests/packages pass, runtime remains22 until fresh idle
guard/normal manager installation. No new APK sincec90 or release/Core change.

Installed115 APKc90a219380cfa813640ccc6bc6ff1b15c5dc5d1fc5c05128974c61126acbdcfa
on exact Non-Pro25 after normal2m50s build/actual Success. Provider22 manager-
loaded on stock232, JAR4280236b.11API/synthetic ACK and independent exact-child
VAAPI decode/filter/encode overlap PASS;20stock hashes/INI/engines unchanged.
No175/185/Pro/Core changes, no publication. Web170738 remains unchanged.

Source/client changes: saved Fixed initial bitrate/ceiling, gradual recovery,
current replacement-frame completion of its own Direct seek, bounded idempotent
publication GET retries, fresh1s real-time reserve, and known-length HLS-body
completion even without read(-1). New observation string exports closed numeric
samples/estimated kbps/low/high/reserve from existing opted-in callbacks only.
52JVM/58backend/6quality tests pass for current source; previous39MCP health
and4proxy/3network-safety checks pass. SOURCE Base pin23e6f24b is in BOTH guards
after bounded review.8fc real
204833Z run receives7samples/~2420kbps but low0 while continuously buffering
(live playbackState2 witness, final media19.804s/not playing). The timestamp
alone expires after10s. c71 kept current state but210408Z still had6samples/
2425kbps/low0: EOF can coincide with READY, and slow full transfers exceed the
old10s history gap. Source now stamps buffering transitions before each open,
retains any in-transfer stall after READY, and preserves low evidence up to30s
between completed reads (upshift stability still10s). Sustained measured-down
preparation uses current position; healthy/manual retains5s lead. No polling,
synthetic frame or new producer limit.7b3 historical213019Z measured4000->1500
rendered commit/advancing A/V PASS. Two-second fixed post-frame check corrected
to bounded actual playback after fast network restore;42s public position is
acceptance, not new output, so gate now awaits actual frames/pending completion.
213454Z7b3 also passes actual42s output/pendingfalse and pause/resume. Recovery
stalls under the external forwarder, NOT established production evidence:
214622Z HTTP1.0 proxy healthy control advances3465ms/14713ms without polling;
215042Z NATIVE c90 control advances13537ms/14763ms. Isolated origin publishes
2s every2s/target3. Existing proxy now preserves known-length HTTP1.1 reuse;
215628Z c90 healthy comparison advances13583ms/14921ms,16TS/18,496,768bytes,
fast headers/body and complete cleanup/stock20. No recovery-threshold weakening.
c90 seekSource retains cooldown/attempts across verified same-source seeks.
52JVM/58backend/6quality/39MCP/6proxy/3network-scope checks PASS, plus7focused
core trace/lifecycle tests.215855Z c90 Media3 full measured4000->1800->2250,
actual current frame commits,42s output/pendingfalse and pause/resume PASS.
Reviewed recovery screenshot burn99.433s/readable captions98/98.5/99s; no HDMI/
audible-sync claim.66TS/52,932,748bytes; all136prefs/CC/power restored, listener
retired/qdisc unchanged/20stock hashes, independent1794780169087ms UTC0activity
and0Direct.220349Z legacy measured4000->2000->2500 functional PASS, first-frame
caption capture not settled proof.221218Z GSY/Media3 and221916Z GSY/legacy pass
manual4000->2800->3500/actual42s and5s seek/pause/recovery plus production web
diagnostic traces. Exact requested/local/prepared positions and source generation
are proven; displayed/stock-UI times correctly unknown. Reader's underscore
enum-name refusal corrected, not a production defect. Settled GSY/legacy22s
caption at23.957s readable; GSY/Media3 and fast legacy need settled follow-up.
222354Z prepare503 physical PASS: retained4000 original/advancing A/V/1producer,
settings/power/CC restore and final0activity/0Direct/stock20. Current Media3
candidate-media503 run is active via owned reverse forwarder. Continue exact
candidate rollback, pending seek/STOP, older/unavailable capability/native/Copy,
settled captions and remaining shared tasks; no checkpoint stop. Local checks:
52JVM+7core,58backend/7quality/6trace/39MCP/10proxy/3scope PASS. No new APK sincec90.

Current physical run uses scripts/direct_network_reverse_gate.py: existing
Unraid Python executes only inside verified232 NETWORK namespace, temporary
source-filtered31911->127.0.0.1:31910 forwarder, no files/packages/modules/
qdisc/device-global-proxy changes. Existing MCP/public APIs and production
Automatic quality UI provide stimulus. Port preference/136prefs/CC/power restore
in finally; proxy stdin stop/420s expiry and exact listener/stock/qdisc checks.
Known kernel prio scheduler is unavailable: do NOT load host modules or retry
the unused tc path. Windows global proxy was ignored by FireOS (zero requests,
original setting restored), NOT an Android adaptation failure.

Previous203108Z real reverse-shaping run proves11TS bodies/12,686,040bytes,
9,142,992 at2400kbps, but no automatic change. Listener retired, qdisc unchanged,
stock20 verified,136prefs/CC/power restored. Known-length completion gap is now
corrected/instrumented in8fc, which observes actual constrained samples but
exposes the sustained-buffering defect above. No measured network PASS yet.
Keep unique failure evidence until actual correction proof.
195735Z8609 scoped Media3 downshift/seek/pause passes with seekPending=false;
publication retry and full recovery still need current-build physical proof.

Continue measured down/up/failure/supersession/fallback and affected backend
gates, then remaining shared experience batch. No provider checkpoint stop;
do not replay unrelated completed matrices or claim real cellular/VPN/iPhone
acceptance from shaped LAN. Historical exact builds/results follow below and
in results/EXPERIENCE-002/PROGRESS.md/TASKS ledger, not current instructions.

## Revision478: completed-file stream swap qualified on four affected backends

115 APK82ceb4ef remains installed Non-Pro25; stock232 manager21 JAR432cdb12.
Media3184908Z/legacy185137Z/GSY-Media3185407Z/GSY-legacy185911Z each pass actual
renderer6000->4200 handoff, independently correct burned content/readable CEA,
42s seek retaining quality and pause/resume. No injected ACK/WAN claim. Previous
client real-time readiness and provider stale writer-hint defects corrected.
32JVM/58backend/5quality/39MCP tests, build/guarded install pass. All136prefs/
CC/power restored; final1794769295674ms UTC0activity/encoders,20stock hashes.
INI/engines unchanged. No175/185/Pro or publication. Results/EXPERIENCE-002/
PROGRESS.md has exact before/after/scopes; raw corrected evidence retired.

Both orders478 now continue remaining failure/supersession/fallback, measured
default-off WAN/two-way quality/shared contracts and approved batch, not another
replay of these four completed rows. Real/unknown writers preserve follow and
refuse new unqualified adaptive handoff. Do not mark parent EXPERIENCE-002 or
full batch complete from this scoped result. Earlier checkpoints historical.

## Revision477: preroll corrected; independent content exposes stale active hint

Installed115 APK82ceb4efd596de281d35cf18a732bad054a7832e37cf649a08871c3154d988dd.
32JVM/58backend/4quality/39MCP checks PASS. Media3/legacy/GSY-Media3 production
menu actual-frame handoff6000->4200, reported42s seek/pause pass, but picture
shows near zero. Do NOT count reported clock/counters as content acceptance.
Canonical source independently confirmed. Isolated provider42s start: active
false ->42.042s burned picture, active true ->0. Client timeshifted flag cannot
establish server writer truth. Existing owning plugin candidate21 uses public
IsFileCurrentlyRecording false to correct stale active hint, preserves unknown/
real writer follow and refuses unqualified new growing-source handoff. Build/
normal manager deployment and actual burned picture/caption/device gates next.
Both orders477 updated; no Core/INI/engine/175/185/Pro changes or publication.
136settings/CC/power restored. Compact results/EXPERIENCE-002/PROGRESS.md and
active raw preserve unresolved evidence. Earlier checkpoints are historical.

## Revision476: stock232 provider20 loaded; fix Android real-time preroll

Normal-manager FFmpeg20 is loaded with qualitySeekRevision1; seven real API
lineage rows pass (synthetic ACK, not rendered proof), protected stock20/INI/
engines unchanged. Android115 built/installed on exact Non-Pro25; diagnostics
APK SHA25622cb46784f3bd6d862cd9c8a7a9463b2726c422b2f281f6f2ec6b984c1fe0816.
31 focused JVM/58 backend/4 quality source checks pass. Production-menu gate
181348Z reproduces published_reserve_IOException, retaining original6000kbps
advancing playback. All136 preferences/power restored; raw active EXPERIENCE-
002 evidence remains while unresolved. This is NOT a successful handoff.

Client correction in progress: Direct uses -re; a candidate starting at old
current position cannot catch its advancing clock plus reserve. Prepare five
seconds ahead, preserve old playback through that interval, attach only once
actual old position reaches candidate start and published media covers join.
Keep exact first-frame ACK/timeout/seek lineage guards. Build/install and repeat
affected Non-Pro Media3/legacy/GSY/caption/control/fallback rows; no Core change,
175/185/Pro mutation or publication. Both orders476 continue this consumer fix,
not the completed provider dependency. Earlier checkpoints are historical.

## Revision475: continue consumer/atomic seek qualification

Web manager170738 now passes real host-WebKit1000->700->900 after actual60s
cooldown, CEA/full QSV/frame ACK/settings preservation and exact abort restore;
51 Java handoff/10 options/13 policy/47 playback/four viewport rows pass.
Android115 source adds Direct quality helper, manual Video->Direct quality
action and default-off measured reductions through Media3/legacy/GSY delegates.
Read samples require closed-segment EOF and exclude first read/HTTP discovery/
consumer gaps; source clock is held only during decoder rebind until exact
current renderer proof. Lost commit replies use the explicitly idempotent
lineage contract; ambiguous outcomes never blindly restore a retired producer.
Focused JVM/compile/source gates are running; NO APK/install/physical claim.

NEXT required owning-provider seam: when a native seek races quality commit,
client cannot atomically know whether old or candidate token is current. Old
restart can be404 after commit; candidate restart is409 before commit. Do not
guess/replay ordered seeks or wait on Android UI. Add optional atomic Direct
quality seek resolution in the existing provider, negotiate it, then install/
qualify consumer on Non-Pro25/stock232. Stock Core remains untouched; plugin
manager19 is currently loaded. Both orders475 updated. Continue, do not stop at
this dependency checkpoint.175/185/Pro untouched; no publication.

## Revision474: Web handoff verified; continue Android integration

Web manager163819 real host-WebKit700kbps switch now uses actual presented
frame ACK with CEA/full QSV; explicit abort restores original playlist/source
position/CEA.46 Java lifecycle/47 playback/26 native seek/9 state/11 policy
checks pass. This supersedes prior Web144638 strict-policy status, not Android
acceptance. FFmpeg19 optional Direct provider already loaded; Android115
consumer/physical Non-Pro gates and two-way policy remain open. No Android
runtime/175/185/Pro mutation or publication. Both orders474 reconciled; Web
results/WEB-052/PROGRESS.md records exact installed/local metadata hashes and
corrected test oracles. Continue work, not a terminal provider checkpoint.

## Revision473: bounded handoff provider ready; consumers still open

Manager19 is now loaded on stock232. Handoff1 five production API rows PASS
with explicitly SYNTHETIC client presented acknowledgement, not renderer/caption
proof. Complete service/HTTP suite and deterministic package/normal-manager
gates pass;20 stock hashes/shared INI/engines unchanged, final0activity/encoders.
Both orders473/validator reconcile completed provider prerequisite with actual
client presentation/shared-contract and Non-Pro gates still open. No new APK,
Android runtime change, public release or175/185/Pro mutation.

User permits a temporary second stream for a producer-managed switch, not a
permanent rendition ladder. New FFmpeg candidate19 prepares/commits on exact
presentation/aborts/expires; this supersedes prior strict break-before-make
policy. Installed18 gates below remain proof only of revision1. Qualify new
provider contract before EXPERIENCE-002 consumer/device acceptance; both orders
472/validator updated. Placeshifter source uses videorateadapt on one encoder;
MIM compatibility exists, but actual output-rate/GPU support remains to prove.
No new Android runtime edits or APK installation at this checkpoint.

Normal manager18/Extension29 are now loaded on stock232. Actual Direct quality
revision1/seven production API rows pass, including VAAPI hardware decode/encode
and6000->1000kbps, retained handoff media, cooldown/Copy/stale refusal, adapted
quality retained on seek and teardown. Web144638 real host-WebKit captioned
single-encoder quality passes; optional browser DVD six scoped profile/menu/
button/restored-native-fallback rows pass. No Android consumer/physical-caption
pass follows from those server/browser tests. Candidate115 trace source remains
unpackaged/uninstalled; Non-Pro25 AFTMM ADB readiness verified, no Pro mutation.
Both orders471 replace completed provider-install steps with remaining client/
contract/device acceptance. No default/keys/Core/INI changes or publication.

## Revision470: single-encoder requirement / local115 implementation

User rejects simultaneous quality renditions for network adaptation. Keep one
effective encoder/output; quality changes stop/confirm the old producer before
starting a replacement and may briefly interrupt playback. Shared FFmpeg18
revision1 currently supports bounded downshift only; upward ramping and Android
quality consumer/physical gates remain open. Do not claim seamless/two-way ABR.

Source candidate115 adds a bounded64-entry PlaybackExperienceTrace through
existing Base/GSY lifecycle and first-frame callbacks, included only in
on-demand diagnostics. Requested/local-accepted/Direct-producer-ready stages
are distinct; unattributed renderer callback is NOT an exact presented target.
Focused trace/controller JVM tests and android-shared Java compile PASS.
No packaged115 APK, install or new physical device claim. Installed client
remains114 development23/code2101141; preserved defaults/keys/stock servers.
Both suggested orders reviewed470; shared provider installation/qualification
precedes Android quality consumption and affected-only final device rows.

## Revision469: approved shared Web/Android experience work

Cross-client source audit now confirms Android MIM Direct actually consumes
HLS-MPEGTS through MimDirectSessionClient and Media3/legacy HTTP datasources;
it must NOT be grouped with continuous TS when evaluating043/044 keyframe/
segment improvements. Existing MIM completed-file probe cache already bypasses
active files; Android STARTUP-001 remains valid evidence against reducing
default player buffers. Existing Direct API has no bitrate-reduction contract.
Web docs/SHARED_PLAYBACK_EXPERIENCE.md records the complete043..055 applicability
and owning boundaries; shared provider contracts precede Android consumers.
No new Android runtime/build/installation or physical pass at this checkpoint.

User requests useful Android counterparts to Web050..055 and reusable plugin
work. Active EXPERIENCE-004 contracts ->001 bounded seek-phase diagnostics ->
002 supported Fixed quality ->003 previews/markers. FFmpeg/MIM owns media
services; optional Client Extension owns existing DVD/state interfaces. Never
require Web Client or MCP for Android playback; preserve native fallback,
stock Core, keys/preferences and existing clocks. No runtime Android changes,
new physical pass or release at task-addition checkpoint. Current Web work
implements source-owned state/local timeline first. Both orders469 reviewed.
Latest clarification expands reuse to all applicable Web043..055 transcoding/
remote startup/seek/reconnect/quality/caption/diagnostic work, tracked005 with
004 contracts before consumers001..003. Prove equivalence for continuous TS/
Push/Pull; browser HLS segment policy is not an automatic Android improvement.

## Revision467: STARTUP-001 startup evaluation COMPLETE

Non-Pro25/AFTMM25, stock232, existing0.5.114-DEV-DEBUG/code2101141; no new APK
or production Android change.8 actual rendered-A/V rows: Media3 Push/Pull/owned
Transcode repeats,250ms Pull trial and independent legacy Push PASS. Existing
callback ring resolves slow host-snapshot ambiguity: OPENURL-to-first_video_frame
1339ms Push,2663ms normal Pull,2691ms250ms trial. Keep500ms startup/1000ms
rebuffer/reserve: no demonstrated gain warrants cutting defaults. No audible/
HDMI/new all-device matrix claim. Broad helper14..17s includes prompt/fullscreen
handling; never call that exact player startup. Matrix activation now compares
persisted dynamic correctly as Push;32 affected tests PASS. Direct in-container
Python needs SAGETV_MCP_CONFIG/PYTHONPATH/workspace/aliases together; documented.
Each owned run restores136 preferences/lease once in finally, app stopped,
lease independently inactive/original7/2147483647. Synthetic bookmark cleared.
Web044..047 own producer/cache/readiness/RAM work; normal manager021832 installed
on unchanged stock232. Final20 stock hashes/no encoders/UIs/recordings pass.
Results/STARTUP-001/RESULT.md retains measurements/scope; resolved raw retires to
root deleteme. Both orders467 reviewed; no175/185/Pro/Core/restart/commit/release.

## Revision465: Linux integration and exact restoration COMPLETE

Non-Pro25 has development23 APK358835679565b8832d306f4a0120c06432fbb75b2ec7e87b810ec616bec92b2b.
STOCKSTATE-001 complete: on-demand state only, exact player/load guards and
safe unavailable handling, no clock substitution. STOCKDVD-003 Native/Copy/
full_gpu controls, paused resume, natural end and menu/back gates pass with
actual manager Extension28/MCP19 on unchanged stock232.154 affected source
checks,6 JVM cases/build/strict1151-entry APK and reviewed preflight checks pass.
Extension artifacts/results/VCE-022/RESULT.md retains exact physical evidence.

User debugging toggle recovered existing ADB identity. Exact136 preferences
restored ONCE, owned test bookmark cleared, hooks blank/nine options original,
app exited/force-stopped with no PID. Automated awake lease ended ONCE and
subsequent status inactive/original7/2147483647. No borrowed state remains.
Final02:43:44UTC0recordings/UIs/clients/full protected manifest/canonical fixture
hash/no child PASS. Root/Android orders465 remove completed Linux integration;
STOCKSTATE-001/STOCKDVD-003 closed in ledger. Windows deferred; no175/Pro/Core
changes, commit or publication. Do not restore completed checkpoints again or
replay passed matrices; new tests take fresh checkpoints. Current APK/inspection/
packages, canonical fixtures/settings/identity stay; completed raw/helpers retire
recoverably per CLEANUP_REPORT. Extension compact VCE-022 result retains details.

## Revision462 / additional stock-plugin mitigations complete (2026-11-10)

Same development20 APK on Non-Pro25; no Android production code change. Actual
stock232 manager Extension25/MCP17 now qualifies optional state provider, explicit
owned DVD Native/Copy/full_gpu start/save/resume/clear and reviewed imported
metadata; artwork audit preserves existing container/Java route. Current Android
does not automatically consume the new state API or change its clock policy.
All136prefs restored once, hooks/options/metadata restored, own bookmark cleared/
app exited. Actual power7/2147483647 with no active lease, final0activity/
protected hashes/no child. Windows185 deferred, no175/Pro/publication. Extension
artifacts/results/VCE-018..021 and docs/STOCK_MITIGATIONS.md are authoritative.
Both execution orders462 reviewed; no unrelated full matrix replay.

## Revision460 / Linux stock migration complete (2026-11-10)

Supersedes active checkpoints below. Non-Pro25 installed development20 APK
2705b95f8a9a5845e15b2d4fee7e49171f648563004ff9c78fb7824baba164b9.
Stock232 manager Extension0.1.22/MCP0.1.14/FFmpeg0.1.17; Core/native/original
FFmpeg and MIM0.4.12 unchanged. Public-API CC relay needs no player hook or
FastLoad change. Current-load custody, ICU, language, DVB/Subtitles priority,
stale setup and GSY delegate corrections pass affected gates. Actual Direct
Copy DVB and native IJK stock Teletext have HDMI evidence; unavailable IJK DVB
and DVD engine/format limits remain explicit, not invented passes.

Extension VCE-017 adds explicit preview startup and corrects early CELL metadata
discarding visible title duration. Linux compact VCE-015/016/017 reports and
functional inventory are authoritative. All136prefs restored once, both hooks
blank/all optional server settings false/native, CC Off, Standards enabled.
Own app exited; power lease inactive/original7/2147483647, final0activity/
protected hashes/no child. No borrowed state remains; no175/Pro/185 or publish.
Windows and original175/Pro TS field confirmation are deferred. Both orders460
remove finished Linux work, not unrelated completed matrices. Independent MCP
Time Scroll commissioning is still unqualified. Retain final20 APK/inspection
for deferred platform work; retire obsolete completed raw data recoverably.

## Revision459 / VCE-015/016/017 ACTIVE (2026-11-10)

Non-Pro25 actual installed development20 APK
2705b95f8a9a5845e15b2d4fee7e49171f648563004ff9c78fb7824baba164b9.
Stock232 manager-loaded Extension19/MCP13/FFmpeg17/Core hashes unchanged;
Extension20/MCP14 are now pending manager updates for VCE-017 preview-skip.
Caption bridge reads public desired STV CC state, never changes MiniPlayer or
FastLoad. Media3/legacy Exo TT CC1 and DVB CC2 have visible HDMI evidence;
en/eng matching, Subtitles-off priority, ICU crash/stale setup and GSY forwarding
are corrected. Actual GSY/Media3 Off->CC2 selects2 and resumes bitmap cues;
GSY/legacy Exo CEA CC1 selects0 with A/V. Disabled Extension plus a NEW normal
load retains explicit local DVB2/no state relay/A/V. IJK native DVB remains
the documented unavailable decoder interface, not a pass; its failed probe is
retained and must not be represented as a caption regression reproduction.

Original136 preferences checkpoint and automated awake lease REMAIN ACTIVE.
Current server globalenabledtrue/captionbridgetrue/TSoptionfalse/ownedfalse/
tracefalse/both TS-DVD hooksblank; both Standards enabledtrue. Stop own session
and restore originals at end (globalfalse, captionfalse, CCOff,136prefs/power).
No175/Pro/Windows access, Core/native/FFmpeg edits, publication or commit.

## Revision455 / STOCKDVD-002 COMPLETE (2026-11-10)

Supersedes progress below. Non-Pro25 installed development13 APK
b03d14ba51c82093be7bc2c041dca4bfd7e00c1c3c353106f89d4e643ac303f3.
Revision3 Copy-only sparse SPU remap preserves Native commands. DVD viewport
custody retains BOTH stock media SETVIDEORECT and GFX SETVIDEOPROP, current
player-only prepare replay and session-clear guards. Missing GFX route caused
Transcode preview crop/oversized bitmap; final all-three DVD preview+Spanish
and ordinary actual Push pass.9focused JVM/86DVD contracts/build/strict APK PASS.
Extended PAL/sparse/real-angle/scan/fallback Linux gates pass to Extension
artifacts/results/VCE-014/RESULT.md scope; actual DVD Media3, not all engines.
Exact136prefs/blank hook/six options/power restored, app exited, final0activity/
stock hashes/no child. Both orders455 remove completed Linux next-action.
Windows185 DEFERRED; no175/Pro/185 changes, release/commit/publication.

## STOCKDVD-002 latest candidate (2026-11-10)

Development10/28c7388a10a53378f4025345c8d566e6c917ab68fef85c036752f740506574bf
is installed Non-Pro25. Strict1151entry/debug signer, focused7JVM cases,85DVD
source contracts/build pass. Revision3 adds Copy-only SPU command translation:
real Copy mux0x20/0x22 ->0x20/0x21 independently proven; original Native branch
retains the exact stream command. Revision1 sparse Transcode and revision2
sparse Copy physically fall back Native with A/V. Extension17/FFmpeg17/MCP11
loaded through actual stock232 manager; protected files/engines unchanged.
PAL/real three-branch angles/measured scans/sparse Transcode/real child-failure
and Standard-disabled Native rows pass to compact VCE-014 report. Final Copy
Spanish correction and borrowed136prefs/power/options restoration IN PROGRESS.
Windows185 stays DEFERRED; no175/Pro access or publication. Order454 active.

## Revision454 / STOCKDVD-002 IN PROGRESS

Extended Linux DVD scope reopened; historical453 scope is not all-format
acceptance. PAL Native/English passes, sparse-SPU Transcode Spanish66 fails.
Development08 sparse physical-ID mapping builds/tests but is not installed.
Actual DVD backend remains Media3 regardless selected preference. Stock232 /
Non-Pro25 only; Windows DEFERRED. See Extension VCE-014 handoff for candidates,
active borrowed136prefs/awake lease and mandatory exact restoration.

## Linux stock-DVD qualification complete (revision453)

Windows185 is explicitly DEFERRED; no185/175/Pro access. Official stock232
protected hashes pass. Real manager: Extension1.10/54253028, FFmpeg1.13/f179a083,
MCP1.10/78bf1b3d, same MIM0.4.12. Non-Pro25 now has local Android114
development07 SHA1b3d2e3bf117f626b74f10c2cd7d783d69209ab3989502de10b04f1b8b93f9cb.
Strict1151entry/debug signer inspection, settings-preserving install, six PES
boundary/ten clock-scan JVM tests,85DVD source contracts and build PASS.

Client07 guards incomplete/empty MPEG-2 PES before any header reads in video
and private AC-3/SPU; natural transformed-title end now reaches Native menu
rather than H262Reader/NalUnitUtil source exception. Guard observed bytesLeft0,
root/highlight visible over HDMI; rapid menu repeat and Transcode small-preview
video/English subtitles pass.06 Native/Copy geometry passes remain relevant.
GFX reload, real child-failure Native fallback, Standard Disable/re-enable,
fresh provider-disabled and public114 no-ack fallback pass to compact Extension
VCE-003 scope. Actual DVD backend is ALWAYS Media3 by existing factory policy;
selected Exo DVD evidence is preference fallback, not independent Exo proof.

STOCKDVD-001 closes bounded client capability/clock/transition acceptance.
Parent Extension/container Windows acceptance remains DEFERRED. PAL/angles/
sparse-SPU/exact cadence are unqualified, not blanket DVD/Core parity. Original
earlier rapid IO report lacks an equivalent stack; keep minimum unique evidence.
All136prefs, blank hook/six options and exact power originals restored. Own app
exited; final0recordings/UIs/clients/protected hashes/no DVD child PASS. No lease
active, commit/publication or public114 replacement. Both orders453 reviewed.

## Historical scoped closeout (revision451)

Non-Pro25 now has Android114 development05/9c352586. Focused Java/build/strict
inspect and83 DVD/35 caption-authority/9 lifecycle/43 GPU checks pass. Native
English SPU, Copy English/Spanish and full_gpu Transcode English subtitles are
visible over HDMI with FFmpeg1.11/5a330dc0, Extension1.7/6fcb50c4, MCP1.8.
Client fixes idempotent cue state, palette retention and converted bitmap-only
ordinal selection. Provider fixed physical-SPU order repairs lost language
identity; source probe proved0x21 discovered before0x20, both downstreamund.
These are authored DVD subtitles, not a new broadcast CC mapping.
Media3/Exo fallback/ordinary Push gates retain their qualified scope. Actual
legacy-Exo transformed subtitles, rapid startup/menu failure, provider/old-client/
Standard-Disable/reload/format gates remain open, as does parent VCE-003.
Windows185 PENDING by user. No broad replay, release/commit or175/Pro change.
Original136preferences, blank hook/options and captured power values restored;
own app exited, final authoritative0recordings/UIs/clients, stock hashes PASS.
Next physical session takes fresh checkpoints/lease and explicit opt-in. Both
orders451 current; no reused stale override. Compact Extension VCE-003 report
retains scoped results and explains retirement of corrected/completed raw files.

## STOCKDVD-001 current (revision450)

User leaves Windows185 PENDING; continue independent stock232/Non-Pro25 gates.
Installed development03/36f763e9 corrects Media3/Exo surface release ordering;
ordinary Push startup/seek/pause/resume and both owned-to-Native repeats pass
with advancing A/V. Exo fallback HDMI shows source69.703s/chapter4. Extension
1.7 loaded (6fcb50c4), FFmpeg1.10/5c9b354b and MCP1.8/aa15bc5d; stock protected
hashes PASS. Native chapter/main-feature start and subtitle-menu highlight pass
to fixture scope, but title SPU visibility remains FAILED/unproven. Repeated
unchanged stream selection invalidates queued events;3/4 focused Java tests
fail before correction, all4 pass after idempotent stream-state handling.
Development04 builds for physical comparison; do not claim that correction
proves subtitle display yet.9 lifecycle/81 DVD/43 GPU source checks PASS.
Original136prefs/awake lease, hook, enabled/owned booleans, skip_menus and trace
must be restored before ending. Mode native now matches original. No release,
commit or Core change. Both suggested orders450 reviewed/current.

## STOCKDVD-001 current (revision449, 2026-11-09)

Local114 development02 SHA9f15f01dc64ba6779105d36d016afaea85f090c4f36eb74fd2eefee9052c226c
installed settings-preserving on Non-Pro25/stock232. Optional bounded per-load
capability handshake and explicit clock=nav_v1 use actual unsigned NAV/STC plus
current rendered decoder epoch; no wall/file/requested-seek anchor. Media3/Exo
and GSY delegates support it; IJK/System never acknowledge unproven MIM support.
Both targeted JVM suites,81 DVD source contracts, debug build and strict archive/
signer inspection PASS. Copy/Transcode seek30 reaches independent HDMI source
34.835/37.271s and correctly advancing source clocks. This is not full parity:
Extension menu/title epoch, scan/fallback/reload and Windows gates stay open.
Extension1.7 candidate is being installed via actual manager to fix unit-proven
zero-based menu/title NAV collision. FFmpeg1.10 loaded stock-only service/exit
status fix, same MIM0.4.12. Core protected hashes remain unchanged. Windows185
SSH unreachable;175/Pro untouched. Borrowed136prefs/awake/owned hook/options,
modetranscode andtrace true must restore before ending session. No release/commit.
Both orders449 reviewed; affected corrections precede later EXT work/matrices.

## Stock container qualification (revision447; latest)

Container STOCK-005 now uses unchanged official Core at232. Android's bounded
STOCKPLAY-001 subgate fixes legacy Exo's retained progressive Push timeline
on FLUSH (Media3 already constructs a fresh source). Candidate da8bd294 is
installed only on Non-Pro25, settings-preserving; public114 unchanged. All four
backends pass actual Push controls; Media3 Direct Copy and VAAPI Transcode/DVB
pass, with independent HDMI picture/captions. A GSY initial tool error is not
a pass; its clean sequential rerun passes with transient output recovery.
MCP server seek observation now honors the requested30s for a single/final
attempt rather than10s; actual Direct target recovery15.837s proves the old
oracle expired early. No extra Seek, target/A-V relaxation, Core/plugin change
or broad matrix.72 host/38 MCP/26 targeted JVM tests and debug build pass.
Basic Fixed's zero-based transcode clock is now observed against the SAME
public server MediaFile-relative clock with a new-FLUSH requirement and
unchanged advancing A/V checks. This is test-only; no new APK clock change.
Actual classic Fixed/DVB and unavailable Direct endpoint fallback pass after
the independent MIM0.4.12 mapping fix, delivered by the real stock manager.
Container's missing-service/SageMC qualification remains in progress; original
136 preference checkpoint and automated keep-awake lease must be restored at
session end. No Pro/175 changes, commits, releases or public posts.
Both Android orders reviewed447; completed subgate does not reorder future EXT.

## Current work (revision445; latest)

RELEASE-005 public publication/reply AND administrative CI follow-up COMPLETE.
Main1204ce5 test-only synchronization passes7 host/7 Linux harness checks,
50 repeated sentinel cases and exact GitHub CI42631739100. Runtime protocol
replies remain nonblocking; no APK/release/tag/physical-evidence change.
Both orders445 remove completed follow-up, next unfinished work remains
EXT-018 hardware negatives/renderer implementation, then019..022. Trial off.
Current closure is documentation only, not another binary release.
Public114/sourcebeb49c5/reply19493102 and compact proof below remain authoritative.

## Prior CI follow-up (revision444)

RELEASE-005 public release/reply are complete, but administrative main79cd636
CI42630870952 failed a test-only cross-pipe race. stdout reply is not a stderr
collector completion fence. Test now waits at most1s for TAIL, preserves RPC
deadline/bounded ring/reader cleanup assertions and avoids printing262KiB on
failure. No production/MCP runtime/APK change. Next focused repeat/exact main
CI; both orders444 prioritize this bounded follow-up. Do not rebuild or retag.

## Verified publication (revision443)

RELEASE-005 COMPLETE. Android0.5.114 latest published from immutable source
beb49c5a839b87521bdafee7028257009e61650c after greenCI42629740169.
Exact tested APK8F31F6F7931F7A34C2D07FC5C244C3E89C725BCD3828E82F950105DB0C37949F
is unchanged from installed Pro29/Non-Pro25. All4 unauthenticated public
downloads/hash/GitHub digests match; source archive1779 files/tag/latest verify.
Release: https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.114
Posted/verified reply: https://github.com/OpenSageTV/Community/discussions/356#discussioncomment-19493102
No issue/discussion closure or reporter-specific fixed claim. Local source1000
(6 explicit skips), MCP178, project/strict APK checks pass; reuse affected
physical/native/JVM/build evidence instead of repeating unrelated matrices.
Current follow-up is documentation only; do not retag/rebuild the public APK.
Both orders443 remove completed RELEASE-005; EXT-018..022 remain open and
hardware stepping trial default off. Next actual work is remaining hardware
fallback/format/track/lifecycle and Media3/legacy renderer qualification.
Retired11 redundant release staging/verification/notes/inspection files,
502361692bytes, recoverably to matching root deleteme paths after compact
results/RELEASE-005/RESULT.md retained hashes. All moved hashes match, current
candidate remains active. No files permanently deleted.

## Prior release preparation (revision442)

Outgoing audit blocked locally on two extra blank EOF lines in newly tracked
Media3 source adaptations; remove only that whitespace and recheck the staged
and cumulative diff before push. No statement/runtime/APK change, no CI failure
email generated because this was caught before push.

RELEASE-005 local preflight passes1000 source tests(6 skips),178 mocked MCP,
project validation, strict exact APK1151-entry/signer checks and task/manifest.
Source-offer ARM hashes and missing IJK scheduling inventory corrected, no
runtime or candidate02 change. Empty generated root step retired recoverably.
Next: commit/outgoing audit, exact-source CI, public114/download verification,
then an accurate Community356 reply. Both orders442 retain publication first.

User authorizes RELEASE-005: publish exact qualified114 APK02/8F31F6F7 and
Android source, then reply to OpenSageTV/Community discussion356 without closure
or claiming the unsupplied reporter recording is proven fixed. Scope is Android
only, not every sibling repo/plugin. Required source/MCP/package checks,
outgoing audit and exact-source CI precede publication/download verification.
Reuse qualified physical/native/build/JVM records; hardware trial remains off.
Both orders442 prioritize publication before further experimental EXT work.

EXT-018 is a working hardware IJK prototype, NOT production enabled or closed.
All EXT-018..022 remain unchecked. Non-Pro25 current candidate02/local114/
code2101141 SHA256:
8F31F6F7931F7A34C2D07FC5C244C3E89C725BCD3828E82F950105DB0C37949F
artifacts/active/EXT-018/hardware-step-02-debug.apk. Pro29 now also installed114
on user request,249 private preferences restored; exact installed APK readback
hash matches02. Pro was disconnected before/after, so no active session audio
override needed restoration. GSY/selected Push (`dynamic`)/hardware unchanged.
Hardware-step trial remains nonpersistent/default off; this is an installation,
not Pro stepping qualification. No server controls/restart/publication.
Old09
F947AF68 rollback under EXT-010/canonical firetv9A older. No Core/plugin/
restart/tuner/recording/publication/commit change. No active physical gates.

IJK MTK AVC hardware stock175 Non-Pro:01 Fixed command28/02 normal Pause and
04 ordinary UK H264 Push pass (33/34ms or UK20ms, actual frames/holds/no29/
FLUSH/resume);03 unchanged software Push/CEA passes.05 is a false absolute
native-vs-rebased oracle failure.06 corrected delta oracle passes steps but
burn158091 versus logical5678+150000 demonstrates~2.4s actual epoch undercount.
Hardware Fixed/native counter is normalized after actual current-serial output;
old unknown-origin accumulation discards its initial progress.02 adds narrowly
scoped trustNormalizedEpoch only for explicit hardware trial/basic replies/
current decoder-output proof. Detailed ordinary streams and software unchanged.
No guessed offset, timer or server seek to fake alignment.

Corrected07/02 passes six initial/replacement normal-Pause steps,34/33ms,
held pause, no server29/FLUSH during each step and both A/V resumes. Reviewed
last burn158725/frame4757 versus native8763+150000 =158763 (38ms). Stock paused
UI158284 lags441ms, not a frame-exact server claim. New6s independent HDMI
169703/frame5086, audio mean-17.7/max-6.7dB; not physical lip-sync/cadence proof.
All136prefs/public CC/power restore, trial off, own client exits. Build21511
PASS49s, strict1151 entries/signer PASS,18 focused JVM PASS and release-Java
97439 PASS34s;5 hardware-oracle/4 native/earlier58 backend contracts pass.

Native AARs remain prototype01 ARMv754b44940/ARM64cd358f4b:712/714 exports,
dependencies and all non-player entries unchanged. ARM64 build/ABI only.
Hardware option is separate from software FIFO flush/raw CEA. Nonpersistent
debug receiver hardware_step_trial, default off; Push protocol flags false.
Do NOT claim all disabled capabilities work or publish as fully qualified.

Next: hardware fallback/format/track-change and lifecycle cancellation negatives;
then independent Media3/legacy renderer-owned stepping (GSY inherits delegates).
Their ordinary Push stepping is still disabled. EXT-019 needs real indexed A/V
packet ownership: FIFO readAt ignores byte positions, queues destructively
dequeue, default3 decoded frames keep only the shown frame. Reverse/System/
full raw-PTS contracts remain distinct unfinished tasks. Both orders440 current.
Compact EXT-018 result preserves provenance; unique open comparisons/current
candidate/rollback inputs remain active. Retire corrected/superseded raw only
after meaningful results and guarded containment/hash checks.
Corrected05/06/obsolete APK01/HDMI02 plus helper now retired21 files/79073315B,
all moved hashes match; root cleanup report records recoverable paths. Current
02/07 and unique ordinary-Push/software/native A/B inputs remain. Final backend
58/project/order440/1780-file manifest checks pass; no commit or publication.

## Prior work (revision437)

All nine scoped server-connected HD300 parity tasks EXT-009..017 are closed
to their documented supported scope. No standalone features or universal
hardware-equivalence claim. Non-Pro25/stock175 qualification completed on local
0.5.114/code2101141. Current09 APK SHA256:
F947AF68880C3D0F4C5884A359F37287F4216B2C58ED4F29AFF1F8891A1F020F
at artifacts/active/EXT-010/forward-cache-default-09-debug.apk.
Canonical artifacts/firetv APK9A remains an older rollback, NOT this build.
Pro remains113; no publication/commit, server Core/plugin/restart or recording
change. Each physical owner restored136 preferences, public CC and power,
then exited only its exact test client.

EXT-010 now uses real selected A/V forward queue transactions in ordinary
detailed Push for Media3 and legacy Exo plus both GSY delegates. Basic classic
Fixed/Always keeps producer-owned seeking; Pull/Direct/DVD keep existing paths.
Broader PUSH_BUFFER_SEEKING and FRAME_STEP remain false. IJK/System cache seeks
are unsupported; their WhenNeeded target limitation is not called a pass.
Use supported classic Fixed/Always basic or Pull rather than fake cache seeks.

Default Media334 tracks/Teletext,35 GSY positive/negative/paused/independent HDMI,
36 epoch and earlier CEA/DVB gates pass. Legacy37 GSY PS,39 DVB,40 epoch,
corrected41 Teletext/audio tracks/cache and42 basic fallback pass. Legacy41
restores enAC3/narMP2 and Teletext by canonicalizing the MP2 MIME alias exactly
as Media3 already did; real29 targets105911000/130444000/151280000us, zeroFLUSH,
1405 callbacks. Final42 uses basic replies/cacheoff, real producer FLUSH each
near/far/paused, two rejected unsupported29 probes, raw origin1400ms. Reviewed
paused burn620153/Core620993 (-840ms): not frame-exact transcoder landing.
IJK10 remains the passed affected CEA batch regression. No broader matrix rerun.

Both extractor adaptations retain pinned public Apache source attribution;
no dependency upgrade/native relink for the cache or alias changes. Canonical
native ARM32/ARM64 AAR hashes remain44e02b9e/f651fe69; ARM64 is build/ABI only,
not physical qualification. Build69338 focused JVM plus release-Java compile
passes; MCP health34 and focused source contracts pass. Final project validation,
manifest and raw retirement are recorded in the compact EXT-010 result.
Both suggested orders437 remove completed EXT-010; unrelated feedback/deferred
tasks remain open. Do not replay these completed matrices as a next prerequisite.

## Prior work (revision436)

Eight of nine scoped tasks complete; EXT-010 remains. Non-Pro25 installed09
F947AF68880C3D0F4C5884A359F37287F4216B2C58ED4F29AFF1F8891A1F020F,
build51676 succeeds45s, strict1151 entries/signer pass. Codec source/queue
07 production logic unchanged since passing37/39/40;09 adds proven MP2 alias
negotiation correction and read-only discovered-profile diagnostics. Shared
FfmpegAudioMimePolicy preserves Media3's existing exact mapping; legacy now
uses audio/mpeg-L1/L2 before its case-sensitive FFmpeg capability query. No
new dependency, native relink, renderer or Core/plugin change.2 Core alias/
2 unchanged Media3 alias/6 transaction JVM gates and focused source tests pass.

Legacy GSY MPEGPS37 PASS near181017/paused621168, actual21168000us queue
transaction/noFLUSH, four playing/paused rejections retain epoch/progression,
paused delta0, public far600000 replacement passes. Reviewed burn620653 versus
Core621168 (-515ms); do not claim frame-exact Core transcoder landing. Legacy
DVB39/08 PASS68226000us/noFLUSH +Off/On/continuity/producerFF/pause/readable
'Well, I mean, to be honest,' bitmap. Legacy default epoch40/08 PASS old
1806910/new48808, one implicit handoff/noOPENURL, pause49956->49956/resume.
Both recording sources audioAC3, so MP2-only capability addition does not
invalidate their transport rows. Media3 unchanged mapping/earlier gates retain
provenance; IJK10 independent bridge regression still valid.

38 Teletext failed before any cache input: source PAT/PMT repeated but no
Teletext descriptors/services/PES, only narration MP2. Frozen discovered codec
profile lacked MP2/MPG1L2 even though active FFmpeg decoded it. Root cause:
legacy queried lower-case audio/mpeg-l2, while its wrapper needs mpeg-L2;
Media3 already had this fix. Read-only diagnostics use existing immutable
profile, never re-probe on startup. New dev_codec_capabilities fields report
discovered codecs/containers (before Fixed masking), not secret preferences.
The legacyFfmpegAc3Available field is only evaluated when an active legacy
backend is detected; false before Watch is NOT an AC3 support failure.

Corrected legacy-cache-corrected-41 running83691 on09, ordinary selected Push
(`dynamic`), actual Push, no debug override. Snapshot confirms MP2/MPG1L2 plus
MPEG1 newly advertised, other video/container lists unchanged; original enAC3+
narMP2 tracks restored, Teletext descriptors2072/services1/PES2585/cues305.
Await full CC/track/cache/pause/visual verdict, then classic basic fallback and
final affected checks/docs/manifest/cleanup. Keep unique38 evidence until
correction fully passes. Core/plugins/restarts/recordings/Pro untouched;
canonical9A rollback still unchanged. Both orders436 current.

## Prior work (revision435)

Eight of nine scoped tasks complete; EXT-010 open. Non-Pro25 installed new
07 SHA3B16EA34BA5380EFD2E67E0667205FC0B22824F713610E42FEA0A57687FC7BA1
for legacy-only qualification. Build60120 succeeds41s after replacing obsolete
Checker compatqual.NullableType with the current existing qual.Nullable type
annotation; no extra dependency/checksum/native change. Strict1151 entries and
same signer pass. Current physical legacy-cache-ps-37.json running26532:
GSY legacy Exo actual Fixed MPEGPS, debug detailed override, real29 + playing/
paused backward/outside-window negatives, public far replacement. Never call
the 'dvd' container profile authored DVD playback. Source adaptation has exact
public Exo2.18.1 originals3aee2b9d.../52f388b5... under root artifacts/temp/
EXT-010-legacy-exo-source, full original Apache headers preserved. No vendor
code/SeekMap/byte seek/dependency upgrade. Same core atomic queue helper;
ordinary detailed legacy FLUSH gets a new source, basic/Pull/Direct/DVD unchanged.

Completed default Media3 gates on06/EF6549CA (no further Media3 runtime change):
34 tracks/Teletext PASS actual104066000us, audio1->0 targets132071000 and
156332000us, zeroFLUSH, offsets/output unchanged, reviewed1405wire/readable
'management and marine biology at Kendall College.' Default GSY35 PASS
near153839/paused621002, four negative playing/paused probes keep queues/epoch
and paused delta0. Actual paused target21112000us, burn621154/Core621002
152ms difference, not frame-exact. Independent6s HDMI reviewed647280 with
645.5/646/646.5 roll-up; audio mean-26.2/max-6.2dB, no lip-sync/cadence claim.
Default epoch36 PASS old1807399/new47490, one local handoff/noOPENURL, pause
48423->48423/resume. IJK batch regression10 on04 passes all CC/seek/pause/
visual gates1396 events; burn80147/78.5/79/79.5 readable. Raw09/10 retired26/
14509373B after compact013 record, rollback preserved. All136prefs/CC/power
restore, exact own client exits. No Core/plugin/restart/tuner/recording/Pro/
publication change. Canonical9A APK remains rollback until final qualification.

Next legacy ordinary default TT+track, DVB, retained-file and classic basic
fallback after37; add only affected tests/docs/manifest/cleanup, not full matrix.
Protocol general cache/frame-step capability remains false, IJK/System safe
unsupported. Both orders435 current. Do not close EXT-010 before legacy gates.

## Prior work (revision434)

Eight of nine scoped tasks complete; EXT-010 remains. Non-Pro25 installed
32E2039AD9CC710411FB86AEB620255FF2638888852305E18E0208BC98EFE5E3
candidate04. Strict1151 entries/signature pass. Candidate05 F756C050 default
Media3 detailed-Push source builds55s but not installed:33 exposes loader EOF
setting readiness false despite unread sample queues. Corrected source retains
selected AV window after EOF, still returns Exo TIME_END_OF_SOURCE. Sparse
optional seek failure restores cursor; no selected AV cannot claim success.
Candidate06 build46289 active; do not install before success/strict inspection.

Epoch30 PASS on03: exactly1 implicit handoff/noOPENURL, old1807673/new47552,
pause48895->48895/resume. Teletext31 PASS on03 actual29 target114058000us,
noFLUSH; CC cycle/producer seek/pause and reviewed readable caption. DVB32 PASS
on04 actual29 target81920000us/noFLUSH, Off/On/cue continuity/producer seek/
pause and reviewed 'I want that. Three points to Matt.' bitmap over video.
Audio33 first switch/probe succeeds (target142123000us), second source-headroom
gate refuses before a command because EOF disabled readiness. Keep unique33
failure evidence until correction; track probes now use5s exact transactions
to fit the finite192s fixture rather than consume it with three20s jumps.

IJK default caption10 running21737 on04, corrected launch PID/signature oracle,
same batching source as final candidate. Next install06 then repeat corrected
track gate, default GSY/Media3 positive/negative command gates without debug
enable, default Media3 epoch and basic fallback if affected. Protocol buffer-seek
flag stays false (forward-only selected queues are not general random access).
No Core/plugin/server restart/tuner/recording/Pro/publication changes. Canonical
9A rollback unchanged. Cleanup81 owned obsolete files/393216709B recorded in
root report; current cache/native inputs and minimal failures remain. Orders434.

## Prior work (revision433)

Eight of nine scoped tasks complete, EXT-010 open. Non-Pro25 installed
45F32119030777967AA9E5EE8FA220F034D74058670BA3EDA1636D58328A0003
candidate03; canonical artifacts/firetv rollback9A539528 unchanged. Strict
inspection1151 entries/signer passes; Gradle75452 succeeds41s. Trial is
debug-only/default off/unadvertised, every helper disables it in finally.

Actual command29 cache28 and CC1-caption29 playing/paused PASS, zero FLUSH,
exact transaction lastTargetUs. Paused burn616683/Core616697 and617016/
617043 errors14/27ms. Independent29 HDMI reviewed628194 with readable
626.5/627/627.5 captions, audio mean-17.7dB/max-4.8dB, not lip-sync proof.
Far600000 public producer seek resets period. Crash27 is corrected by caption
batching/backpressure; no repeat. IJK default09 completes all CC cycles/seek/
pause and readable burn108642 versus107/107.5/108 captions, but final test
falsely treats historical27 crash as new. Corrected child oracle checks launch
PID and signature baseline without clearing logs;35 authority tests pass.

Next: epoch30 currently running (Media3 ordinary Push trial, contiguous old
66285901 ->66285915, seed1800000, pause/resume). Finish default IJK caption
rerun, ordinary-Push TT/DVB cache command gates, track/negative/GSY scope before
production activation. New bounded helper mcp_forward_cache_probe sends actual
zero-reply29 and requires exact transaction/no FLUSH/same-source A-V. No Core,
plugin, restart, tuner/recording, Pro or publication changes. Orders433 current.

## Prior work (revision432)

Eight of nine scoped parity tasks complete; EXT-010 remains. Canonical tested
APK9A539528 in artifacts/firetv unchanged; non-Pro25 currently has experimental
F8D830FA candidate02, trial disabled after each failed gate and136prefs/CC/
power restored. Pro untouched; no Core/plugin/server restart/recording control.

Trial25 TS and26 PS public preparation/near seeks play via producer FLUSH1,
no command29. Do not count them as cache success. New --cache-command-probe
explicitly dispatches client MediaCmd29 for near/paused phases; not a claim
stock Core chose that branch. Probe27 disconnects via app crash18:03:18.370:
ConnectionEventRouter.enqueue Queue full <- MiniClientConnection.postSubtitleInfo
<- LegacyExtenderCaptionBridge.drainTo on pool-4-thread-1. Full diagnostic
20261109-000623_forward-cache-27-disconnect_* under active EXT-010; keep minimal
failure evidence until correction passes. Historical Amazon service crashes
are unrelated; this exact Vibe stack is proven.

Implemented client fix: whole8-byte record coalescing <=16KiB per callback,
one bounded batch per existing clock drain. Connection FIFO remains100, full
queue has typed backpressure (no input replay/drop/growth). Caption Sink catches
only that type, retains data/reset until accepted, preserves608/708 records/PTS
and reset-before-data ordering. Stock CCSubtitleHandler length/8 parsing and
unsigned16-bit callback framing checked. First burst/fragment/order/backpressure/
router/transaction JVM build23437 passes. Candidate03 build75452 pending adds
exact lastTargetUs witness and selected-track-only queue transaction; no install
until success. Re-run explicit27 scenario on new guarded APK, inspect actual
target transaction/native frame, then affected CEA/Teletext/state/epoch gates.
Keep --forward-cache-trial isolated/unadvertised; default source stays upstream.
MCP compact whitelist now carries pushForwardCacheState;34 health tests pass.
Both orders432 current. Source downloads/native SDK scratch remain active.

## Prior work (revision431)

Eight of nine parity tasks complete; EXT-010 remains. Installed non-Pro9A539528
passes Media3/GSY-legacy-PS/IJK ordinary Push/GSY-Media3 safety20/22/23/24;
native caption08 full cycles/seek/flush/pause/resume plus reviewed burn84.251
with readable82.5/83.0/83.5 roll-up passes,1757 wire events.136prefs/CC/power
restore/exact exit. Compact reports retain all harness corrections;21 native
14617ms over14619ms is normal playback, not a jump. No Core/plugin/Pro change.

Continuing real cache implementation rather than stopping at safe rejection:
debug-only Media3 selected-queue trial imports pinned Apache1.11.0 period/source
into distinct VibeForwardPush classes (original tag/source SHA retained). It
never invents SeekMap or reopens byte offsets. Atomic required-AV transaction
restores retained read indices on partial rejection; forward range/epoch only.
Normal code stays on original Media3 source with trial flag false; no preference
or advertised property. New helper --forward-cache-trial requires actual
command29 and no producer FLUSH, public CC restored after temporary test Off.
Trial builds79612/99977 and5 transaction/7 policy JVM tests pass, source
contracts (including all58 backend checks) pass. F8D830FAC2945B3D087B32EE5C200F772256586A377FDF05ADC2A3AA7323B99D
candidate02 is installed only on non-Pro; canonical artifacts/firetv APK remains
tested9A539528, preserve it for rollback. Strict1151-entry/signature inspection
passes. Gate25 TS public preparation/near seeks pass via producer FLUSH, not
command29: valid buffered queue~39s, header mux=-500, so positive feature proof
correctly FAILS. Trial disabled/prefs/CC/power restored. Independent PS gate26
session90364 active with the same candidate and explicit100000ms preparation.
Do not silently count producer replacement as native-cache success. Then caption/
pause/epoch/track gates; no claim of production cache support before those pass.
Both orders431 current. Native SDK scratch/current04 and root staging source
artifacts/temp/EXT-010-media3-source remain active inputs, don't retire yet.

## Prior work (revision430)

Eight of nine scoped parity tasks complete. EXT-016 supported ARM Software IJK
forward step closes: normal Pause-key Push06/Fixed07, actual displayed-frame
clock/hold/resume and final retained-file clock08 pass. See compact RESULT.
Current installed non-Pro APK4B813502, native AAR04; Media3 basic/raw-PTS16
and IJK17 pass preparation/near/far/paused seeks with settings restored.
EXT-010 remains: finish remaining affected delegates/ordinary Push and exact
unsupported command29 negative gates. Client-only guard being built preserves
zero-byte command29 framing and Pull/Direct/DVD ownership. WhenNeeded stock
Core ignores capability flag; don't claim native cache-seek support or closure.
Stock175/Core/plugins/Pro unchanged; recording1 observed, no restart. No publish.
Both orders430 remove EXT-016. Native scratch/AAR inputs remain active EXT-010.

## Prior work (revision429)

Installed non-Pro25 F921D921126DDC9830FDE51E49CA2210C1FD1A4ADB34B5314F6E7ACB0E2823BE.
Final native step06 normal repeated Pause uses production EventRouter, not
only debug command28. Three real frames22883->22884->22886,33/33ms, logical
763560 versus burn763563 (3ms), presented errors0ms. Pause holds, A/V resumes,
6s independent HDMI/readable CC/audio mean-24.6/max-7.4dB reviewed.136prefs/
CC/power restored, exact exit.14 clock/2 gate JVM tests, focused source/build/
strict package pass. Known normalized origin avoids double-counting small
native corrections; actual first-frame/read-start/generation proof retained.
04/05 failed trials remain recorded. EXT-016 final Fixed normal-key/retained-
file gates remain. EXT-010 IJK11 headroom before any seek;12 source100000ms
preparation PASS then read-only UI timeout with healthy playback. Activity32ms,
recording1/no restart.13 preparation PASS but helper reused pre-prep bookmark
when skipping unavailable native cache-depth polling; corrected oracle for14.
Seven scoped tasks complete; EXT-010/016 open. Both orders429 current.
Stock175/Core/plugins/Pro unchanged. No publication/commit this batch.

## Current work (revision428)

Seven tasks complete; EXT-010/016 remain. Real software IJK step01 Push and02
Fixed pass three frames, clock hold, reverse/playing rejection and A/V resume.
Independent reviewed Push images19281->19282->19284/native33,34ms; no FLUSH/
producer Seek. EE68B23A repeats diagnostic03 with6s independent HDMI captured.
Measured native12749/presented9401/effective673440 -> reported682841 against
burn686252, ~3.4s initial progress lost. First PREPARED fresh-origin61A70DCC
failed04 with +837ms overcount; retain unique state, not a ready candidate.
Current source moves fresh proof to actual first video output, revokes on
retained ready-player FLUSH, fences native reads by pre-read time/generation
and refuses older observations rather than re-anchoring/counting twice.
Build49863 active; then install only on idle non-Pro, normal repeated Pause
gate with exact clock alignment plus reviewed burned PTS/HDMI. Actual native
step output is already proven but production normal-key route not yet gated.
FRAME_STEP flag stays false; server raw-PTS command29 bundled paused seek is
separately unqualified. No new server/plugin capability or proprietary copy.
No Pro/Core/plugin/restart/publication change. Both task orders428 current.

## Current work (revision427; latest status)

Seven of nine scoped tasks complete. EXT-010/016 remain open. C6278985 actual
classic Fixed/Always basic fallback passes Media3 MPEGTS08/legacy MPEG2PS10
near/far/paused; ordinary Push legacy09 retains detailed anchors and passes.
All four delegates passed paused-zero F00 correction. No command29 cache pass
from producer-FLUSH rows. WhenNeeded/copy/Direct retain established detailed
contract; need qualify their possible server-side-transcode cache branch.
Native GSY/IJK affected cases remain; do not replay completed unrelated matrix.
Installed/test candidate09467ED8C95C881566C1363536E55256153C05477E6E91AF7CAB9BE882837328
adds ARM Software IJK real one-frame renderer request/completion, not FIFO Seek.
Native02 ABI712/714 exports/deps and all non-player AAR entries unchanged; new
strict AAR hashes9e518b66/f70e5480,2 gate tests/2 native contracts/build pass.
Actual Push step01 active. No positive step claim before actual frames and
resume pass. FRAME_STEP protocol flag remains false because stock paused Seek
also sends raw-PTS command29; that bundled contract is not yet implemented.
Native candidate01 is superseded pre-cancellation development output, NOT
release evidence; native02 is the exact reviewed source/build candidate.
EXT-013 now closed in its feasible software scope; compact result/ABI/build
JSON retained.68 raw files125276566bytes retired under original root-deleteme
paths. Active EXT-010 rollback and persistent cache retained. Native scratch
/tmp/vibe-ext013-wf4ohzqh now serves active EXT-016 builds, do not retire yet.
Stock175/Core/plugins/Pro untouched. No publication/commit this batch.

## Current parity work (revision426)

Seven of nine scoped tasks complete. EXT-013 closes feasible ARM Software raw
CEA with final Push07/F00C6A19 readable STV frame and1700wire events, seek/flush/
metadata reset/pause/resume. Pull02/Push05/hardware-negative03/software native
clock06 also pass; compact results/EXT-013/RESULT.md records hashes/limits.
Both orders426 remove EXT-013. Native hardware output does not expose A53 and
remains unadvertised, not a false hardware caption pass.
EXT-010 candidate C627898583A01FB5FF36BF3DD5B69B5D458E2C9727789453876BFB6E14E7EDBB
adds bounded stock-negotiation fallback: ONLY Fixed+Always+remuxOff+DirectOff
uses basic buffer protocol, avoiding stock Core's unsupported client-cache
seek branch. Other source-clock/unknown modes keep detailed stats/anchors.
Actual Media3 gate08 active; no feature/correction pass claimed before results.
Paused-zero correction already passed all four Exo/Media3/GSY delegates onF00.
EXT-016 real paused renderer step remains; safe rejection is not completion.
No server/Core/plugin/restart/Pro/publication changes.

## Current parity work (revision425; supersedes historical candidate statuses)

Installed non-Pro25 local114 F00C6A1904555BAEFDB66C6961B9FD400561F1268D7649474335AE3042031E60.
EXT-009/011/012/014/015/017 complete; EXT-010/013/016 remain open. Stock175
untouched, no restart; Pro113 unchanged. Both task orders425 list next gates.
EXT-010 real paused Fixed seek held previous-epoch position while native0 had
already rendered target. Same-period post-reset first-frame witness now allows
paused zero only with Push/non-DVD/anchor0; positive progress revokes witness.
Media3/legacy/GSY-Media3 pass actual paused target/clock hold/resume. GSY/legacy
gate07 follows; ordinary Push affected smoke and actual cache-seek disposition
remain. Classic Fixed MPEGTS/PS near/far gates use producer FLUSH, not command29.
Test oracle compares Core mediaTime-seekStart; decoder transcode time is local.
IJK software Pull02/Push05, hardware-negative03 and software clock/handoff06
pass; native raw A53/serial/queue and eligible software FIFO FLUSH corrected.
F00 also resets discovered CEA inventory at seek/FLUSH; final Push07 pending.
ARM exports712/714 and dependencies unchanged; no hardware IJK raw CEA claim.
Current native AARs/source patches/checksums canonical; candidate/baselines and
unique raw failure evidence stay active013 until final report/closure cleanup.
EXT-016 remains real renderer step work, not a withdrawn seekTo prototype.

## Continuing all authorized parity tasks (historical revision424)

User explicitly objects to stopping at checkpoints. Continue independent
authorized implementation/gates, not just a status response. EXT-009/011/012/
014/015/017 are complete; EXT-010/013/016 remain open. Both task orders424
remove completed gates and unblock IJK raw-caption implementation.
EXT-012 compact artifacts/results/EXT-012/RESULT.md records new readable
CEA/Teletext/DVB gates on AB624A1D/local114/non-Pro175 and precise limits;
136prefs/CC/power restore each. Archived disabled stress fixtures stay disabled.
New guarded wrapper delegates CC cleanup in-process and owns prefs/power.

EXT-011 reproducible rejection applies to completed TS imports as well as TV:
legacy OPENURL guesses active=true by extension, and rate eligibility ignored
the loader's resolved source contract. Candidate reuses SAME loader's finite,
non-growing result; explicit active/circular buffers/unopened/Push/DVD still
reject, no new probe/main-thread I/O or server dependency. Imported Media3
gate04 passes2x23308/11621ms, forward33281/8398, reverse-39243/8478 and
return1x3457/3399 with actual A/V. Gate03's APK install succeeded but the
helper looked for a nonexistent installed field; corrected result parser,
restoration passed and04 reused installed bytes without another install.
Gate05 legacy/TV plus independent6s HDMI passes:2x23190/11625ms, forward34618/
8482, reverse-39410/8562, normal3408/3410. Actual PBS feather/readable CC and
audio mean-30/max-6.1dB reviewed. Growing NFL66345476 has two segments:06 API
object and07 finite-snapshot oracles were wrong.08 independently proves
5009371408->5013807720B writer growth and2x rejection/healthy1x. Public
media-relative test preparation selects writer, never a production repair.
EXT-011 compact result supersedes13 retired raw files/15559596bytes.

Earlier candidate APK B34F4A0E1566FB670FDC21958C8EFF56727CD8830C2E2B050AD6286C384FA4AF
also fixes optional display preference restoration: Window-owned weak lease,
Auto0 retained, repeated Off/new Activity/external preference changes cannot
reuse an old global physical-mode ID.6 lease tests plus existing cadence/GPU/
rate policy/controller tests and67-task build pass; no physical mode-switch
qualification claimed yet. Pro113 remains untouched. `.175` is recording:
no tuner, recording control, Core/plugin/config change or restart. `.232`
read-only health timeout, not an idle or runtime-failure witness.

EXT-017 guarded measurement completes both actual renderers with measured
no-change disposition: SageMC Info/Home/preview/highlights/alpha and independent
HDMI pass, queue max1/sampled0..1 both. No quantified batch/diffuse benefit or
new capability claim.16 raw files30351214bytes retire after compact result.

Current non-Pro114 APK EB581C77FE7FD0A0FC45B810F5269C902E569CEA0648A6F573B4BCC335D31157
adds bounded existing-callback diagnostics for display request/restore,
MediaSession play/pause and audio-focus pause/resume. No new background monitor
or ignored PAUSE. EXT-01503 proves apply17958ms -> FireOS MediaSession PAUSE
199ms later -> stock server PAUSE42ms later,0 actual key events, valid Surface,
no codec error. Canonical PAL25fps selects actual50Hz/mode11 from59.94/mode2;
Off restores preferred Auto0.01/02 continuity expectations failed;02 HDMI/pause
trace proves platform pause, not frame/decoder corruption.04 completed exact
Window restoration and explicit test-Play recovery after PROVEN platform pause,
not a seamless mode-switch claim or production auto-play workaround.82 mocked ADB tests,
focused policy/controller/renderer unit/source tests and builds pass.
EXT-014 completes ALADDIN02 plus second authored01 native DVD gates. ALADDIN
lands544080 for540000±12000, pause/play/cadence observation and independent HDMI
pass. Authored FireTV root/Languages/root/title passes with reviewed SPU yellow
selection, main title, actual audio/video. Both restore136prefs/power/exit.
Compact result records reused unchanged DVD001/002/003 evidence and limitations;
no exact-seek/all-device cadence/standalone navigator claim. All gates finished;
no device test remains running. Continue EXT-010/013/016 implementation.
Superseding DVD-idle status: EXT-013 hardware-negative03 now runs on non-Pro175.
IJK software Pull02/1CF1637F passed all stock CC states/seek/pause and reviewed
readable STV text; native01 already worked but missing debug exporter fields
caused oracle failure. Final installed916E78CA adds unsupported-path lease
guard; every hardware/fallback/x86 path remains unadvertised. Native ARM32/64
rebuilt player-only A53 callback, bounded128total queue/93bytes, PTS/native
serial checks, unchanged all other AAR entries. Real data -> stock event225,
no local text duplicate/invented tracks. Actual Push/flush and negative cleanup/
report remain. Both source AAR baselines and pre-native EB APK kept active013
for rollback until native gate closure. Current candidate source/native libs
changed; no need to rerun unrelated completed Media3/DVD/graphics matrices.
No commit/push/release authorized by this batch. Previous sections retain
historical hash provenance, not the current candidate's installed identity.

## EXT-009 complete; EXT-010..017 active (revision418, local114)

User authorizes all nine server-connected playback follow-ups and completion;
standalone USB/CD/music-shell features explicitly excluded. EXT-009 closes
with bounded clock hardening/PTS-wrap tests and focused non-Pro175 IJK plus
final Media3 implicit handoff/pause/resume. Valid unchanged113 legacy/GSY clock
gates remain valid; no repeated full matrix. Final114/code2101141 local APK
9cebf25e269a5f5ac8f694760fe29bcf36104c2c754e94c990b02379eea59ffd installed
non-Pro only; Pro stays113 with its preserved session settings untouched.
Both completed runs restore136prefs/public CC/power and disconnect the client.
Stock175 was recording: no tuner control, Core/plugin/config change or restart.

Implemented but not physically complete: generation-fenced native-rate/scan
callbacks (7 deterministic tests); Auto CC2 distinct-service resolution when
English moves CC1 out of sort position (10 slot tests/34 caption contracts).
Push cache-seek capability now returns false for current unqualified backends:
IJK ignores command29, Media3's unseekable TS period adjusted a buffered paused
53572->53605ms seek back to0 despite105344ms buffered. Its frame-step prototype
was withdrawn, never advertised. Final04 proves safe rejection/no paused-clock
jump; EXT-016 still needs a proper renderer-level positive implementation.
Stock Core's Fixed in-buffer branch ignores the property, so no runtime Fixed
seek repair is claimed merely from negotiation. No fake seek map was added.

Probe02's raw passed=true is a helper error, not feature PASS. It failed a late
assertion after provisional success; catch now sets passed=false.03 correctly
fails. Compact artifacts/results/EXT-009/RESULT.md distinguishes both from the
final safe gate. Keep minimum03 failure evidence for EXT-010/016; retire raw
completed/corrected cases recoverably.85 affected JVM and184 Python contracts,
clean66-task/incremental builds and strict debug APK/signer pass; no skips.
One host caption-test import lacked MCP PYTHONPATH and version-pin test still
expected112; configured container rerun/version114 correction pass. No gate
failure is hidden as a runtime success.

Next: EXT-010 actual Fixed/in-buffer ownership (do not patch stock Core), then
EXT-011 physical rate/return-to-play and EXT-012 physical selection/continuity.
EXT-011 guarded controls probe01 is now complete as NOT_QUALIFIED: exact175/
non-Pro/Media3 Pull and a finite3599095ms old recording, but command30/2x
returns1x before the measurement. Existing native-rate eligibility rejects
historical timeshift/buffer hints; actual growing-versus-completed ownership
must be resolved safely before changing that guard. No claimed2x/scan pass.
136prefs/public CC/power restore and exit pass; retain minimal
artifacts/active/EXT-011/media3-rates-01.json. New
scripts/mcp_server_playback_controls_test.py has three source guard tests,
explicit owned output, exact identity/source/transport and failure cleanup.
Total affected source checks187 (prior184+3). Final non-Pro APK readback hash
exactly matches9cebf25e/code2101141. No test process is still running.

EXT-013 native research read/hash-verifies pinned k0.8.8 source at container
/tmp/vibe-ext013-wf4ohzqh/player/ijkplayer-k0.8.8 (owned system temp; no source
mutation). queue_picture has AVFrame access; existing onNativeInvoke/Bundle
may carry a proper raw callback without a Java AAR ABI change. Payload/PTS/
serial, software/hardware and native rebuild remain unimplemented/unqualified.
No text-to-raw hack or invented CEA track was added. EXT-014/015/017 next gates
remain explicit in TASKS.md4B; no blanket hardware/GFX parity completion.
Both suggested orders418 enumerate all eight remaining tasks individually.
No commit/push/tag/release/issue post has been authorized by this task batch.

## GROW-002 / EXT-008 complete (revision416; local113, not published)

113/code2101131 final APK SHA256
a56b92b5bda95019d23746309f7080e52131c161fd17112b22ed2146fa1f7ec6.
User authorized client fix, non-Pro175 reproduction/qualification then Pro
update, and a current HD300 gap inventory. All are complete for the scoped
defect; no public release/commit/issue post, server/Core/plugin change/restart
or tuner/recording control. Public latest remains112; do not relabel its assets.

Stock Core fastLoad replaces a consecutive TV file without OPENURL/FLUSH.
112 non-Pro reproduced old75-minute clock against new mux8s.113 locally resets
decoder/anchor on a substantial ordinary-Push mux regression, excludes DVD/
trick/EOS/empty/jitter and establishes a two-packet baseline after explicit
boundaries to avoid a stale-header double flush. No guessed seek0/reconnect.
IJK independently re-anchors retained native presentation counters without
simulating time. Source-linked implementation/evidence is in
artifacts/results/GROW-002/RESULT.md and docs/PLAYBACK_DIAGNOSTICS.md.

Non-Pro25/stock175/SageMC actual Push: Media3, legacy and GSY System->Media3
pass original growing CBS->Face the Nation handoff; IJK passes completed
adjacent PBS TV66285901->66285915 after the original destination disappeared.
All have one local handoff/no OPENURL, no redundant seed reset and advancing
new-file clocks/output; IJK native~30fps plus independent HDMI picture/audio.
136prefs/CC/power restore and non-Pro disconnects.33 focused JVM and76 source
contracts(1 explicit skip), clean build/incremental IJK rebuild, strict package/
signer/canonical Gradle pass. No unrelated completed matrix was repeated.

Both devices have final a56b92b5. Pro readback hash/code verify;249 persisted
prefs and latest user source/position (SVU66300913 near1416048ms) restore and
15s actual Push A/V smoke passes. Session-only audio was-600ms, device default
-300ms. Initial preservation check FAILED when install cleared that volatile
override; exact-source follow-up24 restores-600ms through existing active-audio
API without changing saved default. Do not restore the older-450ms snapshot.
Pro stays playing. WORKFLOW now requires active-session preservation as well
as SharedPreferences. No unresolved playback failure is hidden as a pass;
expired-source/full-reload/unsupported-IJK-counter oracle corrections are
explicit in the result. Raw completed/corrected captures retire to root deleteme.

EXT-008's current30-domain source/binary gap inventory is in
docs/PLAYER_SERVER_COMPATIBILITY.md. It supersedes historical99 capability
dispositions (unified surfaces/remote FS/aspect already exist). Hardware STC
reads are proven by HD300 beta call-sites, not guessed from symbol names.
Push frame-step, backend-independent Push-buffer-seeking claim, trick-play/
disc/standalone/caption/GFX/output scope remain distinct candidates; no blanket
vendor implementation or speculative capability enablement. Both orders416
remove the completed tasks and resume existing field-feedback work.

## RELEASE-004 published and verified (revision412)

Public latest is v0.5.112, published2026-11-08T15:20:44Z:
https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.112
Immutable release source/tag701d9fd9f59835b26596818b7d40ded97776d7a7 has green
exact-source Repository checks42494058884 (934tests/5documented skips).
SourceZIPdf1f26a8895442101e953c2ef507f21c43bdaa4dbd50d65c672b9edcf0f713ec;
APK534ad0e1745137b16900e17683179c848094ba30b41e0e8f875cdd250fe84880 remains
the exact non-Pro/Pro-qualified112/code2101121 build, with unchanged signature.

All four public downloads match local bytes, GitHub SHA digests, manifest and
checksums. Clean source provenance,1,711 archived manifest files and tag match
independently. Shared outgoing audit/verify-head/verify-release pass before
this post-publication documentation-only bookkeeping. Tag/assets stay immutable;
subsequent main docs commits do not imply an unshipped runtime change.47 affected
JVM/934 local contracts(6Windows skips)/33 mocked MCP/package checks pass; no
repeated device matrix, server/Core/plugin/config change/restart or issue post.

README/changelog/task/order412 now reflect publication. RELEASE-004 complete;
RESTART-001/SEEK-002 await field feedback, Community356 exact case unconfirmed.
Compact artifacts/results/RELEASE-004/RESULT.md and PUBLIC_VERIFICATION.json
retain release evidence. Owned staging/downloads/corrected local logs retire
recoverably to root deleteme; active failure evidence/signing/settings stay.
Pro/non-Pro already have this exact APK; do not reinstall or retest merely for
this administrative update. Next work begins with the existing open field gates.

## RELEASE-004 local readiness complete (revision411)

Qualified112/code2101121 APK534ad0e1 remains unchanged. Strict APK/package/signer
inspection,47 affected JVM tests,934 host contracts(6 explicit skips),33 mocked
MCP playback-health tests pass. Initial manifest-only failure was stale release
docs before regeneration; MCP import needed commissioned config. Neither is a
runtime fault, and the mocked suite issued no physical controls. All unpublished
104..112 source changes reviewed as the previously authorized client fixes;
no unrelated changes or other-repository publication included.

Both orders411 now target clean outgoing identity/audit/commit/push, green
exact-source GitHub CI, four-asset publication and independent public verification.
Preserve existing clean build/non-Pro/Pro qualification, no repeated device
matrix or stock changes. README still identifies103 until publication succeeds.
Changelog consolidates112 changes and retains private-build qualification history.

## RELEASE-004 authorized (revision410)

User authorizes Android GitHub repository update and release. Publish exact
qualified112/code2101121 APK534ad0e1, not a rebuilt replacement. Review all
unpublished104..112 fixes and existing physical evidence; affected JVM/source/
packaging plus required CI-equivalent checks, pre-commit task/order/manifest,
identity/shared gate audit and exact-commit GitHub success precede publication.
APK/source/checksums/manifest downloads must independently match final bytes.
Only client repository is in scope. No physical matrix replay, stock server
change/restart or Community356 comment/closure. Both orders410 updated.

## GROW-001 complete /112 installed (revision409)

112/code2101121 APK534ad0e1745137b16900e17683179c848094ba30b41e0e8f875cdd250fe84880
independently verified installed on non-Pro25 then Pro29. It packages existing
unreleased105 explicit-Push/111 restart fixes, not another guessed runtime seek
or timestamp correction. Stock175 non-Pro existing growing CBS66345462 single
segment passes16 near-edge->0/60s/15s seeks across Media3/legacy actual Push/Pull,
real A/V and increasing writer size; picture/first-row HDMI reviewed. Every
row restores136prefs/captions/power/disconnected state. No recording/tuner changes.

Then Pro guarded update/15s Push smoke passes, actual picture and advancing
clock/A/V/transport;249prefs/-450ms retained. Fresh original CBS source (user
changed from prior Sunday Today) restored near1130308ms with actual1130744ms/
advancing A/V. Update helper now guards changed source and verifies restoration
instead of ACK. Pro stays playing, non-Pro disconnected.25 JVM/99 host/clean66-
task build/strict package pass; manifest/order409 validated at final handoff.

No Core/plugin/server configuration change/restart, public release/commit/post.
232 unavailable, not an idle witness; not needed because no retune or new capture.
Reporter356 did not supply diagnostic/recording; local original symptom is not
reproduced in either transport, so no proven reporter fix claimed. Obtain their
diagnostic/original TS before any additional runtime change. GROW-001 closes
only requested local qualification/install; RESTART-001/SEEK-002 field feedback
remain open on112. Both orders409 remove the completed local gate. Compact
artifacts/results/GROW-001/RESULT.md supersedes completed raw retired to root
deleteme; earlier open-failure evidence untouched. Do not replay broad matrices.

## GROW-001 non-Pro-first candidate112 (revision408)

User authorizes a plausible Community356 client update, non-Pro test first
then Pro install.112/code2101121 packages existing unreleased explicit-Push
negotiation correction, retaining111 restart and109 credit/wake fixes. No
new speculative timestamp/seek heuristic or production server dependency.
Reporter has not supplied version/transport/log/source; no confirmed fix claim.

Non-Pro25/AFTMM and Pro29/AFTKRT ADB are reachable with persisted keys/time0.
175 has one real CBS News Sunday Morning66345462 capture in progress, single
MPEG2-TS segment; use existing recording Watch only, never retune/cancel it.
232 health is unreachable, so no capture/restart/idle claim. Stock175 stays
untouched. New bounded driver proves actual transport, near-edge->0/backward
landing, advancing A/V and byte growth; snapshots/restores preferences/power.
Build/affected gates pending; install Pro only after non-Pro qualification.
No commit/GitHub release/comment authorized this turn. Both orders408 reviewed.

## RESTART-001 client-only111 installed / user confirmation (revision407)

111/code2101120 final FEA83AE48DA6CDD42661CF884E5B75AA12B9F5FCE4EAFF68CD6D93F9F8BAB412
installed Pro29 and non-Pro25. Pro package path/hash/version independently
match. Original Sunday Today66345457/position,249preferences/-450ms retained.
Final TV48 full-screen1920/no popup, actual reviewed program picture,16.001s
normal clock/video13763->14695/audio7332->7818 pass. Pro remains playing.
44's decoder/media passed but channel prompt blocked fullscreen; cancelled
only the prompt.47 used window-only Full Screen On (wrong oracle), corrected
with the existing TV playback-OSD command. No channel change approved.

Shared MediaCmd/MediaThread one-shot now handles stopped/ended retained
ordinary Push FLUSH after completing the reply. Stock negotiated type5 reload
owns its target/new reader; no guessed seek/private event/runtime MCP plugin.
Normal playing/paused seeks, Fixed, Pull, DVD excluded;250ms dispatch bound,
no timer/retry. Retained Media339 and final GSY System->Media343 prove actual
reconnect and near-zero advancing A/V, then120933/120506ms seeks without another
reconnect. Stock log45 independently witnesses target0/new reader within201ms.
Natural SageMC Media340/legacy41 restart shows actual near-zero picture/CC,
but opened fresh readers already: separate UI/backend controls, not the new
retained trigger.41 distinct affected JVM/99 host/build/source checks pass.

36 was not a new reproduction (user clarified).37/38 local STOP/public Play
was an oracle mismatch,42 manual popup setup unqualified. No new field failure
inferred. VCE-013/MCP-COMPANION-TS-001 deferred/not deployed. Stock175 Sage.jar
still d76ded98... unchanged, no server plugin/config/FFmpeg/service restart.
No commit/release requested or performed. Compact results/RESTART-001/RESULT.md
preserves scopes; completed/corrected raw36..48 retired under root deleteme.
Original27..30 parent failure evidence remains active. Both orders407 await
only user's original Pro Stop/Restart confirmation; do not repeat unrelated
matrices or completed qualification. Do not claim a full IJK/receiver gate.

## RESTART-001 client-only111 candidate (revision406, 2026-11-08)

User clarified no new restart failure occurred now; healthy Pro36/Sunday Today
read-only snapshot is not another failure. Preserve original27 as authority.
Stock175 Core hash still d76ded98... unchanged. No plugin/server restart.

Candidate111/code2101120 APK C9EFD93FDF0C2E74BA15FD9D482DA24EB2433027FD5EF58F45B896548F940162
implements RetainedPushRestartPolicy in shared MediaCmd/MediaThread: actual
and selected Push only; FLUSH of stopped/ended retained decoder marks one
request consumed after reply. Existing negotiated type5 reconnect asks stock
VideoFrame to free/reload its reader at its own position. No inferred zero,
client seek, new protocol or normal MCP dependency.250ms local dispatch budget;
no retry/timer. Wire STOP tracks EOS-masked stop; normal playing/paused seeks,
Pull, Fixed and DVD excluded. Five policy JVM/source/build checks pass.

Non-Pro before/after seam37/38 used local debug STOP but public Play, which
Core can ignore because its own state is already PLAY. Corrected harness
uses local PLAY; do not call those gate failures new reproductions. EOF can
mask local STOP as EOS_STATE; latest candidate accepts both. Physical39 with
updated APK/harness active, not qualified. Pro still110/-450ms; do not install
111 before actual zero-restart/positive-seek/reconnect A/V gates pass.
Next retain settings and use only affected gates; no publication requested.

## RESTART-001 client-only direction (revision405, 2026-11-08)

User requires all fixes to prioritize the client; server/extension changes
are a last resort after an evidenced client/protocol limitation, then Core
only after plugin alternatives. Workspace rules and Android workflow now
state this explicitly. The prior plugin-next action below is superseded:
VCE-0130.1.1 and MCP-COMPANION-TS-0010.1.7 stay local/deferred, not installed,
and the175 restart question is superseded. No server changes or restart.

110 surface correction remains installed/qualified; stock zero-restart still
open. Next inspect stock MiniClientSageRenderer media reconnect/reload and
Android MiniClientConnection's forceMediaReconnect/installMediaReconnectSocket
path for a bounded client correction preserving target/GFX and all players.
Do not infer restart0 from FLUSH or blindly reconnect every seek. Pro user
changed to growing Sunday Today66345457 (two segments); fresh checkpoint
required before controls, segment-relative and total times differ legitimately.
Keep Pro-450ms/preferences and non-Pro state. Both orders405 updated; no
new runtime/physical pass, commit or publication claimed by this policy edit.

## RESTART-001 surface handoff / plugin gate pending (revision404)

110/code2101119 installed on Pro29 and non-Pro25, independently queried Pro
base.apk SHA52FEF47DB9527089010D1C2270A5DCDB43F283F857378C08ED4657CDC8FCF93B.
Pro install/smoke33 passes249prefs/-450ms restored. User had changed to SVU
66300913 before its fresh checkpoint; do not claim33 replays earlier66300914.
Non-Pro109 baseline32 reproduces audio639/video0/hidden surface after existing
debug STOP + public stock Seek/FLUSH + debug PLAY.110 Media3 gate34 and
independent legacy35 pass with valid/shown surface, advancing A/V, positions
63696/63669ms and independently reviewed program screenshots.136prefs/power/
disconnected state restored.31's BUFFERING-only oracle was corrected to accept
prepared READY as well, not hidden by a production change. Client sub-gate
complete;82 affected host tests,3 selected Android JVM/build/project/manifest/
diff/order404 checks pass. No full IJK/receiver/HDMI-wide matrix claimed.

Still OPEN: actual stock zero/EOF restart gap. Optional Client Extension
VCE-0130.1.1 TS hook and Core MCP MCP-COMPANION-TS-0010.1.7 fixed commissioning
controls are implemented/local stock-JAR tested, not deployed/physically
qualified/published. Runtime TS playback needs no MCP; no private fields or
Core copy. Only explicit0 -> public stock MiniPlayer.seek(1ms), default-off/
per-UI/lifecycle/other-seek/third-party guards. Actual stock JAR bytecode
verified target reset omission in zero shortcut.232 authenticated read-only
activity/companion probes time out; no idle proof.175 restart question pending,
no authority/window/restart/Core/plugin/config/server mutation inferred.
Next continue safely available stock plugin before/after, Off/Disable/other-UI/
restoration gates once authorized/reachable. Do not repeat completed client
surface prerequisites. Compact results/RESTART-001/RESULT.md; raw original
failure remains parent active/SEEK-00227..30, current comparisons31..35.
No commit/release requested or performed. Both orders404 prioritize remaining
plugin gate before SEEK-002 field recurrence. No Core MCP .jar is required by
normal runtime workaround; it only keeps test controls bounded and repeatable.

## RESTART-001 new field failure (revision403, 2026-11-08)

User109 Pro175 Law & Order66300914 restart black/past end, then audio-only.
Snapshot27/diag28/server27 preserve exact state: 65KB replacement payload,
BUFFERING/playerposition0, hidden invalid surface, raw server3730479ms beyond
3599999ms guide duration. Stock6:47:12 Seek0 is immediately undone by
FastMpeg2Reader stale target3598 -> old EOF. Verified seek(0) source does not
clear private pending target; MiniClient FLUSH carries no target. Separate
Core parser issue, not inferred from video rendering or proof of credit cause.
Public Seek1ms29 resumes audio but surface stays invalid. Exact public Close/
Watch30 recovers original source near19405ms with video1075/audio614/valid
surface and unchanged-450ms. This is recovery, not permanent stock parser fix.

Client cause: Base.stop hides SurfaceView GONE. ExoStart only restores output
if decoder IDLE; an intervening FLUSH prepares before PLAY, so that branch is
missed.110 shared Base.play now restores only GONE with UI-thread/current-
session/PLAY guards, never background INVISIBLE, no clock/seek/audio changes.
Source normalization pin reviewed98db97f7 in validator/source test.
110/code2101119 built, APK SHA256
52FEF47DB9527089010D1C2270A5DCDB43F283F857378C08ED4657CDC8FCF93B.
Pro guarded install/smoke33 passes,249preferences restored. Non-Pro109 exact
debug STOP + public Seek/FLUSH + debug PLAY seam32 reproduces READY/audio639
but video0 and hidden invalid surface.31's BUFFERING-only oracle was too
strict; READY is equally prepared, so it is not a distinct product failure.
110/non-Pro same regression34 currently running after install; then independent
legacy check. Real STV zero/EOF restart remains separate/unfixed; evaluate
stock-compatible player hook before Core.175 plugin-only restart question
pending; no new permission inferred, no Core/config/plugin/restart performed.
Both execution orders403 prioritize this fresh failure before field follow-up.

## SEEK-002 candidate109 qualified handoff (revision402, 2026-11-08)

Current109/code2101118 is installed on Pro29 and non-Pro25, preserving data.
Build/independent Pro installed APK SHA256:
E6D819F66C4CC148B3550C6CD62848070422C290214024A351D32CA1600FD827.
Ordinary Push wire credit128KiB bounds outstanding pusher work;4MiB ring,
decoder buffers/keys/targets/audio offsets stay unchanged. Explicit Media3
NETWORK wake ownership corrects the verified MAX-detector implicit-NONE
side effect; its relationship to prior TCP loss remains unproven.

Pro stock175: wake-lock acquire/pause/resume/Home/release passes;24 real remote
SNL seeks and6 public seeks pass (frame237..1086ms/READY436..1309ms).
Same Ask60581821 continuity comparison that failed108 at121.96s now passes
150.1s with advancing A/V, client/server gap2178..2410ms (<3000ms), no player
error and real ENDED at EOF. These are callback/clock gates, not fresh physical
speaker/HDMI A/V calibration. User's249 preferences/-450ms remain unchanged.

EOF gate's old cleanup accepted Seek without actual playback restoration.
Read-only24 caught BUFFERING/no A/V at the tail; do not treat that ACK as a
restored position. Helper now guards exact source, closes/reopens only its
own ended file, seeks and requires actual advancing A/V/settled position.
Recovery25 physically verifies original60581821 at1291805ms, offset-450ms.
Two new helper tests protect source guard and verified EOF restoration.

Non-Pro109 stock175: six same SNL Media3 seeks pass frame309..576ms/
READY444..753ms; six independent legacy Exo pass251..337ms/516..1060ms.
Both restore136 preferences, power and disconnected state. Shared wire policy
tests cover DVD/Pull exclusion, custom payload floor/FLUSH, bytes and EOS.
IJK/physical HDMI/receiver matrices not rerun; no unrelated-matrix claim.
33 Core/3 Media3 JVM tests,80 host tests, build/project/task-order validation
pass. Final manifest/diff checks accompany this handoff.

Compact authoritative evidence: artifacts/results/SEEK-002/RESULT.md; unique
failure/JVM/TCP and candidate109 reports remain active for field comparison.
Superseded107/108 installed APK copies retired recoverably to root deleteme,
matching workspace-relative paths; root CLEANUP_REPORT records hashes.
.175 Sage.jar remains D76DED981B9BC51E25B9CEC821B6ABEB771B46C2996DC45E453349B5E703FCB0;
no agent server restart/Core/plugin/config change. No commit/release requested
or performed. SEEK-002 remains open for recurrence feedback on this installed
candidate; original post-FLUSH15s case remains a distinct unproven cause.
Both execution orders402 advance from completed local qualification to field
recurrence evidence; do not rerun all matrices or add blind recovery.

## SEEK-002 candidate109 (revision401, 2026-11-08)

108/code2101117 installed/independent Pro readback B97D3395.24 remote and6
public SNL seeks pass: remote frame266..609ms, READY444..934ms, before-state
to-frame1019..1542ms. Settings249/offset-450 preserved, original file/position
restored. Active matched-remote15/public16/witness15.128KiB wire cap observed.
150s continuity17 stopped121.96s: advancing A/V but server clock4954ms behind
client,3160ms no media header, all replies locally completed/free131072.
This is not a full fix; EOF gate not reached. No counter/threshold weakening.

Exact upstream Media3 1.11.0 ExoPlayerImpl lines458..471 proves detector MAX
implicitly switches default wake mode to NONE. Pro dumpsys Wi-Fi had123
acquired/123 released/no held lock.109/code2101118 explicitly selects
C.WAKE_MODE_NETWORK only for ordinary server Push; adds normal WAKE_LOCK
permission. Media3 owns release at pause/free, no Activity-wide lock or
persistent settings. Relationship to TCP loss unproven; configuration bug is
verified. Retain128KiB credit. Build session51395 running, targeted Core and
Media3 timeout policy tests; next guarded Pro install, actual Wi-Fi lock
acquire/pause/release/Home, matched remote/150s/EOS and idle non-Pro legacy
smoke. Pro still108 with prior playback restored; do not claim109 installed.
All current results under active/SEEK-002; update compact result before raw
retirement. No stock175 Core/plugin/config changes/restarts by agent, no
commit/publication. Both orders401 keep SEEK-002 first.

## SEEK-002 candidate108 (revision400, 2026-11-08)

107/512KiB is insufficient.35 JVM/77 host checks, independent Pro APK readback
66F0F52F and20s Push smoke pass,249 settings restored. External175/OpenDCT/
unrelated-container restart interrupted qualification, not performed by agent.
Cold UI initially failed fullscreen oracle despite advancing A/V; after Main
Menu settled, confirmed SageMC OSD and restored60581821/350055ms/-450ms.

107 SNL public12 seeks pass, third remote key waits15.220s before first frame
(FLUSH->frame427ms/READY582ms), landing+457ms. Synchronized TCP Send-Q393138/
lost272/backoff3/cwnd1/RTO1920ms; same pusher-lock/checkLazies wait, reply worker
socket read; client waiting header/all replies locally written/max38ms.
Original397 post-FLUSH case stays separate. Active public12/remote13/witness12.

108/code2101117 reduces credit128KiB, retains bootstrap/larger forced-payload
floor,4MiB ring, keys/targets/audio/DVD/Pull/EOS boundaries.33 affected JVM and
APK build pass; B97D33952C2F973CC5C754C425D115BDF847E7A46FF3283FB639D23104A62EBD.
Guarded Pro install/smoke14 running. Next original-source remote skips and
throughput/150s/EOS before success claim. No Core/plugin/config/server restart,
commit or publication. Both orders400 keep SEEK-002 first.

## SEEK-002 candidate107 (revision399, 2026-11-08)

User resumes task. Bounded Pro current-file18 seeks pass/restored, then matched
SNL106 test captures a long wait before FLUSH. Stock JVM snapshot proves
VideoFrame seek blocked on decoderLock held by Pusher in FastPusherReply.
checkLazies; reply worker socket read. TCP Send-Q477702/unacked330/RTO4112ms.
Frame313ms/READY464ms after FLUSH; this stage differs from original397's
post-FLUSH header gap. Preserve both, no claim of identical cause.
Original Ask This Old House65798976/22432ms was restored to23420ms, playing,
offset-450ms unchanged. No server changes/restarts. Private witness03 and
matched-public03 in active/SEEK-002. Remote phase did not run after failure.

Candidate107/code2101116: OrdinaryPushCreditPolicy at shared MediaCmd wire
reply bounds credit512KiB after first real ordinary payload; ring remains4MiB
and decode buffers unchanged. INIT/OPENURL reset bootstrap, FLUSH preserves
learned custom payload floor to avoid forced-size deadlock. DVD/Pull/Direct,
negative EOS, keys/targets/audio untouched. Diagnostic fields separate last
completed wire credit from physical player free bytes. Focused JVM/host tests
and APK build underway. Next install guarded107, verify actual wire credit,
rerun only affected matched Pro175 public/remote and continuity/EOF plus
ordinary Push backend smoke. Harness now measures landing from device first
frame, not request wall wait; excessive request latency fails independently.
Both orders399 keep SEEK-002 first. No release/commit requested or performed.

## SEEK-002 intermittent client investigation (revision398, 2026-11-08)

User authorizes a client fix, cites working HD200 and confirms most seeks work.
No Core/plugin/configuration changes. Non-Pro25/AFTMM idle/disconnected before
test; installed existing106/code2101115 APK3B780F26 and exact-context stock175
SNL66330911 GSY(System)->Media3 Hardware actual Push baseline. Six forward/back
seeks including4613031ms: first frame301..720ms, READY495..812ms, clock error
-463..-3584ms inside existing5s tolerance. Non-reproduction, not a fault fix.
136 preferences, power and disconnected state restored. Pro never controlled;
latest read-only state shows actively playing stock175/Push at offset-450ms.
Asked permission before interrupting that viewer for matched testing.

Next reproduce the rare Pro failure and compare legacy stock-protocol buffer/
seek behavior; no speculative timer, duplicate seek or backend restart. No
header for14.8s in the historical incident, then prompt frame. Exact-offset
bounded SMB reads now8..19ms warm cache, not historical I/O proof. Comskip
overlaps but cause unproven; current TCP counters cannot attribute the past
event. Read-only SSH/stock server installation unchanged, no restart. Both
orders398 prioritize SEEK-002. New helper mcp_push_seek_delivery_test.py and
focused contracts; active baseline01 retained, compact results updated.
No new packaged runtime fix/build/version/release claimed.

## SEEK-002 new Push witness (revision397, 2026-11-08)

User reports long pause after skipping106/Pro29/stock175, then pauses playback.
Read-only source/server/client correlation captures SNL66330911 completed7GB
TS: server FF02:08:47.872 -> seek/FLUSH48.086..101 -> first replacement bytes
02:09:03.085 -> first frame03.259/READY03.371. Schema2 incident15.253s with
14.833s waiting_header, equal completed command/reply counts46557, last local
Push reply4MiB free, max dispatch167ms/write52ms, zero socket failure and media
worker waiting in socketRead0 for next header. Actual Push agrees with selected
dynamic/Push; GSY(System)->Media3 hardware MPEG-2/AC-3, current offset-450ms.
Server seek/read preparation is implicated; exact disk/parser/lock cause is not
proven. Final seek refinement is7ms, not the entire15s. postSeek=false is a
diagnostic heuristic miss contradicted by explicit FLUSH/remote/server evidence.
No play/pause/seek/settings/server/APK mutations. User PAUSE02:10:15 and later
server PLAY02:12:30 exist; tool did not send either. Docker Desktop was stopped;
started/reused SDK container/persistent identity to read ADB. Unique active/
SEEK-00220261108 evidence retained; compact results/SEEK-002/RESULT.md updated.
Both orders397 reviewed unchanged: narrowed evidence, no dependency/matrix
change or speculative fix. No new release/build.

## STALL-002 COMPLETE (revision396, 2026-11-03)

User requests troubleshooting changes/install on Pro. Candidate106/code2101115
adds numeric per-connection media socket-stage timing, partial-read progress,
Push data versus empty polls and reply write/flush durations/free bytes. Existing
optional diagnostics setting gates collection; no protocol/recovery/player/
BaseMediaPlayerImpl change. Schema2 incidents carry ID/wall/monotonic clocks,
selected versus actual mode, one bounded off-main media worker stack after1.5s.
Server correlation/TCP metrics are explicit unavailable; no fake remote ACK.
First build's preference constant corrected to AndroidPrefStore.STREAMING_MODE.
Final build,31 selected JVM,90 host/source checks pass. Installed and independent
Pro base.apk readback SHA3B780F26BAC020F23760D362793EE92E85AB03F67B7956F6C9F512E08C19F087
match. Final stock175/Pro GSY->Media3 hardware Push23.428s smoke has advancing
video325->1719/audio216->942/clock6214->29728, packet/reply counters advance,
zero socket failure and visible normal Today picture.249 preferences restored,
offset-375ms unchanged; initially disconnected client returned disconnected.
No server/Core/plugin/restart/power/commit/release. First schema2 long-stall
field incident awaits recurrence, not a claimed upstream fault correction.
Compact results/STALL-002/RESULT.md. Raw retirement command was blocked before
execution; seven owned files/60769487B remain active/STALL-002, recorded in
root artifacts/CLEANUP_REPORT.md; no second staging copy/deletion. Active
candidate is source/dev/.../android-tv-debug.apk; canonical firetv104 retained
as rollback, not relabeled106. Both orders396 return to parent STALL-001.

## STALL-001 OPEN (revision394, 2026-11-03)

Read-only Pro29/AFTKRT105/stock175/SageMC inspection captures reported16.753s
stall at07:40:56.943..07:41:13.695 CST. Selected dynamic/Push is actual Push,
GSY(System delegate Media3)/hardware MPEG-2/AC-3. Growing Today66270563;
user offset now-375ms, unchanged. Byte pipe empty/free4MiB, no Push arrival for
13.139s, no blocked write, no seek/FLUSH/error/reprepare. Delivery resumes and
playback recovers naturally. Not the prior stale-duration bug or Pull mismatch.
Existing stock server/OpenDCT logs and WLAN counters cannot determine whether
producer, server pusher/storage or network stopped delivering; avoid attribution
from cumulative errors or unrelated later locator timeout. Minimum evidence in
active/STALL-001, compact results/STALL-001/RESULT.md. Diagnosis-only: no controls,
settings, install, restart, Core/plugin change or publication. Both orders394
prioritize bounded source/send/receive correlation; SEEK-002 still open.

## SEEK-002 OPEN (revision393, 2026-10-30)

User authorizes honoring actual Push. Candidate105/code2101114 adds a pure
isForcedPush policy for legacy dynamic/explicit push, suppressing Pull containers
only after MIM Direct precedence. Pull/SMB/Fixed and all prior104 changes stay.
Build/affected tests and actual same-engine Pro175 seek/150s/EOS gate in progress;
no publication, keys/audio change or server restart. Physical helper now selects
Push without temporarily spoofing a different backend's capabilities.

User requests interactive testing: automation has stopped and Pro105 is left
connected to175 at SageMC My TV. APK071E4F74F0BFE7E93446BD97B81A9C2BEFADAFA87633ED67753B26293AA0E7E0
is installed; build,22 focused JVM,100 host tests and source validation pass.
Actual same-engine Push negotiated. First seek FLUSH->frame470ms/READY598ms,
host observation1093ms, but a snapshot shortly afterward still held position0
and was21609ms behind the elapsed-adjusted target. Do not claim completed
latency/landing qualification: distinguish startup settling from a real defect.
Private preference restoration verified, but automatic re-Watch errored; readback
confirms normal connected My TV, not restored advancing playback. No subsequent
playback controls; user may start a recording. Gate01 raw remains active.150s/
EOF regression was not reached on105; previous104 results stay separate.
User subsequently reports "Skipping is better" on the installed105. Retain
that interactive observation separately from the incomplete automated landing/
continuity gate. Leave the Pro untouched for continued user testing.

Clarification: user selected UI **Push**, not Auto/Pull. UI/MCP persist it as
legacy `dynamic`; negotiation still advertises Pull containers. Fresh snapshot02
confirms selected dynamic/actual Pull on175. Treat this as a client selection/
negotiation mismatch, not user error. The next correction should evaluate honoring
explicit Push before making unrelated Pull tuning changes. No runtime/settings change.

User reports sometimes-delayed skipping on Pro after104. Read-only ADB/saved
session captures confirm actual Pull/GSY->Media3/hardware MPEG-2 on175, not the
previous Push timeout path. Around02:16:20 final forward dispatch16ms, first
frame7888ms/READY8021ms and17 range opens. Final backward dispatch13ms,
first4890ms/READY5088ms and11 opens. Buffered control205/220ms; applied targets
match requests. No corresponding player error. Trace/source put delay in
out-of-buffer TS range/probe/loading, but precise I/O/CPU/cache contribution
needs matched measurement. Auto's actual transport differed after reconnect;
capability code itself matches100/current, so do not blame104 without proof.
No playback controls, settings/APK change, server restart or implementation in
this diagnosis. Later optional ui.state query found no registered Pro context;
did not reconnect it or attribute that to a crash. Preserve raw active/SEEK-002;
compact report results/SEEK-002/RESULT.md. Both orders392 prioritize bounded
seek investigation; PUSH-001 remains complete for its150s ordinary-Push scope.

## PUSH-001 COMPLETE (revision391, 2026-10-29)

User requests correction after Pro29/stock175 Media3 Push skips every minute,
keeps playing and displays incorrect timeline. Actual installed0.5.100/API30;
private traces show cached2512ms duration, advancing A/V, playing-not-ending
timeout near62500ms then local reprepare/clamp. Fresh repeat captured15:01:52.
Final candidate0.5.104/code2101113 replaces ordinary-Push progressive sources on FLUSH
while retaining the byte pipe, captions/offset wrappers and server anchor. Only
the stale-duration detector is relaxed for ordinary Push, not DVD/HTTP or genuine
buffering/no-progress. Existing growing-Pull policy remains independent.
Stats/web/debug now use the same calibrated Android MediaCmd clock as wire
replies rather than raw mux-write-end. FinalAPK A0BCBC20909B5CE2B1BCC27ACEB3B3463DBD6D3F89BB9C4AD70A5796BF275BB3
independently read back from Pro. Actual GSY(System safely delegated to Media3)
hardware MPEG-2/AC-3 Push on175 passes29405ms tail -> fresh unknown duration,
150.1s A/V progression,69..82ms server/client gap, zero player error/rebuild
and real ENDED at EOF.20 focused JVM and affected host/source/build/validation
gates pass.242 preferences restored, passthrough/-300ms unchanged; independent
readback confirms original dynamic/Pull playback advancing at restored position.
No server/Core/plugin or keys change, no commit/push/release. Both orders391
return to GREEN-001; user can test installed104. Compact authority is
artifacts/results/PUSH-001/RESULT.md; baseline compact report retained and
completed/corrected raw retires to root deleteme. Prior GREEN-001 changes preserved.

## GREEN-001 OPEN (revision389, 2026-10-19)

User reboot restores the exact7.1 windowed preview; HDMI06 now shows normal
picture at unchanged452x254/1280x720 MTK buffer geometry. Failed02 drops257/
renders13 while clock advances4815ms/audio/buffer continue; working full-screen
03 renders258/drops0 across4281ms. Postboot07 same GSY/Media3 Hardware/Pull/
Auto renders~59.7fps but is explicitly full-screen, not preview-cadence proof.
Current server BG property black. A transient windowed decode/presentation
state is proven, not its exact trigger or faulty client/driver code. No runtime
fix or settings/server change justified yet. Keep focused trigger/recovery
investigation open; retain minimum failure/recovery A/B, no broad matrix.

Read-only non-Pro25/stock175/SageMC inspection confirms Vibe0.5.103 has a green
small live7.1 Program Info preview in independent HDMI, not merely screencap.
GSY resolved Media3/actual Pull/hardware OMX.MTK MPEG-2.452x254 surface valid,
clock835390->840205/video908->921; repeated flushes. User then confirms working
full-screen; HDMI03 shows normal broadcast/CEA, same backend1920x1080 surface,
clock968050->972331/video2890->3148. No playback/key/settings change by tools.
Original1.14.0 also had green preview, but that does not explain away Vibe.
Root cause remains unproven: investigate windowed composition/surface/resize
and decoder presentation rather than declaring a stopped stream. No runtime
fix, server change, restart or new release. Preserve active/GREEN-001 A/B until
diagnosed; compact artifacts/results/GREEN-001/RESULT.md. Both orders389 put
this focused task before conditional backlog, not another broad matrix.

## RELEASE-003 COMPLETE (revision387, 2026-10-19)

Android v0.5.103 published2026-10-19T21:08:09Z at:
https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.103
Immutable source0f4c2692e92ce2bdea2fdf81fa119c87c2cc621c has green required
CI39324804279. Four independently downloaded public assets match GitHub and
canonical digests; APK17dc88c5/sourceZIPe393d510. Exact1692-file source ZIP,
safe paths/content hashes and clean source provenance pass. Package/signing,
versionCode2101112 and the RESUME-001 physical candidate are unchanged.
No device/server/plugin mutation or issue comment during publication.

Both execution orders387 remove RELEASE-003; conditional ONN-003 evidence is
next, not a new broad matrix. This documentation follow-up does not rebuild,
retag or replace the qualified release. Compact authority is
artifacts/results/RELEASE-003/RESULT.md; canonical packages stay in
artifacts/releases/v0.5.103. Reviewed disposable staging/raw is retired to
root deleteme with original relative paths and hash checks.

### Pre-publication evidence (revision386)

User authorizes Android repository push and GitHub v0.5.103 publication.
Retain the exact RESUME-001 tested APK17dc88c5/code2101112 and existing
development sideload identity. Run local CI-equivalent source contracts and
package/manifest checks before pushing; require green exact-HEAD remote CI
before publishing APK/source/checksums/provenance. Independently download and
verify public assets. No unrelated device matrix, plugin update or restart.
Prior RESUME-001 physical/build/unit evidence below remains authoritative.
Local full source preflight caught a stale0.5.102 version assertion and hard-
coded scheduled-gate capture-owner addresses before any push. Corrected the
version contract and required explicit shared owners/configured serials;26
resume-oracle,57backend and13environment focused checks pass. Runtime/APK
remain unchanged. Dependency download certificate failure was handled by
verified host downloads and offline container installation, not disabled TLS.
Corrected local CI-equivalent source suite:902tests pass/5documented skips;
full project validation,1692-file manifest and debug-variant package/signer
inspection pass. Shared build-env pilot34402124 has greenCI39133370623.
The required new Android commit's green CI is recorded above.

## RESUME-001 COMPLETE (revision385, 2026-10-19)

The local0.5.103/code2101112 debug candidate is installed on non-Pro
192.168.10.25/AFTMM/API25. APK SHA256:
17dc88c5de7c0493259c64af4dd792d7ccfe56515d120ad59ae0aff2163914d9.
No commit, release or issue comment was performed during RESUME-001;
publication is now separately authorized under RELEASE-003 above.

Stock175/SageMC real three-minute-padded first Watch passes: actual capture
15:27:00.012 for15:30 airing; server target179988ms equals actual padding,
position222041ms at44754ms age. Same first Watch continues289906->356621ms
with unchanged source/seek and advancing A/V; independent HDMI reviewed.
Raw35's typed MediaFile-vs-Result assertion is preserved as an oracle failure;
corrected36 observes that same session without another Watch/Seek/history reset.
SageMC Save Partial pauses were test UI, not claimed uninterrupted cadence.
Owned test65930211/66047642 used independently idle tuner-1; existing Inside
Edition stayed on-0 and ended on its normal schedule. The test schedule was
shortened to15:37:47.166, recordingCount0/exact file no longer recording.
Its historical manual flag/partial file remain deliberately preserved.

Stock175 Media3/legacy Exo normal resume and IJK growing Stop/Watch/continuity
pass with HDMI and136private preferences restored. Actual IJK MPEG-2 Software
fallback is not hardware qualification. Earlier232 independent/GSY completed-
file rows remain valid; unsupported native System TS is explicitly a Media3
fallback, not native System support. No unrelated full-matrix replay.
Clean66-task build/debug package inspection,30focused JVM cases,81ADB,
33health and affected source checks pass;25physical-oracle checks pass.
No new runtime source change since the installed17dc88c5 candidate.

Manual keep-awake ended: original global7/system2147483647 restored.
Normal test playback advanced Inside Edition's bookmark; nothing cleared or
rewrote watched metadata. No stock Core/FFmpeg/installation file, plugin,
server restart, Pro device, key mapping or audio-offset policy changed.
Compact evidence: artifacts/results/RESUME-001/RESULT.md and resume-gates.json.
All remaining114raw local files/95193278bytes retired recoverably under root
deleteme with original relative paths; earlier111files/92294463bytes likewise.
Original USER_TEST3 share files, canonical fixtures, current APK, source,
credentials, settings and persistent ADB identities remain untouched.
Next: finish authorized RELEASE-003 publication, then conditional backlog in
TASKS.md; do not automatically start another device matrix.

## RELEASE-002 COMPLETE (revision376, 2026-10-16)

Companion follow-up: Client Extension0.1.0 beta is now published/independently
verified; SageTV catalogPR130 submitted/open/mergeable. Native VCE-002/005 and
actual malformed public-navigation007 acceptance complete without Core edits
or175 restart. Future MIM-owned DVD003 is not shipped. Both orders376 remove
VCE-006; next ONN-003 affected-user data. This changes no Android release asset.

Androidv0.5.102 is published at immutable sourcebe30933042f630bda87334daed93ca2e739f9040,
green requiredCI38913450648 (866tests/5skips). Four independent public assets
match GitHub/canonical digests; APK1720478b/sourceZIPe5f40207. Exact source ZIP
manifest1681files and packaged debug signer/API23/ARM32+64 pass. Non-Pro25 has
the tested latestAPK installed with136settings/CC/power restored; Pro untouched.

MCPv0.1.6 is published at7734a58 with four verified assets; catalogPR129 is
MERGED at3f910892. Current regular/Beta generated catalogs contain no MCP
entry, so availability remains pending aggregation. Companion release source
a54267fa has greenCI; GitHub0.1.0 beta public, catalogPR130 awaits review.
Archive remains local. Other publishable repos are unchanged/current.

Publication is complete; this follow-up updates tracking only, not runtime/
versions/signing/assets. Keep release tags immutable and pinned to tested
source; do not rebuild just because documentation is newer. Compact authority:
`artifacts/results/RELEASE-002/RESULT.md` and publication.json. Retire reviewed
completed raw/staging recoverably to rootdeleteme; preserve canonical packages.
Both orders376 remove RELEASE-002/VCE-006; ONN-003 remains OPEN/not reproduced.

## RELEASE-002 pre-publication snapshot (2026-10-16)

User authorizes Vibe source refresh, Android0.5.102 and qualified plugin
publication. Candidate APK1720478be78d473e1de5a0183515b1c4330959b7ea94fca7a7e94e631124f957
is versionCode2101111, same debug package/signer; clean66-task build/strictAPK
inspection pass. Core326/shared154 JVM cases and173MCP tests pass. Local866
source-contract run exposed four stale assertions plus an incomplete scheduling
inventory; targeted159 affected cases pass after fixing those tests/docs.
No playback runtime change was made to hide a failure. Require exact-HEAD
GitHub source contracts before publication, then independently verify downloads.

Final-APK stock175/non-Pro25: real MCP exact-context GPU Motion/Field hardware
MPEG2/Pull generatedSD smoke passes59.952 outputs/s, controls and136prefs/CC
restoration; independent HDMI shows advancing picture. This is final-build smoke,
not new every-field scanout proof; prior004/005 physical barcode gates remain
the qualification. Original-IJK hardware AVC Taskmaster/Pull renders advancing
HDMI (13.020->44.557s), client diagnostic page/API both HTTP200,136prefs and
scoped power restored; Dev disconnected/stopped. Stock server unchanged/no
restart. Windows/Pro/unrelated device matrices were not repeated.

Build-env pilot e9be1e1, Core44d1bc2a, MCP7734a58 and new companion source
f8436462 have green exact-HEAD CI. MCP0.1.6 four public assets verify; matching
SageTV catalog PR129 is open/mergeable with no registered checks, not merged/
live availability. Companion source is public but unfinished VCE-002/005/007
gates block its binary/catalog; archive remains local. No stock Core swap.

## ONN-003 published-build HDMI result (revision373, 2026-10-16)

Independent85s HDMI recordings of publishedv0.5.10004276b8d on non-Pro25/232
show normal timeline dismissal on Media3/Pull and IJK/Push, with physical
Right DURING AutoAspectDebug, FF/REW and pause/play. IJK's selected final-marker
EOF trial is excluded; the corrected early-anchor trial preserves1415 and
advancing video. Use Sage Info, not Amazon-reserved Android KEYCODE_INFO.
No stuck OSD/client runtime fix is proven; exact affected STV/plugin/rule state
and diagnostic while stuck remain missing. Attempted aspect-rule navigation
did not establish a changed rule; Source remained visible. Do not count an
unproven non-Source transition as a passed gate.

Original installed0.5.101-DEV-DEBUG/code2101110 was reinstalled preserving data;
independently pulled APK matches saved SHA256
`8faa188097179b43c153f2f9ae98c4f5e445b29835b755d83382669071a5242b`.
All136preferences restored to GSY/System/dynamic/hardware, session disconnected,
scoped awake ended with original7/2147483647 read back.232 has zero recordings,
UI contexts and clients; protected Sage.jar/rootFFmpeg and bridge8a866bb7
hashes unchanged.175/Pro untouched. Exact savedAPK remains for open A/B identity.
Two traces/compact HDMI contact sheets remain in active/ONN-003; redundant raw
videos, invalid trials and staging retire to rootdeleteme with written results.
Authority: `artifacts/results/ONN-003/RESULT.md`. Both orders373 name the next
missing evidence; no Android runtime edit, commit, release or closure.

## ONN-003 retry (revision371, 2026-10-16)

Non-Pro25/AFTMM/API25 ADB works; installed client0.5.101-DEV-DEBUG/code2101110
last updated2026-10-13. Existing app/build unchanged during this retry. Exact
client444556303031 on232 used `/opt/sagetv/server/STVs/SageTV7/SageTV7.xml`.
Both Comskip and AutoAspect imports and aspect-setting calls are in server
logs. The5.5h MPEG2TS/AC3 fixture already has real edl/txt markers and server
mask=TV; no missing-marker or missing-TV-metadata explanation is supported.

MCP-PLUGIN-COMMISSION-002 fixes test-control scope: use apiUI for STVI
compatibility/enable/readback and require true after reload; Library plugins
are passive. Final232 bridge8a866bb7 passes stock-JAR Java8/six Java/tenPython
and actual selected-UI enabled=true. Core/rootFFmpeg unchanged. This fixes
commissioning evidence, not the reported OSD defect.

Physical screenshots show normal timeline dismissal within12s on Media3
OpenGL/GDX Pull and IJK actual Push after Right and FF/REW; Media3 stop/restart
also clears. Selected Media3 Push/dynamic negotiated Pull, so do not count it
as Push.136app preferences restored to GSY/System/dynamic/hardware; scoped
awake ended and app disconnected. The defect remains open pending the affected
STV identity/AutoAspect rules and a diagnostic report captured while stuck.
Compact authority: `artifacts/results/ONN-003/RESULT.md`; minimum comparisons
remain in active/ONN-003. No client runtime fix, commit or release.

## ONN-003 reopened after incomplete negative control (revision370)

Revision369's closure is superseded. The reporter's same-file success on the
old MiniClient and HD200/HD300 makes a Vibe client parity defect plausible.
The `.232` test already had AutoAspect and Comskip Playback enabled, used the
same Amazon AFTMM/2018 Fire TV Stick4K class, and the 5.5-hour fixture already
carried real `.edl` and `.txt` marker sidecars. Revision369 therefore remains a
useful conditional non-reproduction, but it did not reproduce the reporter's
exact STV/per-UI property state and cannot close the defect. The next gate
compares STV popup state, advanced-aspect acknowledgement and GFX clear/flip
behavior. Do not add a blind forced-hide timer.

## ONN-003 conditional non-reproduction (revision369; superseded closure)

The affected user isolated a dependency on the third-party STVI. The
affected user proved that disabling Automatic Aspect Ratio clears the persistent
timeline. Official AutoAspect1.3.4 and nielm_autoaspect1.3.1 were then installed
through bounded stock plugin APIs on `.232`. The server log proves the exact
STVI import and two active aspect-setting calls. Source inspection proves the
STVI patches `MediaPlayer OSD`, calls `SetAspectRatioMode`/`Refresh` on file
load, and polls `OSDBottomIsOn`/`AARMSPopupOpen`.

Fire TV non-Pro `.25` is a conditional negative control: Media3/Pull/hardware
MPEG-2 played the completed 5.5-hour fixture with AutoAspect, Comskip Playback,
and its real marker sidecars active; a real DPAD Right event showed its normal
timeline and it fully dismissed within10 seconds with AutoAspect active. No
client forced-hide timer was added because that could suppress valid STV UI.
Disabling AutoAspect remains a workaround, not the final client diagnosis.
`.232` ended idle and its Sage.jar/root FFmpeg hashes remained unchanged.
Compact evidence and exact hashes are in `artifacts/results/ONN-003/RESULT.md`.

## EXT-001/002/003 completion (revision366)

EXT-001 is complete. Android 13+ predictive Back is registered and unregistered
with each playback Activity and enters the same SageTV Back-command path as the
legacy callback. The manifest opts in and the temporary restricted-resizability
bridge is gone. API33 Tab S6 Lite physical Back and lifecycle gates pass.

EXT-002 is complete for the commissioned Vibe Core path. A self-generated legal
H.264/AC-3 BDMV proved that stock Core incorrectly tries to Pull its directory;
stock `.175` was not modified. The narrow `.232` correction retains Blu-ray's
existing server Push streamer, while Media3 now safely turns Sage's 192-byte
M2TS Push into ordinary 188-byte TS. Shield hardware playback, seek/pause and
ordinary-TS regression pass. This Core dependency must remain explicit rather
than claiming stock-Core BDMV support.

EXT-003 is complete for secure-decoder selection. The isolated debug-only gate
uses Axinom's current published DASH/Widevine vector and entitlement. Shield
reports Widevine L1, obtains the license and selects
`OMX.Nvidia.h264.decode.secure`. Android then correctly rejects protected output
through the non-HDCP HDMI capture sink; that is expected protection enforcement,
not a license or codec-selection failure. The activity is absent from release
manifests. Compact results are under `artifacts/results/EXT-001..003`.

## EXT-005 completion (revision365)

EXT-005 is complete on Shield Tube `.68` against unmodified stock SageTV
`.175`. Advanced Video exposes only Auto, 32 KiB, 64 KiB and 128 KiB for the
legacy `PUSH_BUFFER_LIMIT` capability. Auto sends an empty property so old and
stock servers retain their historical 32 KiB fallback. Invalid or oversized
values normalize to Auto; 512 KiB is deliberately absent because stock Core
clamps the effective pusher size to 128 KiB. This controls the server's maximum
Push write payload, not the client's unchanged 4 MiB ring capacity.

The installed candidate SHA256 is
`fdc848e22460cabb72e1ad11c2e655ca0061f11eb5d47a098dc5fe0354f85f2a`.
Actual legacy Exo MPEG-TS Push measured exact 32768/65536/131072-byte payloads,
lower write-command cadence as the selected size increased, observed maximum
write times of 1..6 ms, no sampled audio/video drops, stable heap, successful
server FLUSH/output recovery, pause/resume and recording-to-Live-TV transitions
for every choice. First-frame wall time ranged from 7.882 to 8.372 seconds and
did not improve with larger writes, so Auto remains the recommended default;
64/128 KiB are troubleshooting options rather than claimed optimizations.

The MCP state now includes configured/effective limit, heap and datasource
write/block/free-space counters. `mcp-push-buffer-matrix` defaults to legacy Exo
because Media3 correctly advertises MPEG-TS Pull and therefore cannot prove this
Push property with the same fixture. The harness enters Live TV once and uses a
direction-aware seek so a retained resume point cannot create a second-tune or
EOF false failure. Focused source contracts pass and the Android changes are in
the prior clean 66-task build. All 45 preferences and Shield power values were
restored; `.175` was not modified or restarted. Compact evidence is in
`artifacts/results/EXT-005/RESULT.md`.

## CODEC-001 completion (revision364)

CODEC-001 is complete on stock `.175` and non-Pro `.25`/API25/mantis. The exact
IJK Pull/hardware Taskmaster failure was not a bad SurfaceView or a universal
MTK decoder limit: its MPEG-TS read began mid-GOP, FFmpeg supplied 106 bytes of
valid Annex-B SPS/PPS extradata, and IJK k0.8.8 discarded it while configuring
MediaCodec. The MTK decoder consequently saw slices before parameter sets and
entered fatal state `0x80001005`.

The narrow native correction supplies existing H.264/HEVC Annex-B extradata as
MediaCodec `csd-0`; it does not rewrite packets, change configuration-record
handling, blacklist hardware, or alter transport, Core, FFmpeg, SDL, clocks, or
surface ownership. Exact reproduction now logs the 106-byte CSD, selects the
same `OMX.MTK.VIDEO.DECODER.AVC`, emits `first_video_frame`, advances playback
with nonzero decode/output and displays the expected physical picture. Focused
13 tests and the clean 66-task build pass. Installed debug APK SHA-256 is
`8faa188097179b43c153f2f9ae98c4f5e445b29835b755d83382669071a5242b`.
The 136-setting transaction and stay-awake values restored; stock `.175` was
not changed or restarted. Compact proof is in `artifacts/results/CODEC-001`.
The optional short generated-fixture repeat finished after the requested pause:
hardware first frame, normal completion near 7.9 seconds, and full settings/
power restoration are supporting evidence, although its nonzero short-fixture
harness result is not promoted to a strict PASS. A later Fire OS ADB-offline
transport is not counted as codec evidence.

## Current4A completion (revision363)

INTERLACE-004..007 are complete for their affected supported scope on debug
APK SHA256 f521ef1a0af3d28fd7a9148c3a382c3074c23ddfb1f344d474919819076cf97a.
Stock175/non-Pro25/API25/mantis qualifies original-field Client GPU MPEG-2:
Media3 Pull NTSC59.8459fields/s and PAL49.9052, independent legacy actual
Push59.9099/60026520bytes, seek/pause/resume, Home/surface recreation and
generated CEA display. Existing Teletext/DVB AVC bypass evidence remains valid.
Media3, legacy and both actual GSY delegates retain their qualified identities.

Boundaries are deliberate: IJK hardware on AFTMM and Android System have no
usable GPU ownership path; IJK software Auto/Fast/YADIF remains. HD full-field
falls back while HD Frame stays supported. Native authored DVD A/V works, but
its program-stream callbacks report gpu_source_field_phase_unavailable, so the
client does not invent pairs. No CPU readback, A/V/caption/source clock, seek,
stock Core, plugin, FFmpeg or server restart change. Compact results are under
artifacts/results/INTERLACE-004..007. The known non-Pro GSY/System, Dynamic,
hardware, Auto-deinterlace, native-DVD profile and server CC are restored.
Lifecycle/DVD runners now own private checkpoint/restore paths. Windows is not
needed; do not rerun completed4A or historical matrices without an affected
shared change.

## Historical4A investigation through revision362

CURRENT installedB4C51BDAD37879D8DAA12FB642BCF052CD8449D2FF4BFFC8E11A550BBD9C50F8:
experimental separate GLES2/standard EGL-fence prepared-field presenter, commissioned
API25/mantis explicit unprobed Field only; actual positive original woven pair
required before worker/display creation. Four retained slots, ready/read GPU
fences, epoch-safe reuse, one output per independent display tick. Input OES
acquisition cannot block that display looper. Deadline/late/backpressure/audio
unchanged; no CPU readback/new master clock/native/Auto/Off change.
87D1/5D431/30BA/64EF all FAIL0outputs/~607..620ms image acquisition, including
single GLES3 context. Shared display is NOT necessary for that regression;
GLES3 input withdrawn. GLES2 input restored; Java EGLExt lacks KHR functions,
so small owned JNI bridge uses standard EGL fence/wait/destroy with current
display and EGL_KHR_fence_sync/EGL_KHR_wait_sync/GL_OES_EGL_sync guards.
No driver/codec code, client GPU wait/readback, audio/master/source-time change.
NDK21 Gradle packages both ARM ABIs; ELF/four JNI exports/16KiB LOAD align pass,
debug strip warning retained, not a playback or missing-library inference.
Initial no-prior-read barrier omission retained only as harmless ordering
optimization, NOT cause/fix proof. Four slots/epochs/strict real-read fences.
Retrieve current real-MCP GLES2 fence gate and matched HDMI before another
Watch/install/capture.58focused source/probe/capture/fixture tests/build/install
prove static boundaries only. No full-field or lifetime PASS/publication yet.
Before another install, graceful selected-device prepare and actual Success.
Nominal ro.opengles.version196610 did NOT qualify actual GLES3 video input;
helper resource/context creation and EGL2-fence availability must still
physically qualify, never guessed from platform/version capability.
Widened preparation admission DC09 FAIL83ms late and is WITHDRAWN; old
one-field rule restored. A917 profile AND unprofiled FAIL81ms,131prefs/CC restore.
PAL BFF spatial/coded-budget COMPLETE:64woven/64correct filtered selections,
independent25distinctpictures/s Frame mode despite50GPU submissions.
HD canonical1cb57d5d90s1920x1080 verifies source IDs/SHA/exact65944762;
isolated F30 inspect64woven/33.33GPU/57.42decoder/clock.97926 and moving HDMI
qualify the post-probe inspection correction, not full-field timing.131prefs/
CC restore; no repeated completed geometry/Windows gates. Both orders362
current;004..007/IJK remain open. Fast stamps preserve SD defaults; partial
geq176947200bytes retired before commissioning. Stock Core/plugin/AAR untouched.
Windows-dependent work complete/restored,185 may power off; no further need
for current4A. No175 restart authority, stock Core/plugin/AAR untouched.
Five completed preparation snapshots19214bytes retired recoverably; report
at workspace artifacts/CLEANUP_REPORT.md. Canonical/PULL003/open raw preserved.
Non-Pro awake guard active; end/verify only at pause/session closure.

HISTORICAL (completed, no longer running):62056AF5 mapped-duplicate protected skip still fails backpressure,
input9/output1/metadata14/queued3/oldest84357us,6expired startup fields. No
GPU PASS. Current installed92E73F0DBE432AA5DC6B8E3E2C4AB19378BCD406E794104B3E6B58996E47723C
adds source-resolution one-pass prepared Fast and explicit finite DEBUG
next-stage profile (no production readback/automatic recurring probe).
Real-MCP profile gate38674 failed and HDMI marker wait15816 timed out;
these are NOT running or picture evidence. Compact005/nonpro-original-field-queue.md
records the trials; no Core/plugin/AAR/Windows change.36GPU/probe/capture-ID
and31MCP health tests pass; build/install actual Success. Native/Auto/Off
and independent engines remain intact; opt-in queued path still unqualified.

Windows185-dependent checks COMPLETE; user may power it off. Stock175/25/
SageMC/exactcontext444556303031 remains current. No175 restart authority.
Sync-only3A7D completed:717valid IDs/327skips/~32.43 advancing fields/s,
despite59.95fps submission counts. NOT retained-field PASS. GPU FIFO D83
with interval1 fails bounded startup backpressure; A216DA89 interval0 also
fails queue_late (input5/output2/queued3). Both gates restore131prefs/CC;
capture marker never reached, timeout is not picture evidence. Current code
also waits for actual source-sized holder dimensions before creating EGL;
candidate build/install/physical qualification follows. No queue bounds or
original timestamp/audio/master clocks relaxed. Further actual video latency
and retained-field verification remain required. Do not replay completed
diagnostics/ADB/native matrices; next queued-output repeat/PAL/HD/IJK/lifetime.
Canonical PAL BFF90s720x576/25coded/50fields/AC3 source SHA
2fe98a64b3bea96cb8c0a4e18dcd0cf84d06eda7c36669d76dd169f0fdffe24b
verifies decoded rows[1,0,1,0],[3,2,3,2]; public scan/exact MediaFile65944751
at /var/media/OpenSageTV_Vibe_Tests/VibeFields-576i-BFF-MPEG2-AC3.ts.
Both TOMLs register generic path/modes; generator --standard pal --order bottom.
Keep canonical fixtures. Minimum unique current failure JSON is still active;
compact proven result precedes retirement. Non-Pro awake guard remains active.

User requests finish without stopping.25/AFTMM/API25/stock175/SageMC/client31/
context444556303031/HDMI on25, real MCP. Generated source56791bf3 validates
per-field IDs before interleave.86144B9F probe proves64woven despite half-
frame metadata, not separated fields. A7F1E9C7 source-PTS mapping selects64/64
correct output IDs (33/31); field-retention/performance still fail. Unprobed
9AF9(two-pass)/1DCB(one-pass) budget failures retained. One-pass WITHDRAWN.
432D immediate-codec-release first-frame metadata failure also WITHDRAWN;
original codec release/deadlines restored. A7F1 fallback59.938fps/seek25s/
pause0ms/resume/131prefs/CC1 restore pass; one-shot failure snapshot survives
GPU disposal. Compact004/decoded-field-geometry.md owns exact scope/limits.

Installed488349a49e6403aba044eb2aa158a87feea42001d78cb20051cc70e691d1c8cd
processes each mapped, pixel-qualified woven picture once and its two ORIGINAL
fields. First uninstrumented15s run58.47fps/59.92decoder/clock0.995/control
and actual moving HDMI pass, but SAME-Activity repeat fails51.76fps sustained
budget and safely returns native.131prefs/CC restored. Do NOT close field
retention, performance or lifetime from that first pass. Next correct repeat
scheduling/retention.720p60 capture capability gives360 encoded frames/6s;
distinct-field qualification remains separate, not inferred from that count.
Independent legacy shares policy but still needs its affected physical gate.
DIAG-002/VCE-011 and ADB-003 operational qualification now CLOSED,
INTERLACE004..007/IJK remain open; both orders355 current. Windows-dependent
work was prioritized and completed,
185 may power off. Upload-only receiver5a623266 replaces
the superseded combined3e235c68 on185 after authoritative0recording/UI/client
guards, one SageTV64 restart, five options preserved and protected stock Core
d76ded98 unchanged. No MCP/FFmpeg change. Android488349a4 real-MCP uploads:
Off/no-write, enabled/manual receipts independently SSH-read with exact SHA,
12text entries/privacy, disable/no-write, unreachable/disabled receiver and
continued native A/V pass. Idle reconnect fresh receipt also passes; valid
archives required nested log/trace/checksum entries and no active-backend
field while idle. Oracles corrected, only remaining reconnect/exit rerun.
Final enabled exit/no recurring writes,131prefs/receiverfalse/Core protection
and independent disconnected-state restoration pass. Windows awake97477
released with RESTORED acknowledgement; original Power saver unchanged.
Stock175 full affected upload gates and independent HDMI continuity also pass,
native59.934fps/clock1.00338/non-silent audio, original131prefs/CC/receiverfalse.
Compact results/DIAG-002/windows-upload-only.md and linux-upload-only.md own
scope/receipt hashes/retired raw. Do not repeat passed upload matrices.
Initial900s fixture startup failure is newPULL-003, separate from uploads;
keep its exact startup witness and classify on175 before client changes.
No175 restart authority. Remaining4A GPU repeat/scheduling/geometry/IJK/
lifecycle/caption gates continue on25; Windows is not required for these.

Latest355:82716 source-sized GPU buffer repeat59.890fps/zero measured native
drops/controls passes, but actual720p60 field IDs expose256skips despite
59.951fps GPU submissions. Native progressive picture-ID control595valid,
593successive/oneexpectedduplicate/zeroskips qualifies the capture rate.
Use registered physical rectangle135,24,1010,672 (observed full video area
including existing underscan), not logical1920 UI coordinates. No settings
change or adaptive crop. Fixed hidden-overlay harness: explicit detailed mode
overrode visiblefalse; historical rates remain valid but not hidden-overlay
proof. Current3A7D5B079d8e1be9d180314961b61d9c5601790478f1c6aafe864ca80cd18b47
historical installed: synchronous queue only for proven original-field pairs, bounded
EGL min/max, source buffers scoped to that proven layout. Physical gate70637
and720p60 capture92058 are complete; see revision356 failure above.
Synchronous queue is still an experiment, not a field-retention PASS.
No original codec release/audio/source timestamp changes. Native/Auto/Off
and previously qualified other-device single-output EGL policies untouched.

Five fresh real-MCP25 gates4.731..4.869s/expiry0/owned-shell reuse and actual
runtime controls qualify ADB-003 operation;79SDK ADB/7framing/4connection tests
pass. Old device-side15s cause explicitly unproven; no ordered replay/SDK
substitution. Compact results/ADB-003/operational-qualification.md.
IJK native glue/AARs untouched, pinned player source in /tmp/vibe-ijk-field-source
for independent inspection. No Core/FFmpeg/AAR/commit/release change.
Automated awake25 remains active with original7/2147483647; end/verify on
pause/session closure. Each finished gate restores131prefs/CC1.

## Current device readiness (revision351)

2026-10-12 by21:32UTC: non-Pro25 is connected again. dev.cmd verifies
AFTMM/mantis/API25; three fresh real-MCP stdio connection/session/info gates
pass4.658/4.602/4.754s, authorization previous0/current0/nonExpiring and owned
persistent-shell reuse. Keys/app preferences/sleep policy/other devices remain
untouched. Initial device-offline failures are not the older MCP-only timeout;
recovery cause (targeted reconnect versus requested manual debugging toggle)
is unproven. ADB-003 parent remains open; readiness no longer blocks25 work.
User confirms USB HDMI capture is now on25, not Shield; reverify actual route
before any new physical playback mutation. No playback/install occurred here.

Windows185 SSH and configured Core MCP8270 are available, plugin0.1.5,
SageTV64 Running; stock Sage.jar matches protected d76ded981b9bc51e25b9cec821b6abeb771b46c2996dc45e453349b5e703fcb0.
8080 is closed but is not the MCP readiness endpoint. Zero UI contexts was
observed, not recording-idle proof; no restart/power/configuration change.
Windows is only needed for DIAG-002 final upload acceptance, NOT GPU/IJK work.
Both orders351 retain unmet4A work, remove stale hardware-unreachable wording
and preserve independent acceptance. Compact results/ADB-003/readiness-recovery.md
supersedes completed readiness raw retired to rootdeleteme; open failure
evidence elsewhere is preserved. No source/build/commit/release change.

## Section4A completion work (revision350)

User requests all4A tasks, not completed matrix replay. Shared GPU timing is
corrected in independent Media3/legacy: bounded one-field admission replaces
5ms. Shield/stock175 SD fresh/repeat50.027/50.020fps, legacy49.990, zero decoder
drops during measured windows; native49.970. HD59.937fps/zero measured drops,
HDMI FRAME247->427/6s, seek/pause0ms/resume and45prefs/CC1 restore qualify.
results/INTERLACE-005/shield-timing.md owns exact builds/limits/retired raw.
Every-field/woven-output/IJK/lifecycle/caption acceptance remains open.

CONTROL-003 complete: real coalesced notification/reply fails before correction;
sole bounded stdout reader/queue fixes it. Seven real-child/four connection
tests/79ADB tests pass; five real-MCP Shield repeats before/five after plus
scoped runtime controls qualify. Original device-side shell timeout cause
stays separate, no replay/key reset. results/CONTROL-003/qualification.md.
Current physical tooling is real MCP, unlike prior explicit SDK sessions.

Required non-Pro25 responds to ping/TCP5555 but is ADB-offline via BOTH
wrapper/MCP. Windows185 TCP22/8080 is unreachable. Readiness question sent;
don't substitute Shield for mandatory CODEC-001/upload/ADB/device rows.
No175 restart permission/Core/plugin/server/release change selected.

Unsupported AVC/HEVC now restores native with truthful Unavailable instead
of unqualified GPU-copy overhead. First Tube AVC has50fps counters but frozen
HDMI; matched native-Off advances normally. AVC-refresh-only trial also fails
and is WITHDRAWN; no new NVIDIA AVC workaround remains. Final9521F142 defers
the EGL display window until frame-format classification, preserving native
BufferQueue/format on unsupported/progressive input. Fresh/repeated same-
Activity Media3 AVC49.993/50.027fps and independent legacy49.968 have moving
HDMI/zero measured drops/seek/pause0ms/resume. SD Motion/Field50.007/49.980
same-Activity repeats qualify. See results/INTERLACE-007/unsupported-input.md.
All45prefs/CC1 restored; final owned Dev stopped/disconnected/no player,
launcher foreground. Automated awake ends, original0+300000 power verifies
inactive checkpoint. All owned test/capture children completed. Actual installed
APK9521f1421ec4470aa49c46755fe6e5d61f4f654550956388b378fa75bd298fee.
13policy/25GPU/7framing/4connection/6fixture/79ADB/10config tests/build pass.
Three validator regression tests also pass: generated build directories prune
before Windows/Linux file stat, and the native SurfaceView guard recognizes
the extracted binding helper with its callsite/native fallback, not only the
old variable spelling. Full host validation now passes; no source guard is
removed and no generated Linux symlink is changed to satisfy validation.
Next actual decoded-field geometry/retention and independent IJK boundary,
then remaining affected lifecycle/CC/Push/DVD/other-device gates. Required
non-Pro25 is offline and Windows185 unreachable; no known WOL MAC is saved
or available in the neighbour cache. Never manufacture a hardware PASS.

## Prior Shield Tube focused GPU result (revision348)

The user-requested Shield Tube/.68/sif/NVIDIA/API30 HDMI session is complete
against stock175/SageTV7.xml, exact client34/context444556303034. Native,
896shader/OES pixels, coded-frame GPU processing in independent Media3/legacy/
both actual GSY, progressive native bypass and seek/pause/resume qualify their
SELECTED gates. Compact artifacts/results/INTERLACE-007/shield-tube.md records
scope, exact builds, rates, picture progression, investigated failures and limits.

Final installed test APK SHA256
126ac475972701296bd9de8ad678a17ec61f4c7355e096a12411ca4f4a0d68cc
preserves all settings. Scope Frame interval0 to API30/sif/NVIDIA Tegra and
EGL minimum0. Scope native-layer refresh to the observed Tube/NVIDIA MPEG-2
GPU->native boundary plus proven MTK scope. Codec-recreate-only failed and the
NVIDIA codec exception is withdrawn; ordinary native/seek/audio/source paths
remain unchanged. Advancing HDMI—not counters—proves the frozen-picture fix.
Same-Activity repeats and independent backends pass; strict GSYMedia3 native
fresh/repeat59.887/59.899fps retain the configured60000/1001 source budget.

Full-field acceptance remains OPEN. SD Motion Field's first50.04fps does not
survive repeat/fresh; Fast Field fails too, with moving native fallback.
Frame SD29.62fps meets ONLY coded25fps budget, not full50-field retention or
perfect motion. The finite GPU timing probe does not prove the exact drop
cause. Preserve minimum SD failure/control comparisons and unproven connection
states; do not equate reconnect/explicit exit with a codec crash or GPU cause.

The harness observes500ms of quiet paused clock before the unchanged drift
gate, and resolves optional expected_video_fps by exact configured fixture
path after a stage closes. Unknown cadence is unqualified, not PASS. The
affected policy/harness/config/fixture/DVD/capture checks and APK build pass.

All45prefs/original serverCC1 restored; final read-only state verifies original
GSY/legacy_exo/Fixed/hardware/Auto, disconnected/no player, launcher foreground.
Manual keep-awake ENDED, original stay_on0/screen_off300000 verified inactive.
All owned test/capture children have completed. No Core/FFmpeg/plugin/server
restart/other-device mutation/clear-data/reboot/commit/publication.

User pause/resume honored; final bookkeeping is reconciled at348 in both task
orders. Completed/corrected raw retires recoverably to rootdeleteme under the
workspace cleanup report; compact evidence supersedes old raw references.
Minimum unique SD/connection comparisons and existing ONN12 remain active.
Next is reproducible field timing/decoded-texture/field-retention proof and
remaining Home/format/film/DVD/Push/caption boundaries, not another replay of
these passing native/Frame rows. Parent004..007 and ADB-003 remain OPEN;
explicit direct SDK functions/public stock APIs did not qualify MCP stdio.

## Current ONN non-Pro focused GPU result (revision346)

User-requested onn-v1/.141/sti6140d360/API34 HDMI session is complete against
stock175/SageMC, exact client35/context444556303035. Native60.03fps,896pixels,
GPU Frame in Media3/independentlegacy/both actualGSY, SD Motion, progressive
bypass and seek/pause/resume pass their SELECTED gates. These are not proof
of full50/59.94-field retention or the absent user's football recording.

Full GPU Field repeatedly fails gpu_presentation_budget and safely returns to
moving native HDMI. One pacing experiment reaches58.54fps but its repeat
fails; both experimental pacing source changes are WITHDRAWN. Do not revive
them or call one nominal observation a correction. Final installed debug APK
2f6efbb5ee77d9c36909d2b740a7fbba5c3e76c9b2bc9dc94aaad621905b8f30 returns
to initial A333 production GPU policy, no publication/version bump/commit.
Only harness STV-ready/async paused-clock observation/explicit mode-change
verdict/actualGSY-witness improvements remain from this session.

All59prefs and original serverCC1 restored. Fresh final connection verifies
original GSY/System/dynamic/hardware/Auto, Main Menu, no player. Manual awake
session ENDED: original stay_on0/screen_off900000 restored and status inactive.
All owned test/capture children completed; no Pro/Core/FFmpeg/plugin changes or
server restart. Direct SDK functions/public stock plugin APIs are explicit,
not MCP stdio qualification; ADB-003 remains open.

Compact artifacts/results/INTERLACE-007/onn-non-pro.md records exact builds,
rates, picture progression, controls/oracle correction/withdrawn experiments
and minimum retained open comparisons. Completed/redundant raw retires to
rootdeleteme recoverably.9policy/23GPU-harness/3capture/11native-DVD contracts
and final build pass. Both orders346 next reliable full-field/decoded-texture
proof, then remaining Home/format/DVD/Push/caption boundaries. Do not repeat
these passing rows or close INTERLACE-004..007 from this partial result.

## Current Client GPU option and native safety gates (revision344)

INSTALLED/testable non-Pro25 APK A333a07a59dae4ec1f3a76cc717e2ea0bcdcc82baf10178125a4b47a98efe196.
Client GPU is explicit in startup/live Video; Client/Auto/Off retain their
existing semantics, MIM Fixed-only, saved settings preserved.008 UI complete.
Native frozen-picture correction passes independent HDMI in Media3/legacy/
both GSY delegates. Current candidate also passes progressive native bypass
and three Media3 handoffs in the SAME PID22943/ActivityRecord8f5acec, plus
independent legacy progressive:~60fps native counters, moving HDMI, seek25s/
pause0ms/resume, all131prefs/originalCC1 restored. No reboot/server/Pro action.
Compact results/INTERLACE-004/native-fallback.md and progressive-and-repeat.md
replace completed/corrected raw retired recoverably to rootdeleteme.

Native recovery/bypass is NOT full-rate GPU deinterlacing: non-Pro GPU Field
still misses its~60fps motion budget, and unknown decoded texture/field
retention must be proven independently. Physical film/field-picture/DVD-GPU/
Home/format/Push/caption boundaries remain open004..007. Do not replay the
completed native/progressive rows or unrelated matrices. Next action is the
decoded-texture/field/performance gate, then those remaining boundaries.

17pure policy/19GPU/3capture/8native-DVD contracts/build pass; existing IJK's
documented skip stays SKIPPED, not PASS. No commit/version bump/push/release.
ADB-003 MCP-only bootstrap timeout remains open; current physical runs use
explicit direct SDK functions and bounded stock plugin APIs, never protocol
PASS substitution. Both task orders344 current. Manual non-Pro test-awake
session ENDED and restoration verified: stay_on_while_plugged_in7 and original
screen_off_timeout2147483647. All physical children/captures have completed.
The test APK remains installed, settings preserved; completed raw has retired
recoverably, while unique open GPU comparisons remain active.

## Current native handoff qualified; progressive/repeat gates (revision343)

User's Client GPU startup/live choice is installed/qualified separately (008).
08c3d555 corrects the real frozen native picture, not merely its counters:
Media3/legacy/GSY(Media3)/GSY(legacy_exo) HDMI advances727->906,752->932,
608->788,640->820 over6s. All~60fps native counters/seek/pause0ms/resume,
131prefs/originalCC1 restores pass without device reboot. Display-EGL detach
alone2edff8ff fails; API25 MTK display-layer refresh supplies the correction.
Compact results/INTERLACE-004/native-fallback.md supersedes corrected raw.
GPU full-field output remains below its motion budget, not qualified.

Current installedA333a07a59dae4ec1f3a76cc717e2ea0bcdcc82baf10178125a4b47a98efe196
on non-Pro25/AFTMM only, actual guardedSuccess. Adds positive MPEG2 progressive/
film/separate-field native bypass (not a slow GPU copy) and per-PlayerSurfaceView
alternating opaque refresh so a second handoff in the SAME Activity is not a
no-op.17pure policy/19GPU contracts/build pass. Media3 progressive native-bypass
driver/capture are RUNNING. Wait final report and inspect HDMI; then same-Activity
interlaced and progressive repeats via --same-activity, which must prove both PID
and exact foreground ActivityRecord unchanged. Legacy progressive gate follows.
No auto runtime command replay, hidden MCP transport fallback or source changes.

Manual non-Pro keep-awake remains active; end after session. Stock175, Pro and
Core/FFmpeg untouched, no server restart/publication. ADB-003 remains MCP-only
setup qualification; current physical runs explicitly use direct SDK functions
and bounded public stock plugin APIs, not MCP stdio PASS. Both task orders343
prioritize bypass/repeated lifetime before remaining field/caption acceptance.

## Current GPU fallback picture failure (revision342)

Client GPU is physically qualified as an explicit startup/live choice (008),
but runtime fallback is NOT qualified. HDMI at3s AND7s stays on FRAME181/6.039s
for Media3 and legacy despite native counters advancing~60fps and controls
passing; GSY/Media3 similarly stays on FRAME188/6.273s. The revision341 recovery
claim below is counter-only and superseded. Native Off's burned frame advances
with its timeline, so this is a real GPU->native display handoff defect.

Candidate separates display-EGL producer lifetime from decoder-input lifetime:
destroy the display window on the owned GL thread BEFORE requesting native
output, while retaining/draining input until actual renderer detach. Compile,
source contracts and non-Pro25/stock175 HDMI advancing-picture retest are next.
No Core/server/Pro changes; prefs/CC/power remain protected. Current installed
APK is still89462806 until guarded candidate install finishes. Manual awake
session remains active. Full GPU field-rate/performance004..007 and ADB-003
remain open; no commit/publish. Both task orders342 prioritize picture recovery
before any further backend acceptance.

## Previous GPU choice / counter-only fallback (revision341; superseded)

INTERLACE-008 COMPLETE: actual startup Pull four choices including Client GPU,
no MIM; selection persistsclient_gpu and returnsparent; Fixed addsMIM. Actual
live compact Video choice/Back-parent pass. Both131prefs restored,16policy/
15source/11IJK/build pass. Compact results/INTERLACE-008 replaces retired raw.

Native fallback root: API25 MTK MPEG2 texture->display calls native_setSurface
and throws IllegalArgumentException, not merely slow decoding. Exact actual
GPU output replacement now recreates video codec only; source/sample queues/
audio clock remain. Real renderer ack owns lifetime and failure starts draining
before retarget.76cef22b actual media3-texture-retarget-recreate-hd PASS:
59.984fps/1.0018clock, errorfalse, decoderinit2/release1, initial82 GPU drops
do not increase in native observation, seek/pause/resume and independent ready-
scoped HDMI CPU44.4%. Native-reference C4b3db08 passes59.967fps/0drops/1.0019.
These are NATIVE recovery, not full-field GPU processing qualification.

Latest INSTALLED894628067a4a26ca340e3f0039a8c00fda44660d5524d7edee6c891aaa67d191
on non-Pro25/AFTMM ONLY, actualSuccess. Same runtime fix; unset GPU output rate
now defaultsField so motion deficits fall back safely, savedFrame/Auto/Client
unchanged. Diagnostics keep native Hardware identity after GPU unavailable.
Current legacy-texture-retarget-recreate-hd driver/capture are running; wait
their actual final JSON and inspect picture. Next GSY/bypass/lifetime/caption
affected rows, not unrelated matrices. Core/FFmpeg175/pro untouched; no reboot
since boot676c8156. Manual keep-awake still active; end after session.

ADB-003 open: MCP stdio occasionally times out on settings-get while wrapper/
direct SDK/server-import read0.79 ADB tests pass, one finite retry only for
idempotent authbootstrap, no ordered replay. CONTROL-002 stderr drain remains
qualified. --direct-tools explicitly invokes same bounded tool functions/public
stock plugin APIs and scopes; it DOES NOT qualify MCP stdio. Current physical
gates use that transparent external route to keep progressing. Both orders341
current;004..007/ADB-003 open, no commit/push/release.

## Current explicit GPU choice / safe fallback (revision340)

New request adds Client GPU in startup and compact live Video/Deinterlace.
client_gpu owns GPU adapters; Client retains IJK software/device field policy,
Auto/Off remain native. MIM is Fixed-only in both menus; GPU requests server
Off and cannot enable IJK software filtering. Unsupported engines accurately
report Unavailable. INTERLACE-008 added and remains open for real UI proof.

346d6a17 per-frame buffer return WITHDRAWN: unfiltered38.38fps/47.46decoder,
Fast27.25fps/45.53decoder, normal clock; controls recover but motion fails.
Their live HDMI stages were missed: no picture proof. Keep JSONs for current
comparisons. Optional background capture wait now permits180s, still requiring
scope/live expiry before graph open and regular progress polling.

B2f15870's three sustained two-second deficit guard triggers actual
gpu_presentation_budget fallback, but retarget loses healthy playback. NOT
qualified. New correction holds Surface/context until playback-thread renderer
disable or retarget returns; application-thread release/retarget deadlines
aren't that ack. Failure drains producer buffers BEFORE main retarget; Media3
and legacy surface owners remain independent. Eight GPU/eight location-policy
JUnit and15GPU source tests pass. Full UI/ownership build is compiling after a
preference-summary type correction; wait actual build Success. Existing
prepare-detach-ack-build passed, selected non-Pro25 only; install after success,
then fallback/picture/controls and UI persistence. Never count callbacks/30fps
capture as retained50/60fields. No restart/reset assumed necessary yet.

CONTROL-002 complete: bounded stderr collector prevents MCP PIPE backpressure
and removes blocking read-to-EOF on timeout. Four tests include300k partial
line/reply and live-server timeout; actual selected-device preparation passes.
No replay/key/shared-server reset. Keep manual non-Pro25 awake session; end
at completion. Both orders340 current;004..008 open, no Pro/server/Core/release.

## Current GPU presentation/lifetime investigation (revision339)

Use non-Pro25/AFTMM/API25/client31/context444556303031 and stock175 ONLY.
No further Pro action; exact pre-Watch witness remains mandatory.
121a4461 buffer-return/scoped-release/immutable-slot build passes HD32.97,
SD Motion32.65 and independent legacy32.90fps, normal clock and seek/pause/
resume, without reboot between those runs. Full50/59.94-field output remains
unproven.14651bca opt-in Field swap0 improves38.06fps but decoder59.87 and
53.95fps minimum expose remaining drops; profile update14.34/drawSwap10.31ms.
Its seek/pause/resume keeps GPU active, not full-motion acceptance.

The following unfiltered comparison fails during clean-start, not playback;
outer RPC40s could interrupt bounded90s graceful cleanup. Restored131prefs;
driver now allows cleanup's own deadline and restores prefs independently of
CC errors. Explicit restore-only mode recovers interrupted private checkpoints.
The fresh retry then fails at native allocation before any GPU frame. Scoped
SIGQUIT PID26318 confirms MediaCodec.native_setup; preserve
artifacts/active/INTERLACE-004/unfiltered-native-allocation-26318.txt. Thus the
three earlier lifetime passes are insufficient closure, not a universal fix.

Current346d6a17 candidate returns each producer buffer after all GPU sampling
commands, using Android's release fence rather than CPU glFinish/readback.
Empty post-return callbacks do not count as pictures or metadata failure.
Compile/13GPU source contracts pass. Third non-Pro reboot verified
d4851418->676c8156; original7/2147483647 restored first, prefs preserved,
no server/Pro reboot. Installed346d6a17 with actualSuccess; manual keep-awake
begun again. Current media3-return-every-frame-bypass run/capture compare the
unfiltered GPU route first, then Fast/field/strict cadence/controls and repeated
startup WITHOUT another reboot. Never call native callbacks or30fps HDMI
proof of retained50/60fields. Keep004..007 open and both orders339 current.
End manual keep-awake after the session. No commit/push/release authority.

## GPU lifetime correction resume point (revision338)

85302f3d stable-context run now passes minimum coded-frame32.40fps, decoder
59.93fps,0.994clock, seek/pause0ms/resume and restored131prefs/CC; independent
ready-scoped HDMI CPU51.6% versus old99%. Keep full50/59.94-field acceptance
separate. Next SD Motion/field run fails at native codec allocation before
GPU callbacks; new PID28574 thread witness is MediaCodec.native_setup waiting.
Do not call that an SD filter or caption result. Snapshot/capture guard correctly
rejects missing live stage. Second non-Pro reset changed boot9a62b8a5->d4851418,
original7/2147483647 restored before reset; no server/Pro action.

New candidate returns latched SurfaceTexture content before synchronous codec
flush/disable/release, drains callbacks until transition ends, and keeps Surface/
context alive until decoder teardown. Nested transitions use API23-safe CAS;
old renderer providers hold an immutable per-builder output slot until decoder
release completes, never the replacement player's slot. Exact API25
OMX.MTK MPEG2 with actual GPU output releases before flush; Auto/Off/other
codecs/APIs remain untouched.11GPU source/eight native-DVD contracts/six policy
tests pass. Immutable-slot ownership build has compiled and is being installed.
Wait actual guarded install success,
guarded install success, begin non-Pro keep-awake, then HD GPU controls followed
by SD Motion/new Watch WITHOUT reboot; require repeated lifetime recovery before
claiming correction.004..007 stay open, both orders338 current. No publication.

## Stable-window candidate under measurement (revision337)

85302f3d installed ONLY non-Pro25/AFTMM/stock175 after guarded clean-start;
current media3-stable-context-performance and scoped ready-file HDMI jobs are
running. It keeps the display EGL surface current instead of switching to
pbuffer every frame, splits finite240-frame bind/update/draw timing, and adds
stable decoder-cadence classification to avoid inventing missing native fields.
Compile/five GPU policy tests pass. Preceding4a1f7595 passes896exact synthetic/
OES/field-interpolation pixels, but active GPU25.54fps fails30fps real time;
overlay-hidden25.60fps is no correction. Its coarse handoff/bind31ms versus
draw5ms motivates this candidate, not proven attribution before the next probe.
Native reference59.93fps/0drops remains valid. Keep shader state/clock/control
PASS distinct from presentation acceptance. GPU004..007 still open.

ADB-002 is complete: two pre-checkpoint MCP setup queries timed out while
wrapper query0 worked; after one-shot DEVNULL isolation actual setup reads0,
nonExpiring/persistent shell/clean-start pass.77 focused ADB tests pass; no
ordered replay, key/shared-server reset, or Pro disconnect. Compact ADB-002
result supersedes retired raw. Both task orders337 reviewed. Retain minimum
active GPU comparison evidence; no commit/publication/server change/restart.

## GPU real-time failure correction (2026-10-11 / revision336)

Use ONLY non-Pro25/AFTMM/client31/stock175; exact pre-Watch scope witness is
required and qualified. Never control Pro32 or guess its previous source.
Current EBD32284 passes768actual GPU pixels/OES transform and GPU seek/pause,
but user observes jerking/high CPU and the counters confirm ~20fps presentation,
normal clock, up to99%total CPU. That aggregate state/control PASS is NOT
real-time acceptance. Native Off reference presents59.93fps/zero drops with
independent live HDMI, CPU snapshot52.5%,131prefs/CC restored. A separate
MediaCodec native-setup/allocation wedge affects Off too, before GPU frames;
verified reboot62135e75->9a62b8a5 and native recovery do not prove its cause.

New Fast implementation extracts a half-height same-field GPU texture then
interpolates those rows for native-size output, without lowering display
resolution or changing audio clocks. Expanded exact OES pixel checks and finite
240-frame DEBUG timing probe compiled successfully; clean-stop helper is
running before guarded non-Pro update. Wait for actual install Success before
gates. Next: pixel test then scoped HD Fast/profile/cadence/HDMI with seek/pause;
benchmark bypass/SD/other delegates only after this path is real time. Harness
now rejects sub-coded-rate output and stale/live-stage capture markers; do not
reuse earlier aggregate PASS as cadence proof. INTERLACE-004..007 stay open,
both orders336 reviewed. Keep minimal unique failure/A-B evidence; no commit,
publication, server change/restart. Scoped keep-awake is active; end it when
the test session completes (original7/2147483647).

## GPU output qualification continues (2026-10-11 / revision335)

CONTROL-001 exact identity isolation is complete: real scoped repeat verifies
serial25/AFTMM/client31/context31 before Watch, never Pro32 fallback.17Core/
16Sagex-Web/30health tests pass;131prefs/CC1 restored. Compact results/CONTROL-001
records the acknowledged wrong-context impact; no previous Pro source was
captured and no restoration guessed. Older field-first aggregate is invalid.
Installed6edd5985 passes512actual offscreen GPU pixel checks and Media3 GPU
Fast startup/picture. The later seek clears fresh metadata and triggers GPU
fallback after an Exo timeout; old aggregate PASS is not GPU controls proof.
New harness verifies filter remains active after controls. Source correction
retains exact release metadata across temporal-history reset, uses observed
MPEG-2 sequence FPS when Format hasnone, and Fast now samples decoder OES
directly to avoid the extra full-HD FBO copy. New build is running; install
only non-Pro25 with wrapper alias/model verification, then affected retry.
INTERLACE-004..007 remain open. Both orders335 reviewed. Keep raw minimum GPU
failure evidence until corrected, then retire it. No publication/server change.

## Exact server-context isolation dependency (2026-10-11 / revision334)

User correctly reports Pro switched to test video. ADB/install targeted only
non-Pro25/AFTMM, but field-first report proves old Core MCP only-remote-UI
fallback chose444556303032 while selected Android ID31 registered. That run
is INVALID_CONTROL_SCOPE, not a GPU failure. First media3-fast-first report
uses31 and shows actual GPU Fast/Hardware, real picture,936filtered frames
and saved131prefs/CC1 restored. CONTROL-001 removes unsafe Core/Sagex fallback,
rejects empty/ambiguous identities including Web, polls only exact read-only
registration and records a pre-Watch scope witness.17Core/16Sagex/28health
tests pass; repeat fresh31 Watch with concurrent32 before closure. Do not
guess previous Pro playback or send it further controls. No server/plugin
changes/restarts required. Installed first GPU candidate has frame-rate output;
new metadata counters and debug-only pixel shader self-test built but not yet
installed at this checkpoint. Keep non-Pro scoped awake until session end.

## Hardware GPU deinterlacing implementation active (2026-10-11 / revision333)

User authorizes INTERLACE-004..007 implementation: retain hardware decoding,
prove decoded field/output behavior and add actual GPU processing, correct
field timing, independently integrate the backends and run affected physical
gates on non-Pro25/stock175. Both orders333 put it first. Existing003 candidate
52d47d6b remains qualified with its explicit hardware-control limits; Client
currently requires MediaCodec but is not a vendor deinterlace toggle. Preserve
Auto/Off/user settings/CC/power and stock Core. No restart or publication
authorized by this task. Read/verify pinned Media3 APIs before choosing the
renderer boundary; setVideoEffects does not support timestamp-changing effects.

## Filter selector qualified (2026-10-11 / revision332)

INTERLACE-003 complete with explicit limits on installed52d47d6b/non-Pro25/
stock175/SageMC. Long-press Video→Video filters has Auto/Fast/YADIF, Session/
Device scope and proper compact parent return. Real Save Default Fast applies
on the next SD playback; TV has no safe live rebuild, and toast explains it.
Media3 hardware algorithm controls remain read-only. Actual filter identity,
Pull/Push/Fixed/Direct labels and Software/Hardware display casing qualify.
Auto HD30.77FPS/1.0000x; SD25FPS/0.9999x; bypass/seek/pause0ms/resume qualify.
Fresh true Push proves32712byte payload/~30–32FPS/0.9982x, seek36.562s and
normal pause/resume. Earlier nominal002/003 Push was actually Pull; compact
records corrected, only affected row repeated. Fresh context registration is
read-only polled; menu-only automationReady is not a universal playback oracle.

125prefs/CC/exact power and original connection restored; owned session filter
override reset/default without Audio/CC changes. Final copyright-safe IJK HD
Auto demo is playing, saved next backend Media3 preserved. Two-ABI native
hashes07334c02/6f041160 and strict source offers verified; FFmpeg/SDL/Java
unchanged.11native-source/7policy/3labels/28MCP/76ADB/build/package/source pass.
Final manifest/order updates and recoverable raw/staging retirement belong to
same closure; compact results/INTERLACE-003/qualification.md replaces raw.
Both orders332 remove003; original release-target acceptance and CODEC-001
remain separate. No publication/server changes/restarts/unrelated matrix.
YADIF HD cost, Fast vertical-detail tradeoff, progressive20FPS, native System
fallback and original AVC no-frame limit are not falsely called passes.

## Deinterlacing correction qualified (2026-10-11 / revision328)

INTERLACE-002 is complete with explicit limits. Final e8bff547 is installed on
non-Pro25/AFTMM/API25 without clearing data; same development signer. Stock175
native Pull and optional232 MIM were tested without server changes/restarts.
Initial temporal HD filter output9.09FPS was a real regression. Bounded
first-field HD420 processing now gives30.77FPS/0.9972x Pull; SD retains
YADIF25FPS/0.9992x. Earlier nominal Push29.63FPS/1.0005x was actually Pull;
003 supplies the corrected fresh real-Push proof above. Final HDMI advances burned
PTS59.593→65.599/frame1786→1956 in6seconds. Seek/pause/resume/repeated starts
pass. HD trades vertical detail for throughput; progressive59.94p20FPS remains
an existing software limit, not a full-cadence pass or lip-sync qualification.

Single Auto/Off/Client/Fixed-only MIM row, compact child/parent navigation and
actual decoder/deinterlace Software/Hardware/Unknown/native FPS qualify.
Native filter activation is a callback, not inferred from preferences. Exo/
GSY actual hardware paths show cleaner fields; requested System fell back to
Media3 and is not System proof. Device means vendor-controlled, no portable
driver filter toggle. MIM232 accepted on and real HDMI/seek25.559s/pause0ms/
resume pass. Healthy startup-seek diagnostic suffix no longer blocks selection:
accepted live producer, not one exact status string, establishes availability.
Server filter implementation remains Unknown rather than inferred from GPU
encoding.17531910 was unavailable; no stock installation change was made.

125preferences/CC/exact prior power restored. Final demo stays playing IJK HD
Client; saved next-playback backend remains user's Media3. Native source/recipe,
strict AAR hashes, unchanged FFmpeg/SDL/Java and LLVM/native notices preserved.
10native-source/16runtime/28MCP/6core/14MIM focused tests, strict build/source/
package pass; final manifest/order update belongs to this same change.
Compact results/INTERLACE-002/qualification.md supersedes completed raw files,
retired recoverably to root deleteme per rootCLEANUP_REPORT. No publication,
unrelated matrix or absent ONN-football closure is claimed.

CODEC-001 retains separate original-native Taskmaster AVC startup failure:
baseline866b8351 with original Java also has MTK AVC/no first frame/0outputFPS.
Speculative zero-start-seek was unsuccessful and reverted. Keep minimum AVC
evidence active until that follow-up completes; do not count it as H264 pass
or attribute it to the deinterlacing hook. Both orders328 remove INTERLACE-002
and keep original release-target work separate. No new AVC fix is selected.

## Non-Pro combing diagnosis complete (2026-10-11 / revision323)

INTERLACE-001 closes only its requested reproduction, not an IJK fix or ONN Pro
user issue.99f5ee19/non-Pro25/AFTMM/API25/stock175/SageMC native Pull: genuine
1080i motion61TFF reproduces pronounced comb teeth with actual IJK software
mpeg2video despite requested Hardware (existing MTK exclusion). Actual Media3
OMX.MTK.VIDEO.DECODER.MPEG2 hardware produces a substantially smoother band;
video876→1956/audio476→1040/zero drops/errors. Configured new60s720p59.94
progressive IJK control lacks pronounced teeth. Stable30fps live HDMI has no
deinterlace/scaling; adjacent source20.020/frame600 and20.053/frame601 are not
exact matches or proof of59.94Hz cadence/perfect vendor deinterlacing.

125preferences/power/CC1 preserved. Original PBS restored1531936ms after the
comparison; user subsequently permits test playback state, final IJK1080i demo
paused20638ms. Saved player settings restored for subsequent playback. Alias,
epoch-vs-relative/startup restoration and pending new-file indexing errors were
corrected in owned tooling, not playback code. Durable coordinate guidance is
in TEST_ENVIRONMENT; source/decoder/fixture recipe in PLAYBACK_DIAGNOSTICS.
Compact results/INTERLACE-001/qualification.md supersedes retired raw. Three
comparison stills remain under active solely for the unfixed IJK field-rendering
issue. No new APK/runtime patch/server restart/release; no full matrix repeated.
Both orders323 remove completed diagnostic and retain original release acceptance.

## Export dialog focus qualified (2026-10-10 / revision321)

DIAG-013 closes on99f5ee1939cb8b93d0065676de587aa66ef48528668fa28ec794a9fe27eeb7cf,
installed on non-Pro25/AFTMM/API25 against stock175. All export footers,
including existing SMB confirmation, now use explicit untinted focus/pressed
blue fill/light border/white text. Initial focus is requested immediately,
including after touch input: chooser Refresh, server confirmation Back, Web
Copy URL, receipt Back and SMB Cancel. Opening a confirmation never sends.
Real D-pad navigation and11image checks across9distinct states/five dialogs
pass; focused face1407..2267blue pixels, other buttons0. Back/Cancel retain
parent, confirmed Send once returns receipt, renderer counters advance with
no player error.125prefs/power/original receivertrue restored; no server
restart/binary changes.17source tests/build/same-signer/permissions package
inspection pass. No dependency, media-clock or playback changes/full matrix.
Early accessibility-bounds pixel oracle included the neighboring button edge;
center-face measurement and visual review corrected it, not production code.
Compact results/DIAG-013/qualification.json replaces recoverably retired raw.
Both orders321 remove completed focus work; original release-target acceptance
remains separate. No commit/release/Pro install; user can test non-Pro build.

## Export chooser qualified (2026-10-10 / revision319)

DIAG-012 closes on c4e33859aca8f3ca5c621e5d9928e9d7ea27138312fe579010e9adac86322639,
installed on non-Pro25/AFTMM/API25 against stock175. The previous bug-icon
controller exposed only SMB/local sharing; the new shared chooser includes
server/Web without changing playback. Web stays gray unless its switch and
live listener are enabled; available Web shows IP/URL/offline QR. Server stays
gray without a connected, confirmed enabled receiver. Read-only bounded async
discovery never enables services; confirmed Send once is a one-report consent,
not a saved automatic-upload opt-in. Existing Off uploadNow/debug semantics
remain unchanged. Child Back/cancel/result keeps the parent menu open.

Actual screenshot QR decoding, unavailable states after discovery resolves,
parent flow, one-report receipt/server readback/hash/privacy and continuing
video/audio counters pass.19978byte/12entry ZIP includes active-player; all
entry hashes match, configured secrets/addresses absent.124preferences/power
and receiver's current originaltrue restored; do not assume its previousOff
state still belongs to the user. Stock Core/rootFFmpeg/transcoder unchanged,
no restart.24JVM/33focused Python passes plus5explicit skips/strict build/package
pass. ZXing core3.5.3 is the only runtime dependency addition, pinned/locked,
independently checksum-verified and Apache-2.0-noticed; no new permissions or
player-version changes. Initial missing verification metadata was corrected
without disabling verification. Tap-focus and legitimate.log/.jsonl oracle
errors corrected in test tooling, not player code. No new complete OSV scan
or broader matrix is claimed. Compact results/DIAG-012/qualification.json
replaces completed raw, retired recoverably per rootCLEANUP_REPORT.

Both orders319 remove this completed task. Original DIAG-002/VCE-011 fresh
release-target acceptance remains separate; no new commit/release/Pro install.

## Stock175 requested plugin update (2026-10-10 / revision317)

One explicit stop-clients/update/restart request completed with Pro29 ordinary
Stop/Dev disconnect and authoritative0recordings/contexts/clients before sole
restart. Extension5a623266/MCP71befa1d now load on unmodified stock175;
Core/rootFFmpeg/transcoder unchanged, existing options preserved, receiver
briefly verified then restoredOff. Final activity0recordings/contexts/clients;
temporary post-startup UI disappeared without another interruption. No standing
175 restart permission remains. This is deployment/control qualification, not
a new Android build/release or fresh full stock client-upload/DVD matrix.
Both orders317 remove completed deployment; Windows/client release scope remains.

## Current diagnostic qualification (2026-10-10 / revision316)
Latest revision316:232/non-Pro upload-only off/on/manual/disable/privacy/
missing/reconnect/continued-A/V gates complete; all124prefs/power/receiverfalse
restored. Compact DIAG-002/upload-qualification.json. Original fresh stock
Linux/Windows release-target acceptance remains outside current232-only scope,
not a pending175 restart request. Completed232 tests are removed from next work.

DIAG-003 through010 and affected DIAG-011 qualification complete on final
efbd6adf.18focusedJVM/6websource/11diagnostic/2probe/2MCPchild/4actualChromium
tests and APK inspection pass. Native Media3 generated CEA/dashboard/seek/log
filters/history/download/manual issue helper/mobile and advancing A/V pass.
Legacy UK hardware Pull/browser/seek/Home-close/foreground-reopen passes;
all124prefs/power restored. Generated picture/CEA visibly reviewed and earlier
synchronized UK HDMI confirms changing video/readable Teletext. User reboot
restores UK startup on stock175 and232; published0.5.101 also failed beforehand.
No codec crash/root cause proven and failed non-IDR experiment reverted. No
production decoder fix. Early listener close precedes existing slow player
teardown; loading distinct from BUFFERING and synthetic CEA PIDs are null.
Compact results/DIAG-003/qualification.json and startup-investigation.md;
completed raw retires recoverably per CLEANUP_REPORT. Public0.5.101 unchanged.

Completed: DIAG-002/VCE-011 upload-only232 gates. One explicitly authorized unknown-
activity MCP bootstrap consumed, current71befa1d/health0.1.5/post-activityidle,
protected Core/FFmpeg unchanged. Extension5a623266 installed using public API,
receiver defaultfalse; no second restart or server browser viewer. Actual
upload/privacy/fallback/restoration passes.175 restart forbidden. Both
suggested orders316 retain only fresh stock release-target acceptance outside
current232-only scope. Older pending
paragraphs below are historical checkpoints, superseded by this status.

## Current UK diagnostic-gate startup investigation (2026-10-10 / revision314)

User reports no picture during the UK caption gate; actual screenshot is black
and Media3 native Pull on232/non-Pro25 records zero video frames at saved
135808ms and at zero, despite20seconds buffered and no player exception.
Legacy Exo also fails; Media3 software outputs only2frames, not healthy play.
All124prefs/power restore on every run. Earlier stock175 caption passes are
separate evidence; no matching old-build A/B proves a web regression yet.
FFmpeg inspection of unchanged Breakfast finds AUDs/non-IDR slices and no IDR
in10..30seconds. The official non-IDR flag experiment does NOT resolve this
failure on c6caad9a and is reverted in source, not shipped as a fix. Current
232 Push with web disabled also fails. User requested175 comparison: same
c6caad9a on stock175 Pull/web-off fails, and independently downloaded published
v0.5.101 (verified6777841d) also fails on175 with zero video frames/36queued,
16audio buffers, position0 and no player error. All12native libraries are
byte-identical between release and candidate. This rules out the new web
diagnostics as the sole cause, not every older client regression or device/
fixture/configuration cause. Next use debug-only pending/reading raw renderer
timestamps (not Sage elapsed time) and a controlled device-state comparison.
Latest debug capture on175 shows video reading at1000001140000us with no
pending codec output; audio has pending1000000520000us. Exo's renderer-stream
offset is not a wall-clock or a SageTV timeline value. Synthetic CEA PID fields
are now null; actual DVB5504/Teletext5503 remain visible. User proposes a
non-Pro reboot after the completed/restored test; recheck the identical175
case afterward before attributing the failure to a code or device cause.
Retain minimum raw failure evidence
under artifacts/active/DIAG-003 until DIAG-011 finishes. No Core/plugin changes.

Seven browser enhancements are implemented, with cached main-thread snapshots,
sampled timeline, browser log filters, bounded opaque history/downloads, truthful
CEA inventory, safe settings/storage/upload summary and manual issue helper.
Actual Chromium/generated CEA playback gate passes on7f94fb60; latest caption
and playback qualification remains open. Corrected synthetic CEA PID labels
and mobile table layout; BUFFERING is explicit even if MiniClient state says
Playing. Timeline identity is captured from the actual player, not retained
MediaCmd. No embedded video, caption selections or remote playback controls
are added by the diagnostic page. No GitHub release/commit this turn.

## Android-owned web server (2026-10-10 UTC / revision312)

User corrected the architecture: web pages must run in the Android client,
not Client Extension. DIAG-003 adds a persistent default-off main Settings
Diagnostic web server / Client diagnostic web port / read-only web address.
Routes on the device: /, /stats, /logs, /stats.txt, /logs.txt, /bundle.zip.
Existing redaction/bundle generation are reused; stats are current lightweight
client snapshots, not invented GPU telemetry. Foreground-only lifecycle closes
on Home/exit/disable, bounded low-priority workers/headers/deadlines/responses,
no playback control or arbitrary file serving. Four real-socket JVM tests and
APK build pass. Non-Pro f74b09ce actual HTTP/log/stat/ZIP/checksum, Home/off/
port-change/app-restart gates pass. Final9ac729db is installed and actual UI
Select/checkmark/persistence/disable gates pass after fixing stale checkbox
display during debug-config changes. All119prefs/power restored; compact
results/DIAG-003 retain distinct APK provenance. Actual browser rendering and
active-playback smoke remain open; host browser launch was policy-blocked,
not a pass. No server
restart needed for this feature. Send diagnostic logs to server remains a
separate default-off setting; extension retains upload-only receiver/storage,
not browser pages. Server-upload gates remain DIAG-002/VCE-011.

## Current diagnostic feature / user target change (2026-10-10 UTC)

DIAG-002 with companion VCE-011/012 is implemented but not closed/released.
The actual main-settings checkbox and app-restart persistence sub-gate now
passes;118prefs restored, Home/Dev-only stop and shell closure complete.
Compact results/DIAG-002/main-settings.json;22completed raw UI probes retire
recoverably to rootdeleteme, never a claim that232 receiver gates passed.
Non-Pro candidate APKd0c433e3 installs as an update without clearing data.
Four real-loopback transport JVM tests, three source contracts and APK compile
pass. Windows185 partial actual off/no-writes, stored ZIP/hash, web text and
advancing A/V pass; user switches target during main-settings test.118prefs,
receiverfalse, device power and Windows awake request restored. Initial2s
blank Settings transition is not a visual result: standalone idle Settings
renders correctly after settling with no current-app exception. Remaining
toggle/disabled/unavailable/browser/reconnect gates run on232/non-Pro only.
User explicitly forbids175 restart.232 oldMCP0.1.4 lacks server.activity;
existing Sagex404/Web401 preflight fails, so a one-time bootstrap restart
exception is requested while independent client checks continue. Never claim
unknown activity is zero. No new release/tag/publication or Core patch yet.

## RELEASE-001 published and independently verified (2026-10-08)

User approved related repository source updates and a new Android sideload
release. v0.5.101/versionCode2101110 Debug APK builds and passes package,
permissions/native inventory/signature inspection. SHA256
6777841db4782cc9728090f5bc52945a89de03d6cb30de55952efb89764012f7;
the signer is unchanged from independently downloaded v0.5.100 (dc531a93).
This retains the existing Dev sideload identity, not production-store signing.
Selected JVM suites: core63/shared93, zero failures; MCP161 tests pass. Required
CI-equivalent source contracts exposed stale settings/cadence/format/cleanup
oracles and missing host-analysis dependencies. Corrected82 focused and13
metadata/dependency checks pass; test-only NumPy/SciPy are pinned and isolated
from the SDK runtime. Exact release-source CI passed749 tests with one skip.

Non-Pro25/stock175 exact generated Pull startup and public Seek produce real
A/V and reviewed burned24.424s picture. First pause oracle incorrectly treated
GetPlaybackRate as pause state: stock returns myRate while paused. Corrected
pause-only121.457s proves stopped decoder clock and resumed A/V without changing
production code. Both groups restore113 preferences and original power; no
server restart/transcode or HDMI/speaker claim. Compact evidence belongs under
artifacts/results/RELEASE-001/qualification.json; completed raw/staging retires
recoverably to workspace deleteme. Final non-Pro is on Android Home with
forceStopped=true and zero175 contexts/clients. Old Fire OS still reports a
pending PID; do not infer active playback or restart/clear settings for it.

All12 existing repositories are pushed and green at their exact HEADs.
Android release: https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.101
Tag/source a541d0f4d259d1ff9ec58e65288bc8240081c0c8; all four public assets
independently downloaded and matched to GitHub digests/checksums. All1603
source files match the clean commit manifest. The post-release closure commit
changes documentation/manifest only; the published tag and runtime stay fixed.
Prototype Client Extension
source awaits the user's choice; its runtime gates remain open. Historical
archive remains local, SageMC visibility stays private, no plugin runtime/
catalog release is implied. Approved publication is complete; both orders306
remove RELEASE-001. Companion physical gates remain
recording-aware prerequisites, not work performed by this publication task.

Stock175 restart exception: user renewed four-hour permission2026-10-08
23:52:59 UTC through2026-10-09 03:52:59 UTC (10:52:59 p.m. Central), unless revoked sooner.
This replaces the expired2 p.m. window; stock Core/files stay protected.
Check clock/new user input before each restart; after expiry ask again.
Only plugin installs/updates remain authorized; no stock Core/files changes.

## Current resume point: DEVICE-002 complete with explicit limits (revision304)

DEVICE-002, TABLET-MIM-001 and GSY-CAP-001 are closed under the user's
best-effort matrix-disposition rule. Installed stream-verified Dev APK is
c62911ae76be7b3e861e0050af4cc6ea8a3e72ba9d0a2b0e94032f3f8839bf4c.
Native40 rows keep their original per-row APK provenance. Compact final results:
artifacts/results/DEVICE-002/matrix.json and owned-watch-recovery.json.

Both GSY delegates pass175 real Direct-only recovery61.328/64.402s,
232 owned2s CEA/seek/pause86.354/77.837s and175 unavailable-service ordinary
Fixed69.333/68.573s. Media3/legacy failure, normal owned controls, playing/paused
public API and latest nonzero/canceled-ticket gates pass. Fresh actual video
precedes the single final Seek; no ambiguous mutation replay or atomic Watch
claim. GSY resolves its selected delegate inventory and retains adapter control.
12 recovery/13 session/2 resolver JVM,65 affected source/backend/lifecycle/order
and15 MCP Python adapter tests pass, as do selected plugin/runtime/build gates.

232 fresh VAAPI h264_vaapi status confirms hardwareDecode/Encode=true;
intel_gpu_top unavailable, so no measured GPU-load claim.175500ms CEA stress
settled text remains malformed (NOT_WORKING, cause unproven);2s controls are
readable175/232. Original tablet UK IJK picture NOT_WORKING; native MPEG-2
DVD safely unsupported; optional transformed title controls pass. Physical
speaker A/V sync/HDMI presentation remain UNMEASURED, not software-counter PASS.

15 preferences per group and exact original power7/600000 restored. Original
175 caption listenerfalse restored/read back; both servers activeJobs/contexts
empty. Protected stock175 Core/root FFmpeg and232 Core/root FFmpeg/INI unchanged.
FFplugin efe2bb7b, MCP6fff42f0 and test Linux MIM6e80a2d9 remain installed with
qualified rollback backups; no new canonical Windows runtime or publication.
Temporary232 import/shared generated2s file removed, ignored case disabled.
366 completed/redundant outputs and staging324,482,575bytes retired recoverably
to rootdeleteme, preserving relative paths. Minimum unresolved175500ms/IJK
evidence and persistent warm cache remain active; no settings/key reset.

Both suggested orders304 remove the completed device. Continue only the next
unblocked authorized prerequisite, not an unrelated full matrix. Conditional
DEVICE-001 needs actual affected evidence; ONN-003 is now closed by revision369,
and VCE prerequisites live in their
own plugin backlog. Approved release packaging/publication remain separate.
Final task-order/source validator/manifests are the closure checks.

### Superseded commissioning notes (not current instructions)

### Revision302 qualification detail

170ad8e4 installed with15prefs restored. Both Direct+Pull68.390s and real
Direct-only59.769s fallback pass stock175 actual fresh H.264/final Seek, with
reviewed generated PTS1.335/4.538. Normal17578.483s owned A/V/FF/REW/pause
passes after moving HTTP seek outside UI progress-position lock.23283.770s
owned caption transport/seek/pause passes; independently reviewed settled
caption PTS23.5/24 at burned24.725 and fresh VAAPI hardwareDecode/Encode=true.
Both servers have FFPlugin efe2bb7b, MCP6fff42f0 and MIM6e80a2d9, protected
Core/root FFmpeg unchanged;232 INI unchanged and selects VAAPI.

CPU175 fast500ms caption transport91.165s passes state/wire but settled text
is malformed, NOT visual PASS. Generate120s2s current A53 control; ignored
TOML owns new enabled owned_cc_visual_2s case and root temp driver selects by
mode, never a magic ID. Generated temporary file/import must be retired and
case disabled after gates. Nonzero/paused/cancel custody, final cleanup/
provenance and original175 caption-listenerfalse restoration remain. No
full parent PASS, publication or broad matrix restart. Both orders302.

### Revision301 qualification detail

Forced Direct+Pull startup failure on175 passes68.390s on d9e9e500: fresh
ordinary Fixed, actual H.264 A/V, final captured Seek and independently reviewed
generated picture PTS1.335.15prefs/exact power restored. Normal74.794s exposed
a broadcast ANR while Direct HTTP seek held playbackPositionLock; the UI's
progress setter also takes that lock. Both Exo paths now execute owned HTTP
before that lock, keeping ordinary seeks and owner/session guards unchanged.
APK6ecfee4a build/inspection/install pass;63 affected source/order/lifecycle
and14 MCP adapter tests pass. Normal seek/pause rerun is active; direct-only
unsupported-track,232 GPU/caption and latest nonzero/pause/cancel gates next.
Both orders301, full TABLET-MIM-001/DEVICE-002 remain open.

### Revision300 deployment detail

Recovery API and Android fresh-Activity/latest-intent handling are wired.
Plugin-only175 FFmpeg/MCP JAR deployment passed public health; Sage.jar
d76ded98 and stock ffmpeg ff4289cd remain unchanged. Caption listener's
original false value was tested false/true/false through the bounded typed
MCP public plugin API; it is now borrowed true for active gates. Restore false
when testing finishes (watch-recovery-server-setting-checkpoint.json).

First tablet normal gate failed141.747s on APKda776596: old plugin MIM
forwarded -sagetvdirect/-sagetvdeinterlace into FFmpeg (exit8), and unsupported
MPEG-2 Pull reached audio-only READY with no player error. This is not evidence
of CPU/GPU starvation. Plugin-owned MIM/FFmpeg/ffprobe binaries now pass actual
175 execution/ABI preflight; MIM candidate6e80a2d9 advertises ownedDirectStreams.
Explicit plugin feature gating and both Exo unsupported-track recovery triggers
are undergoing affected JVM/build validation, not yet physically qualified.
Tablet still has da776596; install inspected latest candidate before rerun.
Normal owned playback, forced recovery/latest seek/pause/STOP, visual captions,
no orphan producers and232 actual GPU remain; do not claim full DEVICE-002 PASS.
Both orders300 retain this dependency order, not another broad matrix.

Use the owned Windows-to-container Python gate driver with paired Docker -w
/workspace/android-client and SAGETV_WORKSPACE=/workspace/android-client,
persistent ADB keys and explicit tablet/stock aliases. dev.sh is a host Docker
orchestrator, not an in-container runner; do not nest it inside docker exec.

### Superseded revision299 integration checkpoint

Plugin snapshot/intent/tickets/staged coordinator and injectable HTTP candidate
compile against stockJARd76ded98/Java8 and pass JDK8/11/17 guards. Bound4/120s,
exact owner/source/intent, cancel after claim/Pause, expiry/replay and listener
retirement are covered. CaptureIntent never reads decoder state/clocks during
OPENURL/SEEK. Stock Watch returns an asynchronous task marker; Pause belongs
only in the independently ready stage before Seek. Existing production HTTP
construction has no recovery service/routes; capability is not advertised.

Stock175/tablet644596ae public fresh-session Watch/42s Seek proof passes:
playing91.843s, paused98.834s, real Exynos H.264 A/V, reviewed burned PTS43.710s,
42.042s paused and46.947s resumed.15prefs/exact power restored; no live gate.
Core MCP drives only this controlled API test, not normal playback. Android's
ordinary Fixed Push clock resets at FLUSH while Core adds transcode seek offset;
use public source time plus actual burned-label pictures. Paused clock proof
must await the fresh FLUSH, not the preceding ready player. Earlier apparent
seek/pause failures were corrected oracle errors, not production-clock fixes.
Compact proof: artifacts/results/DEVICE-002/stock-watch-recovery-boundary.json.

Next: wire candidate service to production plugin and Android latest-intent/
fresh-session recovery, retaining safe ordinary Fixed until normal and forced-
failure gates pass. Validate175 stock first,232 actual GPU then captions,
seeks/pause/STOP, no orphan producers and exact settings. No MIM runtime/Core
change, new client capability, deployment, restart or publication this stage.
No full owned Transcode/DEVICE-002 PASS. Both orders299 current; no repeated
completed matrices. Stock175 restart permission through23:31:05 UTC, unless
revoked. Active compile staging /tmp/mim-watch-intent.ivvJj5 and helper
../../artifacts/temp/test_stock_watch_recovery_boundary.py remain for integration.

### Completed IJK disposition checkpoint

No live gate remains. Corrected MiniMX Breakfast Teletext183.970s PASS on
644596ae:67 new cues/20184ms in20s, gap1.697s, Off clear/re-enable, pause-clock
hold/resumed cue progress, readable independently reviewed184818 output.
32prefs/serverCC/power1/3600000 restored. TABLET-IJK-001 moved to checked ledger
with explicit original UK NOT_WORKING, qualified clean-tablet Surface lifecycle
126.416s/MiniMX original259.585s and no unqualified decoder workarounds.
Completed IJK raw252files/191,332,509bytes moved recoverably to rootdeleteme,
preserving relative paths; compact results and three minimal original-tablet
failure items retained. Open MIM recovery evidence/settings/keys untouched.
Historical raw paths now resolve under deleteme; no permanent deletion.
DEVICE-002 remains active for TABLET-MIM-001/full owned-support boundary and
final provenance/artifact retirement. Both orders294 current; stock175 restart
window expires19:00 UTC, no restart performed. No publication/commit yet.

### Superseded native-oracle checkpoint

Exec58376: same644596ae MiniMX175 IJK Breakfast Off/On20s/pause/15s final hold.
MCP now preserves already exported health_basicIsPlaying; caption_progressed
uses it only when health_probeSupported=false, requiring true/no error/new
nonempty visible cue. Exo requirement unchanged; no APK/runtime change.16
caption/first-frame and27 MCP health tests pass. Earlier243.129s Breakfast has
real68-cue/20097ms continuity and matching readable HDMI, then native pause/
PLAY resumes43s with new cues but test incorrectly used Exo-only defaultfalse.
Holby197.673/269.010s are inadequate-fixture failures: source82.688s ends after
advert, rather than proven renderer regression. Inventory report retained.
First corrected bootstrap21.347s failed before mutation; exact222 ADB reconnect
recovered same MINIMX/AM2/API23 and existing keys. Check final restoration/result
then close IJK best-effort disposition, update compact matrices and retire
superseded owned raw files. TABLET-MIM-001 full owned-support contract remains
unimplemented; safe ordinary Fixed and other40 tablet hardware rows remain valid.

### Superseded first caption checkpoint

Current installed APK on tablet/MiniMX is644596aefba787109472aca9a967e410e6b2ecc054247a8a323998f0ec6f625c.
MiniMX retry493.945s completed: valid rollback121062d7, current hash independently
verified and32 preferences restored. IJK original lifecycle259.585s PASS with
actual OMX.amlogic.avc.decoder.awesome and changing HOME/user-resume pictures,
3 exact replays, preserved manual pause, no crash/teardown;32prefs/power1/3600000
restored. Reviewed settled182012 also shows real picture. HDMI8s overlapped HOME
and is not sustained-video evidence. Tablet cleanMP4 Surface lifecycle126.416s
is physically reviewed PASS; unchanged UK original101.939s remains NOT_WORKING.

MiniMX Teletext197.673s: initially readable27 cue updates; Off/On times out45s
in a commercial break.32prefs/server CC/power restored. Exec62005 now repeats
same controls with120s cue budget and20s continuity; do not claim PASS unless
new readable cues, pause/resume and restoration actually pass. No runtime
caption change, no broader backend/matrix rerun. Stock175 restart window19:00 UTC
only; no restart performed. Next record result, reconcile compact matrices,
then close IJK best-effort disposition and investigate TABLET-MIM-001 boundary.

### Superseded transfer checkpoint (retained provenance)

644596ae original55018 FAIL101.939s: health_videoDecoderOMX.Exynos.avc.dec,
kindhardware1920x1080, firstFramefalse/clock45427;15prefs restored. Original
row remains NOT_WORKING. MiniMX75263 backup-only stopped95.867s/90s timeout;
partial /tmp/device002-before-ijk-u0mo0uy0/base.apk23,658,496bytes/SHA24caea7f
is NOT a valid rollback. No install/preferences mutation; actual remote APK
still121062d766db3c254fb1ccc0700ee433716ba43307485bfc7f9de9568aa3c8ca.
Metadata report moved to owning artifacts/active/DEVICE-003. Retry29486 active:
honor cfg.install_timeout_seconds (at least90s), verify fresh copy hash against
remote before mutation. Explicit artifact-dir now honored; expected-model
MINIMX/device222 guard. Once done, same644596ae affected IJK original
startup/STOP/HOME/TT only, no other backends/matrices. Reused tablet rollback
is known baseline566, deliberately not current intervening trial APK.
Tablet settings/power restored7/600000, both orders291 reviewed.

644596ae install23.398s/hash/15prefs restore; cleanMP4 lifecycle1161 PASS126.416s
with independently reviewed changing HOME174806/174809 and user-resume174819/
174822 pictures. Connection/user pause preserved,3 exact replays/no crash/
teardown;15prefs/power7/600000 restored. Unlike prior clock-only113.123s run,
the display is visibly restored. Original UK source/default options unchanged.
Next same-build original physical recheck via temporary driver, then affected
MiniMX IJK startup/STOP/HOME/TT on644596ae; no repeated broad codecs/delegates.
Both orders290 current, stock175 restart window19:00 UTC only; no restart yet.

bc6ab965 guard-only install21.152s/15prefs restored; strict inspection1145,
build27s/3 readiness/54 backend/26 MCP health/5 MIM policy JVM PASS. No retired
trial class remains in core JAR. CleanMP4 lifecycle13216 clock-PASS113.123s but
VISUAL_FAIL: initial173426/173430 show actual different video; HOME173441/173444
and user-resume173453/173455 blank brown while clock advances. Never count old
lifecycle oracle as hardware-picture PASS. Source proves IJK binds display at
load/STOP-resume only, no SurfaceHolder callbacks; native holder lost on HOME.
Candidate644596aefba787109472aca9a967e410e6b2ecc054247a8a323998f0ec6f625c
registers display-only holder observer, current player/session/holder guards,
valid Surface check, detach on destruction, invalidate/remove before release.
No seek/play/prepare from callback; stale events cannot touch replacement player.
Build24s/4 readiness-surface/3 TT/11 background/strict inspection PASS; guarded
install then same cleanMP4 physical pairs. General IJK readiness and Surface
code require affected MiniMX qualification too; no other codec matrix repeats.
Holby UK SD hardware TT gate92467 FAIL initial startup114.794s;15prefs/server
CC/power restored. Not TT feature PASS. Original UK startup limit remains.
Both orders289, tablet45219, stock175 restart window19:00 UTC current.

120bb6b9 normal-resume lifecycle36031 COMPLETE100.306s FAIL at initial playback;
15prefs/power7/600000 restored. No HOME/caption/picture success claimed there.
After bounded best effort, tablet UK1080i IJK hardware row is NOT_WORKING;
original-start partial positives cannot justify shipping a decoder workaround.
Removed owned prefix rewrite/probe retention/native start-seek/order/static
worker/read-reset code and its six passive bootstrap diagnostic fields. Seven
owned untracked trial sources/tests retired recoverably to rootdeleteme.
IJKPullMediaSource diff is empty; shared/native/default options unchanged.
Retain only !playerReady pending-seek guard (latest zero request otherwise native
rejected-3 and older bookmark replayed), actual first-frame/decoder diagnostics
and pre-existing commissioned Teletext retry.3 focused source contracts pass.
Build/inspection/guarded install followed by positive tablet and affected MiniMX
IJK startup/STOP/lifecycle/caption checks. Keep40 unrelated hardware rows, no
repeated original native-option sweep or dependency upgrade. Both orders288.
Tablet commissioned endpoint45219 current;175 restarts until19:00 UTC only.
Temporary six-file remux stage/import/private inputs can retire after final
compact limitation record; keep minimum native failure evidence until then.

9c6726b8 origin controls76866 COMPLETE172.531s/15prefs restored: initial plus
FF/REW/FF2/REW2 health/pictures, pause clock61620 stable/PLAY68222->72737 and
STOP/rewatch picture PASS. Replay seek0 native accepts0 instead of-3, actual
Exynos selected/no captured replay errors. Original normal-resume lifecycle
58860 FAIL100.728s at initial playback; no HOME stage reached,15prefs/exact
power7/600000 restored. Do NOT call this a fully corrected original.
Next candidate120bb6b9c16e21623d58b732aed5e4455548a786959a4edadb01f5799066a308
uses existing seek-at-start before decoder packets, captures pending Core
position and skips duplicate prepared callback seek unless newer request wins.
Exact completed tablet tuple only. Build24s/5 guard/11 background/6 scheduling
tests/strict1145 inspection PASS; guarded install then saved-position lifecycle
with opt-in --capture-phase-images. Both orders287 reviewed;175 restart cutoff
user-extended19:00 UTC, no175/Core/native/library/key changes or publication.
Guarded install completes21.872s/independent120bb6b9 hash/15prefs restored.
Only the commissioned tablet's ignored TOML serial is updated to user-provided
45219 after physical verification; active device/server aliases unchanged.
This is current endpoint maintenance, not a temporary gate selection override.

Combined86ee20a4 gate1815 COMPLETE193.024s/15prefs restored but FAIL overall.
Initial/FF/REW/pause/PLAY picture exists; FF2 sampled position182761 unchanged
then REW2 recovers. STOP-rewatch FAIL with Exynos error. Native replay log proves
start/seek0 rejected(-3) BEFORE prepared; later callback seeks stale119349.
Client seek() checked PLAY but not playerReady, discarding newer pending seek0.
Candidate9c6726b8e0e95e09785ff9b8c23fc4eb59a9aed0eb69ba917c4911054648d004
queues newest seek until prepared; commissioned static tuple enqueues it before
render start.4 source guards/build26s/strict1145-entry inspection PASS; guarded
install and exact same original controls follow. Helper now waits existing30s
recovery before screenshots, so fixed6s sampling is not a false stall verdict.
After tablet success run affected MiniMX IJK startup/STOP gate for readiness
guard; no repeated codec/delegate matrices. Both orders286; no Core/native/key
change or reliable full-original correction claimed yet.

Fresh3c806417 original test23499 COMPLETE91.036s/15prefs restored but FAIL:
actual Exynos errors0x8000100b/firstFramefalse despite retention1/filter991.
Earlier19b pictures are NOT reliable/full-control correction. Recovered owned
read-reset source/test from rootdeleteme; scoped absolute readAt correctness
returns alongside prefix protection/native retention. Original source/shared
buffer unchanged. Ten JVM/3 guards/build38s/strict1145-entry inspection PASS;
candidate86ee20a428478fed1224797784321949f7cd016cb530308a131f967ba1a23518
guarded install follows, then original controls. Temporary driver now calls
established clear_restored_playback before exact Watch, so delayed server resume
cannot race the intended fixture. No Core/plugin modifications or publication.
Tablet45219 connection/settings recovery below is current. Both orders285
reviewed; DEVICE-002/TABLET-IJK-001 remain open.

User provides new endpoint192.168.10.51:45219; dev.cmd connect with per-command
SAGETV_ADB_SERIAL override verifies actual SM-P610/API33 and persistent keys/
non-expiring authorization. All15 interrupted prefs and exact power7/600000
restored independently through same tablet; old42491 power checkpoint retired
recoverably to rootdeleteme preserving original path. Ignored active aliases
unchanged: always supply45219 override for this current tablet endpoint.
Guarded3c806417 candidate install/control qualification follows. Earlier
offline state below is history, not current restoration status. Both orders284
advance to original controls/lifecycle/captions; no repeated broad matrix.

Wireless ADB192.168.10.51:42491 dropped during candidate19b27669 original controls.
Device still pings; wrapper connect, scoped SDK devices/mdns and TCP check find
no working original port. Current Wireless debugging port requested from user.
Do not reset ADB server/keys or alter ignored active aliases. Interrupted run's
15-pref/power restore is NOT verified: restore persisted checkpoints first after
reconnection. No final report survived initial driver's cleanup exceptions;
reviewed captures show actual initial/changing video and FF/REW picture only,
not a full-controls PASS. Exact444942585142175 context already absent per Core
MCP read-only verification; no other context touched. No175 restart performed.

Emptyfflags trial175bd3ec fails before demux93.233s; numeric0L fixes that option.
a1a19c59 combined prefix/retention/read-reset original PASS real picture51.344s,
clock5343->12603/retention1/filter991/reset7/no captured codec errors,15prefs
restored. Retention-only0aa69f33 FAIL90.838s/15prefs restored. Narrowed prefix+
retention19b276698460cfcb40ba8b303e2352f707f00d6db9c7edd5d6903f2982fea7f5
installed18.22s/hash independently verified/15prefs restored. Reviewed captures
160250/160258 change, FF160304/160308 change, REW160314 visible/timeline25s;
ADB loss occurs before rest of controls. Read-reset workaround source/test
retired recoverably; static tuple/2MiB prefix protection plus native probe
retention remain pending full original seek/pause/STOP/HOME/TT/clean-prefix gates.
Async prepare now catches runtime failure on guarded UI callback; latest built
APK is newer than installed19b candidate and needs guarded reinstall.
Temporary driver now writes intermediate reports and preserves cleanup errors.
57 affected source tests and27 MCP health tests pass. Final compile25s/eight
parser/tuple JVM tests PASS. Current built APK SHA
3c806417430c1f42e23b3922dfb38306e9bdd09da58c92b2adffd1f7a8d93214
is NOT installed: tablet remains last stream-verified19b27669. Final strict
inspection PASS1145 entries/unchanged debug signer;3 caption-discovery and4
first-frame contracts also pass. Manifest regeneration is independent of the
unavailable physical device. Power checkpoint is indexed by old endpoint
192.168.10.51:42491: do not lose it or assume a new port's state_path finds it.
After verifying same tablet identity, restore its exact old checkpoint values
through the new endpoint before beginning another test; never clear app data.
Both orders283 reviewed unchanged. TABLET-MIM-001 remains next, not closed.
Rollback566/private six-file stage/import/input copies retained until qualified.

### Prior native-probe retention trial (revision281)

d04 original47917 COMPLETE90.95s/15 prefs restore: bootstrap991/state4 plus41
absolute-read resets active, but firstFramefalse. Local1000ms recovery7663 also
FAIL93.315s/15 prefs restored: clock9677 while picture remains blank. Core Watch
fromBeginningAppliedtrue/absolute seekTarget1789123215893; do not assume it
landed correctly from that acknowledgement alone. AVC+AC3 copied controls79723
COMPLETE89.544s/15prefs, both independently visible picture/Exynos+AC3. Matched
post-IDR VCL/SPS/PPS/relative timestamps2272 packets/4544 VCL, no transcoding.
Additional subtitle mux/probing remains suspect, not a proven root cause.
Native FFmpeg source verifies nobuffer discards packets used by stream-info
probe; extra subtitle streams can prolong that phase. Candidate175bd3ec now
preclassifies exact eligible source on dedicated IJK-static-bootstrap loader;
only resolved-not-growing opts out of nobuffer, preserving initial valid packets.
UI callback session/player/source guarded, late obsolete source closed, no UI
MediaServer I/O/other tuple/growing-option/native-library change. Builds25+20s,
3 passive/loader guard tests/3 TT discovery/54 backend tests/inspection PASS.
Candidate SHA175bd3ecccd2ea2e7e4a61c83685be089a87932be712eb74706e8e10974a4c86
guarded install43466; original-only physical trial follows. Inspect actual
health_ijkProbePacketsRetained plus frame/captures/errors. This is a hypothesis,
not a full-original correction. All rollback566/stage/private inputs preserved.
Both orders281 current; MiniMX already closed, TABLET-MIM-001 remains next.

### Previous absolute-read candidate (revision280; insufficient original fix)

Original-only11196 COMPLETE90.647s/15 prefs restored: actual bootstrapRequested1,
ProbeState4, filtered991, firstIDR200032; still firstFramefalse/Exynos errors.
Thus two-pass prefix activation alone is not a full-original correction. New
debug fields survive MCP whitelist;27 health tests and2 passive-getter tests pass.
Found executable JNI adapter mismatch: BufferedPullDataSource intentionally
advances sequentially even when position repeats; IMediaDataSource.readAt is
absolute. A toy payload proves read(0) yields0 then1; explicit buffer reset makes
the repeated absolute request return0. Shared legacy buffer/tests unchanged.
Scoped IJK adapter (same eligible completed hardware TS tuple) resets on any
nonsequential native read, records passive reset count; growing/other devices
unchanged.10 JVM tests (8 parser/tuple +2 buffer/policy), build27s PASS.
Candidate d04b6d64b1443a25ed573c596e58892af1af3bc82873b496ba4f54fd6da8e7a4
inspection/guarded install active; actual original picture/controls required
before retaining runtime candidates. Rollback566/roottemp unchanged. Both
orders280 reviewed; no stock/Core/native-library/publication change.

### Previous prefix-only physical evidence (revision279)

60ab trial53280 completes171.845s/15 prefs restored. Broken-prefix video-only
clip visibly renders (first/settled reviewed), original still blank15 Exynos
errors. No full original correction claimed. Bounded2MiB private offline probe
finds first parser0/original vs990/control because original PAT50196/PMT52640
arrive AFTER video. Two-pass valid-PSI resolution then re-examines early AVC;
supports initial missing-PES continuation only with a later full SPS/PPS/IDR,
rejects ambiguous/mutating programme/PID, bad/fragmented PSI, other codecs,
encrypted packets and open-GOP parameter starts. Offline original now991
filtered video packets, IDR byte200032/PID512; control990/188188/PID256.
Only source delivery's undecodeable video prefix nulls; unchanged source file,
byte positions/SIZE/audio/captions/timestamps/first IDR onward.
8 JVM/54 backend/2 passive-diagnostics contracts/build/inspection PASS.
Candidate5c27e21ba803ce739045435b96b707d8c54d6a77b2b784e1b0695308744ff32f
guarded install71497 COMPLETE32.778s/installed SHA verified/15 prefs restored.
Actual trial82642 COMPLETE176.462s: control pictures pass, original still blank
15 codec errors;15 prefs/power restored. Debug field whitelist was missing in
MCP's _compact_state, so those first public snapshots lacked activation proof.
Bridge whitelist added and passive source/bridge tests pass;26 MCP health tests
pass with explicit PYTHONPATH (first invocation without it was tooling-only).
Single original status/capture gate11196 active on unchanged installed5c27e21b,
not another full matrix. No full original correction PASS. Debug health_ijkBootstrapRequested/ProbeState/
FilteredPackets/FirstIdrOffset allow actual activation proof without I/O/locks.
ProbeState0 pending/1 ineligible/2 growing/3 no pattern/4 filtered/5 probeIO.
Next original/prefix/positive pictures, then actual seek/resume/TT/lifecycle
before closure. Rollback566 host roottemp and container temp retained. No
Core/stock175 file modification, transcoding, native replacement or publication.
Private raw inputs: rootartifacts/temp/device002-prefix-{original,control}.bin;
container /tmp/device002-prefix-check.rTYHlp holds two binary copies plus one-use
Inspector .java/.class. Retire these helpers/samples after correction; no binary
payload printed/exported. Both orders279 reviewed.

### Earlier single-pass candidate (revision278; incomplete original coverage)

Native1ms seek candidate trial72285 completed214.242s, original/prefix still
blank;15 prefs restored. Initial potentially-growing hint prevented proven
activation, so do not conclude the native option itself cannot work. Its runtime
option removed. Replacement60ab1bc8 uses IJK's loader-classified not-growing
boundary instead of guessing from OPENURL on UI. Exact SM-P610/API33 hardware
native TS Pull only;2MiB maximum probe accepts CRC-valid single-packet PAT/PMT,
AVC PID, leading non-IDR/no parameters, then a PES starting full SPS/PPS/IDR.
Only initial video TS packets are replaced by same-size null packets. File SIZE,
byte positions, all other PIDs/times and first complete IDR onward identical.
Unknown PSI/other codec/encrypted/valid or open-GOP starts no-op. IOException
in optional probe falls back to ordinary source behavior.6 JVM/54 contracts/
build28+21s PASS; strict inspection/guarded install active. No physical correction
PASS yet. Original rollback56603387 remains host roottemp and container systemtemp.
Retain stage/import/private captures until actual picture/control proof.

### Previous native-option trial (revision277; withdrawn)

Controlled follow-up75382 COMPLETE208.791s/15 prefs restored: original-PTS
clean-IDR TS shows real changing picture; normalized TS retaining11 incomplete
initial packets and full original multiplex are blank (15/6 codec0x8000100b).
Exact coded hashes/post-IDR relative timings match, confirming bootstrap
boundary rather than generic1080i/MBAFF, container or absolute-PTS inability.
No production fix proven yet. Narrow c8323282 trial uses existing IJK0.8.8
seek-at-start1ms only for SM-P610/API33/hardware/native TS Pull/not growing.
Two JVM/54 contracts/build57s/inspection1145entries PASS. Install94765 completed
24.432s/matched installed SHA/15 prefs restored; real pre-trial APK56603387,
not historical67e. Rollback host rootartifacts/temp/DEVICE002-pre-ijk-bootstrap-base.apk
SHA566033871b1323151a7d65e6e032fa1abe7cc9912c88e813998a1068a6d6f8fc;
also system temp /tmp/device002-before-ijk-1_31kp1f/base.apk in reusable container.
Physical72285 active same3 controls/captures. Verify option trap applied and
actual pictures, then resume/seek controls before retaining the source change.
If ineffective withdraw runtime candidate/restore original APK; do not claim
fix or native dependency upgrade. Temporary private test stage/import remains
needed; no cleanup until investigation complete. Both orders277 reviewed.

### DEVICE-003 closure and tablet setup history (revision276)

MiniMX final stock175 native fallback142.159s passes title Select, pause/play,
ff_2/rew_2 A/V recovery with unavailable_stock_fixed/native MPEG2 (not owned
Transcode). The previous187.356s caller tried Pause on looping root, corrected.
Owned232 DVD Transcode195.607/Copy134.345/hybrid180.557s passes real relay and
menu/return/control recovery. APIs show zero caption/Direct sessions after
teardown.32 prefs/server CC/power1/3600000 restored. Temporary clean fixture
imports removed on both175/232; only exact SHA-verified generated file and empty
directory removed remotely.149977940byte local fixture recoverable in root
deleteme/artifacts/temp; ignored case disabled. Compact matrix/task ledger retain
results. Native reverse-8 NOT_WORKING/unproven cause, unsupported HW and IJK CC
boundaries remain honest limits, not fixes or passes. ParentDEVICE-003 closed
at276; no broad rerun/Core/stock175 file modification/commit/publication.

Tablet read-only readiness PASS:51:42491 SM-P610/API33 using persistent container
keys/wrapper. TABLET-IJK-001 same-IDR stream-copy TS/MP4 prepared on shared
TABLET_IJK_BOOTSTRAP task stage using existing232 /usr/bin FFmpeg8.0.1, NO
transcoding. Both2272 packets/4544 VCL NALs, ordered VCL hash007ca26924cdf9e9,
SPSdcf875f7/PPS e3e9a505 match; complete first SPS/PPS/IDR, exact relative
PTS/DTS and firstPTS7200/DTS0. Identical1080High4.0/tt/MBAFF preserved.
Compact report artifacts/results/DEVICE-002/ijk-bootstrap-remux.json includes
commands/counts/hashes, never raw coded bytes. Video-only cannot prove audio/CC.
Stock175 exact task import added/scanned via CoreMCP; ignored-TOML cases
documented/enabled. Comparison20297 COMPLETE88.177s: TS and MP4 both show
changing actual video (all4 captures independently reviewed) and real Exynos
AVC decoder.15 prefs/power restore. This does not prove a production fix:
video-only/remux also normalizes timestamps/removes initial incomplete packets.
Controls75382 active: complete-IDR/original absolute timestamps, normalized
TS retaining11 initial non-key packets, then unchanged original multiplex.
New post-IDR coded hashes/relative timing checked by77586 verification; its
final result must be read before attribution. Two snapshots per clip and actual
codec logs, no clock/callback-only visual PASS. Remove only task-owned stage/
import after investigation. Then TABLET-MIM-001 proven stock plugin runtime
boundary. Preserve existing
40 hardware/posture/caption/DVD rows and settings, no overlapping device gates.

### Revision275 progress (superseded by current resume point)

MINIMX-MIM-001, MINIMX-MIM-002 and owning plugin MIM-DIRECT-004 are CLOSED.
Original long Copy224.062s Media3/247.007s legacy passes unchanged budgets.
Clean2s CEA owned Transcode200.781s has readable CC1 initial/post-seek and Off
clear, actual seeks/pause/strict ownership/fresh VAAPI decode+encode; CC2 blank
expected because fixture has one608 channel/708 service1. Owned legacy TT
236.949s has readable STV text/no local duplicate; controls162.469s and stock
Pull148.187s also pass. APIs/process inspection proves zero caption/Direct
sessions and no FFmpeg/MIM/transcoder processes. All32 prefs/server CC/power
restore. Installed APK121062d7/plugin232e62bee77 unchanged. No broad reruns.

Optional DVD gate9050 ended204.117s on invalid caller Skip_Fwd/Skip_Bkwd
commands, not a proven playback defect; captured native playback alone is not
owned proof. Corrected61857 runs transformed_main_feature/skip menus using
actual ff/rew commands, completed195.607s PASS active/full_gpu with4,268,728
bytes out and visible authored title. Copy13021 completed134.345s PASS active/
copy3,262,464 bytes out. Hybrid selectors59232 completed180.557s PASS:ff_2/
rew_2/audio/subpicture changes/toggle recover A/V, menu switches native and
return reactivates owned full_gpu7,418,104 bytes out. All32 prefs/power restore.
Stock175 fallback77436 failed187.356s because it tried Pause on looping native
root menu (highlighttrue), not title. No app error; unavailable_stock_fixed
and nativeMPEG2 were exposed honestly. Corrected invocation selects title
before Pause/Play and ff_2/rew_2; active guard restores32prefs/power afterwards.
Temporary clean2s fixture import removed through supported API on BOTH175/232,
existing import roots untouched.164 corrected/completed raw124435274bytes
retired recoverably under rootdeleteme; compact matrix preserves cause/results.
Remaining fallback/fixture/artifact closure precedes tablet.
Both orders275 updated; no publication/commit. The four-hour175 restart
exception above overrides historical 'always ask' notes only until expiry.

## Previous progression: revision274 (superseded by current resume point)

The user's Firestick Pro exit was collected read-only on `.29` before any
relaunch/install. At2026-10-08 06:08:07CDT Fire OS reports Wi-Fi disconnect;
both Media/GFX sockets abort at07.703, immediate reconnect gets ENETUNREACH,
and GFX logs abort at07.767. Android records app-request Activity finish at
07.789, return to startup, then Home at06:13:09. Process3769 remains alive;
no new Vibe fatal/native/ANR exit. Fire OS reports4332ms network interruption.
Pro installed0.5.100-DEV-DEBUG lastUpdate2026-10-05 07:34:23, not this session's
MiniMX candidate. The newest crash-buffer entry is unrelated Amazon Settings
on10-06. This diagnoses network-loss teardown, not a Comskip/audio/decoder
crash. Exact AP/radio cause remains unknown. No Pro settings/runtime/source
were changed. Evidence: artifacts/active/PRO-EXIT-20261008/111546; compact
result artifacts/results/PRO-EXIT-20261008/diagnosis.json. Current GFX retry
only retries rejected type5 (null); thrown connect failures bypass it, and
media worker independently closes connection on reconnect exception. Do not
claim that increasing only GFX retries would fix this paired teardown.

MiniMX install73698 completed219.46s successfully,32 prefs restored. Latest
candidate SHA121062d766db3c254fb1ccc0700ee433716ba43307485bfc7f9de9568aa3c8ca
WITHDRAWS ineffective069 fresh-HLS-source recovery (230.514s physical FAIL).
Retains legacy HTTP observer and bounded diagnostics only.14 session JVM,
54 backend contracts,34 caption oracles,26 MCP health tests/build/inspection
pass. Independent installed/built SHA matches121062d7; original long Copy
reproduction33339 fails231.986s,32 prefs/server CC restored. Actual failed
resource is CURRENT session SEGMENT9, http_404_media_not_ready, pos18924ms;
not a retired session, boundMediaItem=current. Copy Off-On continuity13 cues/
20525ms/3.155s gap passes before seek. Focused repeat60494 FAIL235.280s,
32 prefs/server CC restored; Off-On14 cues/21021ms/1.914s gap passes.
Read-only210s witness76039 COMPLETED and proves provider file-lifecycle defect:
sessionHash39699d713ddf segment9 is open/not deleted at1791458917050,
then open/(deleted) at1791458933774 while playlist still lists only0..8.
Producer later lists segment9 at1791458944200 but pathname remains absent.
This explains current-session404 media_not_ready; not stale client binding.
Provider cleanupUnlistedSegments's15s age-only deletion can unlink an
unfinished active segment; retry cannot recover deleted bytes. Protect
not-yet-published writer segments, while preserving cleanup of genuinely
retired segments, behind focused Linux/Windows unit and physical Copy gates.
User authorizes necessary plugin fixes/tests/updates as a standing rule.
Root plus all14 projects' AGENTS/WORKFLOW now share the same task-fix policy;
12 regression tests cover consistency/client-plugin-first/232-last-resort and
175 protection. MIM-DIRECT-004 cleanup correction implemented: only retire
aged files below lowest published index; protect future/referenced/empty
playlist cases. Stock-Sage.jar build/plugin/session/HTTP/caption/launcher tests
PASS. User confirms idle and adds standing232 restart authorization;175 ALWAYS
requires a restart approval. Both rules propagated to all14 workflows/agents.
Installed minimal232 overlaye62bee7731bbd0202fe3ceb2dafb12a84134db06a5b5331d100b0035eb949cbd,
only DirectSession outer/Session class bytes changed fromd2fd13c0, original
non-jar backup-direct-cleanup-20261008 recoverable. Named container restarted,
expected232 IP/API health/zero sessions verified; Core dc6891c8/stockffmpeg
bdf6aabf/liveINI4a5f3e78 unchanged. Original long Copy Media3224.062s and
legacy247.007s PASS; each20s Off-On14 cues, FF/REW5439/10571 and5937/11648ms,
real pause/resume/strict HTTP and32 prefs/CC/power restored. Provider9 exists,
18 listed/no missing files. MINIMX-MIM-001 CLOSED/moved into ledger. Current
14357 runs owned Transcode on configured120s/2s CEA visual fixture, full-GPU
deinterlaceOff, stock CC cycle/seeks/pause. Inspect captures for readable text;
no visual PASS claimed from wire alone. Then TT visual/fallback/DVD/no-orphans.
Stock175 legacy Teletext smoke148.187s PASS32 prefs/server CC/power restored;
cropped still reads 'Wide distribution anyway, you can have over200 kilometres
between'. Owned legacy Teletext162.469s passes ownership/event22579events/
21600bytes/idle-independent clock/FF7272ms/REW5263/pause/settings/power; its
single post-seek still is blank, not visual failure proof or readable PASS.
Follow-up caller used invalid --stv-state abbreviation and exits2 before
playback,21.803s/32 prefs restored; configuration only, not runtime failure.
Use real --cycle-stv-caption-states with bounded holds for visual follow-up.
Both orders274 advance remaining affected gates. No broad
rerun/publication, no test overlap with a server restart.
Unique witness minimx-copy-open-segment-witness.json must not be overwritten.
No test running. At required other-repo permission handoff, MiniMX manual
awake owner ended/restored exact captured stay_on_while_plugged_in1 and
screen_off_timeout3600000. Begin a new awake owner before resumed tests.
Completed one-use segment observer moved recoverably to root
deleteme/artifacts/temp/observe_minimx_segment_files.py. Its unique JSON
evidence remains active. Four copied older Pro traces ended before the actual
Wi-Fi exit, so retired recoverably; actual logcat/session/exit evidence stays.
New health_directErrorSession/Asset/Code/SegmentIndex reads the
actual existing exception dataSpec/url and whitelisted404 error body; no raw
URI/token/body export or extra network request. Actual boundMediaItem=current
on previous202.560s failure; actual resource attribution now proves segment9.
Power baseline is restored. Remove task-owned DEVICE003_CC_Visual
import path on BOTH175/232 at eventual closure, preserving existing imports.
Both orders274 keep remaining affected Transcode/legacyTT gates first,
remaining focused gates then tablet. No broad matrices/commit/publication.

### Historical progression below (superseded by the resume point above)

Newest experiment source/installed069beff8a24f210ef07e5425850aec76a8302c93a31d92421a4faeca29112ba9:
Media3 owned-Direct error recovery recreates only the actual current bound HLS
source/tracker, using captured relative position/play intent and existing retry
budget; no producer/SEEK/offset/default changes. Requested caption slot remains,
applied selection resets for its new group. Factory callbacks generation/player/
session guarded.32s build/55 contracts/strict inspection/214.634s install and
32 prefs restoration PASS; physical longer Copy experiment active. Withdraw
these Media3 recovery methods/test if ineffective, rather than ship speculation.
Legacy equivalent is NOT implemented pending Media3 proof.
bd77 installed217.253s/hash verified;202.560s longer Copy still fails. On-demand
snapshot proves health_directMediaItemSession=current at HTTP404/18703ms/seek57447:
not cancelled/stale rebind. Child tag unavailable is not proof of stale HTTP.
Temporary dedicated DEVICE003_CC_Visual import path added through public Core
MCP on232 and175; files resolve379913/65886221. Remove only that task-owned
exact import path on BOTH at final closure; do not change pre-existing imports.
New folder was created by this task, no prior user work. Remote SHA matches
81ddc86d9f390f6a714ee83b0f3b39925c9aeae3700dac8e307517540d2888f7.
The optional Sagex import-list read failed404 on232; no search fallback or
Core/Web-server changes, actual import/scan/resolve uses the stock MCP boundary.

Current sourcebd77ced5c1c487258b564b045ed451d979b345e03e611b4bb29355653d2fab25:
12s build/strict1145-entry APK inspection/54 contracts/26 MCP health tests PASS.
Install72552 active, private32-prefs checkpoint; wait for success/restoration and
verify installed hash, no overlapping install. Then reproduce longer Copy and
inspect health_directMediaItemSession (separate from unopened HTTP child).
Prior2d installed226.201s/32 prefs restored;206.068/206.719s repetitions fail.
Provider observation JSON shows new58469ms session stalled25s at17795ms playlist
duration then resumed26315/34715ms, still ready. No proven decoder/Core cause.
Observer helper root artifacts/temp/observe_minimx_direct_provider.py is read-only;
its120s run ended, do not overwrite the unique observation report on another run.
Bounded compare diagnostics never expose URLs/tokens; MCP whitelist now retains
both tags (26 tests). Session/live gates accept real legacy HTTP, not Pull
(33 caption tests). New regenerated120s/2s fixture149977940bytes/3595 A53 packets,
SHA81ddc86d9f390f6a714ee83b0f3b39925c9aeae3700dac8e307517540d2888f7 uploaded
to /var/media/OpenSageTV_Vibe_Tests/DEVICE003_CC_Visual/DEVICE003-CCVisual-120s-2s.ts;
configured enabled device003_cc_visual_2s. Public import/clean visual gates pending.
Both orders268 target shared failure first, legacy Teletext/stock smoke next,
remaining fallback/DVD/no-orphans/power/cleanup then requested tablet. Manual
awake remains owned/active, current32 preferences restored after every group.

Observer1bb354cd installed221.635s/hash independently verified;32 preferences
restored. Legacy longer Copy208.361s now proves real owned HTTP/13 new DVB cues
after Off-On, but FF again stalls playlist/404, reproducing MINIMX-MIM-001 on
both Exo families. Not merely Media3 or an ownership-oracle error. Added bounded
health_directSourceSession debug attribution (current/retired/foreign/inactive/
unavailable, no URL/token export); source2d587433 builds55s/13 session+four
observer JVM tests/31 caption authority tests PASS. Strict APK inspection passes.
Diagnostic candidate install51219 active, private32 preference checkpoint;
then repeat longer Copy while reading provider playlist/session/job concurrently
without client control replay. Base/server/keys unchanged. Manual awake active.

MINIMX-MIM-002 added: legacy Copy121.891s real211 frames/active_copy but blank
health source/ownership. Equivalent legacy segment-only HTTP/Teletext observer
candidate compiles68s/four JVM tests/53 source tests PASS; inspect/guarded install
next, then legacy owned DVB/Teletext controls and stock legacy smoke. Direct
Gradle must explicitly select /opt/java/jdk17; image default JDK11 is for Core.
Media3 narrower Copy143.716s passes FF6638/REW6980/pause/readable DVB screenshot;
original longer Off-On playlist stall remains open, not a successful retry fix.
Both orders267 target observer validation then original failure/remaining scope.

User2026-10-08 says wizard done/continue without stopping. Actual232 Main Menu/
automationReadytrue/connected/public matching-context SageTV7/CCOff verified.
Manual MiniMX awake remains active. Copy144.367s failure was omitted explicit
DVB under STV CCOff, not runtime proof. Corrected229.491s passes14 cues/21030ms
Off-On continuity, then FF57032 stalls playlist and gets404; MINIMX-MIM-001
cause still unproven. Original source intact3.6GB/4380.995s/startPTS69793.776.
Owned Transcode181.783s passes strict ownership/FF/REW/pause/STV state cycle;
fresh VAAPI/h264_vaapi job1791450842082 has both hardware flags true/deinterlaceOff.
CC1 screenshot readable but one malformed row, not clean-display PASS.32 actual
current prefs and server CC restored after each group. Source/installed99a47797
unchanged. Both orders266 reviewed; do not rerun completed stock/native rows.
Next investigate Copy handoff/reader with bounded evidence, then remaining
display/fallback/no-orphans/transformed DVD. Finish DEVICE-003 then
prioritize TABLET-IJK-001/TABLET-MIM-001 fixes, explicit NOT_WORKING only after
documented best effort. No commit/release/Core mutation authorized this turn.

Readiness98217 complete: actual232 connected/Configuration Wizard - Choose
Language/automationReadyfalse/playerActivefalse;27 preferences restored. User
asked asynchronously to complete wizard. Leave that UI available; do not start
media, treat wizard as playback failure, or change server setup properties.
Once done verify actual STV/public matching context, then strict owned Copy/
Transcode captions/controls/real backend/no-orphan/fallback and final power/raw
closure. Parent DEVICE-003 remains open; finish it before tablet per user.
Current installed/source APK both99a47797. Manual MiniMX awake owner ended;
actual saved owner values1/3600000 restored and independently verified by
status inactive on222. Earlier7/max notes describe test overrides/other device
history, not the saved MiniMX baseline; never restore guessed values.
Both orders264 reviewed. While waiting, only safe documentation/cleanup or
read-only preparation; no fake failed/passed optional rows or task closure.

Failed experiment/rollback/normal-DVD raw outputs now retired recoverably to
root deleteme. Compact matrix retains attempts/restoration/results; original
decoder-scan detail remains minimum unique unresolved-failure evidence, and
current232 wizard readiness stays active. Historical trial paths below are
recoverable rather than live active files. Source/install both99a47797.
Remaining closed-run snapshots/diagnostic bundles retired after ownership review;
retain only original unresolved reverse-failure detail/logcat/media/state/image,
canonical warm cache and current232 wizard readiness. No test/installer running.

MINIMX-DVD-001 investigation CLOSED with explicit NOT_WORKING reverse-8 preview,
root cause unproven; not hardware incapability or false PASS. Buffer/async
experiments withdrawn. Restored exact99a47797 APK/SDK251.622s/27 prefs/installed
hash verified. Normal ALADDIN119.207s PASS: wall7280/media7262/video166/audio227/
ratio0.997527/no drops, real HDMI cropped picture/audio-35.37dB.116 affected DVD
Python tests PASS. Working native/timed/chapter/menu/SPU rows retained.
Optional232 readiness session98217 active: connect only/saveFalse/private prefs
checkpoint, inspect actual menu/screenshot/first-time wizard before media.
Then owned Copy/Transcode/captions/actual backend/no-orphans, final power/raw
cleanup, DEVICE-003 closure then prioritized tablet. Both orders263 reviewed.

Current facts override older candidate paragraphs below:4s1be reverse96.116s
still fails-8 despite input loading/696ms buffered/render733/queued840/no error.
Existing async mode experiment105.254s also fails native seek output (render1/
audio16), not an accepted fix/default. Both experiments withdrawn from source.
Rollback61s/three original JVM tests reproduce exact99a47797 APK. Single SDK
restore251.622s PASS/27 preferences restored; actual base.apk hash verifies99a
on AM2. Guarded restored normal ALADDIN/cadence6s/15s HDMI hold now active87575;
verify actual output before closing the reverse row,
then reverse preview can be explicit NOT_WORKING with root cause unproven.
Keep working native/timed/chapter passes independent. Both orders262 reviewed;
manual awake remains; optional232/DEVICE-002 prioritized after restoration.

Actual public decoder scans123.328s fail at reverse-8: +2..64 preview output and
normal release pass, -2/-4 render, then -8 buffers2054ms/not loading/render293/
queued362/no error/raw1MiB reserve. MINIMX-DVD-001 added. Candidate pure policy
allows4s only API23/AM2/exact OMX.amlogic.mpeg2.decoder.awesome/reverse/BUFFERING,
callbacks session guarded, normal/READY/forward/other tuples retain2s/skip1s/
raw byte cap unchanged.52 backend/81 protocol/five actual Android JVM tests
PASS, build65s/strict APK inspection1145 entries/same signer PASS. Candidate
1be07b57cd95e457771e0e03d81dfa32f94e9a6a4b4141584e63fe46001a627b single
settings-preserving600s SDK update257.989s PASS/27 prefs restored; installed
base.apk hash independently verifies1be07b57 on AM2. Current guarded native
ALADDIN setup active46189, then use decoder-only reverse selection/start2700000ms
to leave room (two selection contracts PASS) and prove normal A/V release.
Revert if ineffective. No repeated forward rows are needed for reverse-only
policy change. Initial Bash stdin CRLF task-name failure
was corrected by direct argument invocation and documented in WORKFLOW.
Keep unique decoder failure raw. Both orders261 reviewed/manual
awake active. Then optional232/DEVICE-002 per user; no Core/server changes.

MINIMX-DVD-TEST-006 CLOSED: ten tests/67.077s FF/RW/pause PASS/27 prefs restored.
FF settled9607/source9588ms/ratio0.998022/maxdifference1514; RW11088/11086/
0.999820/max983; initial one seek-guess sample trimmed each, persistent/late
drift still fails2000ms bound. Pause source0ms/Play real output resumes.
Public-API decoder-only scans now running on stock175/ALADDIN, not physical
smooth-button/256x proof (actual stock dedicated keys are timed skips).
Next optional232 commissioning/owned Copy/Transcode/backend/cleanup, then
DEVICE-002 prioritized fixes or honest NOT_WORKING disposition. Both orders260.

Completed ALADDIN/cursor/chapter/timed-key raw files and four reviewed snapshots
now retired recoverably to root deleteme preserving original relative paths.
Compact DEVICE-003 matrix/ledger retain measurements; historical paths below
are not live active files. Decoder-scan output remains active and untouched.

Remote timed FF31.574s reaches FLUSH24->26/recovered A/V; first ready clock
diff2827ms then1036,-194,8,-189,73,-219ms. MINIMX-DVD-TEST-006 tracks oracle
correction: only trim initial seek-guess prefix before first agreement, retain
2000ms bound for all later samples and sustained same-epoch A/V/clocks. Ten
tests PASS incl persistent/late drift rejection. Corrected18s FF/RW/pause gate
active. No runtime clock/key/server change. Both orders259 reviewed; remaining
public decoder scans/232 then tablet closure. Manual MiniMX awake active.

MINIMX-DVD-TEST-005 CLOSED: three tests/53.773s PASS, short200ms UP/DOWN7->7,
held3400ms UP7->10/DOWN10->7, recovered1x A/V/27 prefs restored. Explicit
read-only Sagex chapter witness, unchanged authoritative Core MCP controls;
no runtime input/server change. Stock SageTV7 FF/RW are timed skips rather
than SageMC smooth-rate labels. Actual timed-key18s/pause-resume gate running;
next public-API decoder scans (separate from physical button semantics), then
optional232 commissioning/owned/GPU. Both orders258 reviewed/manual awake.

Held chapters39.763s reports one NEWCELL7->8 although UP hold jumps1297762->
2392190ms and A/V recovers. MINIMX-DVD-TEST-005 tracks an independent authored
ordinal oracle, opt-in explicit read-only Sagex GetDVDCurrentChapter (works)
alongside unchanged authoritative Core MCP controls. Three oracle tests PASS;
actual held-chapter-ordinals group active. Short taps unchanged/no seek;
repeat must change >=2 correct-direction authored chapters, no API fallback.
Next dedicated scan gate, optional232 commissioning/owned/GPU then DEVICE-002.
Both orders257 reviewed; no runtime/Core/plugin deployment/new APK.

MINIMX-DVD-TEST-004 CLOSED: five tests/57.853s physical PASS/27 preferences
restored. RIGHT target1319906/anchor error9495/FLUSH8->10; LEFT1185601/error
2819/FLUSH10->12; Back/Play cancel without seek. Explicit user-accepted15000ms
DVD allowance/default4000 unchanged. Synchronous cursor screenshot run103.950s
let stock cursor expire/no fresh flush, not production correction. Use HDMI
without pausing before Center on this slow box. Actual held-chapters gate now
running; next dedicated FF/RW then232. Both orders256 reviewed/manual awake.

ALADDIN functional native gate126.237s PASS: target540000/observed544072 with
explicit15000ms user-accepted approximate tolerance. Device-clock9329ms/media
9314/video215/audio292, ratio0.998392/no output drops. HDMI12s actual changing
picture,360 frames/248 changes above1 mean pixel, not HD200 motion equivalence.
Original2s gate159.831s rejected8.857s position delta while output was active.
Cursor27.356s prematurely failed immediate server clock and finally-PLAY could
cancel queued TS accept. Independent RIGHT/SELECT maps ACCEPT/FLUSH6->8/jump
783643->931830/later A/V recovered. MINIMX-DVD-TEST-004 added; five tests PASS,
corrected cursor async gate active with15000ms explicit tolerance/default4000
unchanged. No production keys/clock/seek change. Both orders255 reviewed.
Next held chapters/dedicated FF-RW semantics then optional232/DEVICE-002.

MINIMX-DVD-TEST-003 CLOSED: selector159.261s/title witness191.317s PASS;
27 preferences restored. HDMI2s image readable ENG DVD SPU/main_feature/
CUE016/PTS30.000/chapter2; six1s spectra all dominant440Hz/RMS-35.67..-35.02dB,
selected Spanish AC3 wire0xBD81. Enabled SPU0x40. Five CLI/hold tests PASS;
no runtime change needed for the initial wrong logical selector units.
Guarded ALADDIN native Media3 stock175 scene540000ms/cadence8s/30s visual hold
now running; watcher captures12s during title. Then remote cursor/chapters/scan
and optional232 commissioning/owned/GPU. Both orders254 reviewed. Keep unique
new motion evidence; retire completed authored-DVD raw after compact record.

Completed authored-DVD control/selector/title-witness16 raw files retired
recoverably to root deleteme with original relative paths after compact proof.
Historical paths below are no longer live active files. New ALADDIN remains.

User directs finishing DEVICE-003 first, then DEVICE-002 with prioritized
tablet fixes. After documented best effort, genuinely uncorrectable tablet
rows must be NOT_WORKING with reasons, never PASS; close the parent once each
row has an honest disposition. Preserve completed evidence/settings/identity.
No physical test remained running after interruption. Corrected narrow DVD
selectors159.261s PASS/27 preferences restored; five selector/hold tests PASS.
Next use bounded30s title hold with immediate HDMI capture to verify readable
SPU and switched440Hz tone. Current99a47797/manual MiniMX awake owner remains.

Authored full controls239.410s recovered after all8 commands but FAIL because
caller expects logical1/0 vs actual wire48513=0xBD81 AC3 track1 and64=0x40 SPU
enabled0. Core forwards packed values; client code confirms units. CLI hex/
decimal explicit help/4 tests PASS; narrow corrected selectors gate14819 now
active. Recorded snapshots have main title/A-V/counters but sampled cue gaps;
need actual readable SPU and switched tone. Later12s HDMI returned root after
finite89s title, excluded from title/subtitle proof. MINIMX-DVD-TEST-003 added,
both orders252 reviewed/99a47797/manual awake active. No runtime/Core change.
Keep unique current DVD evidence until physical oracle correction closes;
all completed caption raw retired recoverably, no whole matrix repetition.

IJK unsupported CEA93.441s PASS/playable generated picture/zero false callback
negotiation/events/27 prefs/server CC restore. Not CEA rendering or hardware
MPEG2 proof; original IJK native bitmap text path unavailable, no advertised
DVB service on Taskmaster. Guarded authored DVD controls now active:
minimx-stock-authored-dvd-controls/detail, explicit root/select/main/chapter
up/down/audio/subtitle/pause/PLAY, known generated selectors1 audio/0 SPU.
Verify actual visible SPU and switched audio, not only command acknowledgements.
Both orders251 reviewed/99a47797/manual awake active; next DVD remote/ALADDIN,
optional232 commissioning/owned/GPU. Caption children closed, retire raw.

Completed/corrected caption raw51files22938641bytes now retired recoverably
to root deleteme, preserving original relative paths. Historical caption/failure/
inspection references below are recoverable there rather than live artifacts.
Active authored-DVD outputs and canonical warm cache remain live.

MINIMX-CAPTION-TEST-003 CLOSED:5 oracle tests/IJK187.629s/M3 STV119.818s plus
all four actual local DVB pauses109.886/111.073/107.213/109.683s PASS, readable
cropped images/state3 clock hold/new PLAY cues/27 prefs/server CC restoration.
Both corrected caption children complete; no codec matrix repetition. IJK CEA
unsupported safe-negotiation gate now runs71367; this is not CEA rendering or
MPEG2 hardware proof. Then authored DVD audio/SPU/chapter controls, ALADDIN
motion/native remote controls and optional232 commissioning/owned/GPU evidence.
Both orders250 reviewed/99a47797/manual awake active. Retire corrected IJK
failure/oracle/completed caption raw after compact results, preserve active
71367 output. No server/Core/plugin/commit/release change.

Actual local Media3 DVB109.886s and legacy111.073s PASS on99a47797: state3/
clock hold, PLAY/new bitmap cue progress, readable cropped captions/27 prefs/
server CC restore. These replace only unexecuted pause claims, not original
valid Off/On/seek results. GSY-M3 then GSY-legacy remain in39671; stop on failure.
Both orders249 reviewed/manual awake active. Then close oracle child, retire
corrected/completed raw, IJK unsupported-caption boundary/DVD/optional232.

MINIMX-IJK-CC-001 CLOSED: corrected readable IJK TT187.629s plus unchanged
Media3 STV TT119.818s smoke/readable event225 text/no duplicate local renderer/
idle-independent clock/27 prefs/server CC restore. Initial smoke16.911s ADB
connect timeout before checkpoint/control; TCP/ping/wrapper proved222 AM2
ready, fresh guard passed with no ordered-command replay. Session39671 now
four local DVB pause gates (Media3 first, legacy, GSY-M3, GSY-legacy), stop on
failure. MINIMX-CAPTION-TEST-003 remains open until those complete. Both orders
248 reviewed/99a47797/manual awake active. Retire corrected TT raw after compact
record. Next IJK unsupported-caption boundary/DVD/optional232; read-only232
had no MiniMX UI context yet, not a commissioning or owned-stream PASS.

Corrected IJK TT187.629s PASS/readable cropped local rows/Off-On20s77 updates/
media20143/natural gap1.769s/FF-REW5s/actual local pause hold/new PLAY cues,
27 prefs/server CC restored. Native recoveryMs=-1 is unknown, not measured.
MINIMX-IJK-CC-001 waits representative unchanged-extractor smoke before closure.
Session76802 runs Media3 STV TT smoke first, then local DVB pause for Media3,
legacy, GSY-Media3 and GSY-legacy sequentially/stop on failure. No whole caption
or codec matrix repetition. Both orders247 reviewed/99a47797/manual awake active.
Next unsupported IJK caption boundary/DVD controls/optional232 commissioning.

Candidate128.329s selects/renders TT58 updates, then Off oracle fails because
IJK has no generic subtitleOverlayAttached field. Actual public selected-1/raw
DISABLE8192/TT false/empty proves Off, not runtime failure. New codec-specific
Off/seek helpers and actual local pause execution/5 tests PASS. Earlier four
local DVB rows requested pause but old runner ignored it: retain valid cues/
Off-On/seeks/readable images, not pause proof. MINIMX-CAPTION-TEST-003 added.
Corrected IJK TT group now active (minimx-stock-ijk-teletext-corrected-oracle).
Next targeted four local DVB pause rows/representative unchanged TT, unsupported
IJK boundary, DVD and232. Both orders246 reviewed/99a47797/manual awake active.

IJK normal-menu TT125.395s FAIL: page888/raw21504 discovered but selectedRaw8192
is DISABLE_TRACK, not a CEA fallback slot; no cues/overlay.27 prefs/server CC
restored. Candidate minimal Base inventory-only default-no-op notification,
IJK-only UI/session/player/ready guarded configured-slot retry on discovery and
prepare.3 source tests PASS; build/install/physical pending. Video transport,
clock/seek/server unchanged; existing extractor backends do not override hook.
Both orders245 prioritize fix then remaining caption/DVD/232; manual awake active.
Keep unique TT failure raw until corrected, no full positive matrix rerun.

Candidate99a47797 built74s/strict debug APK inspection/same signer1145 entries;
3 discovery/52 backend/3 source authority/31 STV authority tests PASS. Single
600s SDK update completed233.829s/hash99a47797/27 preferences restored. Full
static validation20143 PASS/local245; source APK
is explicit install target, canonical firetv artifact was not overwritten.
Physical corrected IJK Teletext now runs (minimx-stock-ijk-teletext-caption-
candidate). Raw33files72031123bytes for completed IJK controls/startup/System/
remaining safety rows retired recoverably to root deleteme; original failure
and candidate inspection/current TT remain active.

IJK UK AVC scripted controls191.423s PASS: FF/REW/large jumps/pause/STOP exact
rewatch,27 prefs restored. Independent final HDMI changing picture2/6s and
audio-35.7/-7.9dB; not a visual witness for each prior command where native
renderer counters are unavailable. IJK local normal-menu Teletext gate78985
now runs; next unsupported CEA/DVB boundary, additional DVD, optional232.
Both orders244 reviewed/F901/manual awake active, no runtime/Core/server change.

System probe76.567s PASS exactly one error fallback -> Media3/Amlogic MPEG2,
independent generated full-screen picture/audio-33.6/-7.2dB. Not System decoder
PASS.27 preferences restored. IJK UK AVC seek/jump/pause/STOP-restart runs
session27610; independent final HDMI required. Both orders243 reviewed;
next IJK Teletext/unsupported-caption safety, additional DVD and optional232.

Final GSY/legacy safety-only77.923s PASS; all four malformed AVC paths complete,
zero repeated positives/27 prefs restored. Static validation65449 completed
PASS at local240 (no root mirror mount); host task-order validates242.
System-player bounded startup probe now runs guarded; verify actual engine and
independent HDMI before crediting, one fallback is not System decoding PASS.
Next IJK controls/Teletext/unsupported-caption safety, DVD controls, optional232.
Both orders242 reviewed/F901/manual awake active. IJK's MPEG2 option defaults
off: its earlier software result is not proof the box lacks hardware MPEG2.

Legacy85.671s/GSY-Media3166.220s safety-only PASS/no new crash/death/zero
positive repetition/27 prefs restored each. Initial legacy9.344s invalid CLI
auto engine rejected before playback, corrected and not a runtime defect.
Final GSY/legacy active in session78009; next IJK controls/captions/system,
additional DVD, optional232. Both orders241 reviewed; F901/manual awake active.

IJK stock175 generated MPEG2/AC3 startup70.089s actual software mpeg2video,
not hardware PASS; independent full-screen HDMI PTS70.771->74.741 across4s,
audio-32.1/-6.7dB. UK AVC startup76.189s actual Amlogic OMX/hardware and readable
private HDMI/audio-33.5/-5.0dB.27 prefs restored each.156 MCP tests PASS.
Safety-only legacy/GSY-Media3/GSY-legacy now run sequentially in session51076,
stop on failure. Next system/IJK controls/captions/DVD/optional232 actual
commissioning and job evidence. Both orders240 reviewed/F901/manual awake active.

Media3 safety-only74.918s PASS: actual truncated AVC safe failure/recovery/no
new crash/death, zero positive rows requested,27 prefs restored. Static MPEG4
injection plan/unsupported H263 and AV1/authorized DRM absence are not physical
PASS. IJK generated long MPEG2 startup now runs session85598; independent HDMI
picture/audio capture required before crediting its output counters. Both
orders239 reviewed; F901/manual awake retained. Continue system/remaining
backend containment/DVD/optional232, no completed codec/caption reruns.

Caption/Media3 safety raw74files39183342bytes retired recoverably to root
deleteme after compact recording; all historical caption raw paths below are
recoverable there, not live artifacts. IJK active evidence remains untouched.

All four CEA/Teletext/DVB extractor paths now pass. Remaining GSY Media3 DVB
169.713s/legacy TT145.908s/legacy DVB167.712s have readable cropped private
captions, seeks/pause and verified public server CC/27 app preference restore.
Session54575 finished0. Safety-only Media3 containment runs in session30862;
new harness flag skips completed positive codec rows, retains existing negative
scope,2 selection/6 inventory/2 capture tests PASS. Static plans and unavailable
assets remain distinct from real physical tests. Next IJK/system/DVD controls,
optional232 with actual commissioning/GPU evidence. Both orders238 reviewed.
F901 installed/manual MiniMX awake active; restore power at session completion.
Startup difference is firmware phone classification; existing TV-browser option
physically verified, original false preference restored, no silent default change.
No commit/release/server/Core/runtime changes in this caption/containment phase.

GSY/Media3 Teletext145.198s PASS/readable cropped STV page888/seeks/pause/
server CC verified restore/27 app prefs. Sequential54575 now Media3DVB then
legacyTT/DVB; stop on failure. Static validation23726 finished PASS (loaded
234 locally/no workspace mount); current host task-order/mirror237 PASS.
Then IJK/system/DVD controls/optional232/containment. Both orders237 reviewed,
F901 installed/manual awake active; no completed row repetition.

Legacy DVB168.369s PASS/readable local bitmap/Off-On20s11new nonempty/
media19029/natural gap5.307s/FF-REW5s/pause/server CC verified restore/27 app
prefs. Media3 and legacy caption types complete, all four CEA paths complete.
Process54575 runs four GSY TT/DVB rows sequentially (Media3TT,Media3DVB,
legacyTT,legacyDVB), stops on first failure. Then remaining IJK/system/DVD
controls/optional232/containment. Static validation session23726 still active.
Both orders236 reviewed, F901 installed/manual awake active; no completed rerun.

Legacy Teletext146.408s PASS/readable cropped STV rows/idle-independent clock/
FF-REW5s/pause/PLAY/server CC verified restore/27 app prefs. Process68847 now
legacy DVB normal-menu/Off-On20s/seeks/pause. Next GSY TT/DVB and remaining
IJK/system/DVD/optional232/containment. Full static validation session23726
also running. Both orders235 reviewed/F901 installed/manual awake active.

GSY/legacy CEA169.713s PASS, readable PTS rows/standard states/wire/FF/REW5s/
pause/PLAY/server CC verified restore/27 app prefs restored. Four CEA paths
now complete. Sequential process68847 runs legacy Teletext then DVB, stops
on first failure. Next GSY TT/DVB, IJK/system/DVD controls/optional232/containment.
Both orders234 reviewed, F901 installed/manual awake active; no repeated
completed codec/CEA rows or runtime/server/commit/release change this phase.

GSY/Media3 CEA172.258s PASS, standard CC/wire/seeks5s/pause/PLAY, independently
readable PTS rows, server CC verified restore and27 app prefs restored.
Sequential process75787 now GSY/legacy CEA. After it, remaining TT/DVB/IJK/
system/DVD controls/optional232/containment. Read-only232 plugin API contract1
ready/zero sessions/reservation available confirmed; not GPU or MiniMX232
commissioning proof. Both orders233 reviewed/F901 installed/manual awake active.

MINIMX-STATE-001 CLOSED: actual legacy CEA167.113s passes server-CC checkpoint/
verified restore before disconnect,27 app prefs restored;5 restore/31 authority/
38 automation tests pass. Legacy CEA Off/CC1/CC2/wire/FF/REW5s/pause/PLAY and
independently readable post-seek PTS rows/no duplicate local overlay. Earlier
uncaptured pre-first-cycle server value remains unknown; do not guess reset.
GSY Media3 then legacy CEA run sequentially in session75787, stop on failure;
then remaining TT/DVB/IJK/system/DVD controls/optional232/containment. All
completed Media3 and legacy CEA rows retained, no native codec repetition.
Both orders232 reviewed, F901 installed/manual awake owner active. End owner
before prolonged handoff; no server/Core/production runtime change this phase.

Media3 native DVB168.448s PASS: explicit Android normal-menu DVB/local bitmap,
Off-On20s13new nonempty/media20032/natural gap3.305s, FF/REW5s/pause, readable
cropped bitmap,27 app prefs restored. No STV CC1/CC2 bitmap claim. New test
workflow gap found: app-only restore didn't restore persisted server CC.
Read-only Core source confirms VideoFrame.setCCState->uiMgr.putInt LAST_CC_STATE.
Caption runner now snapshots existing public API CC after connect/before controls,
restores/verifies before disconnect on success/fail; restore error nonzero.
5 restore/31 authority/38 automation tests pass. Actual legacy CEA cycle/seek/
pause/restoration active (minimx-stock-legacy-cea-caption-preserve). Earlier
original server CC before first cycle unknown; do not guess Off or claim it
recovered. From now preserve captured current value. Both orders231 reviewed,
F901 installed/manual awake active. No APK/Core/plugin/server change.

Media3 Teletext128.859s PASS on stock175 Breakfast: page888/services1/PES475/
cues65, independent clock drain63/media6502/wire28, FF/REW5s/pause/PLAY,
27 prefs restored. Cropped lower CC rows independently readable in STV, no
duplicate local overlay. Raw CEA extractor candidates are not UK service proof;
current caption UI already filters unobserved CEA (source inspected).
Media3 native DVB Taskmaster normal-menu mode/Off-On20s/FF/REW/pause now active
(minimx-stock-media3-dvb-caption). Then remaining caption backends/IJK/system/
DVD controls/optional232/containment; no repeats of completed native codecs.
Both orders230 reviewed, F901 installed/manual awake active; private broadcast
captures not for public release/docs. Compact matrix updated, no new runtime
changes/commit/release/server update this caption phase.

Media3 native CEA stock175163.958s PASS, wire/Off/CC1/CC2/Off/CC1, FF/REW5s
recovery, pause/PLAY and27 prefs restored. Independently readable CC1/postseek
PTS rows, no duplicate local overlay; CC2 blank on channel1-only data, not
extra-service certification. Corrected invocation omits incompatible local
track-codec/event225 flag (priorCLI8.551s rejected before playback).
Media3 stock175 Breakfast Teletext/STV callback/seek/pause now active
(minimx-stock-media3-teletext-caption), then DVB/remaining backends/IJK/system/
DVD controls/optional232. Both orders229 reviewed. Completed/corrected112 raw
files348297499bytes moved recoverably to root deleteme with source/destination
boundary/reparse/ownership/collision checks. Compact result preserves all
Surface/exit/DVD evidence; old raw references below are no longer active.
Manual MiniMX awake owner still active; end at session completion/prolonged
handoff. Current F901 installed; no commit/release/server/Core changes.

MINIMX-DVD-TEST-002 / MINIMX-SURFACE-001 CLOSED: actual authored title lifecycle
134.826s PASS, MediaFile65513423/new titleCell3/menuFalse, same connection1,
OMX MPEG2 init1/2/3/release0/1/2, HOME A/V/manual pause/PLAY/noPID teardown,
27 prefs restored. Four affected MPEG2 paths and authored title/menu/cadence
now verify F901's exact AM2/API23/MPEG2 replacement policy, no runtime/source/
clock/audio/seek/Core changes. Do not repeat completed codec cohorts.
Stock175 Media3 CEA event225/Off/CC1/CC2/seek/pause gate starting
(minimx-stock-media3-cea-caption-wire). Prior8.551s caption command was CLI
rejection of incompatible track-codec+event225, no playback failure;27 prefs
restored, corrected invocation omits local-track selector. Remaining IJK/system,
TT/DVB/other captions/DVD controls/optional232/GPU/containment scopes open.
Both orders228 reviewed, F901 installed/manual awake owner active. Raw from
corrected/complete children retires now after compact results; historical raw
paths below are recoverable in workspace deleteme rather than live artifacts.

Native root-menu lifecycle142.172s passes HOME video/audio return but fails
manual pause on loop. Do not treat as title playback failure or patch runtime
by inference. Existing lifecycle runner now --authored-dvd-title verifies
canonical generated volume through public context/media, activates known Play,
requires new non-menu cell/real A-V before lifecycle checks.3 subject/38
automation tests pass; guarded actual-title retry active (minimx-stock-native-
dvd-title-lifecycle). No new APK/Core/server change,27 prefs restored in failed
root trial. Both orders227 reviewed, F901 installed/manual awake active.

MINIMX-DVD-TEST-001 CLOSED: fixed context/menu cycle56.930s PASS, actual175
authored MediaFile65513423/VIDEO_TS verified before physical keys. Root/
Languages/root/main phases2.794/3.980/2.903/2.539s; independently readable
highlights/title,27 prefs restored. Actual title cadence5s/device6273ms gives
6067ms media/6083ms player/182 video/197 audio, ratio0.96716.12s HDMI independently
shows PTS72.673->78.679 over6s/audio-38.2/-7.1dB. Do not call looping-menu
trial a client slowdown. Native DVD Home/manual-pause/return gate now active
session38295 (existing lifecycle runner, dynamic/native media3, no new runtime
change). Both orders226 reviewed, F901 installed, manual awake active. Surface
parent closes only if this final affected gate passes. Then CC/IJK/system/
optional232/malformed containment remain; no repeated codec scope.

Authored native startup93.007s reaches looping root despite requested skip-
menus; ratio0.2149 is invalid title cadence, not client slowness.312 metadata
callbacks/11.36s and highlightTrue show wrong subject. Oracle now requires
actual title/playing/nonzero A-V before/after. Menu cycle then fails BEFORE
keys on context525...hex parsed as scientific float; preserve opaque
uiContextHint and discover actual public control.resolve_context(clientId)
before fixture-path check.1 new/76 ADB,4 cadence/3 menu tests pass in correct
container Python; host missing sagetv_dev_mcp invocation error is not app.
Corrected current-DVD menu cycle active session8172; no new APK/Core/server
change. Guard restores27 prefs. Both orders225 reviewed, manual awake active.
Current capture45s57,385,987bytes needs review; don't claim title until visible.

GSY/legacy135.355s PASS, actual legacy_exo, same connection1/init1/2/3/
release0/1/2, Home/manual pause/Play/noPID teardown,27 prefs restored. All four
affected MPEG2 renderer paths now recover. Stock175 generated authored native
DVD startup/cadence gate active session91395 with leave-playing for subsequent
bounded menu-cycle verification. It restores27 prefs before that second gate;
check actual active decoder/policy rather than restored preference. Then close
Surface only if DVD title/menu gates pass; captions/IJK/system/optional232
remain open. Both orders224 reviewed; manual awake owner active.

GSY/Media3 affected MPEG2 lifecycle135.395s PASS, actual delegate media3,
same connection1, OMX init1/2/3 release0/1/2, Home/manual pause/Play/teardown
and27 prefs restored. Sequential process6072 now runs GSY/legacy; then authored
DVD native Surface/menu gate. Both orders223 reviewed, parent Surface still
open. Manual MiniMX awake owner active; candidateF901 installed/no new APK.

MINIMX-EXIT-001 CLOSED: HOME once/bounded stable background/one stop,6 revised
tests and actual legacy MPEG2 lifecycle137.393s PASS; same connection1,
video init1/2/3 release0/1/2, Home/manual pause/Play, noPID/stoppedtrue/no
pending termination,27 prefs restored. GSY Media3 then legacy affected gates
active in one guarded sequential process; stop on first failure. Then authored
DVD Surface/menu gates before closing Surface child, remaining MiniMX scope.
Both orders222 reviewed; no codec cohort repeat, no new APK/server change.
Manual MiniMX awake owner active; must end before handing back prolonged idle.

Latest: browser-settle-only exit trial FAIL177.680s post-playback despite
standalone pass. Media3 HOME/manual-pause A/V recovery passes again; do not
promote the exit trial. MCP shutdown candidate now sends Android HOME once,
waits bounded stable background then one force-stop,6 revised tests pass.
Legacy affected lifecycle/post-playback gate active (minimx-stock-legacy-
lifecycle-home-exit); no new APK or changed normal runtime keys. Prior active
session29312 below has ended FAIL/27 prefs restored. Manual awake still active.

F901 Media3 targeted group202.541s passes HOME A/V return, same connection1,
codec init1->2/release0->1, user pause preserved/init3/release2 and replay.
Whole group FAILS final teardown: ActivityManager kills31943 then starts396
phone launcher from pending navigation. MCP exit now waits bounded stable
browser before one force-stop;6 new/all155 MCP tests and standalone actual
stable_browser/noPID/stoppedtrue pass. Full Media3 repeat0 post-playback gate
running session29312 (prior replay already passed); then legacy/bothGSY
affected MPEG2 lifecycle and DVD, remaining MiniMX scope. Both orders221
reviewed; manual awake owner active,27 preferences restored in prior group.
Do not falsely claim whole lifecycle PASS or a broad device matrix closure.

Long stock175 Media3 lifecycle214.298s FAIL: HOME/return preserves connection,
audio resumes, video queued468/rendered386 stop despite valid/shown Surface,
no error/crash. Logs show Amlogic MPEG2 Surface generations without release.
All27 preferences restored. HDMI5s independently shows fullscreen generated
MPEG2 PTS24.224;15s shows HOME, capture audio-37.0/-7.2dB. Unique failure raw
retained. Narrow AM2/API23/exact OMX MPEG2 codec-replacement candidate in
existing shared renderer policy; focused JVM/build active session37183. Next
inspection/guarded update using private600s budget, verify installed hash,
affected four backend MPEG2 lifecycle/Surface and DVD gates, then remaining
DEVICE-003 scope. Both orders220 reviewed; manual awake owner still active.
AM2 candidateF90128fb builds52s,2 policy JVM/52 backend/3 TV-browser/6 inventory
contracts and APK inspection/full source validation pass. Single install234.467s
uses600s SDK/630s outer, success and device hash match;27 prefs restored. Actual
Media3 targeted lifecycle session31945 now passes HOME A/V return, manual-pause
preservation and one replay; final teardown/pref restoration still pending.
No server/Core/plugin update or restart, no commit/release. Read-only wrapper
getprop verifies ro.product.device=AM2;gxbaby is board, not Build.DEVICE.
Completed four-cohort codec snapshots/full reports/logs are being retired to
workspace-root deleteme preserving relative paths; compact matrix retains
build/decoder/fixture/limits/timing/pref restoration. Unique lifecycle failure
raw and active candidate installation remain in active/DEVICE-003.
Readiness/startup/browser/completed AVC and corrected MINIMX-IO-001 raw also
retired23files/183223848bytes; compact results preserve their meaningful
findings. Historical raw references below are recoverable under deleteme,
not live active evidence. Surface/exit failures remain active until closed.
Tablet parallel read-only bootstrap review complete: first11 Taskmaster
non-IDR AUs have no in-band SPS/PPS;firstIDR199738bytes includes sets, first60
max211776.1080High4.0 MBAFF versus progressive720 positiveTS/keypacket0/max38673.
Compact sanitized evidence/command plan in results/DEVICE-002/ijk-bootstrap-
metadata.json; hashes cover first1MiB only, not whole recording. No fixtures,
watch/scan/device/server changes or native fix; next matched-IDR TS/MP4 still
needs normalized VCL/SPS/PPS/timing and actual-picture comparison.

GSY/legacy448.341s PASS12 hardware rows/3 explicit unsupported VP8/VP9,
actual legacy delegate, B69,27 preferences restored. All four native codec
cohorts complete. Long stock175 Media3 lifecycle gate active session12219,
then IJK/system/captions/DVD/optional232 and steady fullscreen HDMI picture.
Both orders219 reviewed; manual MiniMX awake owner remains active. No commit,
release, Core/plugin update or server restart in this session. Earlier active
session references below are historical and superseded by this resume point.

Native legacy445.706s and GSY/Media3466.971s PASS12 hardware rows/3 software-
only VP8/VP9 limits each, B69,27 prefs restored. GSY/legacy full scope complete
(minimx-stock-gsy-legacy-codecs,448.341s); then IJK/system capabilities,
lifecycle/captions/DVD/optional232. Completed native cohorts not repeated.
Per-device install_timeout_seconds now finite30..900/default180; Config->
CLI/server->verified single SDK install. MiniMX private600, tablet/FireTV180;
149 MCP tests pass. Outer install caller needs630s, no implicit retry/reset.
Public Core MCP captions.get on ACTUAL SDK clientId (matchescommissioned)
reports stock175 /opt/sagetv/server/STVs/SageTV7/SageTV7.xml. Visual-theme
SageMC assumption earlier in this handoff was wrong; no STV/server changed.
Compact result corrected and private stock expectedSTV saved. Verify232 later.
Both orders218 reviewed, current B69 installed, manual awake owner active.

MINIMX-IO-001 CLOSED: B69b4cf0 installed/hash/complete package status verified
despite180s SDK install timeout; no overlapping retry. Actual stock175 Media3
MPEG2 STOP->PLAY/output recovery128.306s PASS, diagnostics responsive and27
preferences restored. Getter-only change, no stream/cache/decoder/seek change
or general SIZE-timeout claim. Both orders217 reviewed; legacy full codec scope
running (minimx-stock-legacy-codecs, session45800), then remaining GSY/IJK,
lifecycle/captions/DVD/optional232. Do not repeat earlier12 Media3 codec rows.
Manual MiniMX awake owner active; must end when testing session ends. DEVICE-002
IJK/owned Transcode remain open separately; matched1080 bootstrap comparison
and optional stock-compatible runtime recovery are their next unfinished gates.
Compact provenance now artifacts/results/DEVICE-003/matrix.json; completed raw
retirement after review, unique new failures retained while open.

Prior216 checkpoint:12 native Media3 codec rows PASS (guarded807.239/209.935s), threeVP8/VP9
hardware-only rows explicitly unsupported,27 prefs restored. Long MPEG2 basic/
large seeks/pause work, retained STOP->PLAY leaves debug broadcasts result0.
ANR trace for currentPID17706: main blocked in getSessionReuseCount while
loader tid30 owns retained-source monitor in refreshSize/network reply.
Diagnostic counters now volatile/non-synchronized only; no source bytes/cache/
decoder/seek change.2 new blocked-lock/atomic64 tests+13 existing Pull JVM,
53s build and APK inspection PASS; newB69b4cf0b4faf72e425b6c3dfc9cef9c7d756c2e5002dfb4dea14791ce671b52
guarded update underway. Old private27 prefs restored after isolated Dev
force-stop/normal launch; snapshot responsive again. Do not overwrite a
pending preference checkpoint before restoration. Trace was already present
from OS ANR; attempted SIGQUIT command printed usage, not fresh trace evidence.
Next: finish install/hash/pref restore, rerun STOP->PLAY/seek/snapshot/restore
and separately determine whether underlying SIZE wait remains. Both orders216
reviewed, no repeat of12 unrelated decoded-codec rows. Manual awake owner active.
Tablet IJK read-only review finds positive controls lower-resolution; positive
Annex-B TS also logs nakedCSD. Next is matched original1080 stream-copy MP4/TS
bootstrap/VCL comparison, not another queue guess. Small native fix only if
proved; legacy scripts lack pinned source/NDK13b and use obsolete mavenlocal
consumer, current NDK21/flatAAR path needs isolated build/provenance work.

MiniMX update/UI complete: installedB7fd7dd9f04a3366a30ede934a92b076d41131dc93bd1db38156254b54619cda
matches current built APK. Installer's Android6 dex optimization exceeded
MCP caller120s but finished; private27 prefs restored, no overlapping install
or clear-data. Android6 lacks cmd and rejects implicit package MAIN; tooling
now validates installed component metadata/Leanback instead. Vendor pidof
returns all PIDs even for a nonexistent name; reject PID0/1/diagnostic text
and use exact-name legacy ps fallback.142 MCP tests pass; actual launch/status
now gives correctsinglePID. Existing TV-browser option applies immediately on
Settings BACK, actual MainActivity verified, original false preference restored.
Stock175 Media3 codec batchA (first8) active in guarded session; six initial
MPEG2/MPEG4/AVC rows pass. Early18s HDMI caught launcher/rebuild, NOT MPEG2 proof.
Later60s HDMI independently shows labelled baselineAVC in SageMC preview and
nonsilent audio(-37.2/-6.9dB); short-EOF/preview not full-screen certification.
Manual MiniMX awake owner remains active during testing (original7/2147483647);
end it after session. Both orders215 reviewed. Tablet IJK/owned Transcode stay
open: next IJK hypothesis is upstream0.8.8 naked Annex-B CSD path, unproven
without actual bootstrap comparison. Do not repeat failed queue trial or claim
another runtime fix. Continue MiniMX remaining rows/controls/captions/DVD.

User reconnected HDMI capture and requested continue. Windows now enumerates
USB Video/Digital Audio; five-second FFmpeg recording9,277,646bytes succeeds
and independently reviewed1920x1080 MiniMX server browser. Both orders214 put
MiniMX guarded update/UI/full stock175-first matrix next, optional232 after;
tablet IJK/owned Transcode remain separate/open, completed rows not repeated.
MiniMX update underway with private preference checkpoint and no clear-data.
The missing-capture notes below are historical, not the current blocker.

Caption child TABLET-CC-001 CLOSED: strict owned Copy/Media3 Taskmaster Off/On
20s progression/FF/REW passes104.151s,10 new nonempty cues,19.136s media progress,
longest natural gap5.189s. Earlier5s test was too short, not a persistent freeze.
Independent snapshot182651 is readable;232 API reports zero active sessions.
C56c631a
passes APK inspection,4 signature+6 adapter JVM/3 authority+52 backend contracts.
All corrected232 CEA rows now PASS and independently readable: Media394.269,
legacy110.676, GSY/Media3100.535, GSY/legacy104.999s,5s seek settling, CC
Off/CC1/CC2, pause/resume, no new crash signature. Native preference plus
checked malformed708 decoder-only recovery works; no producer repair claim.
GSY/legacy fallback has no local raw callbacks and still shows readable
side-source PTS rows. Stock175 native DVB smoke88.579s/readable bitmap proves
other captions retained. Public captions.get verifies232 tablet SageTV7.xml;
earlier early-context-empty query was startup timing, not plugin failure.
Fifteen prefs restored per group. Audio8 raw reports17,077bytes retired to
root deleteme after compact recording; originals recoverable. Canonical381
APK unchanged. Valid175 native authored DVD fails60.482s: audio runs with no
MPEG-2 video decoder/first frame, valid Surface and source/SPU packets.232
transformed main feature passes70.498s: actual Exynos H.264 and independently
readable fixture label, not strict owned Direct or stock native/menu/SPU proof.
TABLET-DVD-001 CLOSED on6b71b3fc,64s build/6 policy JVM/3 new+81 DVD contracts
and inspection pass, guarded update-r preserving settings. Explicit Native
uses the policy-filtered MPEG-2 selector before player creation, known-empty
only; safe175 refusal37.277s has no audio renderer/crash. Initial da25 incorrectly
rejected Core's empty native URL before first transformed title payload; source
MiniDVDPlayer1230/1804/1837 proves ordering. Auto/Hybrid now wait for actual
unsupported MPEG-2 tracks, ordinary/transformed/supported/unknown queries stay
on existing paths. Corrected232 transformed93.543s passes chapter+/chapter-/
pause/play and readable authored title with device-clock cadence0.999422.
Stock AVC76.115s on da25 plus current6b71 posture gate proves positive path.
Posture/touch/Back/layout91.196s PASS: rotation requests0/1/2/3 retain declared
landscape2000x1200 and actual A/V, all4 right-icon columns aligned, normal900ms
hold opens menu. Original two rotation settings and15 prefs restored. Initial
/dev/tty hierarchy probe was a tooling failure; corrected unique temporary
device XML is removed in finally. Four layout-oracle tests pass.63 completed
codec raw files29,112,623bytes retired recoverably to root deleteme.
IJK unchanged6b71 UK restart-from-beginning FAIL67.327s. Synchronous-queue
trial A553 startup41.816s and controls78.703s pass first-frame/clock oracles,
but settled193814 screenshot is uniformly blank and screenrecord contains no
usable frames. Do NOT call that a visual/runtime fix. Current D8A6e6d2 adds
bounded debug getMediaInfo decoder identity only (not strong renderer counters);
fresh195042 picture also blank with actual OMX.Exynos.avc.dec. Queue trial and
its owned839-byte test withdrawn, original IJK options restored. Current56603387
build48s/inspection PASS, installed update-r and independently stream-hashed:
566033871b1323151a7d65e6e032fa1abe7cc9912c88e813998a1068a6d6f8fc,
55,019,483bytes matches build. No runtime/native-library/software/Core fix claim.
Tablet manual awake owner ended: actual saved checkpoint7/600000 restored;
this returned checkpoint, not historical2147483647 observation, is authoritative.
15 app prefs restored. Canonical381 APK unchanged. Completed codec/caption/audio
raw retirement recorded; unique open-failure evidence remains. Optional user
choice asked on switching to MiniMX while tablet IJK/MIM follow-ups remain.
Both orders213 reviewed. Host task/order mirror and1583-file manifest checks,
container source validation and all135 MCP tests pass. Fresh wrapper connect
still reports authorized MINIMX at222:5555; timeout setting independently reads0.

MiniMX DEVICE-003 readiness PASS in parallel: .222:5555 MINIMX/AM2 Ugoos,
Android6.0.1/API23 ARM32 (armeabi-v7a/armeabi), S905/gxbaby, installed Dev
0.5.100-DEV-DEBUG/2101109; no TV/Leanback firmware features, phone.ServersActivity.
User confirms HDMI USB capture connected. Baseline artifact DEVICE-003/
minimx-readiness-20261007T192929676Z.png1920x1080 retained for active UI review.
Ignored config now has minimx alias and actual persisted identity (read only);
no active-device/server switch, install or settings mutation. Full matrix follows
current tablet work. Existing use_tv_ui_on_tablet can select TV browser; automatic
model/HDMI heuristics are not a safe replacement for explicit user choice.
Agent fixed Android6 PTY echo/prompt/backspace contamination with bounded new-shell
handshake (stty/PS1/PS2/ready preamble before runtime); authorization ordering and
no replay preserved.65 focused ADB tests + physical read-only222/51 connections
PASS. Config fixtures now isolate ambient aliases/serial; full130 MCP tests pass
in proper /opt/opensagetv-vibe/android-python/bin/python3 + config/PYTHONPATH,
even with tablet alias. Earlier system-Python/missing config/ambient alias attempts
are tooling failures, not app regressions. Agent-owned files adb.py,test_adb.py,
test_test_environment_config.py. Startup UI explicit-selector label/onResume
correction complete,12 focused tests/40s build; original key/default/native TV
detection and preserved-playback resume priority retained. No MiniMX install/
app input/matrix yet. Current built startup candidate differs from installed
tablet566; do not conflate APKs. Root read-only decoder query correctly named
dev_codec_capabilities now exposes Android6 Am CLI rejecting
--receiver-foreground; corrected equivalent -f0x10000000 now passes actual222/
API23 and51/API33 queries,131 MCP/49 affected contracts, no ordered retry.
Actual22 MiniMX video entries: pre-API29 name classification9Amlogic hardware-
labelled/13Google software, not runtime proof; MPEG-2/AVC/HEVC advertised.
HDMI USB capture is absent from both host DirectShow and
Windows PnP, user asked asynchronously to reconnect; only integrated camera/
Logi Capture present, do not launch/use them as substitutes. Need actual USB
presence before physical HDMI claims. First capture failed before opening any
camera; root env codec/config attempts were tooling failures, not device crash.
No live physical gate/process remains. No MiniMX install or app input occurred.
Build contains startup UI correction; tablet remains on earlier validated566.
Need MiniMX guarded install/normal-launch settings-return test and matrix after
current-device ordering choice; physical HDMI evidence waits on USB connection.
CLI cleanup now complete: dispatch closes its own AdbClient in finally on
success/early return/exceptions, four focused tests and all135 MCP tests pass.
Actual read-only MiniMX connection passes5.636s and leaves no orphan shell.
Three earlier abandoned CLI shells were verified by exact target/argv and
terminated individually; shared ADB server, authorization keys and apps remain
untouched. Both orders213 reviewed; device matrices still open, no repeated
completed playback rows. Startup candidate is built but not installed on MiniMX.

### Prior parser-boundary checkpoint (historical)

NOW: caption-only malformed708 protection candidateC56c631a builds60s,4
signature JVM tests pass. Adapter6 tests running session65840. Both factories
wrap only CEA708 default decoder; exact IllegalState/Cea708.processCurrentPacket
+ParsableBitArray.assertValidOffset becomes SubtitleDecoderException. Existing
TextRenderer handles that locally, releasing its held buffers/replacing only
caption decoder; no manual flush, broad catch, whole-player recovery or extra
logs. Media3 setOutputStartTimeUs is forwarded. Non708 default decoders/data
unchanged. Verify adapters, inspect/install, repeat affected caption row next.

Installed ABE23b37 native-source preference failed initial48.188s before CC
cycle: actual Cea708Decoder offset failure caused FAILED_RUNTIME_CHECK/A-V
reprepare. Keep174130 state/log, do not call this an app-process crash. New
guard addresses that observed path. Side-only candidate725 remains rejected;
native-only isolation76.150s/readable172011 proves native preference direction.
All four decoded audio rows on725 pass: Media357.795, legacy52.952,
GSY/Media358.402, GSY/legacy53.473; hardware AVC/decoded PCM,15 prefs restored,
no speaker audibility certification. Container source validator passes; native
Windows host invocation hit generated Linux symlink WinError1920, not source
failure. Use dev.cmd validate/container workflow, not host full-tree scanning.
After caption/Copy20s proof: native/optional transformed DVD, rotation/missing
codec handling, compact results and retirement. Both orders205 match.

### Previous native-preference implementation checkpoint (historical)

LATEST: encoded-only isolation tab232-cea-native-only-isolation PASS76.150s,
settled172011 snapshot shows clean readable PTS75.5/76.0/76.5 against burned
77.411. That is actual source-selection evidence. New implementation removes
failed side-preference from Exo sinks; FixedCaptionSideChannelClient prefers
actual native CEA reported by existing MiniPlayerPlugin.hasObservedCeaCaptionData.
Side polling/cursor continue, duplicate pending ingestion/emission suppressed;
encoding with no native CEA retains its original source tap. No new interface,
Base/Core-server change or continuous instrumentation. Build session39045;
2 authority/38 automation contracts pass. Current installed725 remains the
rejected side-preference test candidate until the running native audio batch
finishes; DO NOT install while that batch owns the tablet. Batch runs Media3,
legacy and both GSY delegates on stock175 Breakfast, decoded output/offset0,
two-track changes. Guard preserves15 prefs/borrows manual awake owner per row.
After batch/build: inspect/install new candidate, repeat affected232 CEA visual
and controls; Copy20s continuity; native DVD/rotation/missing-codec gates.
Both task/order stamps204 match. Canonical381 is unchanged; no release/commit.

### Previous source isolation checkpoint (historical)

NOW: encoded-CEA-only isolation (side channel OFF) is running under
tab232-cea-native-only-isolation.*. Current installed72565054 builds62s,
3 policy+8 bridge JVM/52 backend/2 authority contracts pass. Its attempted
side-channel preference does NOT fix malformed pre-seek captions; physical
75.024s fails first FF verification on audio_stalled_after_recovery. Preserve
20261007-171259 malformed CC1 and171315 failure state/log. Never claim source
duplication is the only cause or this trial a completed fix. Next use isolated
native callback output to decide production correction. A server decode/UDP
path defect remains possible, unproven. No Core/plugin or Base player edit.

Completed167 boundary: stock175 ordinary Fixed/Exynos H.264105.145s, explicit
unsupported_video_stock_fixed, seeks/jumps/pause/STOP-rewatch;15 restored.
Installed167 stream SHA/55019483bytes independently match;725 not yet streamed.
232 ordinary Fixed wire88.305s passes but settled165949 screenshot overlaps
PTS strings, so visual FAIL. Runtime9186 proves VAAPI encode/CPU decode, GPU
tool unavailable; not full GPU or owned Direct. GSY/Media3 native Teletext
94.872s and GSY/legacy native DVB87.817s independently readable/passing.
Owned Copy DVB70.148s short5s continuity rejects after visible cue resumes;
actual subtitle packets every1-3s in first40s, so a silence explanation is
not proved. Repeat20s, same minimum progress; native GSY/legacy20s succeeds.
Then decoded audio tracks, valid-DVD capability, rotation/missing-codec safety.
Both orders203 prioritize TABLET-CC-001. Fifteen preferences restored after
each group; manual keep-awake owner active. Canonical381 APK unchanged.

### Superseded MIM negotiation/fallback experiment details

CURRENT DECISION supersedes the experiments described below: source-capability
advertisement and full-session fallback failed their physical gates and are
withdrawn. Do not advertise MPEG-2 on this MPEG-2-less tablet. Current production
correction guards requested owned Transcode before Core negotiation when native
H.264/MPEG-2 SD/HD Pull fallback is unavailable, reports
unsupported_video_stock_fixed and uses ordinary Fixed; Copy/off unchanged.
Full owned Transcode support remains open pending a negotiated stock-plugin
watch-recovery contract, not an MCP runtime dependency. Native Exo/GSY decoder
and BaseMediaPlayer runtime were not changed by this failed experiment.

Safe candidatef934e61c builds91s (5 policy/12 session JVM) and is installed
update-r on tablet. Toast clarification is building session61450. Native
GSY/Media3 Teletext remaining gate session82466 uses the correct configured
Breakfast-26711345-0.ts on175, candidatef934. Earlier incorrect-path
Breakfast-26719737 test is a fixture invocation error, not a runtime defect;
settings15 restored. Wait for both, inspect/install latest then use existing
mcp_session_test --mim-direct-mode transcode --expect-mim-stock-fallback
unsupported_video_stock_fixed on175 and232 with normal controls. DO NOT use
the Direct-only fault on this now-unsupported tablet. Fault harness rejects
unready negotiation;175 MIM API is presently unavailable (no silent install).
Earlier175 run nevertheless proves ordinary Fixed/Exynos H.264 A/V, not fault
recovery. Full-session candidateb937 failed106.251s with connected main menu
and no active player; retain unique negative evidence. Both orders202 match.

Remaining native caption/audio/DVD/rotation and safe missing-codec handling
still run on tablet; no other-device matrix/release or Core/plugin mutation.
The detailed failed experiments below are historical provenance only.

TOUCH-001 is closed: normal unset touch-hold opens NAV_OSD; bottom-right rows
are aligned. Actual tablet stock175 SageTV7 and232 touch/menu tests pass.
The user requested continuing the full Samsung SM-P610 Android13/API33 matrix;
no new release/commit or other-device full matrix is authorized for this task.
Wireless alias tab-s6-lite uses persisted SDK keys in opensagetv-vibe-dev.
15 current preferences are restored after every guarded group. Manual awake
owner remains active; restore its exact original power settings after testing.

Forty available native hardware rows (Media3, legacy Exo and both GSY
delegates), four typed lifecycle/control paths, supplemental Media3 HEVC/VPx
visual review and native Media3/legacy/GSY caption subsets pass. No native
Android MPEG-2 decoder exists on this tablet. IJK UK AVC remains blank with
Exynos0x8000100b despite clock advancement; new debug first-frame oracle
rejects it and accepts independently visible progressive AVC MP4/TS. The
probe-packet-retention experiment failed and was fully reverted. Do not
claim IJK video PASS, software fallback or a proven interlace/CSD cause.

TABLET-MIM-001: compared stock-compatible MiniPlayer codec checks read-only.
Negotiated Transcode now adds MPEG-2 input acceptance only with native H.264
output support; Copy/off/missing plugin and existing MPEG-2 lists are unchanged.
Candidate3cc1cf3a physical232 test starts active_transcode/MIM_DIRECT, actual
Exynos H.264 video and readable generated CEA. FF/REW/caption/pause controls
recover, but settled ownership FAILS on restart HTTP502; keep exact failure
raw20261007-162109 and tab232-owned-transcode-cea-corrected.*. Fresh MIM status
shows VAAPI decode/encode for that fixture and zero jobs after cleanup, not
yet independent active GPU-load proof or full gate PASS.

Fallback candidate2120880f builds76s and installs update-r,15 prefs retained.
5 policy/13 session JVM,60 MCP ADB and6 corrected lifecycle contracts pass.
Debug fault can force only Direct creation failure and keep the real Pull
source. That physical test FAILS: pre-first-frame track detection requests one
reconnect, but native socket reconnect retains cached source capabilities and
stays audio-only. Current code switches only unsupported-video reasons to the
existing fresh-Activity/session handoff; rebuild session10731 was running.
Resume by polling build, inspect/install candidate then rerun real unsupported
fallback on232 and stock175; do not repeat the40 unaffected native rows.
Use guarded existing mcp_session_test --mim-direct-startup-fault direct-only
--streaming fixed --mim-direct-mode transcode --mim-direct-deinterlace off
--server-path ...VibeSeekTest-1080i-MPEG2-AC3-CC.ts --restart-from-beginning.
Fault cleanup and settings/awake restoration are explicit. No Sage.jar,
plugin/server restart, private event or saved preference mutation was made.

After fallback: investigate restart502 with fresh jobs/readable captions,
remaining tablet native/owned/DVD/rotation gates, actual232 STV check, compact
matrix update and retirement.175 lacks GPU/has restricted CPU, so software
transcoding there is not a GPU pass. Canonical firetv APK stays381ae608;
current build output is a test candidate, not a published release. Refresh
manifest after documents settle. Both task/order stamps201 match.

### Superseded investigation checkpoints (historical, not resume instructions)

Priority now TABLET-IJK-001: fresh settled stock175/IJK Taskmaster screenshot
and8s recording remain blank while position1316974..1327110 advances; actual
OMX.Exynos.avc.dec errors0x8000100b and repeated dequeue exceptions. Old
IJK controls/lifecycle were weaker clock-only verdicts, NOT complete video
PASS. Preserve unique failure raw under active DEVICE-002. No fault attributed
to interlace/CSD yet. Original upstream0.8.8 source review shows its distinct
MediaCodec path; no native-library rebuild, codec blacklist, SW switch or Core
change implemented. Compare progressive generated AVC MP4/TS next.
Debug-only PlaybackHealthProbe/MCP now expose existing first-video callback
and reject known blank-video IJK clock-only startup/recovery. Other backends,
audio-only IJK and older-debug weak fallback are unchanged.3 source contracts,
38 playback automation and25 MCP health tests pass. First MCP test invocation
lacked config/device environment; corrected normal TOML invocation passes.
Build33s/inspection pass, new debug-only candidate
a128cb3dd9ea6192d16692da7737e77078e5f1a4c21d8f1dd816e3b8ded2f4ed
is being guarded-installed on tablet. Typed-backend production40 rows remain
valid on recorded67 candidate; this oracle change needs only affected IJK
negative/positive proof plus representative typed-path smoke, not all devices.
All15 current preferences remain, manual keep-awake owner active. Canonical381
APK stays unchanged. Other missing tablet caption/DVD/owned/visual gates follow.
Both orders199 put targeted IJK investigation first within DEVICE-002.

The a128 debug oracle was guarded-installed; negative Taskmaster now fails
with firstVideoFrameRendered=false, while generated AVC baseline MP4 and
high/B-frame progressive TS pass with true signal, independently visible
burned labels and actual OMX.Exynos.avc.dec/no native errors. Progressive TS
also logs csd-0:naked, so do not attribute failure to container/CSD alone.
Rejected single-variable experiment retained FFmpeg find_stream_info probe packets
only on Samsung SM-P610/API33 hardware Pull. Push/software/all other devices
and OS versions retain original nobuffer option; packet-buffering remains0.
Source-reviewed FFmpeg3.4 NOBUFFER drops initial probe packets, so missing
parameter sets are a hypothesis, NOT yet proven causal correction. New3
policy JVM/52 backend contracts and57s build passed; guarded-installed B6383208
still fails exact Taskmaster startup with firstFrame=false (81.403s),15 prefs
restored. Runtime flag/call changes reverted, our experimental Java test moved
recoverably into root deleteme, rebuilding baseline runtime plus debug oracle.
Do not keep/commit that unproven runtime option. Short filtered follow-up log
was empty, so it does not independently prove an unchanged native error code;
the rejected first-frame result is the actual experimental observation.
Native Media3 extended controls79.518s and Legacy Teletext97.218s pass;
GSY/Media3 DVB73.964s and GSY/legacy Teletext98.744s pass transport,
GSY final screenshots independently show readable local DVB and STV Teletext.
15 settings restored each. Other tablet visual/DVD/owned rows remain; no new
fixtures/server mutations. Resume remaining supported-backend gates after
guarded installation of rebuilt debug-only candidate. TABLET-IJK-001 remains
open; no native hardware fix claimed.

Current tablet candidate67e07f953f11543412c7cfd8c22086c0563193638e2fba204c8556c075c1a343
is installed with15 current preferences retained (initial touch checkpoint14).
Installed base.apk streamed SHA256 matches67e07f95/55019483bytes.
TOUCH-001 default NAV_OSD is only
for absent one-finger touch mapping; explicit OPTIONS/NONE/custom and remote/
multi-finger mappings unchanged. Two right-bottom rows share four columns,
IDs/actions unchanged, notouch grid preserved.4 resolver+8 focus JVM,
2 touch+18 remote+4 layout contracts, build/inspection pass. Actual finger
hold opens175/232 navigation; final175 Media3 hardware AVC/decoded AC3 plus
seek/pause46.813s passes, Audio/Video/CC taps show correct readable panels.
Final232 main-menu screenshot confirms aligned rows and touch close works.
Compact result artifacts/results/TOUCH-001/result.json; completed raw retired
recoverably, preserving tablet codec inventory/settings/keep-awake checkpoint.

User completed both normal wizards. Actual generated tablet identity privately
persisted in ignored alias tab-s6-lite, never DEV001. Initial14 preferences
checkpointed, keep-awake manual owner remains active with original7/2147483647.
Nested gates borrow it; end once testing finishes. Installed381 baseline was
stream-hash verified before correction; do not mislabel later67 media as381.
Canonical artifact still381 until final candidate promoted; testing67 build
output directly, no Git release/commit or changes to other devices/servers.

DEVICE002 runs stock175 full supported hardware-codec rows using existing
strict matrix harness: Media3 batchesA/B ten rows pass; actual no-platform
MPEG2/MPEG4 hardware rows stay separately unsupported, not fake HW passes.
Fix proven failures, preserve settings after every row group. Then legacy Exo,
GSY Media3/legacy and IJK/lifecycle/captions/DVD/optional232 owned modes under
existing acceptance. ADB software visual evidence works; no physical speaker/
HDMI-sync certification. Broader other-device matrices remain closed.
Media3 stock175 batchA eight actual hardware rows PASS257.722s: AVC baseline/
high-B, HEVC Main/Main10, VP8, VP9 Profile0/Profile2 and AVC resolution switch.
BatchB discontinuity/audio-track switch passed under
artifacts/active/DEVICE-002/tab175-media3-codecs-b.*; no unsupported hardware
treated as positive. BatchA restored all15 preferences (one legitimate new
pref since original14 snapshot); manual awake borrowed. Both orders197 tablet
first. Active schema's codec directory is enabled; adaptive per-file storage
warm-up stays enabled, no search-first or private Core control.
Media3 batchB PASS172.166s, both discontinuity/audio-switch AVC hardware rows;
15 prefs restored. Legacy batchA eight rows PASS321.802s with new opt-in
capture-each-case; burned names/picture visually reviewed independently,
not an automatic screenshot PASS. Legacy batchB two rows PASS174.576s,
both actual AVC hardware with screenshots. GSY/Media3 batchA eight rows
PASS319.174s; resolved delegate required,15 prefs restored. Current GSY/Media3
batchB PASS174.533s, both remaining AVC rows. GSY/legacy batchA PASS450.721s
(8 rows), actual legacy delegate/Exynos hardware required; batchB PASS174.871s
under artifacts/active/DEVICE-002/tab175-gsy-legacy-codecs-b.*. All40 available
hardware codec rows now pass (10 each Media3/legacy/GSY media3/GSY legacy).
IJK stock175 Taskmaster seek/jump/pause/STOP-rewatch PASS77.527s and lifecycle
PASS83.771s (HOME/return, user-pause persistence, replay and teardown),15 prefs
restored. Standard health decoder/counter probe is unsupported for IJK, so no
hardware decoder name/counter PASS inferred. One post-controls screenshot was
solid brown with unsupported health fields; investigate independent fresh
rendered IJK video before calling visual pass (could be between-state capture).
Old lifecycle/control oracles returned success: Media375.664s, Legacy77.793s, IJK83.771s,
GSY/Media379.293s and GSY/legacy80.346s. HOME/return, Surface recreation,
user-pause persistence, exact-source replay and teardown independently pass,
15 preferences restored after each. The IJK first-frame defect invalidates
its full playback verdict, not the other four typed-output backend paths.
Stock175 Media3 DVB69.364s, Teletext STV117.232s and Legacy DVB70.872s pass;
Media3 screenshot confirms readable bitmap, CC1/CC2 text and clean Off.
Legacy DVB screenshot still needs visual review. Native controls Legacy78.174,
GSY/Media378.466 and GSY/legacy79.076 pass; Media3 extended controls pending.
Legacy/GSY A/B labels reviewed; clean EOF may show normal STV cards/preview,
not full-screen certification. Remaining visual/caption/DVD/owned gates are
open. Both orders199 reflect targeted IJK investigation first.
38 automation/source and
two new capture tests pass;1568-file manifest written before latest doc edits,
refresh/check again after recording current evidence.
Two capture-tool source tests pass, no APK change. Review burned filenames
and picture/counters; physical speaker/HDMI sync remains unmeasured. Media3
initial ten rows retained as hardware/output proof; supplementary visual MIME
controls remain before full tablet closure, not an unrelated matrix restart.
Read-only public captions.get verifies175's actual SageTV7.xml profile; ignored
tablet stv_by_server.stock saved accordingly, not the older Non-Pro SageMC.
232 STV file must be verified when its tablet context is active; ui.state does
not contain stvFile, and175 context is not queryable while connected only232.
Touch closure23 raw files retired recoverably (18 own/36141431bytes plus five
completed DEVICE002 setup/default screenshots); result stays under results,
active codec/inventory/settings/cache evidence retained. A misplaced new
screenshot was corrected before retirement; empty accidental artifacts/
TOUCH-001 remains after no-delete recovery. Keep owned moves recoverable.

### Prior commissioning checkpoint (revision194)

User explicitly starts full Tab S6 Lite tests without HDMI and asks for no
idle sleep. Actual .51:42491 SM-P610/Android13/API33 is authorized, current381
guarded package/update install succeeds (fresh Dev package, no data clear).
Installed base.apk streamed SHA256 exactly matches381ae608 (55019483bytes).
Launch normally without DEV001/server override; manual initial SageTV setup
must precede automated media tests and actual generated identity recording.
Use streamed ADB screenshots/bounded screenrecord plus independent decoder,
Surface/render/A-V/server/crash evidence. No speaker/HDMI physical-sync PASS.
Durable tablet matrix rows are now in PLAYER_SERVER_COMPATIBILITY; ADB,
install and inventory pass, all media/layout/control gates pending. Stock175 first,
optional232 owned/GPU later, preserve other completed MATRIX003/004 rows.

Tablet manual keep-awake checkpoint active; initial values7/2147483647 were
already set and recorded exactly. Nested gates borrow this owner. End it
after tests or prolonged setup pause and start fresh on resumption; do not
overwrite user power settings permanently. Raw artifacts scoped DEVICE-002.
Both orders194 tablet first, no new runtime fix/Core patch/release.
Normal launcher screenshot works (2000x1200). Actual read-only29-video/35-audio
codec inventory advertises Exynos AVC/HEVC hardware but no Android MPEG-2
decoder at all. Do not label its MPEG-2 hardware row PASS or invent a client
hardware fix; test absence/safe handling separately from native IJK/software
and optional232 GPU-transcoded AVC paths. APK namespace may have no MPEG-2
decoder even though another engine bundles software support.
User was asked to tap175/complete normal first-run until SageTV main menu.
Latest snapshot disconnected, client ID blank; no commissioning override or
automated media start until that required manual step is complete.

### Prior DVD closure checkpoint (revision193)

Current381ae608 on stock175/non-Pro25 closes timed-skip acceptance without
new production playback/Core/STV/key changes. Real remote settled FF/RW,
independent stock public skips, actual source/server clocks and HDMI elapsed
label advance. Pause holds0ms/resumes A/V. STOP/exact ALADDIN rewatch161.181s
passes target3195000/actual3180393 (approximate accepted), cadence0.999477x,
video459/audio298. Rewatch remote repeat58.322s passes FF1.000487x/max474ms
and RW1.000383x/max642ms; HDMI settled54:30..34/54:32..41 advances before
normal auto-hide. Initial seek-guess labels are transitional, not precision
proof. Historical bb2793 frozen label's root cause remains unproven; do not
restore the reverted64-to1024 history experiment or claim a new causal fix.
All113 preferences restored; existing manual keep-awake owner borrowed, not
ended. Non-Pro playback exited and Dev app stopped after verification.
Compact result artifacts/results/DVD-003/timed-skip.json;76 current completed
raw files/497959657bytes retired to root deleteme, historical DVD002 mix retained.

User Tab S6 Lite51 readiness passes: default5555 refused, user TLS connection
port42491/pairing45773; paired using persistent container identity, actual
SM-P610/gta4xlwifi Android13/API33 ARM64+ARM32, timeout0 verified. No Dev
package found, no tablet install/media/settings profile or invented ID.
Ignored alias tab-s6-lite updated with actual inventory; refresh TLS port if
changed. Pairing code not retained. Explicit ADB serial forwarded in both
Windows lists/Linuxallowlist, eight source tests; do not probe active25 by
accident. DEVICE-002 remains unchecked for settings-preserving install,
manual normal first-run and stock175 media gates when testing starts.
Both orders193 remove completed DVD003; matrices not restarted. Eight clock
oracle/22 MCP/eight wrapper/four order-retirement tests and structure pass;
1565-file source manifest refreshed. No APK rebuild needed
for these harness/filter/docs changes. No Git commit/release this turn.

### Prior active proof checkpoint (revision192)

User switched HDMI capture to non-Pro25 and added DEVICE-002 for Tab S6 Lite
51 after DVD-003, with ADB readiness in parallel only. Ignored alias tab-s6-lite
now persists .51:5555; actual model/API/authorization still unverified, no
client ID invented, no tablet APK/media/settings changes. Initial native-wrapper
SAGETV_ADB_SERIAL override selected25 instead; not .51 proof. Use proper
persisted alias and inspect forwarding before another result claim.
DVD003 current381 baseline clocks advance after both timed skips. Strict
remote-tap settled gate57.282s passes both source/server/A-V windows after
excluding old draining health_flushed=true frames: FF0.999623x/5308ms/max310ms
server-client difference, RW0.999920x/12565ms/max387ms. HDMI label contact shows
59:09/10/12/13/14 and59:16/17/18/19/20 then normal auto-hide; standalone
unpolled clip62:12/13/14 advances. Original historical freeze not reproduced.
No new production playback patch. Added bounded timed-skip regression/oracle
(eight tests) and restored already-existing dvdNormalSourceClock through MCP
compact filtering (22 bridge tests); no APK change. Prior falsely failed
strict FF row included old still-flushed output, not a proven new defect.
Finish focused repeated remote/source/visual proof, pause/resume and exact-path
rewatch before closing DVD003; keep its original source-profile/settings.
Both orders192, completed other-device matrices retained, no commit/release.

### Prior resume checkpoint (revision191)

User now requests completion of previously deferred DVD-003. Non-Pro25
has381ae608 installed,113 preferences retained and SageMC's intentionally
selected Default DVD FF/REW timed-skip profile. Use stock175, exact ALADDIN
path/normal native Media3, compare actual post-FLUSH decoded source mapping,
server GetMediaTime and visible elapsed label, not accepted seek estimates.
Original mixed/open evidence remains under active/DVD-002; current raw goes
under active/DVD-003. Do not restore unproven1024-anchor enlargement, remap
keys or change SageMC settings/Core. Current USB HDMI is ONN Pro50; supported
public SkipForward/SkipBackwards provides an independent visual control there
without changing its key profile.175 CPU/no hardware-transcoding constraints
remain part of diagnosis, not automatic attribution for native Push.
Both orders191 put this targeted task first; other completed device matrices
remain measured history. No commit/release or new code/settings change yet.

### Prior completed-matrix checkpoint (revision190)

All requested affected device rows now pass with explicit APK provenance,
not a full historical codec/player matrix repeated on one final APK. Pro
.50/SNA/API34 USB HDMI/stock175 user identity retained; exact current Dev
381ae608 is installed and promoted to canonical artifacts/firetv APK after
archiving0d recoverably. All15 preferences/3+600000 power restored, app stopped.
Stock175 corrected scan46.492s and same9min54.901s both256x/release A/V/PLAY/
TS pass; normal ALADDIN70.112s,0.999803x/10173ms/video579/audio318/pause/PLAY,
22 drops/2 skips/6 gaps/13 nonpositive releases documented. Authored startup
71.975s/menu27.578s and HDMI Languages/yellow SPU highlight pass. Earlier
caption/lifecycle/chapter evidence unchanged. Final232 Transcode115.834s,
strict HTTP/visible CEA/real VAAPI decode+encode/pause/seeks, Copy73.020s and
controlled409 retained-epoch guard29.307s/normal90s recovery pass. Scan-only
native PES change leaves successful HLS/Copy/caption paths untouched.
Targeted shared extraction follow-up on Fire TV non-Pro25/API25:381 installed
preserving113 prefs; startup168.770s (adaptive storage gates retained),
normal1.0x/6230ms/video298/audio195/zero new drops/skips. Public ±2..64
decoder-only scan66.048s and return1x A/V pass, not256x physical-key evidence.
User-selected SageMC timed skips were preserved; first2x remote oracle was
wrong for that profile. First isolation crossed an authored cell and reset
counter928→0; bounded oracle now waits for genuine new output, no production
fix for that test artifact.18 remote/222 affected Python+MCP,10 trick-mode/
12 MIM JVM/build/inspection/structure pass. Other device matrices retained.
Non-Pro app stopped; its existing manual keep-awake owner was borrowed,
not ended.232 active Direct sessions0. No server restart/resource/Core/plugin
change or application-data/key reset.175 CPU/no usable hardware-transcoding
limitation is documented; observed native scan windows had no transcode jobs/
throttling, not a broad claim that server capacity cannot cause stalls.
Compact results: artifacts/results/MATRIX-003/{onn-pro,nonpro,shield,onn-v1}-affected.json;
final inspection there.194 owned raw files/164568930bytes retired recoverably,
plus old canonical0d APK. Keep original unproven232 rejection/175 automation
timeout evidence and deferredDVD003 mixed evidence, settings/keys/caches.
Both orders190 remove completed MATRIX-003/004. Durable docs/compact device
reports and1563-file manifest reconcile affected closure and carry-forward
provenance; task-order/workspace mirror/four workflow tests/whitespace pass.
Non-Pro installed APK streamed hash matches381 (Fire OS has no sha256sum;
read Dev base.apk through qualified container SDK and hash in memory, no
temporary device APK or host ADB). Retirement helper also retired, yielding
195 raw/helper files/164572567bytes plus old canonical APK. Unique original
server/automation failure evidence remains; no continuous observer/replay.
Next Android work is conditional DEVICE-001 when reproduction/hardware exists,
or explicitly approved GitHub source/APK refresh. ONN-003 is now closed by
revision369. DVD-003 remains
deferred; store/EXT external prerequisites unchanged. No commit/release.

### Prior repeat-scan checkpoint (revision188)

Candidate381ae6082eda7e87030f95f4a29bae972d1f9a8970fa8e110e8cb21bfc6bde09
is installed with15 preferences preserved. Focused10 trick-mode JVM tests,
81 DVD source checks, build and APK inspection pass. Scan-only PES exclusion
passes first full scan46.492s and identical public9min Seek/repeat54.901s:
both FF/RW reach256x; release restores advancing A/V, PLAY cancel and TS
separation pass. In repeated row EMPTY samples report0ms ahead, compared
with6.020s at the prior failing RW64 probe. This is bounded evidence, not a
claim that every possible scan stall is eliminated.
Concurrent88.890s stock175 CPU11.982% mean/69.051%peak of one core,
throttling0/no transcode jobs. User-confirmed175 CPU/no usable hardware
transcoding limitation is durable in TEST_ENVIRONMENT/PLAYBACK_DIAGNOSTICS;
do not confuse native Push navigation with software video transcoding.
Normal ALADDIN cadence/pause/audio gate active under
onn-pro-175-aladdin-audio-fixed-normal; authored menu/audio and affected-only
shared DVD scan follow-up remain before correction/parent closure.15 prefs
and original power3/600000 restored after scan; canonical0d not promoted.
Both orders188 reviewed; no commit/release/Core/resource changes.

### Prior scan-only experiment checkpoint (revision187)

Drain-field retry PASS49.317s both256x, but public Seek back to543200/approx9m
reproduces RW64 stall FAIL60.028s (onn-pro-175-dvd-scan-9min-drain).
Key probes: lastPushFlags256 EMPTY, epoch18898944==read18898944, scan capacity
1048576 free, video277/input261 fixed while buffered tail1079→6020ms ages
down. Concurrent90s CPU11.710% mean/34.684%peak of one core, throttling0,
no ffmpeg/MIM/transcoder. This observed wait is not server video encoding;
do not broadly claim no host contention. Raw1048576 advertised scan capacity
is not the normal4MiB physical capacity.
Pinned Media3 ProgressiveMediaPeriod1.11.0 onLoadCompleted derives EOF
duration with includeDisabledTracks=true. Hypothesis: muted normal-speed
DVD AC-3/PES still queues future samples and prolongs the short scan EOF tail.
Experimental DvdPsExtractor now skips only scan audio before PTS adjustment/
queue emission (generic MPEG audio and private0x80..87 AC-3), leaves private
SPU and normal1x audio intact. New source regression red-before/81 DVD tests
pass; focused DvdPsExtractorTrickModeTest/build active (session70985).
Do not call this fixed or publish until identical9min scan and normal/movie/
authored menu/audio gates pass. Current installed5f remains prior code.
Both orders187; no server/Core/resource modification, no matrix restart.

### Prior drain-probe checkpoint (revision186)

Stock175 controlled ALADDIN startup PASS80.249s/543093 approximate540000,
default storage warm-up retained,15 preferences/power restored.
Instrumented scan FAIL42.234s: FF256, RW128 video303/input311 freeze until
release; normal A/V returns. Preserve102920 failure. Overlapping180s stock
container context:36.052% mean of one core/263.984%2s peak, throttling0,
no ffmpeg/MIM/transcoder processes. Not a video-transcoding bottleneck; do
not exclude host contention or assign root cause from averages.
Found MCP filter silently dropped existing dvdEpochPushedBytes and
dvdDecoderBufferedAheadMs, so prior row's ahead was null. Expose only those
already-computed debug values; new red-before regression/21 bridge tests pass.
Expanded existing bounded scan probes with raw/free/clock/reply data, no new
healthy instrumentation or APK change. Current scan retry under
onn-pro-175-dvd-scan-drain-probes (session87674) and90s server CPU helper
under onn-pro-175-drain-scan-cpu (session97745) active. Poll results; inspect
stall bufferAhead/free-space/input/drain/ack before any production change.
31 caption authority tests pass with explicit MCP config/PYTHONPATH.
Both orders186; current5f419983 remains installed. Canonical0d not promoted.

### Prior final-MIM checkpoint (revision185)

Controlled409 Copy guard passes and next normal public90000 seek passes
91535ms, active_copy/HTTP with video94/audio74 and no error; owner exited.
Final5f419983 Transcode PASS115.834s, FF2969/REW3092ms/pause, strict active
HTTP startup+settled, packets810/wire1638, HDMI video42.142/readable40.5/41/
41.5 CEA, audio mean-21.8/peak-7.1.15 preferences/power restored. Current
affected source structure passes,52 backend Python/12 MIM JVM/build/inspection.
Stock175 ALADDIN controlled retry active under onn-pro-175-aladdin-controlled-start;
concurrent180-second external CPU/process/throttle probe active under
onn-pro-175-controlled-start-cpu. Then instrumented dedicated scan/HDMI.
No server/CPU-limit change; earlier idle probe is not fault attribution.
Both orders185, parent still open for DVD scan. Canonical0d not promoted.

### Prior negative-gate checkpoint (revision184)

Controlled real409 gate PASS29.307s on5f419983: normal public60000 seek,
then3 disposable Copy slots at the verified four-session limit. Rejected
150000 request preserves old media67014→69796 (progress2782 over2999ms),
video423→603/audio245→339, advancing/error-free and safe
restart_failed_session_retained_http_409_direct_session_limit state. All3
gate-owned tokens teardown200; never retire Android-owned producer.
15 preferences/power restored. Normal90000 public seek/recovery active;
then final positive Transcode and175 scan/resource-window investigation.
This proves the client failure-path fix, NOT original server rejection cause.
Both orders184; no commit/release.

### Prior rejected-seek checkpoint (revision183)

New candidate5f419983298dfbfc8cf762c191ba2b60150970771e43eb5e13ade10f09c693ca
installed,15 preferences preserved. Correct actual client error: when Direct
restart returned null but retained ownership, Base returned false and Exo
backends applied an absolute local seek to the old HLS epoch. Now consume
that failed owned request, clear pending intent and report failure; do not
shift old stream or silently claim landing. Ordinary stock paths unchanged.
52 backend Python (new red-before regression),12 MIM JVM/build/APK inspection
pass; reviewed canonical Base hasha8655ada pinned in both validators.
Initial post-install restore RPC timed out; next guarded start/roundtrip
proved original15 preserved/restored. Current active Copy started44.387s.
Controlled real409 Direct session-limit gate active under
onn-pro-232-copy-rejection; uses3 disposable Copy slots at nonzero60s epoch,
never stops the Android-owned token, and tears down only its own tokens.
After proof, final positive MIM rows and stock175 scan remain.

Prior343de9 final Transcode PASS133.964s (FF1219/REW4692/pause, strict owned
startup+settled, packets628/wire1576, HDMI readable29/29.5/30 at30.464s;
audio mean-21.8/peak-7.4). Copy PASS73.020s. Retry is not original-cause proof.
Stock175 ALADDIN repro startup FAIL123.391s MCP responseid16 after cold
warm-up cleanup; diagnostic shows no fatal crash and app disconnected.
Do not call this a decoder or CPU fault. Post-failure idle resource probe
59.734s:5.159% of one core, throttling0, no ffmpeg/MIM/transcoder processes.
It does NOT measure the preceding failure window. Resource helper is disposable
workspace artifacts/temp/capture_server_cpu_context.py; use bounded sampling
alongside the next actual scan. Keep original open failures.
Both orders183; canonical0d remains. No commit/release/Core/plugin change.

### Prior diagnostic checkpoint (revision182)

Candidate343de9f966569fddbb1b6a938ebdaa0649ef8540cc5ff182e6218b51ef98a8b0
is now installed on Pro,15 preferences preserved. Only packaged addition since
509c is safe MIM restart rejection reporting: status/closed error vocabulary;
retention, source/seek/retry logic unchanged.12 MIM JVM tests,51 backend Python,
assembleDebug and strict APK inspection pass. Canonical0d remains unchanged.
Strict232 Transcode rerun active under onn-pro-232-transcode-diagnostic with
HDMI watcher. Independent server Direct start/39000/31000 restart probe all200
in2.297/2.797/2.828s, then all3 tokens torn down. This is not a proven fix of
the intermittent retained restart. Investigate the new safe numeric failure
category; next Copy and175 instrumented DVD scan with server CPU context.
Both task orders182; no commit/release or server/Core change.

### Prior HTTP checkpoint (revision181)

2026-10-07: user completed232 wizard; screenshot094834 and menu hint
Dynamic Menu by nielm verify actual SageMC Main Menu. No manual setup block.
User preferences now15; current runs checkpoint/restore15 plus3/600000 power.
232 Transcode commissioned gate FAIL136.230s: startup owned HTTP and real
VAAPI/h264_vaapi decode+encode, visible CEA, FF3216/REW1855ms and pause pass,
but final state restart_failed_session_retained_IOException. Playback retained
its prior session; this is not strict seek success. Preserve095119 failure.
Isolated server Direct start/39000/31000 restart probe active to distinguish
server rejection from client protocol handling before production correction.

User explicitly notes175 cannot hardware-transcode and is CPU-constrained.
Documented in TEST_ENVIRONMENT/PLAYBACK_DIAGNOSTICS: keep175 stock reference,
GPU gates232, record actual transport/jobs and resource evidence. Read-only
Docker inspection identifies175 host-network sagetvopen-sagetv-server-java11;
both containers have quota/period/NanoCpus0 and empty cpuset, so no explicit
cgroup CPU cap is proven. Both expose /dev/dri; mapping alone is not evidence
of working175 driver acceleration. Native DVD/Pull do not server-transcode,
but server navigation/I/O/Push can still be delayed by CPU contention.
Do not attribute scan64 to CPU or client without runtime measurements.
Both orders181. Current509c still installed; no new packaged change/commit.

### Prior wizard checkpoint (revision180; superseded above)

User's question whether232 setup is also needed: YES. The first232 Transcode
gate stopped32.409s BEFORE Watch, with Configuration Wizard - Choose Language
for the Pro's actual new4b5246514c48 identity. This is not a Direct decoder or
transport failure. Corrected earlier advice that175 setup alone sufficed.
Normal232 wizard is now on screen; wait for user completion before touching
physical controls. Its failed preflight restored9 preferences/power.
Then run strict232 Transcode/Copy with HDMI and independent server GPU state,
and return to stock175 for the remaining scan investigation.
The scan gate now preserves its last full bounded state and decoder/input/
drain/UI probes, and captures diagnostics BEFORE cleanup PLAY.17 remote tests
pass (new regression failed before). No production behavior or APK changed.
Existing509c remains installed, canonical0d remains until final proof.
Compact measured current results: artifacts/results/MATRIX-003/onn-pro-affected.json.
Retired70 completed independent Pro raw files/90328716 bytes recoverably to
root deleteme preserving paths; retain open scan/DVD/232 setup evidence,
warm cache, keys/config and current APK/candidate inspection. No deletions.

User now explicitly requests finishing MATRIX-003 on ONN Pro and fixing client
failures; this supersedes the deferral in revision169 below. .50 is onn/SNA/
Android14/API34, ADB authorized and non-expiring0 verified. Installed exact
current0d55918 Dev without reset; user completed manual175 first-run setup and
switched USB HDMI. Paired Main Menu captures verify route/current175 idle UI.
Save actual generated client4b:52:46:51:4c:48 in ignored onn-pro alias; do not
use DEV001 or apply the v1 decoder exception to SNA without reproduction.

First stock175 Media3 fast CEA/CC cycle/FF-REW/pause PASS114.439s:
wire1793, FF1278/REW1316ms and actual HDMI video46.046/readable44.5/45/45.5
captions.9 setup prefs restored, originalstayOn3/systemtimeout600000 restored.
GSY legacy UK AVC lifecycle PASS85.437s, actual Exo2/c2.amlogic.avc.decoder,
init1/release0, foreground outputs322, same connection/manual-pause/replay/
teardown. SNA does not need the v1 exception for this proven AVC row.
Direct legacy MPEG-2 HOME FAIL108.374s: video222/queued173 fixed while
audio1631/head2494080 advances, Surface valid/shown1920x1080, no error,
connection1 and decoderinit1/release0. Preserve032929 failure. Add only observed
SNA/API34/c2.amlogic.mpeg2.decoder to shared supported replacement policy;
Pro AVC remains normal and v1 tuple unchanged. Build/policy JUnit/139 Python
and APK inspection pass. Candidate509c01ad22ad069bcd0ac4fcf5481b0a94846f30646917f695fb1c56a0059714
installed on Pro preserving9 prefs; canonical still0d pending proof. Exact
failure rerun PASS79.957s under onn-pro-175-legacy-mpeg2-lifecycle-fixed:
same connection, video317→488, decoderrelease1/init2, audio312, user PAUSE
retained/explicit PLAY/teardown,9 prefs/power restored. Media3 MPEG-2 lifecycle
PASS77.430s under onn-pro-175-media3-mpeg2-lifecycle-fixed. GSY legacy/GDX CEA
PASS114.125s under onn-pro-175-gsy-legacy-cea-fixed: FF1017/REW1333ms,
STV cycle/pause and wire1860; HDMI picture50.150s/readable48.5/49/49.5 captions.
UK Teletext PASS131.195s (STV cycle, FF1019/REW2060ms, pause, wire491,
readable HDMI) and GSY Media3 local DVB PASS93.065s (Off/On,3 cues/4501ms,
FF1021/REW1545ms, visible bitmap) complete. Authored DVD startup active;
authored startup PASS69.277s and root/Languages/root/main PASS27.169s complete,
with actual HDMI menu/highlight. ALADDIN approximate9-minute/cadence/pause
PASS97.727s:543189ms approximate landing,0.999508x/10157ms,video579/audio318,
18 drops/5 skips/6 release gaps/13 nonpositive releases. Actual HDMI picture
captured after startup; early clip is only a Main Menu preview, not proof.
Chapters PASS56.260s. First held scan FAIL31.650s peak64x, immediate retry
FAIL24.009s missed2x ack; settled same-code retry PASS59.715s both256x and
release/PLAY/TS. Keep first failures open: retry is not a runtime correction.
Strict232 Transcode preflight blocked by STV wizard as explained above;
Copy and scan investigation next after manual setup.
Lower-API devices/v1 tuple
unchanged; do not redo their matrices. Remaining captions/DVD/HTTP follow.
All Pro raw evidence stays artifacts/active/MATRIX-003/onn-pro/.
Guard driver checkpoints all preferences and brackets keep-awake per run.
Follow affected UK/GSY/lifecycle/native authored-menu/ALADDIN-motion checks,
then232 strict Copy/Transcode. Keep old devices' completed results. New captures
stay in this Pro subdirectory; never mix its open evidence with retired v1 logs.

Current v1 closure cleanup is finished:184 raw files/138745103 bytes retired
recoverably to root deleteme, old9404 canonical archived separately,0d is now
the canonical debug APK. Compact v1 report, inspection and Pro prep retained
under results/MATRIX-003; keys/config/fixtures/warm cache/source untouched.
139 affected Python, final policy JUnit/build/inspection and source structure
pass. Task orders both180; regenerate manifest after the final tracking edit.
No commit/release performed. Prior169 deferral/install-needed wording below is
historical and no longer the current resume point.

## ONN v1 affected matrix complete; Pro ADB verified (revision169)

Current candidate/canonical debug APK:
`0d55918acbc453c999a2684176ecdd89ca893c57791e55d44bbd51e48f2eb2da`,
version0.5.100, not committed/released in this task. ONN v1 .141 is
askey/sti6140d360/Android14/API34/DEV005. Stock175 first, optional232 afterward.
Compact measured result: artifacts/results/MATRIX-003/onn-v1-affected.json.

Corrected two independently reproduced HOME failures: AVC video froze while
audio continued; MPEG-2 froze both outputs after Surface replacement. Surface
attachment retention alone failed and was removed. Both Exo generations now
use their supported codec-recreation hook only for this verified device/API and
two decoder names. Existing selector/adapter/fallback/library workarounds,
source/audio queues and clocks remain. No watchdog, server seek, remote-key,
Core or plugin change. Final affected lifecycle, visible CEA/DVB, Teletext,
native DVD/menu/ALADDIN and owned Transcode/Copy controls pass.

Copy's initial FF/REW health samples can fail during producer replacement.
Bounded sustained recovery passes without replay, and the strengthened harness
requires active_copy/MIM_DIRECT/HTTP after each control and final settled state.
The final strict row passes73.260s. This is not a zero-latency or Copy side-channel
caption claim. Transcode117.549s proves owned HTTP, visible fast STV CEA and
MIM0.4.9 VAAPI decode/encode with deinterlacingOff. ALADDIN1.000789x cadence
has0 video drops,14 skips and1 release gap; no precision/HD200 parity claim.

All58 typed settings are restored per run; a final private semantic roundtrip
passes. Initial upgrade was byte-identical, but final XML serialization byte
equality is not claimed. Original power0/900000 restored, timeout0 verified,
Dev stopped/launcher foreground and232 caption/Direct session counts0.
139 focused Python tests, vendor-policy JUnit, APK inspection/build and project
structure pass. Source manifest/task-order checks accompany this handoff.
Completed/corrected raw evidence retires recoverably to root deleteme; keep
compact results, current APK, warm cache, fixtures/config and persistent keys.
Historical raw paths below are not live dependencies.

User separately requested ONN Pro .50 ADB in parallel. Saved alias onn-pro,
authorized after approval/retry; actual manufacturer onn, model
onn. Streaming Device 4K pro, deviceSNA, Android14/API34. Non-expiring
adb_allowed_connection_time=0 verified twice. No Vibe package is installed;
no install, launch, client ID assignment or playback row occurred.
Connection record: artifacts/results/MATRIX-003/onn-pro-adb.md.
Its physical matrix remains after publication; fresh Dev setup/manual wizard
and capture commissioning are still required. Do not apply the v1 decoder
exception to SNA merely because both are ONN/API34.

Parent MATRIX-003 remains unchecked for ONN Pro; current v1/Shield/Fire TV
affected rows are complete. Both orders reviewed/reordered169: release refresh
precedes residual Pro matrix, followed by full MATRIX-004 synchronization.
No commit or publication performed.

### Resolved ONN authorization/update checkpoint (revision158)

Authorization recovered with user approval. Verified sti6140d360/Android14/API34,
DEV005 and adb_allowed_connection_time0; initial SDK screenshot and USB HDMI
capture show the same ONN Home app grid/time (promo rotated between captures).
Original Dev app was stopped, launcher foreground. Actual old0.5.91 debug
receiver rejects settings_checkpoint as unsupported_op. Safely force-stopped
only Dev, read private run-as preference XML in memory, installed inspected9404
with guarded install-r, and verified all58 entries/XML byte-identical afterward.
Preference SHA before/after a702949976afd42b14aabfcb955e1c6a1b2a8b4f1015134737bf676f051cbe2e;
no values printed or retained in public output. New private checkpoint/restore
then passes58. No clear/uninstall/new keys/server change. Run stock175 first
with the existing settings/keep-awake guarded driver and onn-v1 override.
Caption/seek, DVD/menu/cadence and lifecycle rows active; optional232 HTTP must
prove ownership. Keep ONN Pro pending; Shield/Fire TV evidence remains complete.
Both suggested orders review158.

### Resolved commissioning history (revision157)

User requests testing current9404 APK on ONN non-Pro/v1 now, before publication.
This is distinct from Fire TV non-Pro and historical September13 ONN matrices.
Ignored config has alias onn-v1, .141:5555, expected sti6140d360/API34 and
DEV005/client44:45:56:30:30:35. Identity/OS must be reverified after approval.
Native dev.cmd connect with per-command onn-v1/stock-compatibility reached the
device, but returned device unauthorized on the idempotent authorization-time
read. Do not kill the ADB server, regenerate keys, clear data or alter TOML.
Ask user to accept the on-device debugging prompt (Always allow) and switch/
confirm USB HDMI capture to this ONN. No install or physical row executed yet.
Connection-only retries disconnected/reconnected .141 with the same keys.
After the user toggled debugging Off/On, raw connect returns Connection refused
at .141:5555; adb mdns services lists none. The old approval prompt cannot be
retriggered until a network-debug endpoint listens. Confirm the device's current
IP and whether its Developer options exposes Network/Wireless debugging and
an IP:port/pairing screen; do not assume the old port or reset shared ADB.
After approval, verify identity, non-expiring authorization and original app
state, checkpoint/restore preferences and bracket test keep-awake. Update only
Dev in place using the inspected canonical9404 APK. Run scoped stock175
caption/audio/seek, native DVD and lifecycle rows; optional232 owned HTTP
must prove actual ownership, not fallback. Fix reproducible client failures
when the existing stock protocol permits. Current MATRIX-003 parent includes
this newly requested row plus independently deferred ONN Pro; previous Shield
and Fire TV results stay complete. Both suggested orders review157.

## Shield Tube MATRIX-003 affected rows complete (2026-10-06, revision 155)

User authorized Shield Tube rows now, then connected USB HDMI capture. ADB .68
is authorized, Android11/API30/sif; adb_allowed_connection_time reads0.
The existing Dev0.5.91 package was updated in place to38ef and then the rebuilt,
inspected9404 HTTP-policy APK. No app-data/settings reset. Shield identity is DEV004
(44:45:56:30:30:34), not Non-Pro DEV001. Use per-command shield-tube and
stock-compatibility/vibe-test aliases, never edit ignored config to switch.
Initial Android screenshot and USB capture match the Shield launcher. Stock175
caption/seek, UK Teletext/DVB/AC-3, DVD cadence/menu/audio and GSY-legacy
lifecycle rows pass. ALADDIN clocks0.999867x over15s without dropped/skipped
video or audio; the short authored-loop clock reset was an invalid observation,
not a decoder failure. DVB is discovered row2, not the old harness assumption0.
Every mutating row uses
the existing guarded driver (recoverable under root deleteme/artifacts/temp),
restores preferences in finally and brackets keep-awake. Non-Pro is untouched.
Shared manifest usesCleartextTraffic fixes Android11's blocked MIM HTTP:
direct Media3/232 now proves owned Transcode, active/readable CEA side channel,
FF/REW/pause and server VAAPI hardware decode/encode with deinterlace Off.
Merged APK manifest and package/signature/native inspection pass. Exact SHA:
9404b200060fe0a0cf7e7b351d9c3a47f6d602c726708fe2bacf7520a72d4e2d.
Optional defaults and HTTPS certificate validation are unchanged.

GSY/Media3's first follow-ups recorded a pause-state failure, retained producer
after restart IOException, and a separate startup Pull fallback. Do not rewrite
these as passes. Four standalone producer restarts returned200; the harness
now uses the existing lifecycle stable-idle gate before exact-path Watch and
observes one PAUSE request completing within the original budget. Two focused
GSY reruns pass startup/settled ownership, FF/REW, pause/resume, readable CEA
and no crash, without another player runtime/Core/plugin patch. Final idle HDMI
shows video18.585s against settled captions17.5/18s with non-silent audio.
This closes the bounded affected gate, not a guarantee against every I/O error.

30 caption-authority/51 backend Python checks, build/inspection and project
validation pass; the earlier20 Java caption checks retain their evidence
because only the manifest/test harness changed. All44 preferences and device
power restored per run. Compact evidence:
artifacts/results/MATRIX-003/shield-affected.json. Raw completed/corrected
captures retire recoverably to root deleteme; current APK and warm cache remain.
Shield is returned to original idle/Home with the Dev package stopped, not
Non-Pro's ALADDIN. Keep-awake is inactive, original power values are0/300000ms,
and server caption/Direct sessions read0.141 owned raw files and the old APK
(202,996,079 bytes) were retired recoverably; the canonical9404 copy matches
the inspected build. No GitHub
commit/release, server restart, Pro/Non-Pro change, reset or key replacement.

User explicitly chose **keep ONN Pro pending**. MATRIX-003 remains unchecked
only for that independent post-publication row; do not restart completed
Shield/Non-Pro evidence. Both suggested orders review155 and move remaining
MATRIX-003 after publication; DVD-003 remains deferred.

## Caption correction and Non-Pro affected matrix complete (2026-10-06, revision 152)

The user requested fixing all failing affected matrix rows. Raw CEA delivery
shared the 500 ms timeline timer, which batched nearly an entire 608 roll-up
line. Media3/legacy Exo now have a separate session-owned 33 ms active caption
clock (matching GSY delegates inherit it), 500 ms idle/paused, guarded by
session/player/runnable identity and canceled with progress updates. No
timeline extrapolation, seeking/growing recovery, decoder or audio-clock change.

Fixed/MIM's original HTTP worker also blocked presentation while fetching.
One independent presentation worker now drains prefetched packets, while the
HTTP worker keeps its 250 ms budget and rejects stale generation/bridge
responses. The new slow-HTTP test failed before and passes after separation.
Seven Fixed plus 13 cadence/bridge Java tests, 74 affected Python checks,
compile/package build and APK inspection pass. No Core/STV/plugin change.

Installed on Non-Pro .25 only, preserving all 113 settings:
38efadaac011562ac9791037ad4a36721d9383cb8463d434f94a3ad05183f5aa.
Stock175 Media3/legacy Pull,232 Media3 Pull/Off-CC1-CC2-Off-CC1, Direct
Transcode, GSY legacy/GDX Pull and GSY Media3 Direct show readable fast CEA
after FF/REW; pause/resume and crash probes pass. CC tracing remains off.
USB HDMI startup frames show video19.520/22.522/25.526s with newest complete
captions19/22/25s; post-seek video38.372s has stable37/37.5s rows. Android
screencap can stall video while captions advance, producing an apparent lead:
use --pre-seek-hold-s20 for screenshot-free HDMI evidence instead of adding
a guessed clock offset. Gray moving rectangles match a source FFmpeg frame
at19.520s and are part of testsrc2, not caption corruption. Server status
still verifies MIM0.4.9 VAAPI/h264_vaapi hardware decode/encode for this fixture.

Compact measured results: artifacts/results/MATRIX-003/nonpro-affected.json.
Corrected/completed raw captures are recoverably retired to root deleteme;
historical references in older reports are not live dependencies. Previous
owned-Copy and native-DVD rows are reused; their runtime paths were unchanged.
MATRIX-003 remains unchecked only for other-device post-publication rows;
DVD-002 stays closed and DVD-003 stays deferred. Both orders reviewed at152,
with the completed Non-Pro prerequisite removed from next-action wording.
No GitHub commit, publication, server restart, settings/key reset or Pro test.
Final project validation and 1558-file manifest verification pass; the native
Windows task-order check confirms both mirrors at152. The canonical debug APK
copy has the same38ef hash as the installed package input. Non-Pro has been
returned to stock175/exact-path ALADDIN with verified advancing A/V and one
Full Screen On command; no exact bookmark-position claim. Manual keep-awake
ownership remains unchanged.146 completed/corrected raw files and the driver
were retired recoverably; see workspace artifacts/CLEANUP_REPORT.md.

### Historical revision150 diagnosis (superseded by the correction above)

User requested completion of DVD-002, then affected Non-Pro MATRIX-003 rows on
`.175`/`.232` using its USB HDMI capture. Keep the timed-skip timeline issue
deferred separately as DVD-003. **DVD-002 is closed under the user's explicit
functional acceptance: working playback and skipping are enough; DVD need not
land on an exact spot.** Do not label the recorded stock seek overshoot a
precision PASS or claim certified59.94fps HD200 parity. Those are accepted
measurement limitations, not additional closure prerequisites. Native recovery,
normal menu/title cycles, audio/pause/restart and navigation gates pass.
MATRIX-003 affected Non-Pro rows are now authorized before publication; other
device rows remain post-publication. No Core/plugin correction is needed for
the accepted approximate DVD navigation. Historical observations below retain
their original dates and do not reopen the superseded precision/parity criteria.

MATRIX-003 has started on Non-Pro25/final candidate9c27. Stock175 generated
MPEG-2/AC-3/CEA Pull controls and visible STV captions pass.232 verified owned
Copy controls and native authored-DVD startup/root/Languages/root/main pass.
The original500ms-update fixture leaves empty/gray caption areas on232 Pull
and Direct Transcode despite resumed event225. Fresh matched120s fixtures now
isolate update cadence:2s cues are readable on Pull and Direct Transcode,
including after FF/REW;500ms Pull reproduces the blank rendering. Do not mark
that fast stress row PASS or call232 universally unable to display captions.
Fast tracing-on displayed text; identical Off/On cycling tracing-off did not.
Debug logging perturbs the rendering/timing and is not a production fix.
Generator sends14 field1 pairs per16-character timestamp line at29.97fps
(~467ms);500ms cues allow almost no settled view alongside the300ms Core
roll-up effect. Exact defective scheduling/render component is still unproven.
Normal visual controls pass; next investigate the high-rate roll-up path, not
missing transport, GPU support, or STV selection alone. No runtime fix made.
The first Copy event225-only gate was a wrong expectation: current provider
reserves a tap only for Transcode; Copy showed readable in-band CEA locally.
No claim of STV-rendered Copy captions. Installed232 modified Sage.jar SHA256
dc6891c8a9b5aac9ca724862b07d92a6b817a1365c480093d6b8b6d1dd08f654 verified.
Stored ignored-TOML Unraid credentials work via host Paramiko and existing
known-host verification. The correct installed status entrypoint is
/opt/sagetv/server/SageTVTranscoder --mim-status, not the stock ffmpeg binary.
MIM0.4.9 lastTranscodeJob confirms vaapi/h264_vaapi, hardwareDecode=true and
hardwareEncode=true for both old/slow fixture runs. The old helper's missing
temporary key was a tooling error, not absent server access or GPU support.
Compact current results:
artifacts/results/MATRIX-003/nonpro-affected.json.
Diagnostic documentation validation: project validator passes in the reusable
development container; native Windows validation hit the existing generated
FFmpeg symlink (WinError1920), not a source failure. Host task-order check
confirms both mirrors at150; manifest1556files and scoped diff check pass.
No rebuild/unit-matrix rerun needed because runtime inputs did not change.
Completed175 DVD-002 evidence is reused. Temporary guarded
driver is workspace artifacts/temp/run_android_affected_gate.py; it runs only
existing project harnesses, captures/restores preferences in finally and borrows
the manual keep-awake session. New outputs use artifacts/active/MATRIX-003,
not legacy firetv. Retire that temporary driver when these rows finish.

Session hand-back: Non-Pro returned to stock175 and exact-path ALADDIN;
advancing A/V verified, Full Screen On sent once (not a toggle). All113
preferences restored. No exact resume-position claim.17 completed-gate raw
files moved recoverably to root deleteme, six compact reports moved to results;
embedded raw screenshot references are historical.232 visual-caption evidence
remains active. Both owned120s remote fixtures and their dedicated temporary
import were removed after hash verification; the normal library scan completed.
cc_debug restored false and all113 preferences restored per guarded run; the
manual keep-awake owner was not ended. Temporary fixture cases are disabled
after retirement. The earlier175 post-STOP HDMI recording had a Stopped popup
over advancing video; not a separate UI-dismissal PASS. No test process remains.

Current installed Non-Pro debug APK (settings preserved):
`9c27f55e072d9aa7e0a188ed62714cba78405f5d49af2f5ada165dce88ab077d`.
This optional one-shot recovery candidate passed its focused physical gates.
Stable-Surface experiment bcabc919 was rejected and reverted. Prior narrowed build
was `5cbf804e7f2f34d5e57a10f721c533c015538c24122773a7744283b346443bbc`.
The unproven source-clock ring enlargement was reverted to 64 entries before
this build; bounded dvdNormalSourceClock diagnostics remain. No Sage.jar, STV,
server plugin, saved player/transport or remote mappings were changed.

Completed focused observations on stock .175:
- ALADDIN device-clock cadence: 28579ms source progress / 28578ms device health
  interval = 1.00003x; 1371 video and 893 audio outputs, zero new dropped/skipped
  frames or release gaps. This rules out uniform wall-clock slow playback in
  that interval, not all perceived-motion/HD200 parity criteria.
- Pause: both samples held mediaTimeMs=997280, playerPositionMs=454216 and
  video/audio counters 21786/14215. Resume: counters advanced to 21984/14344,
  then 22189/14478, without a player error.
- Generated DVD root, Down highlight and Languages submenu visually verified
  (closure-generated-root, root-down and submenu screenshots under active DVD-002).

The old cadence harness reported 0.811x because it compared device-captured
positions against later ADB delivery time. mcp_disc_test.cadence_window now uses
the existing health_capturedMonotonicMs; MCP passes this field through. Host
delivery time remains separately reported, and older APKs have an explicitly
labelled fallback. Three focused tests pass. Do not reinterpret all old reports
as PASS; only the newly measured interval has this corrected evidence.

Generated DVD exact path resolves to ID 65513423. Root -> Languages -> DVD Menu
-> root Select stalled at zero time; 4MiB new bytes arrived but no reads. SIGQUIT
of the verified development app PID showed ExoPlayer:Playback inside native
MediaCodec.flush via MediaCodecRenderer.onDisabled. The new native-only renderer
releases the proven OMX.MTK MPEG-2 codec before super.onDisabled and an affected
keyframe super.onPositionReset, preserving
Surface/player/Push ownership and the configured codec adapter/queueing factory.
Ordinary TV, transformed DVD and other codec families retain existing behavior.
Two pure policy tests, four source contracts, affected Java tests/build pass.
The latest affected Python run passed 107 checks (DVD protocol, remote
long-press, lifecycle, cadence and cursor-oracle contracts). Four cursor tests
retain the actual key-down intent and decoded anchor, not a late server echo.

First workaround run showed the main-feature burned PTS 00:00:00.701 / frame 21,
advancing A/V. A subsequent authored-title interval measured 0.9893x, 685 video
and 368 audio outputs, five drops and one gap; do not call that zero-drop parity.
The disable-only candidate repeat **failed**: main time=0, video=0, audio=16; source had
10,496,000 bytes read, 12.4s buffered and eight decoder inputs. Its thread dump
showed the playback thread idle (no native flush block), with the loader waiting
on ProgressiveMediaPeriod's load condition. ACodec logged nBufferCountActual=9
failure and a forced old-codec release. This is not yet a proven Surface/driver
or fixture cause. Local output refresh did not recover it; a later Media3
buffering timeout appeared. The supported keyframe-position-reset release then
passed three root -> Languages -> root -> main-feature cycles on stock .175:
video 32->288, 51->307, 36->295; audio 34->169, 44->180, 36->173; no player
error. Candidate hash was 5411ef392fe3484d89450dbe1f3495042c90debeb460e562c4bb35e1401cba83.
The final 5cbf build retains those lifecycle hooks and removes an unused manual
queue retry experiment. No broad retry loop or clock-history enlargement remains.
Media3 1.11's video flush-policy hooks are final; the implementation uses its
supported lifecycle methods, not a library fork, reflection or a final override.

Original failure checkpoint prefix:
artifacts/active/DVD-002/20261006-150930_closure-generated-title-stall;
trace: 20261006-151147_closure-title-stall-trace_playback-trace.jsonl.
The trace also spans the still-open timed-skip investigation; retain it as mixed
open-failure evidence. Main-feature screenshots: closure-title-release-fix and
closure-title-release-final (the latter was not produced because repeat failed).
Compact lifecycle/context results now exist at
artifacts/results/DVD-002/native-codec-lifecycle.json. Corrected lifecycle raw
captures can be retired after recording; the mixed timed-skip trace and unique
precision/cadence comparison evidence remain active.

Recovery check: ordinary exact-path Watch back to ALADDIN succeeded with advancing
hardware A/V (time 1088945ms, video 1708, audio 1153, no error). Therefore do not
assume a device-wide decoder failure or require an OS reboot from the menu failure.
Stock .175 final-build STOP unloaded the player; Back exited the leftover menu,
and exact-path ALADDIN rewatch rendered advancing A/V without an error.
SageMC fullscreen OSDOptions retained normal arrows. Stock STV on .232 showed
Wide OSD Options and kept ordinary RIGHT/DOWN focus navigation, no client TS.
Back reached Main Menu's 652x340 preview; RIGHT/DOWN entered TV/Watch Live TV
while the preview kept playing. Full Screen Off alone did not produce that
preview; accepted command metadata was not treated as physical proof.
Temporary cross-server switching requires dev_prepare_clean_start before
dev_connect_server(save=false): a live activity teardown otherwise closed the
newly published .232 connection. The existing clean-start workflow restored
the connection without changing Core or adding runtime reconnect behavior.
The Non-Pro was returned to .175 using that workflow and exact-path Watch.
SageMC's 452x254 preview passed RIGHT/DOWN navigation through MyTVPopup to
Recorded TV while video/audio continued and client TS stayed off. Both STVs'
completed context gates need no unconditional rerun.
The pre-existing manual keep-awake
session was already active; no new power-setting snapshot or ownership takeover.

Forward TS precision still fails on stock .175: requested 698170ms, server
dvdStc45Khz=31909878 -> destination709108ms, decoded anchor about709166ms.
The client agrees with the server-selected bytes. Stock VM Seek interpolates
sectors against elapsed time; see third_party/Ogle/java/sage/dvd/VM.java in
google/sagetv. Reverse TS anchor error -533ms and Back/Play cancellation pass.
Do not substitute a late server echo for the requested destination or fake
the client clock. An asynchronous user question asks whether to investigate
an optional Client Extension correction or explicitly defer precision; no
answer yet. No Companion or Core implementation has been authorized/changed
in this turn. The current USB capture delivers valid 30fps, not verified
59.94fps presentation; archived HD200 ALADDIN is not the same generated fixture.

Final 5cbf root/Languages/root/main smoke passed (video252->557, audio149->310),
but after a later root return, selecting main stalled for the bounded108s
observation: eight video inputs, zero video outputs, audio16, 12.4s buffered.
Current-PID SIGQUIT showed Playback idle in MessageQueue, not native flush.
The new checkpoint is 20261006-164551_closure-final-title-reopen-stall_*.
This is fresh open-failure evidence; the earlier corrected flush checkpoint
was already retired with its written result, while the mixed trace remains.

The stable-Surface candidate uses Media3's supported
codecNeedsSetOutputSurfaceWorkaround for exactly OMX.MTK.VIDEO.DECODER.MPEG2
inside the native-only renderer. No device-model profile or library fork.
Three policy tests/five contracts, affected Java build and APK inspection pass.
An early repeat appeared stalled at the short observation budget but recovered
later; do not call that permanent failure or a timely-start pass. The stronger
30s phase-aware test then failed Languages at15 inputs/no video. Report:
artifacts/active/DVD-002/stable-surface-menu-cycles.json. The new authored-cycle
harness waits for a fresh cell and advancing real A/V before issuing another
key, refuses unverified fixture volumes through existing stock MCP state, and
does not change settings. Two pure gate tests pass. Twenty MCP playback-health
tests pass, including retention of the existing device capture timestamp.

Later controlled runs: async three server-controlled menu cycles passed, then
restored sync passed three matching cycles. Do not change queueing defaults or
claim causal attribution from that result. Restored default passed three actual
Fire TV-key cycles (final-firetv-native-menu-cycles.json) and natural title end,
root and title restart (video227->480/audio136->270). The first-buffer debug
probe build2829476 then passed three further key cycles. Its normal first input
and output had matching renderer timestamps1000000000001us; output was processed
immediately. Those are normal Media3 renderer offsets, not source DVD time.

Bounded Push capture is off. FFprobe identified a14,352,384-byte MPEG program
stream, MPEG-2 720x480 at30000/1001, AC-3 and DVD NAV. It decoded1165 frames;
partial initial data produced0x0-dimension warnings. This was a healthy capture
control, not proof of the earlier stalled epoch's byte validity. Host SHA256:
6121a65e6fce8d6e5d96e5c41fff1e39ea417ed5e6f884c6f0b0617336f16b3a.
The extra external-storage device copy was removed after exact byte-count
verification; host active native-push-packet-check.ps remains available.

The current candidate adds Settings/Playback/DVD Playback/Native DVD decoder
recovery (default on, applies at next start/rebuild). Off uses the original
Media3 renderer. Eight inputs/no decoded output for4s, additional ready local
samples, valid Surface and the affected codec family allow one local codec
restart. It retains the period, sample queues, Push reader, Surface, A/V/source
clock and requested queueing/decoding mode. Consumed startup pictures cannot be
replayed; recovery begins at the next queued key picture. An output held by
scheduling and an empty/slow source do not qualify. Native factory scope stays
DVD-only/non-transformed; other codecs/transports use existing behavior.

First-input/output metadata is bounded and debug-only, with no encoded payload.
The debug-only one-shot output withholding validates the retained-queue boundary,
not the real firmware cause. Stock Sage API cannot control Android codec
callbacks: existing stock MCP still owns Watch/menu/seek; the local debug
receiver adds no Core/private event/GFX/socket fault. Always disarm in finally.
114 affected Python contracts pass; affected Java tests/build and APK inspection
pass. Physical one-shot gate uses scripts/mcp_dvd_codec_recovery_test.py and
passed: exactly two codec initializations/one release, video99->389 and
audio100->249; source FLUSH5 stayed constant during post-recovery verification,
no error, fault disarmed. Synthetic injection proves the boundary, not the
original hardware failure's cause. Final normal menu cycles3, actual audio
selection48512->48513->48512, main-title pause13334ms/counters231/139 and
resume17543ms/counters484/272 pass. ALADDIN STOP/rewatch produced1.00083x
source/device-clock progress (13307/13296ms),638 video/414 audio and no new
drops/gaps. Ordinary/transformed rendering is unchanged by the native guard.
A prior clean-start request exceeded the harness's short reply budget; read-only
inspection proved the app stopped and no server context remained. Connect was
issued only after that observation, not an implicit replay. The focused fault
harness uses45s control budgets and always closes its MCP process/disarms.

Next: the matched caption comparison is complete at150; investigate the
remaining500ms roll-up/render failure, not the passing2s controls. Public
MCP/API first, no metadata/Core mutation. Reuse completed controls/DVD
evidence unless code changes.
Do not retest deferred DVD-003. Other device rows still wait for publication.
Both task orders reviewed at150. No commit/release or server restart performed.

Prior runtime administrative verification: 114 affected Android/harness contracts and
20 MCP health tests pass. Native Windows task-order validation confirms both
project and workspace mirrors at147. Manifest regenerated/checked at1556
files. Six passing compact menu/recovery reports now live in
artifacts/results/DVD-002; their49 raw screenshots were moved recoverably to
root deleteme preserving their original workspace-relative paths. Embedded raw
paths in those reports are historical, not current active evidence locations.
Open precision/comparison evidence was not moved. No settings were cleared.

## Deferred SageMC timed-skip timeline investigation (2026-10-06, revision 142)

User requested deferral after identifying **FF/RW timed skips** as the action
that leaves the SageMC timeline stale. Do not resume this DVD-002 sub-gate
without a new request; other DVD-002 criteria remain open. No verified fix,
commit or release resulted from this investigation.

Stock `.175`, non-Pro `.25:5555`, ALADDIN media ID 42983134. The user enabled
SageMC Default DVD FF/REW and confirmed timed skips work before reporting the
timeline issue. Do not undo that choice or change mappings/settings on resume.
Actual event 8 (`ff`) was dispatched with the existing Android debug command.
HDMI `artifacts/active/DVD-002/actual-skip-timeline-hdmi.mp4` shows elapsed
`0:53:21` frozen across changing movie frames; contact sheet is alongside it.
Server observations: before 3197293ms; initial post-skip 3211531ms; three seconds
later 3204868ms; another three seconds later 3211908ms. A later experimental
rerun also fell from 4113198 to 4107202ms before advancing to 4114676ms.
These observations do not establish whether source-clock handoff, landing
precision or STV refresh is the primary defect; do not fake a timeline advance.

Experimental client-only patch retains 1024 rather than 64 normal source-clock
anchors and exposes `dvdNormalSourceClock` in existing bounded debug snapshots.
Focused DvdNormalClockHistoryTest, DvdPsExtractorTrickModeTest and
DvdScanBufferPolicyTest plus debug APK build passed. Installed APK SHA-256
`bb2793a045191196667d9a08391f949aa1c9b218d8b7bbd852d02a5b1899a8f4`, preserving
settings. **Not a proven fix:** actual diagnostic reported count=1, not a full
ring, while the symptom persisted. Do not release the history enlargement as
the correction; reconsider it before any eventual publication. Source edits
and tests remain uncommitted. No Sage.jar/STV/server-plugin change was made.

The guarded Windows installer twice timed out during ADB authorization setup,
before installing anything. Direct execution of the same guarded Python CLI in
the reusable container succeeded; it verified the development package, used
ordinary update installation and retained settings/keys. No reset or clean
install occurred. Keep both `-w /workspace/android-client` and
`SAGETV_WORKSPACE=/workspace/android-client` in container commands.

Control caveat: the existing Core MCP allowlist accepts short `Skip Fwd`/
`Skip Bkwd` names, but the inspected stock UserEvent lookup uses `ff`/`rew`
or full `Skip Fwd/Page Right`/`Skip Bkwd/Page Left` names. The full names were
rejected by the bridge allowlist. Accepted short-name calls are not proven
dispatch and must not count as skip evidence. No bridge fix was implemented.
Use the already supported Android event-8/9 diagnostic or public Skip API
media-control operations for a future bounded reproduction.

Retain unique open-failure captures under artifacts/active/DVD-002, including
actual-skip-timeline and clock-history-skip HDMI/contact files. Earlier
skip-timeline and timed-skip-clock captures include a rejected/no-op command
and are not valid successful skip gates. No test remains running from this
investigation. Deferral updates both task orders to revision 142 and does not
launch another playback test or mutate device/server settings.

## Current Last icon, focus fallback and DVD context gate (2026-10-06, revision 141)

Installed debug APK on non-Pro `.25`, settings preserved:
`3eac679559e8c2aa06e05d005a7c7dbbc3b3cc633e419637493c7892b40bf1d5`.
UI-003 and UI-004 are complete: Last/Previous Channel occupies the blank cell
between Page Up/Down in all three active layouts; its new white 24dp return-
arrow/TV vector uses existing event 60. Focus now prefers the same axis, then
the nearest icon ahead in any row/column. Eight focus JUnit tests, three Last
contracts and compile pass. Actual hierarchy: Last x960..1070/y586..696,
Page Down Up reaches Last; Page Down Right falls back to Video Info and Video
Info Up falls back to Page Down. Live two-channel recall was not tested; this
UI sends the pre-existing Previous Channel event rather than implementing a
new tuning transport. Completed raw hierarchy XML is retired recoverably.
An extra Page Up chain attempt ran after the local icon dialog closed; its
surface-only hierarchy is invalid staging, not another physical PASS row.

DVD-002 is still open. DvdInputContext now requires an OSD playback hint,
no popup and known non-preview server destination bounds. The key listener
uses ordinary mappings for DVD previews; TS, held chapters, dedicated scans,
legacy pulses, authored-menu overrides and the chapter display all guard that
context and abandon timers on leaving it. Three pure context tests and 16
remote source contracts pass. Physical final window/popup approval is pending;
the user reports arrows failing with a SageMC menu over full-screen video.
Asked whether that is the Audio/Subtitles/Aspect DVD bar or Options popup and
to leave it visible. Do not assume an inline OSD bar sets popupName, and do
not claim the visible-menu gate closed merely from geometry or unit tests.
One actual full-screen snapshot reported Multispeed FF/REW Options Menu with
1920x1080 destination; later arrows showed TS inactive, but intervening menu
changes mean this alone is not a clean visual navigation verdict. Open raw
screenshots stay under artifacts/active/DVD-002 until clarified/verified.

Two guarded installs failed before installation on the idempotent Android
settings-provider bootstrap (15s timeout). Raw scoped shell get/put/get then
verified adb_allowed_connection_time=0; an explicit guarded retry installed
successfully. No keys, data, server or OS were reset. Keep wrapper workflow.

Verified why stock STV FF/RW skips ten seconds: PseudoMenu routes events 8/9
to VideoFrame.ff/rew, whose default TIME_ADJUST values are +/-10000ms. SageMC's
DVD listener checks sagemc/default_DVD_FFREW: true calls SkipForward/Backwards;
false changes DVDPlaybackRate. A future optional Companion endpoint could call
the public Skip APIs without changing that setting, but none was implemented
or deployed. No SageMC property/STV/Core change was made. Next work: confirm
visible-menu input ownership, then remaining TS precision/menu/cadence gates.
No broad matrix, commit or release; orders reviewed at 141.

## Current DVD defaults and sparse menu navigation (2026-10-06, revision 140)

Latest debug APK installed on non-Pro `.25`, settings preserved:
`ded7be21bbe13b167fbf0e7b7e77a71d307d1bdb1afcc53d25fb5ebb3406e813`.
The user confirmed the DVD keys work perfectly. Main key mappings / DVD
Playback now expose default-on DVD arrow navigation and a separate default-on
DVD FF/RW tap and hold option. Missing preferences resolve true; stored false
choices are preserved. The scan controller honors its switch and existing
custom command overrides. Two default/persistence JUnit tests, 15 remote source
contracts and the APK build pass.

UI-002 is complete: NavigationDialog's event-only focus helper preserves
columns on Up/Down and rows on Left/Right, skips blank cells and hidden or
disabled icons, and retains focus at an axis edge. Center, Back, clicks and
playback/STV input are unchanged. Six focus JUnit tests pass. Actual `.25`
hierarchy checks: Options Right/Right reaches Down across gaps; further Right
reaches Page Down and stays there at the row edge; Left returns to Down;
Down crosses the empty row to Pause, and Up returns to Down. No polling added.

The chase-scene Up/Down regression passes four rows on stock `.175`
(`artifacts/results/DVD-002/dedicated-scan-chapter-chase.json`). A previous
mid-film run showed only one observed cell during the short repeated hold;
its compact diagnostic stays under active DVD-002. Do not silently call that
first result PASS or infer a new client/Core regression from that count alone.
The dedicated scan eight-row result remains applicable: later changes only
add the default-on preference gate and local icon focus. No full matrix was
restarted. Forward TS precision, authored menus, actual scan throughput and
motion/cadence remain open under DVD-002. Orders reviewed at 140; no Core
change/server restart/commit/release. Completed raw capture/XML is recoverably
retired to root deleteme; written results and compact final JSON remain.

## Current dedicated DVD scan buttons (2026-10-06, revision 139)

Installed debug APK SHA-256:
`62f5658ba63c54d026d9d10f2b4a8bc1cb595979bb82b855d4e79c800326993c`.
The user's newest FF/RW requirement supersedes the older 16x tap cap and local
Android rate banner. Dedicated taps change one scan rate and stay active.
Holds ramp once per acknowledged one-second step up to 256x; releasing a hold
resumes normal 1x. Opposite taps reduce the current magnitude, with logical
zero/off represented by Play (never rate zero). Play cancels an active hold.
No Android DVD/rate banner appears during scanning; the stock STV timeline
remains available. Left/Right Time Scroll and Up/Down chapters are unchanged.

DvdScanGestureController owns one foreground physical DOWN/UP identity, consumes
repeat DOWN, waits for rate acknowledgement, bounds an unacknowledged hold at
four seconds, and abandons its timer on another gesture, menu, connection,
player, foreground or teardown change. It uses existing FF/REW listeners
through 16x, and public Faster/Slower events above that range. Stock Core
VideoFrame.faster/slower doubles/halves the signed rate. SageMC's independent
DVDPlaybackRate label can remain 16x at higher rates; this is not proof of
actual scan speed. No Core/private protocol/plugin dependency was introduced.
The debug-only foreground DOWN/UP test seam additionally accepts dedicated
FF/RW; it still rejects other keys and bounds duration to 20..12000ms.

`scripts/mcp_dvd_scan_gesture_test.py` passed eight focused ALADDIN rows on
non-Pro `.25` / unmodified stock `.175`: tap +2/+4, opposite taps +2/1x,
FF and RW holds reaching signed 256x, release with independently advancing
normal video/audio, Play cancellation without timer restart, and dedicated
scan exiting the TS cursor. Result: `dedicated-scan-hold-stock.json` under
`artifacts/results/DVD-002/`. HDMI capture reviewed: no Android DVD/rate banner,
STV timeline retained. Focused policy JUnit/build, 14 remote source contracts
and four MCP held-input tests pass. The later chase-scene Up/Down recheck
passes; see revision 140 above.
Forward TS source-anchor precision, authored-menu behavior, actual high-rate
throughput and motion/cadence remain open. Do not close DVD-002 or restart a
broad device matrix. Settings preserved; no server restart/commit/release.

## Current DVD arrows: stock Time Scroll (2026-10-06, revision 138)

The user supplied a stock STV sequence that avoids a Companion seek bridge:
Time Scroll opens the seek cursor, primary Skip -/+ adjusts it, and Time Scroll
again commits through the STV's Seek. The latest requested preset maps Left/Right
to that cursor flow, Center to accept, and Back/Play to cancel without seeking.
Dedicated FF/RW exits the cursor and retains the established scan mapping.
Up/Down is explicitly unchanged: short taps do not change chapters; deliberate
one-second holds start repeating next/previous chapters until release. Authored
DVD-menu arrows remain immediate navigation. Existing dvdplaying_hold_arrows
storage is preserved; its label is now DVD arrow navigation and off keeps saved
mappings. Ordinary TV mappings are unchanged.

Added DvdTimeScrollPolicy/Controller and stock SageCommand event 10. Center/Back
key-up is consumed with its original downTime, repeated arrows are bounded,
and connection/player/menu changes abandon local cursor ownership. There is no
HTTP/runtime plugin dependency, background timer, new private event or Core
change. The STV owns the selected timeline; the Android source-position display
is hidden while its cursor is active to avoid showing a conflicting position.
The Core MCP bridge source now allowlists Time Scroll and passes stock Java 8
linkage/contracts, but that separate JAR has not been deployed to `.175`.

Focused command/policy JUnit, APK build, 80 DVD/13 remote source contracts and
three MCP cursor/held-input tests pass. The installed APK SHA-256 is
`db6fc4824dda40bcf154a517efead28a616afba30750ba8ea1150a5e8da256e1`.
Physical Up/Down preservation passes (`ts-up-down-chapters-stock.json`): no
chapter on a 200ms tap, repeated chapters on a 3.4s hold, release stops repeats,
advancing normal A/V with no error. TS repeated/opposite cursor movement,
Back/Play cancel without seek/exit, and dedicated FF/RW +2/-2x separation pass.
Reverse Center commit passes at -720ms decoded-source anchor error. Forward
Center commit performs a real FLUSH and advancing replacement A/V but remains
outside the precision gate: +10.3s near the chase, and +2.9s/+8.4s late-film
examples. Do not close the combined cursor gate or DVD-002. Next work is that
precision discrepancy, authored menus and cadence, not repeating input rows.

The bounded foreground cursor queue sends each command once at 150ms spacing;
Back/Play clears queued adjustments, teardown abandons the queue, and there
is no periodic TS keepalive or retry. MCP compact snapshots initially omitted
the new cursor fields; that adapter bug is fixed with a regression test. It
invalidates the initial cursor-failure verdict and does not establish that the
STV command spacing was the cause. Earlier TS diagnostics used an incorrect
pre-command moving/paused anchor, and one later attempt had no flush followed
by unrelated scan movement; the explicit harness now rejects concurrent remote
input. Compare the actual STV cursor/Core GetMediaTime anchor with decoded A/V,
not just accepted commands or local cursor intent. No server restart, Core
change, settings clear, commit or release was performed.

The following sections retain revision-136 history. Their held Left/Right
256x scheme and optional Companion runtime-seek proposal are superseded.

## Local artifact retention (2026-10-05)

The user authorized retiring raw evidence for completed gates and corrected
failures. Superseded Android packages, redundant screenshots, and historical
D6/audio/seek/caption/SMB/plugin-setup captures have moved to workspace-root
`deleteme/`, with their original workspace-relative paths preserved below a
retirement-pass prefix where needed to avoid collisions. Old raw run logs and
diagnostic snapshots were retired too, including corrected-failure output.
Historical
raw-image/video links below for those completed cases may therefore no longer
exist at their original location. Their written results, task ledger, structured
reports and generation procedures remain authoritative; do not reinterpret
retirement as a failed or untested gate. Workspace `artifacts/CLEANUP_REPORT.md`
records the scope and recovery path. The user may empty `deleteme/` afterward.

DVD-002 remains open and its active evidence/comparison recordings are not
retired. OSD/tablet investigations, canonical fixtures, source, settings,
persistent ADB keys, caches/databases, configuration backups, the current
release and active compiled APK are preserved. No device/server state was
changed by cleanup. Both suggested execution orders are reviewed at revision
134; DVD-002 is still the next focused playback task. Follow the end-of-test
retirement procedure in WORKFLOW/AGENTS instead of retaining every capture
forever. No commit or release was made for this cleanup.

New output belongs in `artifacts/active/<stable-task-ID>/`, with an explicit
output path for every capture helper. Disposable staging belongs only in
workspace `artifacts/temp/`; final compact reports may use
`artifacts/results/<stable-task-ID>/`. No new quarantine folders or loose root
captures. The current `legacy-extender-server-branches.txt` reference was grouped
under `artifacts/active/DVD-002/`. Local completed MIMFIX-003 written evidence is
in `artifacts/results/MIMFIX-003/HD200.md`; its old empty
project-local folder was retired. Cleanup now stages about 36.85 GiB for user
deletion, while preserving settings/keys, original handoffs, source differences,
current release/build inputs, canonical fixtures and open investigations.

## DVD-002 native scan controls in progress (2026-10-05)

Latest requirements supersede the older tap-skip/Left-Right chapter proposals
below: hold Left/Right to scan with a one-second gradual 2/4/8/16/32/64/128/256x
ramp, release to Play; hold Up/Down for one second before repeating chapters.
Short Up/Down taps do nothing. Authored menu arrows remain immediate. The
default-on DVD Playback held-arrow preference preserves saved mappings when
disabled. A non-focusable Android DVD position display stays visible during
navigation and briefly after normal playback resumes; stock NEWCELL supplies
only an offset, so it does not invent a total-title percentage. This client UI
requires no server plugin or STV change. High-speed preview timing now permits
16.667 ms intervals at 128/256x; normal title timing is untouched.

The public stock exact-seek source-clock gate passed after the normal PES
anchor-ring correction: +10s landed with 108ms source-anchor error, -10s with
-743ms, normal resumed at 0.99784/0.99377x, with advancing A/V and no player
error (`exact-seek-anchor-check.json`). A proposed production companion seek
bridge was withdrawn when requirements changed; it was never deployed.
The earlier held-input report is invalid for the DOWN tap: it began at 32x,
not normal playback. Concurrent input is suspected, not proven. The new
harness refuses that precondition. Its isolated UP tap did not change chapters.
The latest APK builds, held-arrow/extractor unit tests pass, 12 remote source
contracts and 2 MCP held-input tests pass. `held-arrows-256-stock.json` passed
six physical input rows: short Up/Down no chapter, deliberate holds repeat,
signed 256x ramp and release restore advancing A/V. HDMI capture confirms the
position display. This is input/lifecycle evidence, not throughput acceptance.
Actual 64x measured 31.47x. A full-existing-pipe experiment measured
39.81/49.19/40.74x at selected 64/128/256x and was reverted. The final client
keeps the one-MiB scan byte budget and two-second decoded cap, and removes
redundant hold-rate Toasts now covered by the position display. Optional
Companion-assisted public-seek coarse navigation has been asked about but
not implemented/deployed. Parent DVD-002 remains open for high-speed
throughput, final landing, authored menus and cadence. Both order reviews
are at 136. No Core/server deployment, commit or release.

The stricter final short-reverse oracle remains FAIL. A 1.5s Left hold restored
1x A/V but landed ahead of its starting position; do not reinterpret the prior
lifecycle-only smoke PASS as accurate reverse landing. An anchored 16x drain
experiment reached reverse previews sooner but still landed +16.9s ahead
(`held-arrows-anchored-drain-smoke.json`), showing queued input was already
ahead of the rendered starting point. That experiment was reverted too.
The final build retains the tested held-arrow/position-display changes and
original bounded reserve-drain behavior. Accurate short reverse and actual
high-rate search remain open. Await the user's choice about optional
Companion-assisted public-Seek coarse/fine navigation; no production plugin
changes or server deployment have been made for it.

Final restored debug APK installed on Non-Pro with settings preserved:
SHA-256 `1d5ab5ecc1474047143b8072a5f59e8867e202278ae26d4288462fe3b0e87ed0`.
The failed full-pipe and anchored-fast-drain experiments are not in that build.
Nine extractor timing tests, two held-arrow timing tests, affected DVD policy
tests, 80 DVD protocol contracts, 12 remote contracts and two MCP input tests
pass. Task-order validation includes the Windows workspace mirror at 136.
The position display/control preset can be tested, but do not publish or close
DVD-002 while high-rate throughput and short-reverse landing still fail.

Current resume point: Non-Pro `.25` with USB HDMI capture / unchanged stock
`.175` / SageMC. New outputs use `artifacts/active/DVD-002/`; the preserved
HD200 ALADDIN comparison is under `hd200-reference/` there. APK updates use
`dev.cmd install` and preserve all settings. No server/Core/STV mutation,
restart, commit or release was performed in this phase.

The old 4 MiB raw/12-second decoded scan reserve made rate changes sluggish
and reverse return-to-Play overshoot. Scan-only load control now caps decoded
lookahead at two seconds and advertised raw capacity at one MiB, accounting
for bytes already queued; normal title buffering remains five/twelve seconds.
A 256 KiB raw / 500 ms decoded experiment deadlocked a hardware decoder's
retained reference pictures and was rejected. Short skips now hold a bounded
4x pulse rather than escalating to 16x; repeated taps update one target.

With the one-MiB/two-second build, a forward physical-key run in a later
ALADDIN chapter measured 1.98/3.97/6.41/16.04x; the confirmed nine-minute
chase-section run measured 2.06/4.00/6.80/16.01x with advancing frames and no
player error. These focused rows passed the approximate scan-rate gate, not
the whole DVD task. Reports/captures: `scan-one-megabyte-buffer-forward.json`
and `scan-one-megabyte-buffer-chase.json`/`.mp4` in the active directory.

The chase run exposed an uncorrected 1x clock base after scan cancellation:
decoded source resumed near 19 minutes while the client initially reported
about 10.6 minutes. The latest APK adds a bounded normal-play PES/source-to-
presentation anchor ring, selects only boundaries already reached by the
player, and holds the source clock across all native DVD FLUSH transitions.
Focused extractor/policy unit tests and the APK build pass. The stock public
exact-seek source-clock gate subsequently passed as recorded above; held-arrow
release landing still requires the new physical gate.

Remaining DVD-002 acceptance: repeated/opposite tap landing and latency;
opposite scan decrease without a Play/reseek/rebuild; current STV timeline
and label agreement; normal ALADDIN motion and generated authored-cadence
comparison, chapter/menu/pause/STOP/restart and optional-extension fallback.
The existing opposite-direction policy still sends Play plus lower-rate
FF/REW events for SageMC's private DVDPlaybackRate label. Stock Faster/Slower
can avoid that reseek, but do not synchronize that STV-local variable. A
stock-supported plugin event/UI API boundary exists (PlaybackRateChange plus
SetVariableForUIComponent); no new plugin implementation or deployment is
claimed. Do not silently modify Core or treat this as a completed gate.

The following paragraphs retain the preceding failure history; their old
artifact paths may have been retired during cleanup, and their APK hash is
not the current installed build.

Non-Pro `.25` / stock `.175` / SageMC is the active DVD gate. Native ALADDIN
uses the Media3 DVD Push fallback; saved GSY/System and Fixed preferences are
unchanged. No Core, STV or server-plugin change was deployed for this work.

Stock DVD VM chooses authored forward/back VOBU-table jumps using integer
`abs(rate)/3`, clamped 1..14, assuming half-second units and about six preview
pictures/second. HD300 binary evidence independently shows discard-P/B and
STC-speed handling. The client therefore keeps normal 1x separate, suspends
audio during scan, emits I-picture previews, maps rendered preview positions
back to source PTS, and now paces previews by source distance/requested rate
with bounded repeated/reordered/missing-PTS handling.

Rate changes retire the superseded local reserve. The current uncommitted
patch holds the last source clock until the replacement first frame instead
of exposing zero/compressed position during that rebuild. Dedicated FF/RW use
SageMC's native listeners so its rate label follows; opposite keys use Play
plus the lower-rate sequence. Play/Pause during scan resolves to Play.

Focused Java tests/build and the new native-scan clock source contract pass.
`scripts/mcp_dvd_remote_test.py` measures every +/-2/4/8/16 rate using source
time and frame progress, and then checks decrease/cancellation. A pre-hold
run exposed forward-8x underspeed and reverse-16x transition/reset problems:
`artifacts/dvd002/nonpro-dvd-all-scan-rates-stock-continued.json`.
The corrected-clock/repeated-PTS physical rerun remains FAIL. Its five-second
window confirmed reverse rates about -2.24/-3.86/-8.06/-14.18 and cancellation,
but forward 4/8/16 remained about 2.19/3.08/7.05 with intermittent BUFFERING.
The latest build also bypasses normal-play telecine parsing/rewriting during
scan. Its shorter check recorded reverse -1.98/-4.23/-7.90/-14.77 but forward
4/8/16 only 2.59/2.88/8.53. One reverse step-down showed a source-clock jump
back to the 783299-ms cell instead of retaining the previously displayed
position; the rate label alone is not a passing landing gate.
Evidence: `artifacts/dvd002/nonpro-dvd-all-scan-rates-stock-clockhold.json` and
`artifacts/dvd002/nonpro-dvd-all-scan-rates-stock-no-telecine-scan.json`.
Installed latest debug APK SHA-256:
`633fd2e16880fb22882c634e552ed1ed13e91af271c4c69b0b2280ad76c76b72`.
The full focused DVD/remote source-contract run passes 87 tests, Java targeted
tests/build pass, and both task orders are synchronized at revision 132.
Do not close DVD-002 or claim all jumps work from selected-rate snapshots.

Short arrows still require resolution: combined Right/FF and Left/REW can be
consumed by SageMC's tertiary FF/REW listener. FF2/REW2 are chapters by default,
not ten-second skips. A bounded scan-and-Play pulse could approximate a stock
skip, but exact landings require a supported server seek control. The user
wants optional Client Extension support and a no-extension stock path, with
no Sage.jar modification. Keep this limitation explicit while implementing.
No commit, release or server restart has been performed in this phase.

## MIMFIX-003 legacy-extender closure (2026-10-05)

MIMFIX-003 is complete. Its final legacy row passed on replacement HD200
`001d6a4bfafe` against unmodified stock `.175`, using physical USB HDMI and
audio capture while keeping the extender inside the SageTV STV. Generated
MPEG-2/AC-3/CEA playback and post-seek CC1, H.264 codec-transition fixtures,
authored-DVD menus/title/chapter/pause/audio/subpicture/return, STOP/Home STV
repaint, and a real growing 5.1-to-7.1 transition all retained advancing A/V
and the same connected UI context.

UK H.264/AC-3 samples remained stable. The lack of Teletext/DVB rendering on
this legacy path is the directly reproduced 2010-era stock-FFmpeg limitation,
not a regression from the optional Vibe plugin. The apparent shutdown of two
HD200 units was independently traced to Automatic Power Off 1.0.7; after the
user removed it and restarted SageTV, the replacement completed the remaining
gates without another policy-driven power off. Earlier cross-player,
plugin-state/failure, Linux/Windows, completed/growing, caption, seek,
fallback, restart, and zero-orphan evidence remains applicable. Stock
`Sage.jar` was unchanged. Local evidence is indexed in
`artifacts/results/MIMFIX-003/HD200.md`.

## MIMFIX-003 Windows lifecycle closure (2026-10-05)

The remaining current-plugin stock-Windows lifecycle portion is complete on
stock `.185` with non-Pro Fire TV `.25`. SageTV runs as `LocalSystem`, so the
user-session `V:` mapping was not sufficient after power-on; the same SMB path
was mapped persistently in the service account context. The fixture remained
available after a real `SageTV64` restart.

Media3 Fixed/MIM Direct Transcode and Direct Copy both proved strict plugin
ownership through `Media3MimDirectHttpDataSource`. Transcode delivered hardware
H.264 video with AC-3 audio; Copy preserved hardware MPEG-2 video with AC-3.
Focused affected gates covered deterministic seek, FF/REW recovery,
pause/play, repeated source start, Stop/exact rewatch, crash checks, and clean
exit. The harness restored all 110 preferences and the device's prior sleep
policy after each run.

During an active Transcode session, restarting `SageTV64` removed the old
Direct session. The plugin returned `state=ready` with zero sessions, and a
fresh post-restart strict Direct Transcode session reached sustained A/V and
cleanly stopped. Final capability checks reported zero caption and Direct
sessions; Windows reported no `SageTVTranscoder`, MIM, or FFmpeg process.
Stock `Sage.jar` was unchanged. Existing Windows QSV/software-fallback,
CEA/Teletext/DVB, and caption-after-seek evidence was retained instead of
repeating unrelated matrices. Those remaining rows subsequently closed in the
legacy-extender gate above.

## SEEK-001 closure, non-Pro stock reference (2026-10-05)

SEEK-001 is complete without another Pro session. The existing Pro `.29` /
stock `.175` runs already recorded exact `180000 ms` Pull and Push landings,
an injected physical long-Right landing at the next `420000 ms` marker, fresh
Left/Right behavior, retained encoded offset, sustained A/V, and no player
error. The user's subsequent visible confirmation that long-Right/Comskip works
provides the final Pro acceptance.

The remaining affected reference passed on non-Pro `.25` against unmodified
stock `.175`. Media3 hardware Pull opened the generated
`VibeSeekTest-1080i-MPEG2-AC3-CC.ts`, positioned at `137372 ms` inside its
first generated commercial, and issued the real SageTV right/Comskip command.
The server requested `180000 ms`; video and audio both landed at `180000 ms`
with `0 ms` error. A/V recovered in `572 ms`, playback remained active, both
clocks continued advancing, and the harness reported no failure or backing-up
loop. All 110 Android settings and the device's pre-test sleep values were
restored. No model-specific workaround, server Core change, build, commit, or
publication was needed for this closure.

## GFX-002 and DVD-001 closure, Pro stock gate (2026-10-05)

Both tasks are complete on Fire TV Pro `.29` against unmodified stock `.175`.
The final debug APK is SHA-256
`4a8ccb1309e2c92c8bdd7a7e81087ab3e1608de99d6da7ea7c61e851cd3e75d3`.
Its debug-only reconnect seam now rejects the first local type-5 attempt before
opening a socket, accurately driving the bounded production retry without
making stock SageTV accept and rebuild twice. Physical connection telemetry
records `reconnect_test_first_attempt_rejected`, then socket type 5 accepted
and `reconnect_succeeded` on the following attempt.

The companion plugin also exposed a real stock DVD Push behavior: immediately
after reload, `MiniDVDPlayer.seek()` can echo the requested position before its
reader STC moves. The adapter now waits three seconds before accepting that
clock, retries only the plugin-owned public `Seek(long)` at most three times,
and never uses a private event or client-local Push seek. In the decisive
ALADDIN run it observed attempts 1 and 2 still at `19519 ms`; attempt 3 reached
`520586 ms`. Sixty seconds after the forced rejection/retry, client and server
both reported about `580.9 s`, Media3 hardware MPEG-2/AC-3 A/V was advancing,
and video/audio drop and player-error counters were zero. A separate fresh
stock gate reached the eight-minute target and sustained `0.9996x` cadence
with zero A/V drops. Prior focused gates already cover Unified Off/On,
passthrough/PCM, live encoded offset, and audio-output restart.

Stop/Back after both a normal GFX reconnect and the forced retry returned to a
fully rendered SageMC start screen. This joins the earlier non-Pro post-fix
repeats and closes GFX-002: the identified interrupted-command dispatch bug is
fixed, the bounded context-loss path remains available, and the reproducible
fault sequences no longer leave stale or garbled frames. Evidence files are
`artifacts/firetv/20261005-dvd001-pro-stock-recovery-pre.json`,
`20261005-dvd001-pro-stock-settled-retry-pre.json`,
`20261005-dvd001-pro-forced-retry-pre.json`,
`20261005-gfx002-pro-sagemc-clean.png`, and
`20261005-gfx002-pro-forced-retry-clean.png`.

Stock `Sage.jar` remains SHA-256
`d76ded981b9bc51e25b9cec821b6abeb771b46c2996dc45e453349b5e703fcb0`.
The installed development Client Extension JAR is SHA-256
`3b51ae250aa845903dfb5e2cc051514d10a06fda3c6fa6f11abf778d6e15b9f5`.
Both UI DVD overrides were restored blank, recovery/trace were restored false,
device preferences and sleep values were preserved, and exact temporary
on-device screenshots were removed. No commit, publication, or Core change was
made.

## GFX-002 GFX reconnect frame integrity, non-Pro stock gate (2026-10-04)

The second saved pre-fix DVD/GFX screenshot was re-inspected after the user
reported corruption: `artifacts/firetv/20261004-221824_gfx-dvd-repeat-mytv.png`
is **not clean**. It has broken SageMC text and a mostly black pane. The prior
one-pass visual assessment below was wrong. The client log also recorded a
GFX ZLIB `invalid stored block lengths` read failure and a rejected type-5
reconnect before the client returned to its server list. This is concrete
DVD/GFX-sequence evidence, but does not prove that an EGL context was lost.

Source inspection exposed a separate definite bug: after a GFX read failed
mid-command, `MiniClientConnection` installed a new GFX socket but then
published the interrupted old command buffer to the renderer. The reader now
discards that partial command and starts reading from the new stream. This is
stock-protocol-only; it changes neither server Core nor plugin negotiation.
The focused connection tests pass (24), and the debug APK built and installed
on non-Pro `.25` without clearing settings. With the same stock `.175`, exact
generated DVD, debug-only GFX socket fault, and Stop/Stop/Home sequence, two
post-fix runs returned a complete SageMC start screen; the second also opened
`My TV` with readable recording rows. Screenshots:
`artifacts/firetv/20261004-gfx-fix-stv-after-fault.png`,
`20261004-gfx-fix-stv-after-fault2.png`, and
`20261004-gfx-fix-mytv-after-fault2.png`. The fault still resets DVD to its
root menu; that is DVD-001, not a graphics pass. GFX-002 remains open for a
natural-corruption recurrence and cause confirmation. No `.175` restart,
settings reset, app-data clear, commit, or release was made.

After the earlier GFX-001 missing-handle gate, the non-Pro showed a distinct
SageMC failure: the right pane had black areas, duplicated/misplaced glyphs,
and repeated image fragments. Navigation did not repair it. A full Android
client reconnect restored complete text/artwork on stock `.175` without a
server restart, plugin selection, settings reset, or `Sage.jar` change. The
Client Extension DVD override for that UI was blank, so do not attribute the
observed rendering directly to the server plugin.

The Android OpenGL renderer now treats a *second* `onSurfaceCreated` while a
MiniClient connection is live as invalidating cached GL texture/FBO names.
It schedules the existing fresh-Activity/client handoff on the UI thread,
preserving the stock watch state rather than sending user STOP. A one-minute
process cooldown prevents a context-loss loop. A debug-build-only,
exact-server-guarded `gfx_context_recreated` trigger exercises this path;
it is not a release-client protocol command. The updated APK built and was
installed on non-Pro `.25` with settings preserved. All 23 focused connection
source-contract tests passed. On stock `.175`, the guarded trigger logged
the recovery and a new MiniClient connection; `My TV` then showed complete
SageMC text/artwork. An authored DVD root/title plus debug-only GFX-read
fault, Stop/Stop/Home, and `My TV` also returned clean artwork/text.
Screenshots: `artifacts/firetv/20261004-211412_sagemc-current-render-20261004.png`
(observed corruption), `20261004-220544_gfx-trigger-mytv-clean.png`
(guarded recovery), and `20261004-221338_gfx-dvd-poststop-mytv.png`
(DVD/GFX/Stop/Home), under this project.

The guarded context-recreation trigger proves that recovery path, not that
EGL loss caused the observed corruption. The later re-inspection and
interrupted-command correction above supersede the earlier claim that the
DVD/GFX sequence did not reproduce the corruption.

## GFX-001 SageMC image recovery (2026-10-04)

SageMC artwork was intact before the stock `.175` generated-DVD/GFX tests, but
one DVD Stop/Home sequence left image-backed menu elements missing. Android
logcat repeatedly reported `Failed to Render Texture` because the server drew
handles such as `-54` that the client `ImageCache` no longer held. A fresh
client connection restored the menu without changing SageTV or app settings.
The stock MiniClient renderer already accepts image-unload replies by clearing
its native-image pointer; a subsequent repaint reloads that image. The client
now skips the missing draw, reports each lost handle at most once per two
seconds, and coalesces a full repaint after the frame at most twice per second.
The tracked handle set is bounded and resets on successful image load or cache
cleanup. No new server event, plugin feature, or `Sage.jar` change is needed.

The debug APK built successfully and the three focused policy JUnit tests
passed. On non-Pro `.25` against stock `.175`, generated DVD Watch/Select,
Stop/Stop/Home preserved full SageMC artwork and text. A separate DVD test
closed only the GFX read socket through the debug-only, exact-server-guarded
receiver, then Stop/Stop/Home again returned to complete artwork/text. The
sampled log had no further texture-null errors. Evidence screenshots are in
`artifacts/temp/vce-physical-20261004/gfx-start.png`, `gfx-after-stop.png`,
and `gfx-after-fault.png` under the workspace, outside the project. The DVD
reader-position and actual transient type-5 rejection gates remain DVD-001;
this UI fix must not be taken as passing those distinct gates. No commit or
release was made for this checkpoint.

## MIMFIX-003 caption-after-seek visual resolution (2026-10-03)

The equal-duration generated 90-second CEA-608 A/B fixtures were exercised on
non-Pro Fire TV `.25` against stock `.175`/Pull, Vibe `.232`/MIM Direct, and
stock Windows `.185`/MIM Direct. The 2-second-cue fixture now shows complete,
legible STV-rendered caption rows after FF on all three paths. The decisive
Linux Direct screenshot is
`artifacts/firetv/20261004-025227_caption-media3-fixed-legacy-callback-settled.png`:
PTS 30/32/34 at video PTS 35.9, without an Android-local overlay. Windows
Direct shows the same rows in
`artifacts/firetv/20261004-025741_caption-media3-fixed-legacy-callback-settled.png`.
The fast 0.5-second fixture also shows correctly spelled text after seek on
`.175`, `.185`, and `.232`; individual stills can land between short cues, so
it remains a packet/cadence stress source rather than the sustained visual
oracle. These are authored, copyright-free fixtures, not a real broadcast.

On `.232`, the FFmpeg plugin's loopback caption tap originally produced
missing CEA pairs, while the authored elementary stream and remux were
complete. The default Linux UDP receive queue was ~208 KiB; a test-only
plugin class overlay requesting 4 MiB before bind, plus a decode-order
cursor correction, delivered complete raw pairs and legible slow-cue text.
The queue-overflow mechanism is strongly supported by before/after raw tap
evidence, but no kernel drop counter was captured. The client removes an
ineffective 350 ms Fixed-caption delay and corrects the bridge's flush lock
order. The caption harness records settled packet PTS and player-clock values
separately from its event-225 wire gate. The same client build passed stock
Windows fast and slow Direct captions after FF. The Android build, 20 focused
Python tests, and targeted bridge/Fixed-side-channel/Direct-clock JUnit tests
pass; FFmpeg plugin tests pass separately. No full unrelated matrix was rerun.

All 108 Android settings and device stay-awake values were restored after
each physical run. The exact generated imports/files were removed and the
libraries rescanned on all three servers. `.232`'s outdated Core MCP bridge
was updated to tested 0.1.4 to use the stock `RemoveLibraryImportPath` API for
cleanup; its prior JAR is recoverable under a non-`.jar` suffix. `.232` retains
the test-only FFmpeg caption-class overlay and a recoverable original JAR.
Stock `.175` and Windows `.185` Sage.jar/plugin binaries were not changed.
No commit, GitHub release, or plugin publication was made. The broader
MIMFIX-003 legacy/client/lifecycle matrix remains open.

## MIMFIX-003 Windows owned seek/pause follow-up (2026-10-03)

On unmodified stock Windows `.185` and non-Pro `.25`, the generated 90-second
2-second-dwell MPEG-2/AC-3/CEA fixture was staged through the stock Core MCP
import API. Media3 Fixed/MIM Direct Transcode kept the HTTP stream owned and
the caption side channel active. An STV-authoritative Off/CC1/CC2/Off/CC1
cycle and two FF/REW commands delivered event-225 updates; the two seeks
reported A/V recovery in 3.282 and 3.535 seconds. The post-seek screenshot
`artifacts/firetv/20261003-222247_caption-media3-fixed-legacy-callback.png`
shows caption text, but its rolled-up PTS rows are malformed. This is a visual
quality issue to isolate with the authored 608 generator and stock decoder;
do not equate wire recovery with correct rendered text.

The first broader session resumed near the end of the 90-second fixture, so
its FF reached EOF and made the subsequent pause observation invalid. A repeat
started with an explicit server-side `--start-ms 0` and passed owned HTTP A/V,
FF/REW, and pause/play. The session harness now rejects `afterState=5` as an
end-of-media false positive; 38 focused automation tests pass. A third,
pause-only physical run using that revised harness proved `beforeState=2`,
`afterState=2`, `outputHealthy=true`, advancing audio and video, and 3.041 s
recovery. Passing the
Windows path as `C:/ProgramData/...` resolves and starts through Core MCP,
whereas backslashes passed through the Windows-to-WSL CLI were rejected. The
server and `Sage.jar` need no path fix for this boundary.

After the gate, the temporary Windows import and exact hash-verified
112,483,408-byte file were removed and the stock library rescanned. Windows
`cc_debug=false`, SageTV64 running, stock `Sage.jar`, and the previously
working FFmpeg JAR were verified. Android restored all 108 preferences and
device sleep settings. Direct deletion of the local generated fixture was
blocked by command policy; its exact hash-verified copy was moved to
`C:/TMP_SAGETV_DOCKER/artifacts/cleanup-quarantine/mimfix003-cea-dwell-2s.ts`
and remains recoverable. No commit or release was made for this checkpoint.

## MIMFIX-003 caption visual control (2026-10-03)

The earlier visual failure was reproduced with the 0.5-second-cadence
generated CEA fixture on both stock `.175`/Media3 Pull and stock Windows
`.185`/MIM Direct Transcode, despite continuous event-225 traffic. A real
PBS broadcast recording on stock `.175` then **visibly rendered CC1** on the
same non-Pro `.25`, Media3 Pull, STV-authoritative callback path; CC2 and Off
were visually clear. This rules out a general STV/event-225 display failure.

For a controlled fixture alternative, `generate_a53_seek_fixture.py` produced
a separate 90-second, copyright-free MPEG-2/AC-3/CEA file using
`--caption-interval 2.0`. The Vibe FFmpeg output was hash-verified and
temporarily imported on unmodified stock Windows `.185` through Core MCP.
Media3 Fixed/MIM Direct Transcode with deinterlacing Off and an active caption
side channel visibly passed CC1, Off, then CC1 again. In the first CC1 capture,
the STV drew three timestamped caption rows; the final CC1 capture drew two.
The Android-local cue remained empty, so this was the stock STV renderer, not
an overlapping local overlay. The 0.5-second fixture remains suitable for
packet/seek stress but is **not** evidence that normal stock STV captions fail;
its near-continuous 608 row updates leave little stable display dwell. This
is a strong fixture-cadence inference, not yet a same-duration single-variable
proof. Retained private screenshots are
`artifacts/firetv/20261003-220805_caption-media3-fixed-stv-2-cc1.png`,
`20261003-220823_caption-media3-fixed-stv-4-off.png`, and
`20261003-220832_caption-media3-fixed-stv-5-cc1.png`. The real-broadcast
control is `20261003-215516_caption-media3-pull-stv-2-cc1.png` and must not
be used in a public report without permission.

The caption harness now exposes a temporary `--fixed-caption-side-channel`
switch for deterministic Fixed testing. Its 20 focused caption tests pass.
All 108 saved Android settings and sleep values were restored. The generated
Windows import and its 112,483,408-byte test file were removed after exact
path/hash verification and a library rescan; the local generated copy was
removed and can be recreated with the command in
`docs/PLAYBACK_DIAGNOSTICS.md`. Windows `cc_debug` is back to `false`; stock
`Sage.jar` and the known-working FFmpeg plugin JAR remained unchanged.
MIMFIX-003 is still open for same-fixture owned seek/pause stability and the
remaining stock/legacy/cross-player rows. Windows exact-path Watch through
the Windows-to-WSL wrapper returned HTTP 400 for the drive-letter path even
though Core MCP resolved the same path directly; MediaFile-ID Watch (`20737`)
passed. Resolve that automation path boundary separately, without changing
the working stock Core or mistaking it for a media-playback failure.

## MIMFIX-003 Windows/non-Pro commissioning checkpoint (2026-10-03)

At the user's request, the remaining stock-Core Windows `.185` / non-Pro `.25`
gate was brought forward. SSH was enabled, and the approved guarded deployment
installed the unreleased stock-compatible Core MCP 0.1.4 JAR. The desktop
SageTV processes that had locked the prior attempt were already absent; only
`SageTV64` was restarted. The stock `Sage.jar` stayed byte-identical. ADB
connected through `dev.cmd`, and the USB HDMI adapter showed the non-Pro at
1920x1080. The Android harness's exact-path reply budget was corrected.

The `.185` database still indexed a nonexistent `V:` drive. An original,
hash-verified generated MPEG-2/AC-3/CEA fixture was copied to a temporary
local Windows directory, registered and scanned through stock SageTV APIs,
then played by exact path. Media3 Fixed / MIM Direct Transcode with
deinterlacing Off proved plugin-owned HTTP transport and advancing A/V. A
focused FF/REW attempt failed once and passed on repetition, so seek stability
is not closed. The caption side channel was enabled, attached, and active:
the later packet counters recorded 1,807 CEA packets, and the stock server
received more than 2,000 standard event-225 callbacks. The earlier generic
session gate's zero Android-local cues was not a caption transport failure;
STV callback mode intentionally detaches the Android overlay. Explicit Android
CC1 visibly rendered the generated PTS text. However, two stock-Windows STV
CC1 screenshots after 10-second holds showed no caption text, despite the
Core MCP API reporting CC1 and continuous callback bytes. This is a **failed
visual STV caption gate**, not a pass inferred from wire counts. An experimental
STV-only renderer suppression was reverted because it would hide the working
local fallback; the settings-preserving non-Pro debug APK is back at the
known-good SHA-256 `5b6b8bd97417fea75cd7c595b4d393499a8497d0a545c58f947f7a14121958ae`.
The dedicated caption harness now labels event-225 checks as transport-only
and retains screenshots for a separate visual review. FF and REW recovered
event-225 output in 2,727 and 2,737 ms in the extended run; this does not
close the broader owned-seek stability row. The session test has an explicit
`--fixed-caption-side-channel auto|on|off` override and enables it automatically
when a Direct caption gate requests captions. Its 38 focused automation tests
pass.

A diagnostic FFmpeg plugin JAR with read-only caption packet counters passed
local Java tests but changed Direct startup behavior on `.185`. It was rolled
back to the known-working installed JAR; the diagnostic copy has a non-`.jar`
suffix and cannot load. A final strict Direct-owned A/V smoke passed after the
rollback. The temporary import was removed through Core MCP, its verified
duplicate fixture/directory was deleted (recoverable by copying the preserved
original fixture again), and the library was rescanned. The `.185` stock
`Sage.jar` and known-working FFmpeg plugin hashes remain unchanged. All
108 checkpointed client settings and Android stay-awake values were restored.
MIMFIX-003 remains open for Windows captions/seek stability and the remaining
plugin-state, codec, lifecycle, and legacy-client/extender rows. Do not rerun
already completed unrelated Linux or audio matrices.

## AUDIO-005/006 closure (2026-10-03)

Both audio tasks are closed for the current Pro `.29` / unmodified stock `.175`
build. The C920 original TV/surround, direct-HDMI PCM A/B, PBS speech, authored
pulse, dual-audio track, PMT/format, live replacement, seek, and pause gates
are documented in `docs/AV_SYNC_PHYSICAL_GATE.md`. A final focused
`mcp-lifecycle-test --encoded-offset-ms -400` passed direct Media3, direct
legacy Exo, GSY Media3, and GSY legacy Exo. Each retained the applied encoded
clock path across HOME/return, user pause, second HOME/return, explicit PLAY,
and teardown, with all 234 saved settings and Android sleep values restored.
The opt-in encoded setting remains off by default; IJK remains unsupported.
The user requested closure before MIMFIX-003, so a later shared A/V change
requires only affected-row revalidation under that compatibility task.

## Latest Pro webcam gate (2026-10-03)

With the Pro on the original TV/surround route and stock `.175`, a direct
1920x1080/30 C920 video/microphone capture proved the encoded-offset response
near both slider ends: `-3750 ms` requested measured `-3777 ms` relative to a
nearby zero baseline, and `+3750 ms` measured `+3719 ms`. Each passed the
four-corner framing gate. Both exact `-4000/+4000 ms` endpoints were accepted
and visibly displayed; exact multiples of the fixture's two-second click
period cannot independently prove their absolute physical displacement.
Reset to zero returned within one 30 fps frame of the first zero baseline;
the retry's overexposed top-left mark made it diagnostic-only, while an earlier
four-corner zero-reset row passed. The user's `-400 ms` encoded setting and
Android sleep settings were restored, and playback was exited. Close an open
calibration dialog before setting a new initial offset: that dialog does not
inherit a changed player value while open.

The capture helper already resets C920 Zoom/Pan/Tilt before and after FFmpeg
opens its DirectShow graph. Judge settled frames, not the first second. The
framing analyzer now skips the transient crop and prefers warm authored
corners over neutral bezel glare; the older truly cropped recording still
fails. `docs/AV_SYNC_PHYSICAL_GATE.md` has the full measurements and limits.
The focused cross-player lifecycle acceptance subsequently passed at revision
113, closing AUDIO-005 and AUDIO-006 on the current build.

## Reproducible physical A/V synchronization gate (updated 2026-10-03)

The embedded Media3 calibration asset and the stock-server PBS/OTA-profile
fixture now share the same authored impact/click clock. Both use a
lower-luminance ring, smooth frame-by-frame motion, and a 200 ms post-impact
hold. The embedded 1280x720 H.264/AC-3 asset is now 60 seconds long so the
complete `-4.000..+4.000 s` slider can be exercised without crossing its
repeat boundary; the server fixture is
1920x1080 top-field-first MPEG-2 at 30000/1001 with stereo 48 kHz AC-3 and a
7 Mbit/s transport mux. Stock `.175` holds the current generated file at
`/var/media/OpenSageTV_Vibe_Tests/OpenSageTV-Vibe-PBS-1080i-MPEG2-AC3-AVSync-v2.ts`
with SHA-256 `3c81a7447650e8fdc719c9d04d258131db0f1c2496401d74e249c2d5294b8391`.

`capture_av_sync_webcam.py` records the directly attached C920 video and mic
through one Vibe FFmpeg DirectShow graph and Matroska clock; `--video-only` is explicitly a clarity
preflight and cannot close an audio gate. `analyze_av_sync_webcam.py` removes
the static fixture background, locates impact holds, detects the 1 kHz clicks,
and reports signed audio-minus-video milliseconds. The expected selected
offset is supplied for values beyond half a second. Exact multiples of the
two-second event period still require the selected offset and player evidence
because identical impacts alone cannot identify an event number. Generator
controls measured 6.166 ms (embedded zero),
4.716 ms (server zero), +408.5 ms (authored +400), -393.0 ms (authored -400),
and +4009.5 ms (authored +4000).

The debug MCP surface exposes `dev_show_av_sync_test`, and `firetv.toml` has a
mode-controlled `pbs_av_sync` exact server-path fixture. Direct C920 video and
microphone capture now passes at 1280x720/30 in one FFmpeg DirectShow graph.
FFmpeg's DirectShow graph was reapplying stale Zoom 144, Pan 1, and Tilt -10
controls after the original pre-open reset. The capture helper now resets those
controls again after graph open. Zoom 100/Pan 0/Tilt 0 records the complete TV,
and all four authored registration corners pass the primary framing gate.

On Pro `.29` and stock `.175`, direct Media3 Pull measured `-416.667 ms` for a
requested `-400 ms` and `+410.000 ms` for `+400 ms`; pause/resume retained
`+389.333 ms`, and an exact seek retained `+382.667 ms`. GSY Media3 Pull
retained `+430.000 ms`. Direct legacy Exo Pull produced an endpoint-to-endpoint
slope of 1.016 across `-400/+400 ms`, and GSY legacy Exo Pull measured
`-389.333 ms` for `-400 ms`. HOME stopped the audible click sequence at the
transition. The embedded encoded test measured `-370 ms`, `+410 ms`, and
`+4034 ms` relative to its matched route baselines; decoded PCM zero was stable.
Legacy Exo Dynamic negotiated real SageTV Push and truthfully deferred the live
offset rebuild (`passthrough_offset_push_deferred`); the Pull implementation is
the validated live-adjustment path.

Complete-TV four-corner framing now passes. These cases concern the Pro's actual HDMI audio device; a matched
non-Pro zero-offset row is not required. AudioFlinger showed a live DIRECT AC-3
thread on the Pro, so `FORCE_NONE` and `mHdmiSystemAudioSupported=false` do not
prove passthrough is absent. A later diagnostic opened while the main player's
audio-output rebuild was still pending and produced
`ERROR_CODE_AUDIO_TRACK_INIT_FAILED`, then a visible recovery-limit error.
Both Media3 and legacy Exo now carry diagnostic audio suspension across player
replacement and track selection, and the MCP diagnostic normally waits for the
requested output to settle. An explicit immediate-open stress gate passed on
Pro `.29` / stock `.175`: `diagnostic_audio_suspended` preceded
`audio_output_live_rebuild`, the new diagnostic log had no AudioTrack-init
failure, and playback reached normal EOS with `audioOutputErrorCount=0` and
`health_errorState=false`. All 234 saved settings and Android stay-awake values
were restored. A repeated synchronized receiver measurement has now passed
on the user-confirmed original TV/surround route.

**AUDIO-001 is complete.** Centered C920 captures on stock `.175` measured
direct Media3, direct legacy Exo, GSY Media3, and GSY legacy Exo with encoded
`0/-400/+400 ms`; all passed the four-corner physical gate. Direct Media3
decoded PCM at zero and a live encoded zero reset passed too. On the real
PBS NewsHour 23-minute speaking interval, source-matched speech showed the
expected reduction as encoded offset moved from zero to -400/-650 ms, while
decoded PCM also retained route delay. The source TS has primary AC-3 PTS
`1380.000000 s` and nearby MPEG-2 PTS `1379.995833 s`, not a 500 ms source
gap; live player snapshots at the PBS interval and authored fixture reported
zero audio underruns, output errors, and error state. Do not introduce a
model-wide correction. The alternate direct-HDMI PCM A/B is now complete:
the full-raster authored fixture measured -91.7 ms on HDMI capture versus
+628.0 ms on the original TV/surround webcam path; PBS speech at 23 minutes
measured -179.4 ms versus +730 ms respectively. These are route-specific
observations, not proof that the TV/AVR alone accounts for the difference;
the HDMI sink/EDID and capture-card timing also changed. AUDIO-005 retains
only the final post-MIMFIX-003 lifecycle matrix; AUDIO-006 retains its
full-range/end-state physical gate. Private captures remain local; see
`docs/AV_SYNC_PHYSICAL_GATE.md` for methods and measured tables.

Supporting lifecycle evidence is now complete for format and live-source
replacement. Direct Media3, direct legacy Exo, GSY Media3, and GSY legacy Exo
each passed the generated `h264-pmt-audio-track-switch.ts` transition through
stock `.175`; a focused matrix run now terminates after the requested row and
does not append unrelated codec cases. The same four backends each passed a
real `2.1 -> 5.1` stock-server live channel/source transition with advancing
hardware audio/video, visible full-screen playback, no crash signature, and
all 234 settings restored. These rows prove lifecycle stability but cannot
replace the missing original encoded receiver/ARC measurement.

Selectable-audio lifecycle is also complete as supporting evidence. The new
debug-only `dev_set_audio_track` MCP control calls the existing active-player
API and never changes SageTV Core or the production wire protocol.
`mcp-audio-track-test` used the commissioned dual-AC-3 seek fixture to switch
5.1 -> stereo -> 5.1 under encoded `-400 ms` on direct Media3, direct legacy
Exo, GSY Media3, and GSY legacy Exo; every row retained advancing A/V and all
234 settings were restored. The Media3 selector now replaces an earlier
same-type override atomically, preventing a post-output-rebuild selection from
snapping back to the restored/default track. The mixed UK Breakfast AC-3/
MPEG-L2 pair additionally passed both directions in decoded mode through the
Media3 FFmpeg audio decoder with the same offset. Use dual AC-3 for the encoded
offset gate so codec fallback is not confused with passthrough timing.

The final 2026-10-03 camera recheck found that the camera was already positioned
to see the complete TV. The apparent crop was software state applied when the
DirectShow graph opened. A verified post-open reset restores Zoom 100, Pan 0,
and Tilt 0 on every capture. At 1920x1080/30, all four registration corners are
visible; the analyzer accepts yellow that camera exposure clips to neutral
white only inside the expected L-shaped edge masks. A zero-offset capture then
measured a stable `+611.333 ms` route baseline. Changing the same open encoded
dialog to `-400 ms` measured `+251.333 ms`, a `-360 ms` corrected effect and
`40 ms` residual. A reusable `mcp-av-sync-screen` command opens the calibration
surface through MCP without menu coordinates and can set the active diagnostic
output/offset. The earlier cropped endpoint rows remain diagnostic history.
The output route reports `mHdmiSystemAudioSupported=false` and `FORCE_NONE`,
but AudioFlinger separately confirms the active DIRECT AC-3 output. Those
flags must not be used as a proxy for passthrough. The remaining gate is on
the Pro HDMI path, including an error-free calibration-dialog open/close;
non-Pro ADB authorization is unrelated to this audio closure.

The same work found a stock DVD test-control race, not a decoder regression.
ALADDIN's first public `Seek(long)` can be accepted while MiniDVDPlayer is
replacing its startup title and then be discarded without an STC anchor. The
MCP gate now observes each attempt for a bounded interval and retries the same
public server seek at most three times when no STC is emitted. On Pro `.29`
against unmodified `.175`, the rerun landed at `481848 ms`, sustained hardware
MPEG-2/AC-3 output at `0.991x`, and passed harness-owned Stop/teardown with
Unified graphics enabled. The local C920 ALADDIN capture is private supporting
evidence only and must not be published. A subsequent debug-only forced GFX
socket fault on this same Pro/stock-server path accepted type-5 immediately,
reconnected media, and resumed A/V without a player error, but the DVD
position fell from about `512790 ms` to `14629 ms`. Stock Core's DVD reload
captures the old position yet skips `player.seek(...)` when its reloaded DVD
looks like an initial load. DVD-001 therefore remains open for stock-compatible
position preservation and the still-unproven transient type-5 rejection retry;
do not treat the successful handshake as a completed reconnect gate.

On 2026-10-04 the user restricted further DVD testing to non-Pro `.25`.
That device reproduced the same stock `.175` position reset: ALADDIN was
positioned at `481848 ms` with sustained A/V, then a debug-only graphics-socket
fault reconnected but left its timeline at `37378 ms` in the first post-fault
snapshot. Through the already-installed stock-compatible Core MCP plugin,
public `Seek(long)` was accepted. The first request did not emit a new DVD STC;
a second bounded request did, and the client reached `494745 ms` with video
and audio output advancing. Evidence begins at
`artifacts/firetv/dvd001-nonpro-baseline.json`; the manual fault and API
responses were observed in the test session. Playback was stopped, SageMC's
Stop popup dismissed, and the non-Pro's pre-existing keep-awake values were
restored. This validates the API *remedy*, not automatic recovery or a genuine
transient type-5 rejection; DVD-001 remains open. The Android client has no
existing authenticated stock-Core API channel for a production seek, and a
local MiniPlayer seek cannot reposition the server-owned DVD reader. Resolve
that stock-compatible automatic trigger without adding a private MiniClient
event or claiming the test-only manual seek is a fix.

The user physically tested **Restart audio output** on Pro and reports that
it works. SEEK-001's corresponding sub-gate is closed at checklist revision
115, paired with the earlier automated proof that passthrough, selected AC-3
stream, `-400 ms` offset, and server playback position survive a healthy live
rebuild. The final visible skip/Comskip acceptance and non-Pro reference remain
open. The scoped Pro stay-awake settings were restored after the DVD test.

## Bounded automatic Push-stall diagnostics (2026-10-02)

DIAG-001 adds a default-on switch under the main **Diagnostics Settings**
screen for release-build evidence when an already-playing ordinary Push stream
buffers for at least 1.5 seconds. The incident sampler exists only during that
bounded failure window, runs for no more than 30 seconds plus a three-second
recovery tail, retains at most 140 numeric/state samples and four incident
files, and persists on one background executor. Disabling the setting cancels
an active sample and prevents a file from being finalized.

The JSONL evidence contains no media payload, path/URI, server address,
credentials, or client identity. It correlates datasource reads/waits, Push
arrival/completion and blocked-write time, ring occupancy/free space, player
position/buffer/state, selected decoders, and connection generation/reconnect
count. Manual ZIP and Always-mode exports include the same bounded files. The
main diagnostics screen also consolidates the existing file-log, log-level,
unmapped-key, aspect, log-share, bundle-export, and independent diagnostics-SMB
controls without changing their stored keys or values.

The focused Core telemetry tests, Android compilation, 18 diagnostic/settings
tests, strict validation, and clean 60-task APK build pass. On stock `.175` /
non-Pro `.25`, an enabled fixed-Push run captured a real 1.892-second rebuffer
and its recovery tail while A/V continued and the crash check remained clean.
The same playback with capture disabled produced no additional incident file;
all 108 saved settings and the original enabled value were restored. The
recorder itself does not recover, throttle, or alter Push playback. A future
occurrence of the intermittent longer Pro stall can now be diagnosed from an
ordinary exported bundle without a special build.

## v0.5.100 publication (2026-10-01)

Commit `ff2549c` is published as v0.5.100 with grouped bullet-form release
notes and all five required assets. The release packages the bounded stock-
Push post-Comskip recovery, Fire OS stale long-press containment, manual app-
owned audio-output restart, and persistent MCP ADB authorization. The affected
source/Core tests, strict validation, 1,487-file manifest, physical stock
`.175` / non-Pro Push gate, settings-preserving Pro installation, clean
60-task APK build, and strict APK inspection pass. GitHub repository checks
and Pages deployment also pass; the release tag targets the tested commit,
the latest-release API returns v0.5.100, and the permanent Pages downloader
returns HTTP 200.

All five public assets were downloaded again and match their local SHA-256:

- APK: `04276b8df011a89169539d50d815fb4b45092166c093cc254ff48b1e8c23eea7`
- source ZIP: `63626a321a9081c620cec323400e873e3f92ab4e4bdb69f0dcf1dbdddc82fd89`
- GitHub review ZIP: `b250e0cfd5a671228caa388990bfc681e12b6b6508eb0a522c761cca26d2e466`
- release manifest: `3fb306c60bc6a2ace6c011ea024034334029c1a233253afa61895b855e92ab3a`
- SHA-256 list: `2d0962460659bbf94e6260b5542a3a92c7a28a0a16b6ead3787f2f5a23f4c2f0`

Final visible Pro Comskip landing, fresh FF/RW input, and manual audio-reset
acceptance remain explicitly open under SEEK-001; publication does not claim
those user-visible checks as complete.

## Manual app-owned audio reset (2026-10-01)

The live Audio settings menu now includes **Restart audio output** when the
active backend is Media3, legacy Exo, or a GSY delegate backed by either one.
The action uses the existing bounded live-output rebuild to release the player
and encoded/PCM Android `AudioTrack`, retain the current datasource, recreate
the player, restore the selected audio stream, and resume. Session passthrough
policy and audio offset remain unchanged; saved device defaults are not
modified.

This is the strongest safe reset available to a normal Android application.
It cannot restart privileged Fire OS AudioFlinger/HAL services or power-cycle
the HDMI receiver. Failure to clear a fault therefore identifies a lower-layer
route problem that still requires a Fire OS audio-mode toggle or device
restart. The 133 affected tests and clean 60-task APK build pass. APK SHA-256
is `f8f5e4f3d76ba185b992bf88902f1bc293d514ea27c1321a9c3405255d22943f`;
it was installed on Pro `.29` without clearing settings.

## Fire OS stale long-press containment (2026-10-01)

Pro `.29` exposed a second input defect while accepting SEEK-001: after one
long-Right commercial skip, later Left/Right presses could continue to send
the long-press action instead of their configured FF/RW actions. The key
processor previously stored long-press state globally and assumed every
physical gesture delivered ACTION_UP. Fire OS can omit or delay that release
while playback is rebuilding after a seek.

`KeyMapProcessor` now binds hold state to the active key code and Android
`downTime`. A fresh key gesture resets an abandoned hold before command
mapping, and a delayed release from an older key cannot clear a newer active
gesture. This does not change short/long mappings, remote timing, or the
server-owned Comskip target. The affected 91 tests pass, and this fix is
included in the newer manual-audio-reset APK above. Visible user acceptance
remains open under SEEK-001.

The same Pro snapshot showed encoded AC-3 passthrough with the previously
saved `-400 ms` passthrough offset actively applied. No
`post_seek_push_recovery_started` event was present, so the new automatic
second reprepare did not run in that observed session. If recovery does run,
the existing extractor retains the same atomic passthrough-offset controller
across `setMediaSource(...)/prepare()`, so the configured value continues to
apply to the replacement epoch; an output receiver can still exhibit a short
transient while its encoded queue relocks.

## One-shot post-Comskip Push recovery (2026-10-01)

The open SEEK-001 work now includes a shared, device-independent recovery path
for the reported long-Right/Comskip stall. The Android key mapper only arms the
active player; SageTV still owns the Comskip command and destination. Recovery
cannot become eligible until the stock server subsequently sends FLUSH and the
first non-empty payload of its replacement Push epoch. Media3, legacy Exo, IJK,
and their GSY delegates then observe first-frame and buffering callbacks. A
stalled local reader may be flushed/re-prepared once, but the client never
sends a second server seek. Pull, SMB Direct, plugin-owned MIM Direct, DVD Push,
and external/system-player ownership remain excluded.

The first physical Fixed gate exposed that stock transcoding can report a
valid mux timestamp of zero. `MediaCmd` now publishes the first non-empty
post-FLUSH payload as the epoch confirmation without treating zero as an
absolute timeline anchor; positive timestamps retain the existing calibration
behavior. This keeps the recovery available on an unmodified stock server.

Six focused controller tests plus a zero-mux Push-epoch protocol test, 576
repository tests, 104 MCP tests, Core JUnit, project validation, and a clean
60-task APK build pass. On non-Pro `.25`
against stock `.175`, `PBS News Hour` ran through Media3 Fixed/Push with
hardware video and advancing audio. A real Android long-Right followed by the
stock `Seek(long)` control produced `post_seek_push_recovery_armed`,
`post_seek_push_server_flush`, `post_seek_push_server_anchor` with mux time
zero, `first_video_frame`, and `post_seek_push_recovery_healthy`; it did not
emit `post_seek_push_recovery_started`. The test restored all 107 client
settings. APK SHA-256 is
`4c57abffecb9feb25638d8f56a7f1c9d212b92f15b20975b77d50af5280398a7`.
That exact final APK repeated the stock `.175` physical gate and was installed
in place on Pro `.29` as version `0.5.99-DEV-DEBUG` without clearing its data.
Final visible Pro Comskip destination/landing acceptance remains open under
SEEK-001.

## Persistent MCP ADB authorization (2026-10-01)

`adb_connect` now establishes its persistent device shell, writes
`settings put global adb_allowed_connection_time 0`, and requires a matching
readback before reporting success. The returned `adbAuthorization` object makes
the setting, prior/current value, scope, and non-expiring state visible to every
physical-test caller. This changes only the lifetime of a key the user has
already approved; it cannot bypass the initial Android/Fire OS authorization
dialog. A rejected or ignored setting stops the half-initialized shell and
fails visibly.

The focused 55-test ADB suite passes. Real MCP stdio calls on non-Pro `.25`
and Pro `.29` both returned `currentValue=0`, `nonExpiring=true`, and one live
persistent shell. No APK or playback setting changed; this is host/MCP tooling.

## v0.5.99 publication (2026-09-30)

Commits `14eef99` and `fc9aacb` are published as v0.5.99. Repository checks
and Pages deployment passed; the release tag targets the tested source commit,
the latest-release API returns v0.5.99, and the permanent Pages downloader
returns HTTP 200. All five public assets were downloaded again and matched
their GitHub SHA-256 digests. The versioned APK is
`64ff1be013e9ded1a1a5ab7c9f0c945a2205888ab9fbe2c0ed0054f6116f5af8`,
the exact source archive is
`bdad5462da339e554d301df4d43dcd0dd1f2797b5b5bfc13bee284e73ce2ba24`,
and the review bundle is
`0ec955547175dbd4ada2a6aa85be36b0332e1cacd17cf0c5905684aed7b7ed35`.

The evidence-backed diagnosis, correction, stock `.175` physical gates, and
release link were posted to issue #3 at
`https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/issues/3#issuecomment-5915800759`.
The issue remains open for reporter confirmation as requested.

## v0.5.99 stock-server growing Pull correction (2026-09-30)

The diagnostic bundle attached to issue #3 after v0.5.98 isolated a second,
stock-only form of the startup failure. An ambiguous legacy `stv://` Pull source
still called `classifyGrowthBeforePlayerBuild()` on Android's main thread. The
temporary MediaServer connection raised `NetworkOnMainThreadException`; the
legacy datasource converted that exception into a zero-size result, so the
growth policy resolved the active recording as completed. Media3 then received
the roughly 1.2 MiB opening snapshot as the final content length and exhausted
it after only a few seconds.

The prebuild path now performs no network I/O. Explicit Vibe active/completed
metadata remains authoritative, while a legacy SageTV candidate only prepares
the builder-time timeout policy. The retained Media3 datasource performs the
bounded size-growth classification from its real loader-thread `open()` and
then reports unknown length only when the file actually grows. A completed
recording still reports its finite length and remains seekable.

Focused source and Java policy tests pass, as does the clean APK build. On
non-Pro `.25` against unmodified stock `.175`, the active Live TV Pull gate
advanced video/audio in stable fullscreen. The completed-file control reported
a finite 899,959 ms duration and passed FF/REW recovery with continued hardware
MPEG-2 video and AC-3 audio. Both physical gates restored all 103 settings and
reported no player error or crash. Publication and reporter confirmation are
recorded separately below; issue #3 remains open until affected hardware
confirms the result.

## v0.5.98 publication (2026-09-30)

Commit `5251547` is published as v0.5.98. GitHub repository and Pages checks
passed; the public APK, source archive, review bundle, release manifest, and
hash file match the local SHA-256 values. The latest-release API returns
v0.5.98, its tag targets the tested commit, and the permanent Pages downloader
returns HTTP 200. The reproduction, cause, fix, and validation were posted to
issue #3 at
`https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/issues/3#issuecomment-5911726108`.
The issue remains open for reporter confirmation as requested.

## v0.5.98 in-progress recording recovery (2026-09-30)

Issue #3 was reproduced on non-Pro `.25` against Vibe server `.232` with the
v0.5.97 client. MIM Direct session startup exhausted its bounded playlist wait,
the original-source Pull fallback then classified growth on Android's UI
thread, and a concurrent connection replacement cleared the mutable datasource
before Media3's factory consumed it. The resulting
`NetworkOnMainThreadException`, null factory result, and fatal
`setupPlayer must create a datasource` returned the client to its server UI.

The correction trusts the already-authoritative active/completed metadata
without a UI-thread network probe, captures the selected datasource for the
current Media3 setup generation, and routes a synchronous missing-source
fallback through the existing one-shot stock-Fixed reconnect. The behavior is
bounded to pre-first-frame Direct recovery and does not change the saved
transport preference or ordinary Pull setup. Per-read stable references also
prevent the retiring Media3 loader from dereferencing a datasource or command
stream that concurrent teardown has just cleared. Focused automated and
physical gate results are recorded before publication below.

The final candidate passed three consecutive Direct Transcode starts before
the teardown hardening and one after it, plus matched ordinary-Pull controls.
Every run used Media3 hardware decoding on non-Pro `.25` against `.232`,
produced advancing video and audio on channel 2.1, reached stable fullscreen,
and restored all 103 client settings. Direct runs retained
`active_transcode`. After a clean log reset, the final Direct and Pull runs
contained no `NetworkOnMainThreadException`, missing-datasource fatal,
null-reference, app-fatal, or ANR signature. The final debug APK SHA-256 is
`86abcdd264bf3222939b4fef75f7a47d7feba19560ddc7c439dda60ff41588d2`.

## v0.5.97 release preparation (2026-09-29)

Version 0.5.97 packages the already-validated MIM Direct growing-stream client
fix described below. Release validation is intentionally impact-based: the
affected source contracts, MIM Direct client tests, MCP playback-health tests,
manifest, clean APK build, strict APK inspection, and independent source
archive gate are required; unrelated completed device/DVD matrices remain
retained evidence rather than being rerun.

## MIM Direct growing-stream checkpoint (2026-09-29)

The Android client now propagates SageTV's existing timeshifted state to the
optional MIM Direct start request and uses the plugin-returned effective seek
offset as its timeline anchor. An out-of-range growing seek therefore no longer
leaves SageTV at the impossible requested time after the owned HLS
representation is rebuilt. The existing playback trace records the clamp, and
the debug-only exact-seek receiver dispatches an owned producer restart off the
BroadcastReceiver main thread. Ordinary player seeks and stock/plugin-absent
fallback behavior are unchanged.

The focused physical gates pass on non-Pro `.25` against `.232`: Media3 Direct
Transcode produced hardware H.264 plus advancing AC-3, clamped a 24-hour seek
to playable live media and recovered, then a separate bounded run proved REW
(-29,807 ms), FF (+6,463 ms), and two 5.1/2.1 channel transitions while every
stage retained `active_transcode`. The harness restored all 103 settings and
the plugin ended with zero active sessions. The tested debug APK SHA-256 is
`78661e9f899e6cf96b46f8a30365725ff95d28c5b3599804028c9756611345ea`.
Only affected tests were run; no unrelated full matrix was repeated.

## Owned-stream DVD success-gate checkpoint (2026-09-29)

The four locally executable MIMFIX-003 owned-DVD success rows now pass on the
non-Pro Fire TV `.25` against Vibe server `.232`. Direct Copy exercised the
authored root and Languages submenu, highlight placement, activation, repeated
entry, returns, menu/title transitions, and end-of-title behavior. Main-title
controls passed STOP/restart, chapter next/previous, repeated FF/REW, exact
seek, pause/resume, and a fresh playback after clean teardown without a stale
session or incorrect timeline landing.

STV-issued DVD commands selected Spanish audio selector `48513`, English
subpicture `64`, Spanish `65`, and Spanish-off `129`; audio remained `48513`
through every subtitle selection. Each server flush/reseek recovered advancing
video and audio, while DVD sample diagnostics retained timestamp/sync evidence.
Direct Copy reported `copy` and `dvd_mim_copy_v1`. Direct Transcode reported
`full_gpu` and `dvd_mim_transcode_v1`, exposed AVC to Android hardware decode,
and completed a 30-second cadence gate at 1.009x real time with 937 additional
video outputs and 977 additional audio outputs. Every run stopped cleanly and
restored all 103 private client settings.

Evidence is retained under `artifacts/firetv/` as
`mimfix003-dvd-menu-direct-copy-20260929.json`,
`mimfix003-dvd-controls-direct-copy-20260929.json`,
`mimfix003-dvd-stop-restart-direct-copy-20260929.json`,
`mimfix003-dvd-audio-subpicture-authority-direct-copy-pass-20260929.json`, and
`mimfix003-dvd-direct-transcode-cadence-20260929.json`.

The DVD-specific failure/fallback row also passes. With the plugin unavailable
on unmodified stock `.175`, Direct Copy reported `unavailable_stock_fixed` and
native hardware MPEG-2 retained menu activation plus pause/resume. On `.232`,
a guarded DVD-only provider shim separately failed before input and after
consuming 2 MiB. Both failures set the runtime-fallback diagnostic, restored
native MPEG-2 with advancing A/V and working pause/resume, and avoided a crash,
black screen, or lost session. The original MIM executable was restored at
mode 755 and its exact SHA-256 was reverified. Failure evidence is
`mimfix003-dvd-plugin-unavailable-stock-fallback-20260929.json`,
`mimfix003-dvd-provider-start-failure-fallback-20260929.json`, and
`mimfix003-dvd-provider-runtime-failure-fallback-20260929.json` in the same
artifact directory. The broader Windows/legacy/growing/transition row remains
open. Release validation continues to rerun only affected gates unless a full
matrix is explicitly requested.

A focused follow-up on clean stock-Core Windows `.185` proved the boundary that
must remain open: the authored DVD starts through the stock-compatible Core-MCP
`Watch` path, but an old Core never queries the optional `DVD_DISC_*` contract.
The session therefore remained native DVD Push (`discTransformedTransport=false`,
hardware MPEG-2) even when Direct Transcode was requested. The no-false-pass
cadence gate rejected it at 0.168x instead of reporting plugin ownership. This
does not invalidate the already-passed Windows QSV Direct gate for ordinary
video; it proves that plugin-owned DVD transport still requires the negotiated
Core DVD contract or a future stock-compatible design. Evidence is
`mimfix003-windows-dvd-direct-transcode-20260929.json`. Client settings were
restored after the failed gate.

## v0.5.96 public release (2026-09-29)

The remaining MIMFIX-003 late-start black-screen gap is closed. If Direct
session creation fails and the original exposed Pull source also fails before
the first rendered frame, the client suppresses Direct only for the current
connection and closes the existing GFX socket through the MiniClient's native
reconnect mechanism. SageTV then renegotiates capabilities and opens ordinary
Fixed/Pull while retaining the same Activity, UI/watch session, and connection
generation. The saved Direct preference is not changed. A bounded fresh-
Activity fallback remains only for platforms where the native reconnect cannot
be requested.

The debug APK includes a release-excluded one-shot fault that forces both
failure stages. On non-Pro `.25` against `.232`, the focused physical gate
passed with `connectionGeneration=1`, reconnect activity on the GFX/media
sockets, `mimDirectSessionState=late_failure_stock_fixed_reconnect`, empty
negotiated Direct mode, `playbackSource=SAGETV_PULL`, advancing hardware video
and audio, fullscreen playback, and no process exit or crash. The harness
cleared the fault and restored all 103 private preferences. The exact-path MCP
launch verifier now ignores a transient player error only while that named
handoff is active; 18 focused playback-health tests prove the recovery case
and an unrelated-error negative control. Per the workspace release rule, only
affected gates are rerun unless a full matrix is explicitly requested or a
broad dependency change requires one with a documented reason.

The v0.5.96 release candidate was rebuilt after that physical gate. Its debug
APK SHA-256 is
`b6fb14b8262643fa5f3098d974d916a224827fa4f142df0bfa0e5e9fc5f7ecba`.
Impact-based release validation passed the 60-task APK build, 149-task AAB
build and bundletool inspection, 213 affected source-contract tests, 78
affected MCP/ADB/playback-health tests, eight changed Java policy/client test
classes, and the Core MiniDVDPlayer compile/test boundary. The unrelated full
device and legacy DVD matrices remain deferred rather than being represented
as rerun for this release.

The public v0.5.96 release contains the versioned APK, source archive, review
bundle, release manifest, and SHA-256 list with bullet-formatted release notes.
Every downloaded asset matches its local hash, current repository and Pages
workflows pass, the latest-release API returns v0.5.96, and the permanent Pages
download endpoint returns HTTP 200.

## Direct full-hardware/deinterlace checkpoint (2026-09-28)

Fixed Transcoding Settings now exposes the persistent Fixed/MIM deinterlace
baseline as `Auto`, `On`, or `Off`. The active-player Video menu exposes the
same choices as a current-session override, which survives Direct start, seek
rebind, and restart but is cleared with the playback session. With `Off`, the
plugin reported `full_gpu` using VAAPI on
Linux `.232` and QSV on stock Windows `.185`. Non-Pro Fire TV `.25` passed
owned-stream startup, MediaTek hardware AVC decode, FF/REW, pause/resume, and
crash checks against both servers. Linux also reports full-GPU VAAPI for Auto
and On; Windows Haswell Auto/On accurately retain the mixed fallback because
its QSV VPP deinterlacer rejects the surface contract.

The Linux caption gate exposed and corrected a distinct ownership race. MIM
Direct preserved the CEA track and simultaneously forwarded decoded CEA over
the Fixed side channel. In STV authority, arrival of side-channel evidence now
reapplies the server-published CC1/CC2 state and disables the local Media3 text
renderer, leaving event 225 as the only renderer. The generated fixture passed
Off/CC1/CC2/Off/CC1 cycling; debug state kept local cue text empty, CC1 was
visible, and Off was clear. Evidence is
`artifacts/firetv/20260929-025928_caption-media3-fixed-stv-1-off.png` through
`20260929-025953_caption-media3-fixed-legacy-callback.png`.

The current settings-preserving APK SHA-256 is
`ce08a5df807776859233626c9cf58fb5db6952756d5893a003192b5aceacede0`.
It was installed with settings preserved and the harness restored all 102
preferences. The persistent deinterlace selector was then physically verified
on non-Pro `.25` with `Auto (server chooses)` displayed. All 575 Android/source
tests, 99 MCP tests, Core JUnit, strict validation, the 1,483-file manifest,
and diff checks pass. `.232` ended with zero caption/Direct sessions and no MIM or
FFmpeg process. Windows `.185` AC standby was restored to ten minutes; the two
verified temporary deinterlace deployment artifacts were removed. MIMFIX-003
remains open for the DVD, growing/transition, legacy-client, and late-fallback
rows listed in `TASKS.md`.

## Stock-compatible Fixed caption and Direct transport checkpoint (2026-09-28)

MIMFIX-001 and MIMFIX-002 are complete. The optional FFmpeg Standard plugin is
discovered over its tokenless LAN-scoped API and uses opaque, bounded
reservation/session handles. Direct Copy performs no video/audio decode or
encode. Direct Transcode uses the plugin/MIM negotiated GPU, mixed, or software
fallback. Neither mode changes `Sage.jar`, and an absent or unavailable plugin
restores ordinary stock Fixed behavior.

The Direct service now publishes a bounded live playlist of MPEG-TS segments
instead of asking FFmpeg's HLS muxer to convert DVB/Teletext to WebVTT. This
preserves CEA, Teletext, DVB bitmap streams, language descriptors, and timing.
Media3 wraps only those Direct segment requests with a passive byte observer;
the established Teletext PES probe and local Teletext/DVB rendering paths
therefore receive the same source packets without continuously instrumenting
other playback modes. Playback diagnostics identify this source as
`MIM_DIRECT`.

On non-Pro Fire TV `.25` against `.232`, Direct Copy, full-GPU Direct
Transcode, CEA Off/On, Teletext CC1/CC2/Off/CC1, DVB Off/On, pause/resume,
repeated start, reconnect, teardown, and settings restoration passed. Direct
and Pull displayed the same DVB multi-region composition. The current plugin
JAR deployed to `.232` has SHA-256
`35352767f1954c49782d23646f1f38da907c8ec4adab9709ed05e16e7eb473f9`.

The cross-player portion of MIMFIX-003 is also complete. Media3, legacy Exo,
GSY Media3, and GSY legacy Exo passed both Direct modes with advancing A/V,
pause recovery, crash checks, and clean exit. IJK passed Direct Copy. Physical
Direct Transcode evidence showed IJK 0.8.8 repeatedly entering an illegal
MediaCodec state without advancing playback, so the concrete-player boundary
now rejects only that combination and reports
`mimDirectSessionState=unsupported_player_stock_fixed`. The same request then
passed through ordinary `SAGETV_PUSH`, including advancing A/V and pause
recovery. No device-specific profile was added.

The same matrix exposed a shared old-player/new-player ordering race: a late
release could reset video geometry after the next load had already received
`SETVIDEORECT`. New-load generation state now invalidates stale geometry before
queued replacement, and old-player release preserves new-generation geometry.
Legacy Exo and both GSY delegates consequently reached stable full-screen video.

Against unmodified stock `.175` with `vibe_ffmpeg=false`, an explicit Direct
Transcode request reported `mimDirectSessionState=unavailable_stock_fixed` and
continued through ordinary `SAGETV_PUSH`; hardware AVC, AAC output,
pause/resume, repeated source start, settings restoration, and the crash check
all passed. Exact-path control correctly required the optional Core MCP plugin;
the documented unique-title Sagex fallback selected
`Breakfast-26711345-0`. MIMFIX-003 remains open for Windows,
legacy-client, growing-media, transition, and the remaining media/lifecycle
matrix; the Android cross-player portion is complete.

The `.232` compatibility conditions are now physically separated and proven.
With the caption service disabled, and again with a real pre-Direct plugin JAR
that exposed caption contract v1 but no `mimDirect` member, the current client
reported `unavailable_stock_fixed`, negotiated no Direct mode, and used
ordinary `SAGETV_PUSH`. Both passed advancing A/V, pause recovery, crash/exit,
and restoration of all 102 client settings; the disabled run also passed
STOP/restart. For the distinct late-start case, the current plugin continued
to advertise Direct while `ffmpeg_MIM` was temporarily made non-executable.
Session creation failed as intended, the client reported
`start_failed_pull_fallback`, and the already exposed source played through
`SAGETV_PULL` with FF/REW and pause recovery. The original INI/JAR SHA-256,
MIM executable SHA-256/mode `755`, and API availability were verified after
restoration; temporary commissioning backups were removed.

That late-start evidence also identifies the remaining fallback gap precisely.
Direct negotiation suppresses SageTV's Fixed push-format declaration so the
server supplies an original Pull path. A session-creation failure can use that
path immediately when the Android backend supports it, but it has not restored
ordinary Fixed if that source is itself unplayable. MIMFIX-003 must retain this
open row until a bounded reconnect/re-watch path renegotiates with Direct off.

Direct-transcode caption selection and seek continuity now pass on non-Pro
`.25` against `.232`. The generated MPEG-2/AC-3/CEA fixture first exposed that
Media3/legacy Exo could accept native track `0`, then immediately replace it
with an unrelated persisted DVB choice during asynchronous track publication.
Explicit active-session selections now win that lifecycle race. A Direct seek
then exposed a second boundary: the replacement backend inherited the old
applied track number even though its renderer override and subtitle view no
longer existed. Backend release now clears only applied selection state while
preserving the requested track, which is rebound when the replacement track
map appears. Timestamped rendering, same-session Off/On, continuous cues, FF
A/V recovery, post-seek caption recovery, crash-free teardown, and restoration
of all 102 settings pass. Evidence is under
`artifacts/android/mimfix003/`; the repository-wide manifest/final gate remains
pending until the remaining MIMFIX-003 work is complete.

The user-requested owned-stream DVD gate is now explicit in `TASKS.md`: menu
and submenu navigation/highlights, repeated entry/return, main-title and
chapter/seek/STOP controls, audio/subpicture selection and Off behavior,
timestamp/sync evidence, Copy versus Transcode policy/stage proof,
menu/title/end transitions, cadence, teardown, and unavailable/failed-plugin
fallback all remain required before MIMFIX-003 can close.

The final source gate passed 573 static/scaffold tests, 97 MCP tests, Core
JUnit, complete validation, and a clean 60-task Android build. The resulting
debug APK SHA-256 is
`02f025515ca398dce35dd546f17bb838c974d2cfe2691687417d12ecc4ac12b5`.

## Growing-recording stale-duration correction (2026-09-27)

The supplied BargainHunt log and screen capture proved that the spontaneous
rewind was not a SageTV seek. Media3 1.11's
`StuckPlayingNotEndingDetector` fired after playback continued beyond the
finite TS duration discovered at initial OPEN, raised `ERROR_CODE_TIMEOUT`,
and the generic recovery reprepared from 392,261 ms at an earlier 332,272 ms
sync point.

`Media3PullDataSource` now resolves ambiguous stock-server growth before the
player builder runs, using a separate one-shot MediaServer connection that is
explicitly released and cannot mutate the real session-owned Pull datasource.
Only a proven growing, non-SMB MediaServer Pull source receives the largest
positive Media3 playing-not-ending timeout; buffering, no-progress,
suppression, and all other stuck-player detectors remain at their defaults.
Probe failure safely retains default Media3 behavior. Push, Fixed/MIM, SMB,
completed files, and explicit seeks are excluded.

The focused policy test and clean APK build pass. The completed
`BargainHunt-Naseby31-26776208-0` recording then passed Media3 Pull/hardware
playback on non-Pro `.25` against stock `.175`/SageMC with hardware AVC,
advancing AC-3 audio, completed-source classification, zero player error, and
zero retry. A real stock-server Live TV recording subsequently remained
healthy beyond the former 60-second boundary with advancing A/V and no timeout
or jump-back. Both settings transactions restored all 98 preferences. The
installed debug APK SHA-256 is
`ad6ddc256534bfaeb3ad6d8b85b925a504583bdb8fabe2762aaf327841f68651`.

## Physical-test artifact cleanup (2026-09-27)

The non-Pro Fire TV `.25` shared-storage root had accumulated 282 generated
screenshots, UI XML dumps, text traces, and two screen recordings from earlier
manual physical tests. They were verified as test artifacts and removed; Vibe
settings, private diagnostics, unrelated media, Android application folders,
and the JVL client were untouched. Available `/data` space increased from
about 122 MB to 324 MB, then to 335 MB after removing the separately verified
`/data/local/tmp/dalvik-cache` generated by test tooling.

`AdbClient.screenrecord()` now stages each capture under the unique path
`/sdcard/OpenSageTV_Vibe_Test_Temp/screenrecord-<id>.mp4`. A `finally` block
removes that file after success or failure and non-recursively removes the
directory only when empty, so concurrent or unexpected files are never
deleted. Screenshots already use `adb exec-out` and create no device file.
Fifty MCP ADB tests pass, including failed-pull cleanup, and a physical
one-second `.25` capture proved the remote directory was absent afterward.

## Default Vibe test server `.232` (2026-09-27)

The ignored local `config/firetv.toml` now selects server alias `vibe`
(`192.168.10.232`) as the default for further commissioning. Its authenticated
Core MCP plugin is enabled on the LAN listener and the non-Pro Fire TV `.25`
resolves as UI context `444556303031`. Keep `.185` configured as the stock
Windows comparison target; it is no longer the default. Real credentials and
the Core MCP token remain only in the ignored local configuration.

## Stock Windows `.185` acceptance (2026-09-26)

Non-Pro Fire TV `.25` completed the Windows FFmpeg-plugin acceptance matrix
against an unchanged stock `Sage.jar`. Fixed QSV and forced server-side
software/libx264 playback passed startup, audio, pause/resume, FF/REW, skips,
Comskip, restart, clean exit, and crash checks. Separate CEA callback,
Teletext, and DVB bitmap gates passed. Authored-DVD native menus/title and real
ALADDIN native MPEG-2/AC-3 playback also passed; stock Windows Core's public
DVD `Seek(long)` accepted but did not accurately land an exact 480-second
request and is documented as a stock DVD-reader boundary.

The DVD harness now reconnects after its deliberate cold-start discard before
performing the measured retry, and waits for server-owned title/menu state to
settle before an optional exact positioning seek. Targeted DVD tests pass 79
of 79. The `.25` user profile was restored to GSYVideoPlayer/system, Dynamic
Push, hardware decoding, native DVD, automatic timestamp repair, and automatic
caption service 1 after commissioning.

## v0.5.95 release candidate checkpoint (2026-09-22)

The reusable SMB server and media-mapping editors no longer allow their form
or scroll container to take Fire TV remote focus. The server path is explicit
for anonymous and authenticated profiles, the mapping path adapts when a
server/folder becomes available, and both dialogs initially focus their first
editable field. A settings-preserving install on Pro `.29` physically reached
the name, endpoint, share, authentication, credential, folder, and action
controls. The screenshot evidence is
`artifacts/firetv/pro-smb-add-focus-fixed.png`.

The Pro skip report was traced to ordinary Push playback returning zero while
SageTV replaced its mux timestamp after FLUSH. A rapid second skip could then
be calculated from the recording start. `PushTimelineContinuity` now retains
only the last backend-proven media time during that bounded interval. It does
not apply to a new OPENURL, initial playback, Pull/SMB, or DVD Push. Unit and
static policy tests cover those exclusions. On Pro `.29` against stock `.175`,
the corrected trace produced 10 `push_media_time_held_during_flush` events for
10 sampled FLUSHes; 20 physical FF/REW key commands retained hardware video,
audio, a valid surface, zero player errors, and zero retries. The broad Pro
bundle is `artifacts/firetv/20260921-182306_pro-seek-after-fix_*`. Non-Pro
`.25` then completed the affected Media3 hardware Fixed/Push FF, REW, large
jump, and both Comskip reference session without a crash. Fixed transcoding
restarts its local stream clock, so backend-relative values from that mode are
not misrepresented as absolute program landing evidence.

A second review of the user's exact Comskip sequence found an independent
ordinary-Push offset. Stock Core's `MiniPlayer.pushBuffer0` explicitly sends
the mux time at the *end* of the bytes in the current PUSHBUFFER command, but
Media3 and legacy Exo report a position relative to the *start* of the
post-FLUSH byte epoch. Adding those directly advances SageMC's visible time by
the queued media duration, so its correct commercial-marker calculation can
request the wrong marker. `PushTimelineAnchorEstimator` now measures the
bounded first-to-last MPEG-TS PES-PTS span and converts the raw mux-end value
to the decoder epoch start. Unknown, malformed, discontinuous, non-TS, DVD
Push, Pull, and SMB paths retain their previous behavior. Core unit tests
cover fragmented input, reset/fallback boundaries, and the complete
PUSHBUFFER-to-GETMEDIATIME result. The remote key mappings were deliberately
not changed. Physical Pro acceptance remains required after installing the
new settings-preserving build. The pre-version-bump clean 60-task debug APK
build passed; its SHA-256 was
`72a4cb0470f75fbce97c458786ed95eb43a3ac7e812af3f5563f52120a7ef035`.

Version 0.5.95 also wraps every official automated MCP playback test in a
private device-local preference transaction. It restores stale checkpoints
before a run and restores all supported preference types after both success
and failure. Credentials and preference values never leave app-private
storage. GH-008 owns the final reproducible source/APK gates and publication;
SEEK-001 remains open only for the user's final visible Pro Comskip landing
acceptance. The versioned primary gate passes the 1,473-file manifest, 571
project/static tests, 91 MCP tests, Core Java tests, full project validation,
a clean 60-task APK build, and strict debug-APK inspection. The `0.5.95` debug
APK SHA-256 is
`33dda07567abb008dcd4cec2ecff412d81f29a140f541f72701347d94586a6c4`.

Commits `f203a1f` and `98ad7f6` are public, and tag `v0.5.95` resolves to the
release-preparation commit. The exact Git-less source archive independently
passed its 1,473-file manifest, 571 tests with the expected Git-metadata-only
skip, 91 MCP tests, Core Java tests, full validation, a clean 60-task build,
and strict APK inspection. All five downloaded public assets matched their
local SHA-256 values. Both repository-check runs passed; one of the duplicate
Pages runs was superseded/cancelled and the other passed. The latest-release
API returns `v0.5.95`, and the permanent Pages downloader returns HTTP 200.
The public release is
`https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.95`.

## v0.5.94 release checkpoint (2026-09-21)

Version 0.5.94 packages the completed post-v0.5.93 stock-server and optional
DVD-transform compatibility work. It replaces private commissioning events
230-233 with the authenticated stock-compatible Core MCP bridge and local
Media3 Surface refresh, migrates legacy Fixed Transcoding preference types,
and uses functional, provider-neutral `DVD_DISC_*`, `VIDEO_PLAYBACK_RATE`,
`dvd_mpegts_v1`, and `transformed_main_feature` contracts. Unmodified stock
Core retains its established fallback behavior; transformed DVD playback is
advertised only to a matched updated Core with an available plugin provider.

The primary source gate passes 566 project/static tests, 91 MCP tests, Core
Java tests, project validation, the complete 1,466-file manifest, a clean
60-task APK build, and strict debug-APK inspection. The versioned candidate
APK SHA-256 is
`651ffe51a4a76cad75d1820cc9c5f166ce478c2c252c1ba875c3f6161140fd4f`.
The exact source ZIP independently passed its Git-less manifest, 566 tests
with the expected Git-metadata-only skip, 91 MCP tests, Core Java tests, full
validation, a clean 60-task build, and strict APK inspection. Commit `0e70947`
and tag `v0.5.94` are public. All five downloaded release assets match their
local SHA-256 hashes, repository checks and Pages deployment pass, the GitHub
latest-release API returns `v0.5.94`, and the permanent Pages downloader
returns HTTP 200.

## Provider-neutral DVD transform negotiation (2026-09-20)

Android now advertises `native,dvd_mpegts_v1` through
`DVD_DISC_TRANSPORTS` and sends the provider-neutral
`transformed_main_feature` policy. Updated Core selects a matching optional
plugin provider; absent, unavailable, or failed providers retain or restore
native DVD. Android has no MIM executable or server-process dependency.

Saved `mim_main_feature` preferences and the former server URL marker are
accepted only for bounded migration/receive compatibility. New preferences,
wire values, diagnostics, and MCP state use transform terminology. Focused
protocol and policy tests cover negotiation, migration, and safe fallback.
The full gate passes: 566 Python tests, 91 supplemental tests, Core Java tests,
project validation, manifest verification, and a clean 60-task debug APK build.
The APK SHA-256 is
`6e0b24ce092756ef543aad3f92c149d0c6e8a8ffc71077e0e006f689594ada4d`.

## Functional MiniClient capability names (2026-09-20)

The optional DVD and playback-rate negotiation no longer exposes Vibe-branded
wire properties. Updated Core queries `DVD_DISC_TRANSPORTS`,
`DVD_DISC_POLICY`, `DVD_DISC_SKIP_MENUS`, `DVD_DISC_SKIP_PREVIEWS`,
`DVD_DISC_NATIVE_FALLBACK`, and `VIDEO_PLAYBACK_RATE`; Android answers only
those functional names. There are deliberately no `VIBE_*` aliases, so these
optional capabilities require a matched updated Core/client pair. Unmodified
stock Core continues through the existing safe fallback paths.

Unknown capability GET requests return an empty unsupported value. Unknown
SET requests are acknowledged and ignored without throwing or closing the
connection. Ninety-seven focused protocol tests and the Android Core Java
suite pass. The clean 60-task APK has SHA-256
`ad37ccee5abd02a027641b5302edc4c4f2951ffd0ecda6bef01affe446e6c4e0`.
It was installed with `-r` and launched successfully on non-Pro `.25` and Pro
`.29`; both retained their original install dates and reported
`0.5.93-DEV-DEBUG`, with no new fatal exception in the bounded post-launch
log check.

## Stock Core MCP bridge integration (2026-09-20)

The commissioning MCP now prefers the sibling stock-compatible Core MCP bridge
when a server explicitly configures `core_mcp_enabled`, its base URL, and its
local bearer token. The adapter uses the bridge for exact paths, watch, seek,
UI commands, channel tune, caption state, library scans, diagnostics, and
watched-state clearing while retaining only operations that Sagex/Web can
actually verify when the bridge is absent. Android emitters and debug receiver
routes for private commissioning events 230-232 are removed; exact-path
requests now fail clearly if the bridge is unavailable instead of treating an
unknown event as accepted.

On non-Pro Fire TV `.25` against unmodified stock `.175`, Media3 hardware Pull
passed exact fixture start, from-beginning, advancing 1080i MPEG-2 and AC-3,
fullscreen, forward/back recovery, pause/resume, and an empty crash-log gate.
Live TV and bridge-driven exact channel `2.1` also passed. The `.175`
`Sage.jar` SHA-256 remained
`d76ded981b9bc51e25b9cec821b6abeb771b46c2996dc45e453349b5e703fcb0`.

The stock plugin now resolves DVD parent roots as aliases of indexed
`VIDEO_TS` media. Public `Seek(long)` physically repositioned ALADDIN DVD Push
from 621,386 ms to 240,000 ms immediately and continued normally; additional
stable forward/backward targets passed. MCP automation therefore no longer
uses private event 233. The normal DVD display-mode recovery path is now local:
Media3 keeps the same player, Push datasource, logical clock, audio selection,
and play/pause intent while it rebinds the Android video Surface. It neither
seeks nor asks the server to recreate the stream. Private events 230-233 are
therefore removed from the Android protocol and the matching Vibe Core
handlers; stock Core is the primary gate with unified graphics disabled.

## Fixed-transcoding settings crash closure (2026-09-20)

Opening **Fixed Transcoding Settings** previously force-finished the app on
non-Pro Fire TV `.25`. The captured fatal exception was an AndroidX
`ListPreference` inflation `ClassCastException`: existing video and audio
bitrate values were stored as Android `Integer` values while the migrated
preference UI requires `String` values.

`FixedTranscodingFragment` now normalizes all list-backed fixed-transcoding
keys before XML inflation. The two numeric bitrate keys retain their exact
values, invalid legacy types on other list keys fall back only that key to its
documented default, and unrelated preferences are untouched. `AndroidPrefStore`
reads both numeric and string integer representations, while debug/MCP writes
the canonical string form going forward.

The settings-preserving APK SHA-256 is
`9698e61ea450ecf27f948d14e27bd3683d289e2eb9f2a2f50347c38b919e3f1f`.
On `.25`, the real retained `<int>` values `4000` and `128` migrated in place
to strings, the activity and bitrate chooser rendered, focus stayed on the
activity, and logcat contained no fatal exception. No preference reset or app
data clear was used.

## Historical DVD MIM plugin integration checkpoint (2026-09-20)

The first explicit `mim_main_feature` gate passed on non-Pro Fire TV `.25`
against isolated Vibe server `.232`. That Core-owned transform has since been
replaced by the provider-neutral contract above; the physical evidence remains
valid for the MIM media path. MIM reported VAAPI `h264_vaapi`; Android reported
`video/avc` through `OMX.MTK.VIDEO.DECODER.AVC`, 92,659,936 pushed bytes,
1.002x cadence, 675 video outputs, 704 audio outputs, zero dropped video
frames, and no runtime/native fallback. Pause/play, FF, REW, chapter-up, STOP,
and teardown all recovered.

Current debug state reports `discTransformedTransport`; Playback Stats and
`mcp_disc_test.py` apply the correct transport-specific
gate: hardware AVC/no runtime fallback for MIM versus MPEG-2 sequence and
interlace evidence for Native. Final evidence is
`artifacts/firetv/ffmpeg-plugin-dvd-mim-main-feature-20260920.json`; independent
generated-content HDMI evidence is
`artifacts/firetv/ffmpeg-plugin-dvd-mim-hdmi-20260920.mp4`.

Stock `.175` was not changed. Ordinary Fixed/MIM plugin playback remains
compatible with stock SageTV; transformed DVD playback needs updated Core's
optional provider SPI because stock Core has no discovery hook.

## v0.5.93 release checkpoint (2026-09-19)

The accumulated stock-server playback, captions, unified graphics, growing-
stream recovery, audio synchronization, DVD Push buffering, and consolidated
playback-control work is prepared as `0.5.93`. The primary tree passes 564
project/static tests, 87 MCP/workflow tests, Core Java tests, the complete
1,463-file source manifest, full project validation, a clean 60-task APK build,
and strict debug-APK inspection. The `0.5.93-DEV-DEBUG` APK SHA-256 is
`c85be3e468e141b20e6b83cb6421e0b9757697429a654e1c29b157c016df1d39`.

GH-006 is complete. A fresh Git-less source extraction passed its 1,463-file
manifest, 564 project/static tests with the expected Git-metadata-only skip,
87 MCP/workflow tests, Core Java tests, full validation, and a clean 60-task
Android build. Commits `3cf637d` and `6c4b890` were pushed to `main`; the public
[`v0.5.93` release](https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.93)
contains the APK, source ZIP, combined review bundle, release manifest, and
checksums. Its release page uses bullet points grouped under Changes, Fixes,
Compatibility, Validation, and Known limitations. All five downloaded public
assets match their local SHA-256 hashes, GitHub repository and Pages checks
passed, the latest-release API returns `v0.5.93`, and the permanent Pages
downloader returns HTTP 200.

## Playback-control consolidation checkpoint (2026-09-19)

The long-press playback row now keeps Aspect ratio and places dedicated Video,
Audio, and Subtitles/CC controls beside it. The obsolete standalone player
switch and Smart Remote four-arrow shortcut are removed. Video settings is a
compact two-column panel with direct Player, Decoding, Codec Queueing, Source
buffering, Display, DVD playback, decoder restart, and reset rows; it no longer
duplicates audio, caption, Playback Stats, or Test Current Video controls.
Player and setting values are left-aligned, labels remain single-line without
ellipsis, and the video panel has an independent wider bound for long player
names. GSY choices identify and control their delegate explicitly: Auto,
Media3, Android System, or Legacy ExoPlayer.

The triangle retains its direct full-screen Video Information behavior. Its
left pane now uses compact SageTV label/value rows and its right pane contains
Vibe diagnostics, refresh, and export. The Fire TV crash was caused by casting
the dialog's themed context to `Activity`; the dialog now retains its actual
constructor Activity. The focused player/DVD/caption contracts, complete
project/static tests, MCP tests, Core Java tests, and debug APK build are the
required publication gates for this checkpoint; physical menu navigation was
previously exercised on non-Pro `.25`, while the final wider-layout revision
is covered by source contracts rather than a new HDMI capture.

## Fire TV Pro native-DVD checkpoint (2026-09-19)

The ALADDIN exit was reproduced with unified HD graphics disabled and the
legacy `SEPARATE` connection path, so Unified is ruled out as its cause. The
failure combined sustained DVD Push starvation, a ZLIB graphics read failure,
a transient stock-server type-5 reconnect rejection, and a secondary
track-diagnostics callback racing player teardown.

Media3 DVD Push now builds a title-playback reserve (`5,000 ms` at startup and
after rebuffer, bounded by a `12,000 ms` maximum) instead of repeatedly
resuming near an empty decoder queue. A dedicated
load-control wrapper bypasses that reserve as soon as the active DVD reader
generation ends or a reprepare is pending, so tiny authored navigation cells
can still drain. GFX type-5 connection establishment receives bounded retries,
and Media3/legacy-Exo track diagnostics are change-driven and validate their
captured player/session before touching selectors.

The settings-preserving APK
`46730ed701f1c6b6ceb794f84d3b6140df2b1a44d289ff20743bee665ed825f9`
passed Pro `.29` against stock `.175`: ALADDIN sought to `479846 ms`, advanced
`56123 ms` over `60145 ms` (`0.933x`), rendered 1983 video and 1738 audio
outputs with zero drops, and retained its process. Applying a live encoded
`+500 ms` passthrough offset during ALADDIN also retained active playback and
zero drops. The authored test DVD physically rendered its root menu and the
Languages submenu across its short-cell transition. DVD-001 remains open for
an exact forced type-5 GFX recovery, Stop/teardown, and Unified On comparison.

The remaining opening stop/start loop was separately reproduced as real
Media3 READY/BUFFERING oscillation while stock DVD Push arrived close to the
authored average bitrate. With the five-second reserve installed, a new
ALADDIN observation exceeded 60 seconds with no post-start READY/BUFFERING
transition or AudioTrack underrun and approximately `5.7..13.5 s` of decoded
media ahead.

## Live decoded-audio output checkpoint (2026-09-19)

Audio settings now also contains an embedded **A/V sync test**. It loops the
generated `vibe_av_sync_ball.ts` asset through a standalone Media3 path using
the active session's decoded/passthrough choice. Ball impact and the 48 kHz
AC-3 click share the same authored one-second boundary. Left/Right
changes the calibration by 25 ms, Center resets to zero, and Back applies the
value to the active session before returning to Audio settings. The underlying
program continues muted during the test and its prior mute state is restored.
This is a local display/audio/HDMI/receiver calibration; server transport and
lifecycle remain separate physical gates.

The calibration retains its original full-height bounce. All explanatory text
is confined to unused left/right side columns, and the compact control panel
occupies the empty lower-right side column instead of crossing the impact
path. The fixture no longer flashes its outer border and includes a quiet
continuous 220 Hz reference tone so an HDMI/receiver path does not sleep
between the dominant one-second clicks.

The first implementation changed the displayed value and controller but could
reuse samples already extracted into the fully buffered local loop. Each
settled adjustment now recreates the embedded source at the same position so
new samples are extracted with the requested timestamps. Both decoded and
encoded calibration routes use that byte-preserving timestamp controller.
Pro `.29` on-device evidence reported `+1.125 s` as 1,742 shifted audio
samples, `-1.125 s` as 3,555 delayed video samples, and zero after Center; Back
returned to the active MiniClient without a fatal exception. The screenshot
also confirms the center ball path is unobstructed. The USB HDMI capture was
not connected to the Pro during this check, so audible TV/receiver/ARC
synchronization remains open and no quarantined capture is evidence.

The installed settings-preserving debug APK SHA-256 is
`c2554aab36f994b6e05b683b203009287cc4aa019bd9eb085cd8e5b293d2f621`.
The complete validation gate passes 562 client tests, 87 MCP tests, and the
core Java build.

The long-press playback panel now has a dedicated speaker icon that opens
**Audio settings**. Media3 and legacy ExoPlayer install a PCM-only
AudioSink when decoded mode is selected, downmix multichannel/mono PCM to
stereo, and apply a signed sample-domain `-4000..+4000 ms` offset without
changing SageTV's media clock. A live decoded/passthrough change performs one
same-position rebuild while retaining the active Pull or Push datasource and
selected audio track. GSY Media3/legacy delegates forward the same contract;
IJK reports its fixed decoded output and rejects an impossible request to
enable passthrough. Encoded mode now exposes a separate default-off
**Passthrough offset** switch for Media3 and legacy ExoPlayer. It shifts
presentation timestamps at the extractor boundary while delegating encoded
sample bytes unchanged: positive values delay audio and negative values delay
video. GSY inherits the selected delegate; IJK remains unavailable. Offset and
toggle changes update that active atomic controller in place and perform one
debounced same-position seek to flush old queued timestamps. They do not tear
down an encoded AudioTrack/player. Output-mode changes alone retain the
required same-position rebuild. Playback Stats and debug/MCP state
identify the requested and applied path plus shifted-sample counters.

The original offset implementation rebuilt the complete player on every
settled slider adjustment. On Pro `.29`, Fire OS recorded repeated 5-second
input-dispatch ANRs in `MiniClientOpenGLActivity` while encoded AudioTrack
teardown blocked the UI thread, then killed the process. There was no Java
`FATAL EXCEPTION`. The in-place controller plus lightweight re-anchor removes
that offset-only teardown path. The rebuilt APK then passed the same physical
Pro path on `.29` against stock `.175`: rapid automated changes followed by
the real on-screen slider (`8x` right, `8x` left, Back/Save) retained the same
process, kept playback active, and produced no new ANR or fatal exception.
Cleanup returned the session to decoded PCM, passthrough offset off, and
`0 ms`.

The main panel follows Kodi's concise two-column organization while retaining
Vibe's colors. Its live offset editor is a compact top slider: Left/Right moves
in `25 ms` increments, Back keeps the current-playback value and returns to the
audio parent, and **Set as default for all media** is the explicit persistent
action. Physical non-Pro validation at 1080p confirmed live `0.025 s` steps,
zero reset, focus restoration, and Back navigation.

The AUDIO-006 implementation, automated gates, and the focused Pro ANR
regression pass, but the task is not closed: its saved default remains off
until direct Media3, legacy Exo, and
their GSY delegates pass both signs, zero reset, seek, pause/resume,
track/format change, live transition, HOME/return, and teardown on a real
encoded TV/receiver/ARC route.

A focused client-path smoke also passed on non-Pro `.25` against stock `.175`
using indexed `Scream_1`: direct Media3 Pull and legacy Exo Pull each applied
`+25 ms` to audio timestamps and `-25 ms` to video timestamps, then reset to
zero. The exported shifted-sample counters identified the intended side on
both backends, playback remained active with no player error, and the session
was returned to decoded PCM with the passthrough-offset switch off. This does
not claim audible synchronization or close the real receiver/ARC lifecycle
gate.

The debug-only MCP tool `dev_set_active_audio` now changes output mode,
passthrough-offset enablement, and signed offset independently. MCP discovery
reports the tool, and the rebuilt APK accepted a live Media3 `+25 ms` request,
reported advancing shifted-audio counters, then accepted zero/off/decoded
cleanup while playback remained healthy. This is the preferred automation
surface for the remaining physical matrix; it avoids menu-coordinate input.

Physical stock-server validation passed on `.175`: Pro `.29` Media3 Pull
changed decoded -> encoded -> decoded during active playback and telemetry
changed between FFmpeg software AC-3 decode and hardware passthrough; a live
`+250 ms` offset and reset to `0 ms` did not interrupt playback. Non-Pro `.25`
passed Media3, legacy Exo, IJK, and GSY Auto startup, and legacy Exo passed the
same live output transition. The original TV/surround-path synchronized
measurement and the complete generated A/V-pulse lifecycle matrix remain open
under AUDIO-001/AUDIO-005; no model-wide automatic offset was added.

Focused Python contracts (45), the complete Python/core/Android unit gates, and
APK assembly pass.
The final debug APK was installed in place on `.25` and `.29`, preserving
settings. SHA-256:
`aa5231c52d9178fdb655c71d8c63109933f31cc759078c0be639bd0df0f53900`.

## Explicit-only DVB control checkpoint (2026-09-19)

DVB is no longer mapped through virtual CC1 or CC2. Those two profiles resolve
only CEA-608/708 and Teletext, including in Auto mode. The read-only stream
inventory still reports DVB but labels it `select DVB`; choosing the single
top-level `DVB` mode directly activates the local bitmap track. This matches
the protocol boundary: SageTV CC1/CC2 are callback caption channels, while the
original extender handled DVB through a separate subtitle/PID command.

The short-lived persisted `CC1/CC2 Type = DVB` value normalizes to Auto in the
UI, runtime resolver, and debug diagnostics. Debug configuration also rejects
new slot-DVB assignments and directs automation to
`legacy_server_caption_mode=dvb`.

Core policy tests, 92 focused Python tests, the full source contract, and a
clean APK build pass. APK SHA-256
`e5551f9b1af0dd178aae86b12f05702b2ef1352646d95f1e0b7d6eb26db31944`
was installed in place on non-Pro `.25`. Against stock `.175`, top-level DVB
selected track 2, rendered DVB bitmap cues, left the Teletext overlay inactive,
and preserved hardware H.264 video plus AC-3 audio.

## Single caption-renderer checkpoint (2026-09-19)

Stock SageTV can keep rendering the last event-225 Teletext channel after the
Android menu changes to a locally rendered DVB service. That produced two
captions: the stale SageTV/Teletext caption plus Vibe's DVB bitmap. Explicit
local `CC1`, `CC2`, and `DVB` modes now take exclusive renderer ownership when
the server has not supplied `VIDEO_CC_STATE`. Vibe clears pending Teletext,
disables both callback mappings, sends one legacy CEA screen reset, and then
selects the Android Teletext or DVB track. `STV` mode retains the original
callback path.

The active-caption inventory is also truthful for UK recordings: its heading
does not advertise CEA, synthetic CEA tracks remain hidden until actual CEA
samples are observed, and a stock STV DVB command is labeled `STV Subtitles`
rather than `CC1` or `CC2`.

Focused caption-authority tests and the full source contract check pass. APK
SHA-256 `b8dc2dd5a16e900dba06086b9b5e221c6fe8ebe83323bcadda1b8b12241249f4`
was installed in place on non-Pro `.25`. Against stock `.175`, Media3 Pull with
hardware video selected DVB track 2, decoded AC-3 audio through FFmpeg, and
rendered one bitmap-caption surface with 50 cue updates (47 non-empty, 94
bitmap cues). Visual evidence is
`artifacts/firetv/20260919-152730_caption-media3-pull-visible.png`.

## Broadcast CC versus subtitle selection checkpoint (2026-09-19)

SageTV exposes two related but different concepts. `VIDEO_CC_STATE` and the
STV `Off/CC1/CC2` choice are broadcast closed-caption authority. Vibe maps
those virtual slots only to CEA-608/708, DVB Teletext, or DVB bitmap services.
The normal subtitle-language preference is for SRT/PGS/DVD subtitle playback;
it is not a CC language fallback and does not enable broadcast captions.

The active-player menu now says **Broadcast captions (CC)** and lists only
broadcast services, with a read-only note that **SRT/DVD subtitles are
separate**. This avoids the old situation where a CC request fell through to
the generic subtitle resolver and appeared to work only after Subtitles was
selected. Auto CC language remains English-first unless the per-slot CC1/CC2
language is explicitly changed. The fix is stock-server safe and applies to
Media3, legacy ExoPlayer, IJK, and GSY through the shared caption policy.

Validation completed on APK SHA-256
`c51ce222718d4f44694c05db3ac81c5416c8d3c1666065e32ff4a3445533b6a5`:
full Python/MCP/Core/static validation passed, the APK was installed in place
on non-Pro `.25` with settings preserved, and stock `.175` Media3 Pull hardware
playback passed the Breakfast stream inventory, continuous Teletext clock
check, and SageTV Off/CC1/CC2/Off/CC1 event-225 cycle. The stream exposed
CEA608/CEA708 compatibility entries, DVB, and Teletext page 888; Auto selected
the real Teletext service rather than an empty synthetic CEA entry.

## Unified graphics capability checkpoint (2026-09-16)

`Settings > Playback Settings > Use unified HD media-player graphics
(experimental)` is an opt-in, persisted A/B switch for the stock SageTV
`GFX_YUV_IMAGE_CACHE=UNIFIED` capability. Disabled returns the prior empty
property response. Enabled negotiates the HD200/HD300 classification used by
stock Core (DVB tracks retained and MPEG-TS Push chunks aligned to packet
boundaries), and the GDX/OpenGL renderers decode format-256 Y/UV image lines
into ordinary RGBA textures. Android's MediaCodec video remains a separate
`SurfaceView`; any HD300 video-plane handle is logged and safely uses the
normal rectangle path rather than being misapplied to a decoder surface.

The debug APK exposes `dev_set_unified_graphics(enabled)` and the existing
`dev_set_player_config(unified_graphics_surfaces=...)`; both report the saved
state and `unifiedGraphicsAppliesNextConnection=true`. This was added only
after comparing `MiniClientSageRenderer`, `MiniPlayer`, `MiniDVDPlayer`,
`Global.GetRemoteUIType`, and the archived HD300 command path. It does not
select a player, decoder, buffering, seek, DVD transport, remux, or
transcoding mode. The format-256 GDX path was also corrected to upload every
subsequent Y/UV row into the existing texture rather than retaining only the
first frame.

The physical non-Pro A/B gate passed on 2026-09-16: APK SHA-256
`0f827b7b3955594e67fef4a763b5644c8fca5a555bfc81b63262b7bfe2769489`, Fire TV
`.25` (AFTMM/API 25), stock server `.175`, Media3 Pull, hardware video, and
the `Meet the Press` recording. Both OFF and ON sessions passed ordinary
playback/audio, fullscreen, seek, pause/resume, STOP/teardown, reconnect, and
error-state checks; no decoder was recreated during seeking. MCP/debug setting
control and persisted-state reporting passed as well. The ordinary title does
not exercise Core's format-256 command, so that decoder is additionally
covered by unit tests. An HD300 video-plane handle remains a deliberately safe
logged fallback to Android's normal `SurfaceView` rectangle because it cannot
be composed directly into a MediaCodec surface.

## Explicit DVB caption-mode checkpoint (2026-09-16)

The long-press caption selector now exposes five top-level modes:
`OFF`, `CC1`, `CC2`, `STV`, and `DVB`. `DVB` is an explicit Android-local
bitmap-subtitle mode. It selects the first discovered DVB track, remains active
even if a server later sends `VIDEO_CC_STATE`, and prevents generic preferred
track resolution or the legacy Teletext bridge from replacing it. If no DVB
track exists, the client disables captions and reports that fact while retaining
the selected mode for late track discovery. `STV` remains the separate
server/STV authority, and CC1/CC2 remain virtual compatibility slots.

The previous implicit fallback that could choose Teletext when an Auto slot
resolved to DVB was removed. This keeps the UI and diagnostics truthful: DVB
bitmap captions are shown as DVB, and only an actual Teletext track is emitted
through the legacy CEA callback. The Android shared tests, core compilation,
debug APK build, and non-Pro in-place installation pass.

Follow-up fix (2026-09-16): `MediaCmd.getLegacyServerCaptionMode()` now
preserves the stored `dvb` value instead of normalizing it back to `stv`.
The caption selector also limits the SageTV-authority message to explicit
`STV` selection. This was the cause of the menu appearing to revert after
choosing DVB. The rebuilt debug APK was installed in-place on non-Pro Fire TV
`.25` without clearing application data.

Playback-start follow-up (2026-09-16): Media3 and legacy Exo now reapply the
persisted caption slot from `onTracksChanged`. This covers the case where DVB
tracks are not available during the initial preference pass; the saved DVB
mode is automatically applied once the player exposes the track.

## Growing Pull position-recovery checkpoint (2026-09-15)

The supplied `TheChase-26742651-0.ts` report was traced as a growing H.264
MPEG-TS playback path: Media3 Pull, hardware H.264 video, AC-3 audio, and DVB
subtitle signaling. The original client log ended when the user stopped the
session, so it did not contain the spontaneous rewind itself. A narrowly scoped
`GrowingPlaybackPositionGuard` now detects only an unexplained backward jump
greater than two seconds in a server-proven growing Media3 Pull source. It
preserves the last stable position and re-prepares through the existing growing
Pull seek path. Explicit seeks, completed files, Push, Fixed/MIM, SMB Direct,
and DVD paths are excluded.

The guard has focused unit coverage and the Android shared Gradle test passes.
The debug APK was rebuilt and installed in place on non-Pro Fire TV `.25`
without clearing settings. After a stock-server library scan, `.175` indexed
the exact MediaFile `TheChase-26742651-0` (ID `65552026`). Direct SageX playback
then passed with hardware H.264 and AC-3, and an 18-sample/90-second idle
observation advanced monotonically from 178,129 ms to 286,274 ms with no
backward reset, error, or loss of playback. This is a focused regression pass,
not a claim that the reporter's 10--20 minute event has been reproduced; keep
the longer affected-device evidence task open until an affected session or
longer observation is available.

## Stream-aware caption-slot checkpoint (2026-09-14)

TTX-003 is complete and replaces the crowded caption chooser with two persistent virtual
SageTV slots. The five editable rows are Captions (OFF/CC1/CC2/STV), CC1 Type,
CC1 Language, CC2 Type, and CC2 Language. Type choices are Auto, Teletext,
CEA-608, and CEA-708, filtered to services discovered in the active stream;
language choices likewise come from the matching active services. Above those
controls, the dialog shows a read-only current-video inventory and the actual
underlying service resolved for each slot. Refresh updates it after late track
discovery. DVB originally appeared here but was removed by CC-007; it now uses
the single top-level DVB mode.

CC1/CC2 are profiles rather than literal CEA-608 channel numbers. Fully Auto
CC1 and CC2 resolve to distinct best services when two exist. Explicit type or
language is authoritative and a missing combination reports `No matching
service`. CEA-608 language is always shown as Unknown unless a later reliable
source is implemented; the client does not treat extractor compatibility
metadata as broadcaster signaling. STV mode continues to follow server/STV
state and does not silently apply either explicit profile. Stock-server
fallback profiles are reapplied after asynchronous player track discovery.

Physical stock-server validation passed on non-Pro `.25`. Breakfast retained
hardware Media3 Pull and continuous event-225 delivery through the full stock
STV sequence Off, CC1, CC2, Off, CC1. The CC2 capture
`artifacts/firetv/20260915-035431_caption-media3-pull-stv-3-cc2.png` visibly
contains the decoded page-888 text; the following Off capture
`artifacts/firetv/20260915-035438_caption-media3-pull-stv-4-off.png` contains no
caption. The first cycling attempt hit a transient stock web/Sagex timeout only;
the already-playing client continued decoding and sending captions, and the
immediate retry completed every state.

### Caption-scoped original-extender audit

The archived official HD300 `stp300.bin` was inspected only for the active
caption question; the broader firmware audit remains deferred as EXT-004. Its
unstripped MIPS MiniClient contains `dvbsubdecoder.c` symbols and calls the
Sigma subtitle-surface APIs from `UpdateDVBSubpicture`. It does not call
`SendSubpictureUpdate` there. Binary call sites instead show event 225 being
produced by `ProcessCC` and caption flush/push paths. This establishes two
separate original-extender contracts:

- CEA-608/708 packets travel client-to-server through event 225 for SageTV/STV
  decoding and rendering.
- DVB bitmap subtitles are decoded and rendered locally; the server selects a
  PID with media command 36/type 1 and uses bit `0x2000` to disable it.

Vibe now preserves the source PID in Media3/legacy-Exo subtitle tracks and
implements that non-DVD command-36 selector, including arrival before
asynchronous track discovery. DVD sessions retain their existing authored-SPU
path. Taskmaster on stock `.175` / non-Pro `.25` separately passed local DVB
bitmap rendering with hardware H.264 and AC-3 audio.

Stock SageTV exposes the DVB subpicture list and sends command 36 only to a
client classified as an HD300 standalone media player. That classification is
tied to `GFX_YUV_IMAGE_CACHE=UNIFIED`, which also enables unrelated high-
resolution YUV/JPEG surface behavior Android does not implement. Vibe therefore
does not claim that false graphics capability merely to unlock the server menu.
On such a stock server, the long-press client selector remains the safe DVB
bitmap control. There is no reverse GFX channel or bitmap payload accepted by
event 225, so a client cannot upload DVB pixels for the stock STV to render.

## DVB Teletext rendering checkpoint (2026-09-14)

TTX-002 is complete. Vibe now has an independently implemented DVB Teletext
Level-1 subtitle-page decoder on top of the bounded TTX-001 transport parser.
It discovers type-2/type-5 services, decodes Hamming-protected magazine,
packet, page, and row identity plus the required Latin G0/control subset,
schedules updates and clears from PES PTS, and exposes page 888 as a real
`TELETEXT` track. No GPL reference-player source, libzvbi, server JAR, MIM, or
server FFmpeg change is used.

For an unmodified SageTV server, up to two Teletext language/page services map
to the existing STV CC1/CC2 choices by emitting the proven legacy-extender
event-225 CEA records. A selected Teletext track can also use the shared local
Android overlay. The long-press CC icon now opens the full selector directly:
Follow SageTV STV, Off, mapped CEA/Teletext CC1/CC2, explicit DVB bitmap mode,
and CC1/CC2 language/page assignment. DVB bitmap and Teletext remain explicitly
different track types and cannot occupy the same virtual CC slot.

The initial physical implementation exposed a real continuity defect. Cue
delivery was drained only when SageTV sent `GETMEDIATIME`; stock STVs can stop
polling it after the timeline/OSD hides, so captions appeared to freeze and
then catch up after later UI activity. A lifecycle-bound 100 ms task now reads
the active player's own clock and drains due Teletext independently. The
bridge serializes that task with any simultaneous server-clock drain so later
event-225 batches cannot overtake earlier ones. It stops while paused, resumes
with playback, and resets on seek, flush, source replacement, EOS, and teardown.

Physical stock `.175` / non-Pro `.25` evidence passed with hardware Media3
Pull. Breakfast's decoder produced more than 1,100 timed page updates; during
an idle-OSD sample, the independent drain counter advanced from 1,888 to 2,246
and wire events from 518 to 641. The FFmpeg-only 30-second HDMI capture
`artifacts/firetv/ttx-flow-clock-fixed-30s.mp4` shows different, correctly
advancing caption text in all six five-second samples. Pause held media time,
clock drains, and wire events steady; Play resumed all three; a large seek
resumed page text at the sought program scene. Classic Holby separately
exposed English page 888 and reached 94 event-225 updates with visible text in
`artifacts/firetv/20260914-191236_ttx-classic-holby-visible.png`. The caption
selector evidence is
`artifacts/firetv/20260914-190855_ttx-caption-selector.png`.

## Teletext PES preservation checkpoint (2026-09-14)

TTX-001 is complete and adds a bounded pre-decoder Teletext gate to Test Current Video. A
dormant Core probe is activated only for the user-confirmed diagnostic, taps
the existing Pull, Push, and SMB Direct byte paths, analyzes no more than
64 MiB, and records only stream metadata and counters. It identifies MPEG-TS
packet size, PAT/PMT Teletext descriptors, subtitle services/pages, Teletext
PES/data units, PTS progression, continuity errors, source discontinuities,
and the transport that actually supplied bytes. It never retains media
payload or decoded subtitle text. Core synthetic positive/negative/dormancy
tests, Android MIME-alias tests, and the full project test/build gates pass.

Physical stock-server `.175` / non-Pro `.25` validation passed. Breakfast
preserved PID `0x157f`, English subtitle page 888, 446 timestamped PES packets,
and 1,338 data units. Classic Holby preserved PID `0x0947`, English subtitle
page 888, 76 timestamped PES packets, and 98 data units. Both had zero PTS
regressions and zero continuity errors. Taskmaster played through the stock
MediaServer exact path and correctly returned `not-detected` as the
DVB-bitmap-only negative control.

The first Breakfast attempt exposed a separate stock-server compatibility
bug: Media3's FFmpeg extension recognizes the case-sensitive alias
`audio/mpeg-L2`, while Vibe's SageTV codec model supplied
`audio/mpeg-l2`. Media3 was demonstrably able to decode the resulting MP2
stream, but the false capability reply caused stock SageTV to reject Pull and
fall back to a 352x240 MPEG-2 transcode. The client now canonicalizes only the
Media3 MPEG-L1/L2 aliases before capability negotiation. The retry used the
original 1920x1080 H.264 TS over `SAGETV_PULL`, hardware AVC video, and the
bundled Media3 FFmpeg audio decoder.

## v0.5.92 SMB release checkpoint (2026-09-13)

The completed SMB-001 implementation replaces normal raw URL and repeated
credential entry with reusable device-local SMB server/share profiles. Media
mapping, configuration-profile, and diagnostic destinations each use a saved
server chooser and read-only remote folder browser. The media editor keeps the
typed SageTV path, selected server, selected folder, Test, and Apply controls
together; editing resolves its own mapping target rather than inheriting the
last mapping. Folder rows have real folder icons and a persistent `..` entry;
at share root, `..` returns to the separate server chooser.

Server endpoints default to SMB port 445 and accept an explicit `host:port`.
Anonymous and credential authentication remain per profile; username,
password, and domain controls are enabled only when authentication is selected.
The UI materializes the established internal media, configuration, and
diagnostic settings so existing SMB consumers retain their behavior. Normal
guarded APK installation now uses an in-place update and preserves commissioned
servers, client identity, player preferences, and SMB configuration;
`install-clean` is the explicit destructive reset.

Physical acceptance passed on the non-Pro Fire TV `.25` against the stock
`.175` `sagemedia` share: server selection, root/nested browsing, parent
navigation, selected-folder Test, Apply, mapping reopen, and settings-preserving
APK update all passed. The final primary gate passed 543 project/static tests,
85 MCP/workflow tests, Core and Android JUnit, the full validator, a clean
60-task Android build, strict APK inspection, and the complete 1,431-file
manifest. The `0.5.92-DEV-DEBUG` APK SHA-256 is
`dbceca2d0fd03e9f5eb5de81f55c4a1fd65144eb8c7eb5ad2fa28f2cb8872ba5`.
GH-005 is complete. The fresh Git-less source extraction passed its 1,431-file
manifest, 543 project/static tests with the expected Git-metadata-only skip,
85 MCP/workflow tests, Core JUnit, full validation, and a clean 60-task Android
build. Commits `d7dda33` and `8a3def2` were pushed to `main`; the public
[`v0.5.92` release](https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.92)
contains the APK, source ZIP, combined review bundle, release manifest, and
checksums with grouped bullet-point notes. The downloaded public APK matches
SHA-256 `dbceca2d0fd03e9f5eb5de81f55c4a1fd65144eb8c7eb5ad2fa28f2cb8872ba5`.
GitHub source contracts passed, the latest-release API returns `v0.5.92`, and
the permanent Pages downloader returns HTTP 200 and queries that latest API.
Phase #5 remains stopped by user direction.

## Release-candidate checkpoint (2026-09-13)

ONN `MATRIX-002` is complete against stock SageTV `.175`. Applicable Media3,
legacy ExoPlayer, IJK, and GSY paths passed hardware MPEG-2/AC-3 startup,
audio, seek, pause/resume, STOP, and recovery. The authored DVD, physical
Scooby-Doo menus, and exact 8:00 Aladdin main-title checks passed native menu,
title, audio, subtitle, chapter, cadence, compatibility-fallback, and clean
teardown gates. Cross-device `MATRIX-003` remains intentionally deferred until
the GitHub source/APK release is published.

The release reporting flow is also complete in the working tree. The
long-press menu has separate Test Current Video and diagnostic-export icons;
the latter supports independent authenticated/anonymous diagnostic SMB with
Off, On request, and Always behavior. A physical ONN connection test passed
URL, DNS/connect, authentication, share, write/read/hash, cleanup, and delete
in 391 ms. Public issue instructions use tightly cropped screenshots captured
while the generated Vibe test fixture was loaded, so no broadcast or movie
frame is included.

Known-file automation now tries a supplied server path first, then indexed
MediaFile Watch, and uses the STV Search screen only as a final compatibility
fallback. `--direct-only` makes controlled fixture selection fail closed. Raw
`dev.sh adb` is scoped to the configured device unless an explicit ADB target
is supplied; this fixes the unintentional multi-device authorization prompt
found during release screenshot capture.

GH-001 is complete for v0.5.91. The consolidated changelog, handoff,
compatibility/diagnostic docs, GitHub issue form/screenshots, release metadata,
and complete project manifest are synchronized. The project test gate passes
536 scaffold/static tests, 84 MCP tests, Core JUnit, and its Gradle test build.
GH-002 is also complete. The primary tree passed the full validator, clean
60-task APK build, strict APK inspection, and handoff/GitHub bundle creation.
A fresh Windows-extracted, Git-less source checkout passed its complete
1,423-file manifest, 537 scaffold/static tests (one Git-metadata-only skip),
84 MCP tests, Core JUnit, full validation, and another clean 60-task APK build.
That gate found and fixed inherited parent-Git enumeration in extracted
manifest checks. Resume at GH-003: logical commits, clean final bundle, push,
tag/release publication, public hash verification, and Pages redirect.

## Stable master-checklist rule (2026-09-12)

At the user's request, `TASKS.md` is now a stable, revisioned master checklist
rather than an active-only backlog. Every item has a permanent ID; completion
changes its existing box to `[x]`; additions, removals, and reorders are
recorded in the checklist ledger. `AGENTS.md` enforces this rule. Future status
reports must reproduce the canonical checklist instead of reconstructing a
different list from conversation history. Release-relevant evidence continues
to be recorded here and in `CHANGELOG.md`.

Decoder-stability tasks D1 and D2 are checked complete. The new classifier
distinguishes datasource, container/parser, decoder initialization, fatal
runtime decoder, audio-output, and teardown/transition failures and bounds the
allowed recovery/presentation behavior. Media3 and legacy Exo now enable
fallback only after Vibe's Hardware/Software/Fallback policy has filtered the
candidate set. Focused Core tests, 66 static player tests, and Android Java
compilation pass. D3 decoder-attempt telemetry is the active resume point.

D3 is now also complete. `DecoderAttemptTelemetry` retains a maximum of twelve
events per playback session and exposes ordered candidates, selected decoders,
codec/audio errors, underruns, track/format counts, session exclusions, and
fallback reason/result. Both player families reset it per media load; GSY
delegates are unwrapped by diagnostics. Detailed stats, MCP, Test Current Video,
and diagnostic bundles use the same redacted data. Core tests, 40 static player
tests, and Android TV Java compilation pass. Resume at D4 session-local fatal
decoder quarantine; do not persist exclusions or quarantine parser/datasource/
seek/flush failures.

D4 and D5 are now also complete in the implementation tree. Fatal runtime
video-codec quarantine is session-local, limited to the selected decoder, and
allows one position-preserving renderer/codec reconstruction. Audio underrun,
audio output, downstream format, and track-change callbacks are bounded in the
same diagnostic telemetry. The fixture generator now creates
`mpeg2-sequence-resolution-switch.ts`, `h264-ts-timestamp-discontinuity.ts`, and
`h264-pmt-audio-track-switch.ts`; a two-second generation pass produced all 17
media fixtures and three explicit non-generatable/fault-injection records.
Forty-seven focused tests, Core tests, Android TV Java compilation, and diff
checks pass. Resume at D6 hardware-only regression; D4/D5 physical behavior is
not claimed until that matrix passes.

## Kodi/VLC decoder-stability audit (2026-09-12)

The audit-first source comparison is complete in
`docs/DECODER_STABILITY_SOURCE_COMPARISON.md`. It pins Kodi revision
`b08930bb0056b235e3b45c80113046721896694b` and VLC revision
`0a544554996ae900813ba92c70cd8c9408062497`, records the inspected demux,
clock, MediaCodec, AudioTrack, subtitle, DVD-navigation, and lifecycle paths,
and preserves the GPL/LGPL-to-Apache clean-room boundary. Reference players are
not launched, their source is not copied, and MX Player is closed-source
capability evidence only.

The audit rejects duplicate TS/MKV/DVD demuxers, master clocks, MediaCodec/CSD
state machines, AudioTrack sinks, speculative device blacklists, larger Pull
caches, and guessed byte seeks. The active dependency order is D1 error
classification, D2 policy-filtered initialization fallback, D3 decoder-attempt
telemetry, D4 session-local fatal-decoder quarantine, D5 bounded transition and
audio evidence, then D6 physical hardware validation. DVB Teletext is correctly
identified as a separate licensed decoder feature rather than mislabeled as
CEA or DVB bitmap.

## Direct stock-server MediaFile launch rule (2026-09-12)

Do not use on-screen SageTV Search as the normal way to start a known test
recording. After the MiniClient connects, MCP must resolve the requested title
to a unique SageTV MediaFile ID through Sagex or Nielm's stock-era Web
Interface, resolve the exact MiniClient UI context from its client ID, and send
the context-aware direct Watch command. For Web Interface-only servers the
command is `MediaFileCommand?command=WatchNow&context=...&MediaFileId=...`.
The Web Interface keeps recordings and imported media in separate `TVFiles`
and `MediaFiles` search indexes, so server-side resolution queries both and
deduplicates IDs. This lookup does not navigate the STV Search screen.

`mcp-playback-test --text ...` now uses that direct path first and verifies the
same MediaFile becomes active with healthy A/V. On-screen Search is permitted
only when server-side direct control is unavailable/not found, or when the
caller explicitly supplies `--force-ui-search` to test the UI itself. If a
direct request resolves the MediaFile but playback fails, MCP reports that
failure instead of masking it with Search. The stock `.175` physical gate
resolved `Taskmaster` to MediaFile `65500403`, targeted UI context
`444556303031`, started it without opening Search, and passed Media3
Pull/hardware A/V verification with `OMX.MTK.VIDEO.DECODER.AVC`.

## Bounded same-file Pull cache checkpoint (2026-09-12)

Media3 and legacy ExoPlayer now share the session-owned
`RetainedBufferedPullDataSource` behavior: one MediaServer session and an
8 MiB access-ordered cache of exact random-read bytes for stable completed
files. It never caches inferred offsets or parsed metadata. Path changes,
observed size/growth changes, disabling, and final release clear the cache, so
extractor and decoder policy changes cannot reuse parsed state.

The in-client ONN current-video test proved the useful local case: the repeated
target consumed 524,288 cached bytes, landed exactly, and recovered in 362 ms
while `c2.amlogic.mpeg2.decoder` remained initialized. A controlled distant
seek-away/return experiment then compared 8 MiB with 16 MiB using the same
`MeetthePress-65149351-0.ts`, Media3 Pull/hardware path, 985220 ms target, and
120000 ms away distance. Doubling memory did not materially improve the result:
recovery remained about 6.1--6.2 seconds with roughly 143--156 physical reads
and 37--41 MiB per target recovery. Decoder init/release stayed 1/0 for video
and audio. The 16 MiB experiment was reverted; the remaining long seek delay is
MPEG-TS timestamp/demux discovery and moves to the source-comparison phase.

## In-client current-video diagnostic checkpoint (2026-09-12)

The active playback long-press panel now has a distinct play/pulse
**Test Current Video** icon in shared, Android TV, and no-touch layouts. The
release-safe runner uses the current `MiniPlayerPlugin` and current loaded media
instead of an MCP-only path. It captures baseline/cadence health, pause/resume,
safe reversible first/away/repeat seeks, landing and recovery timing, frame
output, buffer/source reads, Pull reuse/cache, active decoder, display and sync
state. It skips unsafe DVD-menu/short-media checks and restores the original
position and play/pause state. Exceptions and player-session replacements are
contained and recorded instead of crashing playback.

Each run writes one redacted report through `CurrentVideoTestStore`; the newest
four are included in manual diagnostic ZIPs and Always/On-request SMB exports.
Physical ONN v1 validation used Media3 Pull/hardware with
`MeetthePress-65149351-0.ts`: 6 passes, zero warnings, zero skips, 9889 ms. The
first/repeat seek recovered in 360/362 ms, the away seek in 2199 ms, and the
player retained `c2.amlogic.mpeg2.decoder`. The inspected bundle
`artifacts/firetv/onn-current-video-test-diagnostics.zip` contains
`current-video-tests/test-1.txt` and no media path/server address. The current
APK SHA-256 before the documentation-only edits is
`22846c02f0066abb083dfcf6ab344d8ab7441b1f66b5e640c36863dcbc3f0f48`.

## ONN stock-server MPEG-2 seek checkpoint (2026-09-12)

The stock `.175` `Meet the Press` OTA MPEG-2/AC-3 recording has now run through
Media3, legacy ExoPlayer, GSY/Media3, and GSY/legacy-Exo on ONN v1. Each path
selected `c2.amlogic.mpeg2.decoder`, retained hardware video plus decoded audio,
and recovered from its applicable seek, skip, and pause checks.

The preserved legacy-GSY reproduction is
`artifacts/firetv/onn-meet-the-press-gsy-legacy-isolated.json`. During the right
skip, physical Pull reads continued, but the 10-second watchdog replaced the
extractor anyway. That caused 42 additional opens, about 83 MiB of reads,
18.9 seconds of read wait, and a recoverable
`ERROR_CODE_PARSING_CONTAINER_UNSUPPORTED`; video recovery took 21.55 seconds.
Both Exo generations now consult `PullSeekRecoveryPolicy`: a buffering watchdog
defers when the datasource has advanced since arming and completed a physical
read within the bounded grace window. Stale/no-progress cases retain the old
reprepare recovery. Core unit tests cover active, stale, unchanged, unknown, and
non-monotonic observations.

The exact post-fix repeat is
`artifacts/firetv/onn-meet-the-press-gsy-legacy-postguard-repeat1.json`: recovery
completed in 844 ms with three reads/1.5 MiB, no parser error, no reprepare, and
no video decoder release/reinitialization. The broader before/after artifact is
`onn-meet-the-press-gsy-legacy-active-io-guard.json`. Independent 15-second
full-screen HDMI evidence is
`onn-meet-the-press-post-active-io-guard.mp4` with its three-frame contact sheet.
The runtime tuning override used for diagnosis is reset; normal defaults are
active. The next active item is the bounded same-file stream/seek-hint cache,
followed by Kodi/VLC/FFmpeg/Media3/legacy-Exo source comparison. Reference
players must not be launched for this work. MX Player is closed source, so it
is excluded as a rule or code source; a user's successful MX playback remains
useful only as evidence that the device and media are capable.

## TV diagnostic export and issue-report checkpoint (2026-09-12)

The Android client now creates bounded, redacted support artifacts without
requiring email or a file-manager app on the TV. Media, configuration, and
diagnostics SMB destinations remain independent. Diagnostics has its own URL,
anonymous-or-credential authentication, test action, and Off/On request/Always
mode. On-request output is one ZIP with logs, playback traces, a live player
snapshot, redacted device/configuration metadata, and checksums. Always mode
uses one rotated UTF-8 session log, an app-private pending spool, atomic SMB
replacement, bounded local/remote retention, and checkpoints at the periodic
interval, STOP, playback error, app background, and exit.

The long-press remote panel's bug icon is immediately beside the triangular
Video Info icon in the shared, TV, and TV no-touch layouts. Physical ONN
evidence is `docs/images/diagnostics-long-press-menu.png`; selecting it opens
the dialog shown in `docs/images/diagnostics-export-dialog.png`. The GitHub
playback issue form and `docs/PLAYBACK_DIAGNOSTICS.md` explain the complete
no-email workflow.

Physical diagnostics-SMB validation on ONN reported URL 4 ms, DNS/connect
190 ms, authentication 184 ms, share open 83 ms, write/read/hash/delete
377 ms, total 916 ms, with verified cleanup. A reserved unreachable address
produced a redacted DNS/connect failure and a pending local spool whose size
and SHA-256 survived `am force-stop`. Relaunching with the real destination
automatically uploaded and removed the old pending file. The client was
restored to On request mode and all exact local/remote validation artifacts
were removed. The final gate passes 514 project/static tests, 73 MCP/workflow
tests, project validation, a clean 60-task APK build, GitHub issue-form YAML
parsing, physical icon activation, and `git diff --check`. The resulting APK
SHA-256 is
`27db1fd90d8617fdbc9d186b3d21cdd9c7425d57fbacb0bda4426b25a6258`.

## ONN long-recording and debug-reconnect checkpoint (2026-09-12)

The V1 ONN client is fully commissioned for ADB/MCP and has a unique
MiniClient ID. Debug-driven server changes no longer race the previous player
activity's teardown: the client explicitly closes the old connection, finishes
the resumed OpenGL/GDX player activity, and launches the replacement connection
after a bounded 750 ms delay. Physical switches `.175 -> .232 -> .175` each
created a new live connection generation without an immediate close request.

The reported persistent timeline/OSD was tested with the completed 5.5-hour
`ReconstructionAmericaAftertheCivilWar-48000171-0.ts` recording. Stock `.175`
and Vibe `.232`, Wait-for-playback On/Off, smooth FF, Stop, restart, and a
separate idle window all cleared the OSD normally on ONN. Vibe server logs show
`setPlaybackRate(4.0)` during shuttle and `setPlaybackRate(1.0)` at Stop and
Play, while client telemetry returned to `playbackRate=1.0`. This establishes
that recording duration and a stale normal shuttle rate are not sufficient to
cause the forum report; it is a non-reproduction, not a claim that the affected
Fire TV case is fixed. Evidence is under `artifacts/firetv` as
`onn-vibe-long-osd-shuttle-stop-restart.mp4` and
`onn-vibe-long-osd-idle-after-restart.mp4`, with matching contact sheets.

HDMI capture now uses the compiled sibling Vibe FFmpeg through
`capture_hdmi_validation.cmd` and its Python implementation. Do not launch VLC
for capture or media inspection.

## ONN encoded-audio checkpoint (2026-09-12)

ONN v1 `192.168.10.141` is commissioned as alias `onn_v1`, MiniClient ID
`44:45:56:30:30:35`, against unmodified SageTV `.175`. `Meet the Press`
reproduced a false-healthy AC-3 passthrough state: renderer counters advanced,
but the Amlogic HAL logged invalid raw frames and HDMI capture measured only
digital silence (`-91.0 dB` mean, `-84.3 dB` peak). Media3 and legacy
ExoPlayer now default to a PCM-only AudioSink capability policy and prefer the
bundled FFmpeg audio renderer, while video remains on
`c2.amlogic.mpeg2.decoder`. Passthrough is still an explicit user choice by
disabling `Decode encoded audio to PCM` in that player's settings.

Physical captures under `artifacts/firetv` prove the result:
`onn-meet-the-press-no-audio-baseline.mp4` is silent;
`onn-meet-the-press-ffmpeg-pcm-audio.mp4` measures `-27.0/-11.6 dB` mean/peak;
`onn-meet-the-press-legacy-exo-audio.mp4` is the silent legacy baseline; and
`onn-meet-the-press-legacy-exo-pcm-fixed.mp4` measures `-26.1/-10.1 dB`.
IJK and the GSY Media3/legacy delegates also have independent captures with
real program audio. Their applicable seek/FF/REW/pause/resume gates pass.

The complete video/DVD fixture matrix is intentionally deferred until the
targeted ONN and Kodi/VLC/FFmpeg-derived corrections are stable, as section 3 of
`TASKS.md`, so it is run once as a release gate rather than after every small
player change. NVIDIA Shield Tube and ONN 4K Pro must receive the same matrix
with separate aliases/client IDs; no Git commit or push is authorized yet.

## Clean-build/non-Pro stock-server closure (2026-09-12)

The complete validator and clean 60-task Dev APK build pass. The installed APK
is 50,449,749 bytes with SHA-256
`114d84471b4fd4854c8258e6a9e843bbb2c5788ab592e8114e1e3cf22f5403cf`.
After a clean install on non-Pro Fire TV `.25`, stock SageTV `.175` accepted
the normal MiniClient session and stock-compatible `ALADDIN` MediaFile launch.
Native/hardware Media3 selected `OMX.MTK.VIDEO.DECODER.MPEG2`; the bounded
cadence window advanced 36,546 ms media time over 36,306 ms wall time
(1.0066x), emitted 1,740 video and 1,134 audio outputs, and added zero video
drops, skips, or release gaps. Structured evidence is
`artifacts/firetv/nonpro-aladdin-final-clean-build.json`.

The independent USB HDMI capture is
`artifacts/firetv/nonpro-aladdin-final-clean-build.mp4`: 34.726 seconds,
1920x1080 H.264 video plus AAC audio. Its sampled frames show active main-title
video throughout the capture. The app session was then stopped cleanly.

## Native-DVD NVIDIA/Fire TV cadence closure (2026-09-12)

The Kodi-derived missing-PTS repair is now retained as a decoder-family rule,
not a device-model profile. `Auto` covers MediaTek OMX/Codec2 and NVIDIA
OMX/Codec2 MPEG-2 implementations, while explicit `On` and `Off` remain usable
for physical A/B testing. The NVIDIA Shield Tube `.68` passed stock-server
Aladdin Native/hardware playback with `OMX.Nvidia.mpeg2v.decode`: 30,530 ms of
media over 30,112 ms wall time (1.0139x), 1,098 video outputs, 941 audio
outputs, zero dropped frames, and zero sustained/non-positive release gaps.
Independent HDMI evidence is
`artifacts/firetv/shield-aladdin-auto-nvidia-final.mp4`; structured evidence is
`artifacts/firetv/shield-aladdin-auto-nvidia-final.json`.

The affected non-Pro Fire TV `.25` regression also passes with
`OMX.MTK.VIDEO.DECODER.MPEG2`: 31,042 ms of media over 31,294 ms wall time
(0.9919x), 1,501 video outputs, 978 audio outputs, and zero drops, skips,
sustained gaps, or non-positive release intervals. Evidence is
`artifacts/firetv/nonpro-aladdin-auto-post-nvidia-rule-cadence.json`. An earlier
run failed only because the stock `.175` server does not implement the private
debug-only exact 8:00 positioning event; startup, decoding, and cadence were
healthy. The production DVD/STV seek controls are not replaced by that test
hook.

## NVIDIA UK DVB checkpoint (2026-09-12)

Unmodified SageTV `.175` and NVIDIA Shield Tube `.68` now pass the supplied UK
DVB recordings through Media3, legacy ExoPlayer, GSY/Media3, and
GSY/legacy-Exo Pull hardware paths. `Breakfast` proves a leading MPEG-L2 NAR
track does not displace the English AC-3 primary track; `Classic Holby City`
proves English MPEG-L2 primary selection over NAR; `Taskmaster` provides the
long seek fixture. All three expose the real DVB bitmap track, and the long
fixture passes same-session subtitle Off/On plus FF/REW with advancing NVIDIA
H.264 output and advancing audio. Representative captures are
`20260912-163350_caption-media3-pull-visible.png`,
`20260912-163526_caption-exoplayer-pull-visible.png`,
`20260912-163719_caption-gsyplayer-pull-visible.png`, and
`20260912-163838_caption-gsyplayer-pull-visible.png` under
`artifacts/firetv`.

Two defects were corrected during that gate. Playback health now ignores
disabled renderers before reading decoder counters, so an unused extension can
no longer erase the active NVIDIA or FFmpeg renderer evidence. Completed stock
recordings now use the datasource's observed SIZE-growth result for seek
policy, not the ambiguous legacy OPENURL hint; this prevents a full TS
reprepare on ordinary seek and retains the current source for a duplicate
startup SEEK 0. Core seek-policy tests and the debug APK build pass.

At this checkpoint DVB Teletext was still an explicitly unsupported boundary:
Kodi owned a separate Teletext decoder/player path, VLC used libzvbi, and the
bundled Android FFmpeg extensions were audio-only. That boundary was
subsequently closed by the pure-Java, stock-server-compatible Level-1/page-888
implementation documented in the 2026-09-14 DVB Teletext checkpoint above.
The implementation does not copy or link Kodi/VLC decoder code and does not
disguise injected ATSC declarations as Teletext. DVB bitmap and Teletext remain
separate selectable track types. MX Player remains closed-source comparison
evidence only.

The Media3 FFmpeg audio AAR now has a complete release boundary in
`THIRD_PARTY_NOTICES.md`, `docs/DEPENDENCY_AUDIT.md`, and
`third_party/source-offers/README.md`. Its component-only rebuild script is
`source/dev/media3/buildffmpegext.sh`; it pins AndroidX Media 1.11.0, the exact
FFmpeg 6.0 commit, NDK 26.1, the decoder list, and the distinct
`libmedia3ffmpegJNI.so` package name. Static checks reject missing source/hash
records or accidental inclusion of FFmpeg video decoders.

## GitHub Pages latest-APK checkpoint (2026-09-11)

`docs/index.html` is the repository's stable latest-APK landing page. It calls
the public `releases/latest` API, accepts only the established
`OpenSageTV-Vibe-Android-Client-v*.apk` asset name, exposes a manual download
button, then performs a browser redirect. A permanent latest-release link and
safe text-only error state remain usable if automatic navigation or the API
fails. GitHub Pages is configured to serve `/docs` from `main` with HTTPS
enforced. The resulting URL is
`https://opensagetv-vibe.github.io/opensagetv-vibe-android-client/`.
This host-only addition does not change the APK; the checkout's existing
`REQUIRES_BUILD=true` still reflects the earlier v0.5.91 Android discovery
change. The completed gate passes 507 repository tests, 72 MCP/workflow tests,
Core Gradle tests, structural validation, and a clean 60-task build. The APK
remains byte-identical at SHA-256
`9d102efcbb5910df58e6286aa4e78086e770b01525be3d4bf71b1e6c951d8073`.
Repository checks and Pages deployment passed at commit `9c58061`; the live
page returned HTTP 200 and selected
`OpenSageTV-Vibe-Android-Client-v0.5.90.apk` from public release `v0.5.90`.

## Directed-broadcast server discovery checkpoint (2026-09-09)

The v0.5.91 client sends the unchanged SageTV `STV` discovery request to both
the legacy IPv4 limited broadcast and every unique directed broadcast address
reported by an active non-loopback interface. This covers Fire OS/network
stacks that do not forward `255.255.255.255` while preserving stock-server
protocol compatibility and manual/direct connection behavior. Duplicate
responses are collapsed by address, advertised port, and locator ID. A broken
or stale interface cannot prevent attempts on the remaining targets.

Focused Core tests and the complete host test suite pass. The clean APK has
SHA-256 `9d102efcbb5910df58e6286aa4e78086e770b01525be3d4bf71b1e6c951d8073`.
After a clean uninstall/install on non-Pro Fire TV `.25`, Android package
metadata reports `0.5.91-DEV-DEBUG` and a fresh launcher discovery lists stock
`.175` and isolated Vibe `.232` exactly once. Screenshot evidence is
`artifacts/firetv/20260910-001956_20260909-directed-discovery-clean-install.png`.

## Stock-server all-player MKV checkpoint (2026-09-09)

The v0.5.90 APK retains the physically proven v0.5.89 player source and plays
ordinary MKVs without a modified server. The
strict aggregate report is
`artifacts/firetv/20260909_stock_mkv_all_player_matrix.json`. On non-Pro Fire
TV `.25` against unmodified SageTV `.175`, `The Lion King` (H.264/AAC,
5,303,721 ms) passed 28/28 startup/control checks and `Scream_1`
(MPEG-2/AC-3, 6,656,404 ms) passed all 28 checks across legacy Exo, Media3,
IJK, and GSY Auto/Media3/legacy-Exo/System selections. One GSY/Media3 forward
seek on `Scream_1` recovered slowly in 15.352 seconds after 18.510 seconds of
Pull datasource read wait; no case crashed, exhausted the watchdog, or failed
to recover. MTK hardware AVC/MPEG-2 decoder identity is proven for the
Exo/Media3-backed cases. IJK's legacy health API proves control/timeline
recovery but does not report its decoder name; the existing AFTMM rule
intentionally rejects that device's broken MPEG-2 MediaCodec and falls back to
bundled FFmpeg. GSY System selection uses the datasource-compatible Media3
backend for Pull, which the report records rather than claiming native Android
System MediaPlayer playback.

Use `dev.cmd mcp-stock-mkv-matrix` (or the shell equivalent) to repeat the
gate. It reads `fixtures.mkv_searches` from the private TOML and uses stock
Sagex `Watch`, avoiding STV-dependent Search keyboard navigation. The common
matrix verifies the active post-launch configuration and retries one clean
apply/connect cycle when a stale prior setting is observed. These are host
workflow changes only; no Android player source changed. v0.5.90 rebuilds the
APK so GitHub provides an installable asset matching the current version. The
clean APK SHA-256 is
`7d2343d20bee7decb285ddb0a8631c8cf97da3c84616aecc39826b6b090a1469`;
inspection passes, and the exact artifact installs and launches on `.25` with
device package metadata `0.5.90-DEV-DEBUG`. The local gate
passes 503 project tests, 72 MCP/workflow tests, Core Gradle tests, structural
validation, manifest verification, and diff checks.

Stock SageTV supplied valid durations and seek targets. A separate `The Lion
King` entry on the modified test server was indexed as a 1 ms Matroska file
with no streams, so that server could only request a 1 ms seek. Treat that as
invalid server library metadata, not a player-side MKV failure. Prefer
stock-compatible client/protocol behavior; optional Sage.jar/MIM changes are
last-resort enhancements and must retain a safe stock fallback.

All generated video, caption, audio-codec, Kodi-codec, and authored-DVD
regression fixtures now live beneath
`/var/media/OpenSageTV_Vibe_Tests` / SMB share directory
`OpenSageTV_Vibe_Tests`. The obsolete authored-DVD backup was moved to the SMB
recycle directory; real recordings and commercial DVDs were not moved. The
post-move local gate passes 496 project tests, 72 MCP/workflow tests, and Core
Gradle tests.

## MCP connection reuse checkpoint (2026-09-09)

`dev_connect_server` now returns the existing healthy session when its address
and port already match and no renderer switch was requested. This prevents a
short follow-up MCP process from replacing the MiniClient sockets established
by the preceding process. Explicit renderer selection retains the established
reconnect path, and unavailable/older state snapshots safely fall through to
normal connect behavior. Unit tests and the physical MCP smoke test on non-Pro
Fire TV `.25` pass. This is MCP host tooling only; the v0.5.89 APK is unchanged.

## SageMC HOME and user-pause lifecycle gate (2026-09-08)

The lifecycle runner now accepts `--repeat 0` so HOME/background behavior can
be gated independently from the server's optional exact-watch replay loop. On
non-Pro `.25` against isolated `.232`, Media3/hardware Pull preserved the exact
MiniClient connection, hid/released and recreated the surface, resumed
advancing A/V after HOME only when playback had been active, preserved an
explicit user pause without emitting an automatic PLAY, and completed clean
teardown. The follow-on same-file replay remains a separate Core activation
gate rather than invalidating this lifecycle evidence.

## SageMC native DVD control completion (2026-09-08)

Native Media3/hardware DVD pause and resume pass on non-Pro Fire TV `.25` and
isolated server `.232`. Playback paused at 6,976 ms, resumed with both backend
play signals true, and advanced to 18,168 ms with renewed audio/video output.
The complete matrix, including STOP cleanup, is
`artifacts/firetv/sagemc-dvd-pause-resume-20260908-rerun.json`.

DVD Return was then verified visually on the commercial
`SCOOBY_DOO_AND_BATMAN` disc. The Sage command path opened the root menu, moved
RIGHT to Languages, selected its submenu, and returned to the root with
`dvd_return`. The four screenshots are `20260908-115225_screen.png` through
`20260908-115251_screen.png`; structured evidence is
`artifacts/firetv/sagemc-real-dvd-return-20260908-horizontal.json`. Earlier
transport-green attempts using DOWN were rejected after screenshot review
because this disc's root buttons are horizontal. Physical video evidence,
not merely an active player object, is the completion criterion.

SageMC may keep the stopped player object after HOME closes `StopPopup`.
`mcp_disc_test.py` now accepts that cleanup state only after the exact popup
was observed and dismissed and both `health_isPlaying` and
`health_playWhenReady` remain false. Full teardown is still accepted normally.
The combined playback-automation/DVD-protocol suite passes all 106 tests.
The complete post-change local gate also passes: 494 project/static tests, 70
MCP tests, Core Gradle tests, structural validation, and a clean 60-task APK
build. Because this slice changes only test automation and durable documents,
the rebuilt APK remains byte-identical to v0.5.88 with SHA-256
`f1791bf74cefc1c8ca98718c75912e2e7d4f0c12dc8de26ae7522f8cce247e3b`.

## SageMC retained-player interoperability (2026-09-08)

SageMC leaves a stopped MiniPlayer loaded behind `StopPopup`. The debug-only
exact-file helper now treats that player as stopped only when
`health_isPlaying=false` and `health_playWhenReady=false`, then sends the
neutral HOME command and waits for the popup to close before issuing the next
watch request. It reports `retainedStoppedPlayer` and `stopPopupDismissal`, and
fails closed if the old backend remains active or the popup remains open. The
focused 33-test MCP playback-automation suite and Python compilation pass.

The resulting physical run proved that the popup no longer consumes the next
request. It also exposed a separate server behavior: a redundant watch request
for the same stopped MediaFile returns success without restarting playback.
That correction belongs to the opt-in Vibe Core commissioning event and is
being physically gated on isolated server `.232`; stock `.175` remains
untouched.

## Post-release SageMC automation compatibility (2026-09-08)

The shared physical MCP root guard now accepts either stock `Main Menu` or SageMC's
historical `Dynamic Menu by nielm` as an idle automation root, while retaining
the connected/no-player/no-popup/no-text-input safety checks. Connection-order,
playback, Media3/player/tuning matrices, SMB A/B, embedded-preview, lifecycle,
and session runners all consume that one guard. The focused 38-test
playback-automation suite passes. Exact-file Media3 Pull and stock-compatible
Live TV both completed through SageMC on non-Pro Fire TV `.25` against isolated
server `.232`; the Live TV gate verified stable full-screen advancing audio and
video. Visual exact-file evidence is
`artifacts/firetv/20260908-085858_collect_screen.png` with matching trace and
system diagnostics. The first UI matrix also rendered Home, Guide, Recordings,
Schedule, Search, Video Library, Setup, Guide navigation, and recording details;
its screenshots use the `20260908-0914*` through `20260908-0917*` artifact names.
This is test-harness compatibility only; it does not alter the APK or playback
implementation.

## GitHub v0.5.88 release (2026-09-08)

Growing-file seek is corrected and physically gated on the commissioned
non-Pro AFTMM/API-25 Fire TV (`192.168.10.25:5555`, DEV001) with hardware
decoding. The completed-file Pull matrix at
`artifacts/firetv/20260907_all_player_pull_hardware_seek_matrix.json` ran seven
player/engine selections and all 42 absolute seek, forward, backward,
pause/resume, Comskip-right, and Comskip-left checks recovered. Stock `.175`
growing Live TV then passed server-owned rewind/forward on legacy ExoPlayer,
Media3, IJK, GSY Auto, GSY Media3, and GSY Legacy Exo. The guarded GSY System
selection is deliberately a compatibility fallback on this device: its native
probe records `GenericSource: Failed to init from data source` and
`android_system_player_error`, then Media3 hardware playback recovers.

IJK's native bridge must expose the current growing file size to FFmpeg; `-1`
causes the demuxer to cache the source as permanently unseekable. After a
successful seek, only a proven backward raw-clock discontinuity enables the
segment-relative clock offset. The final strict IJK run rewound 8,190 ms and
advanced 11,823 ms. The live test now promotes and verifies full-screen output
before seek measurement because its earlier timeline-only verdict passed while
HDMI still showed an STV menu. Corrected visual evidence is
`artifacts/firetv/20260908_ijk_live_seek_fullscreen.mp4` and its contact sheet.

Local release gates are green: 494 project/static tests, 70 MCP tests, Core
Gradle tests, validation, and a clean 60-task build. The APK is
`artifacts/firetv/OpenSageTV-Vibe-Android-Client-debug.apk`, SHA-256
`f1791bf74cefc1c8ca98718c75912e2e7d4f0c12dc8de26ae7522f8cce247e3b`.
Standalone CI repairs are included. GitHub Repository checks run `34194405901`
passed from a clean standalone checkout, including the repaired
`source-contracts` job. The deterministic source archive, development-signed
APK, checksums, and review bundle were independently inspected before the
`v0.5.88` GitHub release was tagged.

## GitHub v0.5.87 release (2026-09-07)

The final source tree, deterministic source archive, development-signed APK,
release manifest, and SHA-256 checksums are published from the `main` branch
under tag `v0.5.87`. This is a GitHub source/APK release; Amazon Appstore and
Google Play submission remain explicitly deferred in `TASKS.md`.

## Final playback-recovery regression (2026-09-07)

The remaining executable playback gates are complete on the commissioned
AFTMM/API-25 Fire TV (`DEV001`). The Fire TV Pro retains its independent
`DEV002` client ID and was not used by the final automation.

STOP followed by PLAY now exercises the actual SageTV retained-session
contract. Media3, legacy Exo, IJK, and guarded GSY/System pass Pull, Push, and
Fixed with hardware MPEG-2 output. Media3 and legacy Exo also pass SMB Direct;
their SMB/shadow sessions remain open across STOP and close only on terminal
FREE/DEINIT. IJK avoids its native 0.8.8 `stop()`/`prepareAsync()` crash path by
pausing and retaining the loaded decoder/source until DEINIT. IJK and
GSY/System perform resume-time Surface work on the Android UI thread and reject
stale callbacks. The physical runner clears old logcat before each session so
an earlier tombstone cannot fail a healthy rerun.

Media3 distinct-file switching passed over Pull and SMB Direct from the
generated caption fixture to `MeetthePress-65149351-0.ts`, retained
`OMX.MTK.VIDEO.DECODER.MPEG2`, and recorded zero fallback. Full replacement for
legacy Exo, IJK, and guarded GSY/System passed across Pull, Push, and Fixed.
All four player selections passed real Vibe-server tuner transitions limited
to 2.1 -> 5.1 -> 2.1. An unmodified stock server cannot acknowledge the
test-only Vibe channel event, so `mcp-live-test --current-channel-only` now
proves ordinary Live TV independently; Media3 and legacy Exo both passed with
advancing A/V. The normal startup timeout covered the bounded legacy SIZE
growth probe and HDD wake delay without an unbounded wait.

Caption regression passed without an Android enable gate. On stock `.175`,
Media3 and legacy Exo each passed SageTV/STV Off -> CC1 -> CC2 -> Off -> CC1
while event 225 continued and the local duplicate overlay stayed detached. On
Vibe `.232`, both passed continuous event-225 delivery from the generated A/53
fixture. Automated STV-state cycling is intentionally a stock-server evidence
path here because `.232` has no configured Web/Sagex endpoint; the underlying
Vibe callback gate itself passed.

Final local results: 489 project/static tests, 70 MCP/workflow tests, Core
Gradle tests, project validation, strict debug APK inspection, and a clean
60-task build all pass. APK:
`artifacts/firetv/OpenSageTV-Vibe-Android-Client-debug.apk`; SHA-256:
`8953aaef148c45fb035b5bad048daf062152f0ac0cb9deaebcaebcffd4e6a006`.

## Unified local commissioning environment (2026-09-07)

`config/firetv.toml` is now the only local commissioning/regression settings
file. It is ignored and excluded from packages. Its schema-2 form supports
multiple named/aliased Android clients and SageTV servers; each server keeps
its Web/Sagex details and flat `smb_*` fields in the same table, so changing
`active_server` cannot accidentally retain another server's SMB credentials or
mapping. A selected device may supply its own automated client ID. The old
root `device` format is still accepted.

All physical Python runners derive the default SageTV address and MiniClient
port from the selected server. The session, SMB A/B, fast-switch, and playback-
rate workflows also consume that server's SMB mapping/credentials. Sagex and
the stock Web Interface match credentials by the server address. Use
`SAGETV_TEST_DEVICE_ALIAS` or `SAGETV_TEST_SERVER_ALIAS` for a one-shell
selection override. `dev.cmd config-check --summary` prints only a redacted
view.

New contributors run `commission_test_environment.cmd` or
`./commission_test_environment.sh`. The first invocation creates the ignored
file from the sanitized example and exits for editing. Subsequent runs validate
the configuration and unified toolchain, create/reuse canonical regression
fixtures, and run test/validate/build; install/launch is opt-in. It never
publishes or overwrites remote SMB media automatically. Durable instructions
are `docs/TEST_ENVIRONMENT.md` and `docs/COMMISSIONING.md`. Acceptance passed
487 project tests, 70 MCP/workflow tests, Core Gradle tests, both shell syntax
checks, PowerShell parsing, and the real bounded
`commission_test_environment.cmd -SkipFixtures -SkipBuild` preflight on the
selected AFTMM/API-25 device. The completed TOML/commissioning item has been
removed from `TASKS.md`.

## STOP/restart and SageMC startup OSD diagnosis (2026-09-07)

SageTV STOP is not terminal: stock Core may later issue SEEK/PLAY against the
same loaded MiniPlayer without sending another OPENURL. Android previously
ended the playback session generation at STOP, so the later PLAY was rejected
as stale and produced a black stall. STOP now advances only the operation
token; FREE/DEINIT remains the terminal session boundary. Physical `.25`
testing against stock `.175` confirmed STOP, restart at zero, prepare from
idle, and a new first frame.

A second captured symptom was only cosmetic. On a never-watched recording,
SageMC 169 briefly displayed `1:22:00` at the end of a `1:02:00` airing before
correcting to zero. Twelve bounded startup trace replies from Android were all
exactly zero, with no EOS or end seek, while the server opened its OSD during
its initial zero-duration window. The stock SageTV7 STV did not reproduce it.
The opt-in **Wait for playback before first OSD** setting now coalesces the
first playback-OSD presentation until the active backend reports its first
presented video frame, with a hard five-second failure release. The guard is
enforced at both `flipBuffer()` and the actual
OpenGL/libGDX render boundary so an already-pending render request cannot expose
the stale frame. A successful MiniPlayer load also re-arms the guard when
SageMC keeps `MC MediaPlayer OSD` active across a file switch and therefore
does not emit a second menu-entry transition. It does not change the player
clock, seek target, protocol
reply, or STV state, and it has no per-frame player query after the bounded
startup window. The earlier clock-based release remained too early and menu-
entry-only arming missed consecutive files when SageMC retained the same OSD.
Physical `.25` testing against stock `.175` confirmed the load-triggered first-
frame release removes the visible end-to-zero jump. Evidence is also preserved
under `artifacts/firetv/20260907-234226_sage-mc-start-osd-first-frame_*`. MCP now provides
`dev_reset_media_watch_state`: its unconfirmed call is read-only and returns a
warning; `confirm=true` clears the complete Watched/resume row for one explicit
MediaFile through Sagex or Nielm's stock Web Interface. Evidence is
`artifacts/firetv/20260907-zero-start-watch.mp4`,
`artifacts/firetv/20260907-zero-start-watch-flash.png`, and
`artifacts/firetv/20260907-210419_player_playback-trace.jsonl`.

The associated backend-parity audit covers all selectable player paths.
Media3 and legacy ExoPlayer use their rendered-first-frame callbacks; IJK and
GSY/System use their native video-rendering-start callbacks; the GSY adapter
delegates the resulting state. The audit also corrected GSY forwarding for
explicit growing-file metadata and the complete extended player contract.
These code/host gates cover every backend, while the physical confirmation
above is specifically Media3/Pull/hardware on `.25`; the broader player/mode
matrix remains active in `TASKS.md`.

## SageMC Guide texture lifetime and channel-logo optimization (2026-09-07)

Stock server `.175` with SageMC exposed two related OpenGL defects on the
commissioned AFTMM/API-25 `.25`. Guide background textures were sometimes
black because `ImageCache.unloadImage()` nulled a shared holder on the protocol
thread before the GL thread executed its queued draw. Image disposal is now
owned by each renderer; OpenGL and libGDX enqueue it after earlier draws, and
OpenGL deletes its texture on the owning GL context.

SageMC's channel-logo files are commonly 1024x768 despite being displayed as
small Guide thumbnails. Full decode/upload consumed about 3 MiB per logo and
the 64 MiB logical cache repeatedly churned while paging. OpenGL now recognizes
only the stable `ChannelLogos` resource-cache path, samples those bitmaps to a
maximum 256-pixel edge, and retains the original logical dimensions for SageTV
source rectangles. Other artwork remains unchanged. The default logical image
cache is now 128 MiB; persisted user choices remain authoritative.

The exact physical build (`45b8898a8c2d47a341dde01c46853315c935f9da23f67d5e5e880b3a833012dd`)
is installed on `.25`. The initial and three-page SageMC Guide checks show the
correct blue background, sharp logos, and correct selection cells. No texture
render exception, fatal error, slow image decode, or slow texture upload was
logged. `dumpsys meminfo` reported GL memory near 39 MiB after the change,
versus about 115 MiB in the reproduced pre-optimization state. Evidence is
`artifacts/firetv/vibe-guide-opt-first.png`,
`artifacts/firetv/vibe-guide-opt-nav.png`, and
`artifacts/firetv/vibe-guide-opt-paged.png`.

## Persistent trace and stock full-file switching (2026-09-07)

A stock `.175` SageMC file switch was captured with SageTV's generic
`sage.PlaybackException`. The server log supplies the decisive cause: after
closing the prior MiniPlayer it waited for a new player socket, could not open a
connection to `.25`, requested a media reconnect, and timed out in
`MiniPlayer.load()`. Android previously waited for TCP EOF after replying to
DEINIT. It now breaks that read loop after the reply and immediately registers
a fresh media socket. A repeated switch later found that Exo media-session
release could itself block the media-command thread before that reply was
written: Media3 and legacy Exo now deactivate/release `MediaSessionCompat` on
Android's main thread, after the protocol path is free to answer DEINIT. The
same capture also proved why stock resume began at zero. Both Exo
implementations called `seekTo()` before attaching the new
MediaSource, so source attachment discarded the old-timeline seek. In addition,
stock SageTV provides no explicit active-file metadata and the compatibility
fallback marked every `.ts` as growing. Publishing unknown length for a
completed transport stream prevented the extractor from seeking even after the
source-attachment order was corrected. The queued position is now supplied to
`setMediaSource(source, position)` atomically, and all four Pull bridges verify
the legacy-only active-file guess with one bounded 750 ms SIZE-growth probe.
Explicit Vibe metadata remains authoritative.

The debug APK now writes a bounded app-private `playback-trace.jsonl` on a
low-priority worker. One 2 MiB current file and three rotations retain exact
events through player teardown; URI credentials/secrets are redacted. Every
record includes wall/monotonic timing, connection/reconnect and playback
generation, positions/duration/buffering, state, surface, and decoder counters.
Seek and OPENURL records include useful sanitized detail. Player-diag and MCP
diagnostic bundles export all rotations; MCP can query status, persistently
enable/disable new records without deleting evidence, or clear only the trace
files. Analysis sorts asynchronous records by event time while retaining an
out-of-order count and checking actual sequence loss.

Physical AFTMM/API-25 `.25` results against unmodified `.175` are complete:

- Meet the Press: requested/resumed at 1,274,317 ms; first physical read was
  byte 828,250,732 and hardware MPEG-2 A/V advanced.
- Direct switch to `VibeSeekTest-1080i-MPEG2-AC3-CC`: DEINIT received a reply,
  Android recycled the media socket, reconnect succeeded, and replacement
  OPENURL arrived 48 ms after DEINIT. It resumed at 543,079 ms and rendered its
  first frame 2.18 seconds after the server seek with no traced error.
- A stock live recording changed SIZE from 1,349,612 to 1,419,964 during the
  750 ms probe, remained open-ended, and continued hardware video/audio. The
  runner's channel-identity failure is expected because `.175` lacks the
  Vibe-only debug channel-event acknowledgement, not because playback failed.
- Six consecutive stock SageMC full switches on `.25` crossed Media3 hardware
  MPEG-2 sessions without an exception. Every DEINIT was followed immediately
  by `media_socket_recycle_after_deinit`, `.175` accepted every replacement
  socket/OPENURL, and the server recorded zero `PlaybackException` and zero
  `Did not find a player socket` timeout.

Evidence is in
`artifacts/firetv/20260907-154249_stock-resume-growth-fixed_*`,
`artifacts/firetv/20260907-154648_stock-file-switch-fixed_*`, and
`artifacts/firetv/20260907-154909_live-tv-failure_*`, and
`artifacts/firetv/20260907-185555_stock175-user-switch-test-followup_*`. The
installed APK SHA-256 for the repeated-switch fix is
`75e6c3119cb45ff3535f217be0b5f41ff251dfcc2ac1ec3e8f759c6f88383022`.

## Growing live-TV boundary and recovery fix (2026-09-07)

The Fire TV Pro live-TV rewind was reproduced and traced to Media3 1.11's
`StuckPlayingNotEndingDetector`. The active recording had been exposed as a
finite resource using its size at `OPEN`; after the decoder reached that stale
timeline end and remained there for 60 seconds, Media3 raised
`ERROR_CODE_TIMEOUT`. The generic retry then called `seekTo()` on the errored
player and `prepare()`, which restarted the recording at zero. No SageTV seek,
flush, client reconnect, datasource error, or server restart preceded it.

Both Media3 and legacy-Exo Pull adapters now return unknown length for a
growing recording and perform a bounded SIZE/growth check only at the actual
read edge. Pull/SMB error recovery reattaches the media source at the position
captured by the error callback; PUSH/FIXED position remains server-owned.
Media3 player retention is explicitly rejected while the current item is
growing so a program-boundary `OPENURL` receives a clean player/datasource.

The native IJK and GSY/System bridges received the equivalent growing-source
contract, with a bounded ten-second edge wait for tuner write gaps. Their
state-changing callbacks are now session-generation guarded. Physical testing
also found and fixed IJK's null media-clock dereference after release: a queued
DVD/SPU clock probe could otherwise crash the whole MiniClient while a live
program player was being replaced.

Physical AFTKRT/API-30 `.29` results against test server `.232`:

- Media3 Pull/hardware: six alternating 2.1/5.1 changes, PASS.
- Legacy Exo Pull/hardware: four alternating changes, PASS.
- IJK Pull: four alternating lifecycle changes, PASS with no crash. Its old
  runtime disables MPEG-2 MediaCodec on this model, so this is not recorded as
  an IJK hardware-decoder pass.
- GSY Auto (Media3), GSY legacy Exo, and GSY System: two alternating changes
  each, PASS; System was intentionally run last.

A separate Media3 Pull/hardware run against unmodified server `.175` remained
healthy for roughly two minutes, beyond the old 60-second failure point. Its
duration stayed unknown/dynamic, media position and reads advanced, the active
decoder was `OMX.MTK.VIDEO.DECODER.MPEG2`, and retry/read-error counts remained
zero. `.175` accepted but did not act on the Vibe debug channel event, so the
runner's final `channel_identity_not_confirmed` label is an automation/control
limitation, not a playback failure. Evidence is retained in
`artifacts/firetv/20260907-132101_pro-stock-live-growing-120s-post-fix_*`.
The installed APK SHA-256 is
`3ba4eb5f07be6481784d742fca306fbc62d1b2dd3aca582065e5f6d5f9454598`.
The same APK was finally installed on the normal AFTMM/API-25 `.25` target and
passed a two-change Media3 Pull/hardware 2.1/5.1 smoke; `config/firetv.toml` is
restored to `.25` for subsequent work.

## Fire OS service-lifecycle playback fix (2026-09-07)

The latest Fire TV Pro failure was reproduced before changing code. SageTV
displayed `sage.PlaybackException`, while Android logcat showed the actual
failure: `RejectedExecutionException` from
`Media3MediaPlayerImpl.resetLegacyCaptionsForDiscontinuity()` during
`BaseMediaPlayerImpl.load()`. `MiniclientService.onDestroy()` had terminated the
Application-owned `MiniClient.backgroundService`, even though Fire OS retained
the Application and foreground Activity. Every later `OPENURL` in that process
therefore failed before video could start. This was a client lifecycle defect,
not a `.175`/`.232` server failure and not a cost of sampling Playback Stats
CPU.

`MiniclientService` no longer shuts down the singleton client. Explicit
Application teardown retains ownership of `MiniClient.shutdown()`, and both
Media3 and legacy Exo defensively ignore executor rejection for optional legacy
caption flush/drain work during final teardown. Static lifecycle coverage
locks both rules.

The rebuilt APK passed full tests, validation, build, and APK inspection. It
then passed real hardware Media3 Pull playback on AFTKRT/API-30 `.29`; the user
confirmed playback and requested that all further testing return to non-Pro
`.25`. On AFTMM/API-25 `.25`, the same APK passed hardware MPEG-2 Pull against
Vibe server `.232` and an independently invoked stock-server `.175` Watch of
Meet the Press. The `.175` result reported advancing video/audio,
`OMX.MTK.VIDEO.DECODER.MPEG2`, a valid 1920x1080 surface, zero Pull read errors,
and no `RejectedExecutionException`, `PlaybackException`, or fatal exception.
Primary evidence is
`artifacts/firetv/20260907-002425_pro-video-exception-before-repro_logcat.txt`,
`artifacts/firetv/20260907-004801_pro-post-fix-second-open_screen.png`, and
`artifacts/firetv/20260907-005950_nonpro-stock-post-fix_logcat.txt`.

## Fire OS total-CPU compatibility (2026-09-06)

The Playback Stats CPU sampler no longer depends exclusively on aggregate
`/proc/stat`, which newer Fire OS application sandboxes may hide. It first uses
the original aggregate tick source and otherwise derives the same 0-100%
device-capacity value from `/proc/uptime` cumulative idle time and the available
CPU count. If Fire OS hides that file too, it uses cached read-only
`/sys/devices/system/cpu/cpu*/cpuidle/state*/time` counters. A source identifier
prevents a runtime source change from comparing different units. No permission,
shell helper, persistent process, or sampling outside the visible overlay was
added. The `/proc/uptime` fallback physically reported Vibe, Other, and Total
CPU on AFTMM/API-25. AFTKRT/API-30 denies both proc sources and physically
passed through the sysfs fallback; evidence is
`artifacts/firetv/vibe-pro-cpu-sysfs.png` (Vibe 1.4%, Other 44.5%, Total 45.9%
for the captured interval).

## Stock-server caption seek/placement correction (2026-09-06)

The standard legacy-extender callback path is now robust across MPEG-2 seeks.
The apparent STV placement problem was corrupted CEA-608 decoder state: MPEG-2
B-picture caption packets were reaching SageTV in decode order, and parallel
CEA-608/708 extractor callbacks could repeat non-adjacent packets. The bridge
now keeps a bounded exact duplicate history and sorts pending callbacks by PTS.
Both Media3 and legacy Exo extractor wrappers also discard incomplete caption
samples at every extractor seek, while the player-level reset clears read-ahead
and resets the stock SageTV decoder before new packets are delivered.

Physical AFTMM/API-25 `.25` validation against unmodified server `.175` passed
the STV Off/CC1/CC2/Off/CC1 sequence and FF/REW/FF2/REW2 for both hardware Pull
backends. The final Media3 evidence is
`artifacts/firetv/20260906-181311_caption-media3-pull-legacy-callback.png`; the
legacy Exo evidence is
`artifacts/firetv/20260906-181613_caption-exoplayer-pull-legacy-callback.png`.
Both show ordered roll-up captions in the normal lower-screen region after all
seeks, and their latest displayed caption is within two seconds of the burned
fixture PTS. Installed APK SHA-256:
`c44cacb8e9e8f6c784842e15a1b6d79cd1d819a417f37cfc387950a999a2b3ec`.

## Long-duration native DVD cadence closure (2026-09-06)

The reopened non-Pro Fire TV DVD cadence task is complete. The disc harness
previously capped every cadence observation at 180 seconds even when 600 was
requested; the bounded maximum is now 900 seconds and has regression coverage.
The exact installed APK played Aladdin from the same 8:00 motion scene for a
true 601.349-second observation. Media advanced 601.096 seconds (0.99958x),
hardware MPEG-2 rendered 28,837 frames with zero drops, only two isolated
skips, and no new long release gap or non-positive release interval. Audio had
zero drops and the final A/V sample delta was 131 ms. The final detailed overlay
reported approximately 7.9 seconds buffered, 7.7% Vibe CPU, and no transient
EOS. This does not reproduce a client buffer, CPU, decoder, or timestamp-drift
failure and therefore closes the current bounded task without another playback
tuning change.

Machine evidence:
`artifacts/firetv/dvd-aladdin-10m-true-long-cadence-20260906.json`.
Visual evidence:
`artifacts/firetv/20260906-dvd-aladdin-10m-sample-2m.png` and
`artifacts/firetv/20260906-183728_screen.png`. After the final clean build and
install, a separate 20-second startup/cadence/STOP smoke also passed in
`artifacts/firetv/dvd-aladdin-final-clean-apk-smoke-20260906.json`.

## Playback Stats and reopened DVD cadence investigation (2026-09-06)

The long-press Active Player Adjustments menu now owns a universal, mode-aware
Playback Stats panel. Compact/detailed persistent modes, a bounded 30-second
mode, hide, and redacted export are available. Sampling runs once per second
only while the panel is attached and is cancelled when the playback Activity
pauses or is destroyed. Common decoder, video/audio, timing, frame, display,
buffer, synchronization, and recovery evidence is joined only by the current
Pull, SMB Direct, Push/Fixed, caption, or DVD section. The three live bars show
measured media-byte activity, mode-scaled buffered playback time, and fixed-scale
device/Vibe CPU. Each value is shown only above its bar; the duplicate text rows
and invariant estimated link-capacity bar were removed. Consumer-only fields
from the visual reference are deliberately excluded. The long-press navigation
overlay also has a direct bar-chart toggle
beside the gear and CC controls. It is white when disabled and green when
active. MCP's `dev_set_active_player_overlay` supports `toggle`, `off`,
`compact`, `detailed`, and `detailed_30s`, while retaining the prior Boolean
contract. The CPU bar separates Vibe from the remainder of total device usage
on a 0-100% scale and does not poll either value after the panel closes.

The final simplified three-bar layout is physically verified in
`artifacts/firetv/20260906-154036_playback-stats-cpu-color-font-final-20260906_screen.png`.
It shows media activity, buffer health, and a 0-100% stacked CPU bar only. All
detail text uses the graph-label font and size; the sample color-matches blue
`Vibe 20.3%`, orange `Other 17.6%`, and neutral `Total 37.9%` to the bar. The
exact installed APK SHA-256 is
`8141957fb0a4d318ba9158616d390244c3d990431da34b2e6efbc71246841cda`.

The same build fixes a real Media3 release crash in which display-refresh
inspection called `getVideoFormat()` from SageTV's GFX worker. Display-mode
application is now marshaled to Android's main thread and the OFF/restore path
never queries player metadata. A clean hardware Media3 DVD start, seek, play,
and stop cycle passes in
`artifacts/firetv/dvd-aladdin-refresh-thread-fix-smoke-20260906.json`.

The actual submenu was exercised on AFTMM/API-25 `.25`. Hardware Media3 Pull
and native Aladdin DVD views were both readable over active video and contained
only their applicable transport rows. HOME removed the overlay and sampler.
Evidence is retained in
`artifacts/firetv/20260906-134458_screenshot_screen.png` and
`artifacts/firetv/20260906-135003_screenshot_screen.png`. The DVD snapshot at
about 8:00 showed a six-second decoder buffer, no renderer drops, five
cumulative release gaps, active timestamp correction, and a sampled +252 ms
A/V delta. Long-duration DVD cadence degradation reported after extended
playback is therefore reopened as the active investigation; short healthy
windows do not close it.

The direct icon and corrected grid were physically verified in
`artifacts/firetv/20260906-playback-stats-nav-icon-fixed.png`; its active green
state is in `artifacts/firetv/20260906-playback-stats-nav-icon-green.png`.
MCP toggled the snapshot state false and then true. Earlier CPU sampling
evidence remains in `artifacts/firetv/20260906-playback-stats-cpu.png`; the
final evidence and installed hash are recorded above.

## GitHub publication preparation (2026-09-05)

The public repository is a true fork of
`https://github.com/OpenSageTV/sagetv-miniclient` at
`https://github.com/opensagetv-vibe/opensagetv-vibe-android-client`. Local
`origin` points to the Vibe fork; `upstream` fetches from OpenSageTV and has a
disabled push URL. The Vibe branch is `main`; upstream history remains
available on the fork's `master` branch.

The local prepublication gate passed 451 repository/static tests, 63 MCP
tests, Core JUnit, every `dev.cmd validate` contract, a clean 60-task debug APK
build, and the strict debug APK inspector. The inspected package is
`opensagetv.vibe.miniclient.debug`; permissions are limited to network state,
Wi-Fi state, Internet, wake lock, and Android's generated dynamic-receiver
permission. The APK is development-signed as documented. Final exact-commit
hashes and GitHub release assets are recorded after the clean-tree rerun.

Public source no longer contains a preselected SMB configuration share or SMB
test username/password. Commissioning values remain in ignored
`config/firetv.toml` and must be supplied explicitly. The protected original
`C:\TMP_SAGETV_DOCKER\SageTV-MiniClient-Dev` remains untouched.

Release `v0.5.85` is published at
`https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.85`.
The exact APK SHA-256 is
`b143d8201496bd12039ebf5a452e591dfc2ec3684f5464e35dc93014abcbcd65`;
the verified source archive SHA-256 is
`311a88e1089ad18cc096f3317cdfa540c4ae307a0007009baf2e1d5fc546b0be`.

## Current physical DVD baseline (2026-09-05)

Android now has a physically commissioned implementation of the standard
legacy-extender caption producer. Media3/legacy Exo/GSY extractor delegates return raw CEA
packets through event 225 and advertise `GFX_SUBTITLES`; IJK advertises false.
This is intended to let an unmodified SageTV STV own and render CC exactly as
the hardware-extender path did, while retaining `VIDEO_CC_STATE` as an optional
compatibility extension. The exact APK passed `.25`/`.175` negotiation, raw
decoded and wire counters, the STV Off/CC1/CC2/Off/CC1 cycle, post-seek
recovery, and no-duplicate-overlay checks. Media3 passed the complete stock-STV
cycle; legacy Exo produced 1,017 events/35,096 bytes and recovered after FF in
1.02 seconds after its attached-overlay race was fixed. IJK stayed playable,
advertised no callback producer, and emitted zero event-225 bytes.

Physical remote long press is restored on `.25`. Key ownership is now at the
MiniClient Activity above OpenGL/GDX/player-surface focus, while the original
configured key maps remain authoritative. DVD menus consume only short D-pad
and Select presses. Both Android-TV navigation layouts contain Active Player
Adjustments, and the dialog treats that optional view defensively. The exact
installed APK passed an injected Fire OS hold and visibly opened the complete
navigation/player-controls overlay without a crash. It remained visible in
captures at 100 ms and one second after injection while Meet the Press played;
evidence is `artifacts/firetv/longpress-100ms.png` and
`artifacts/firetv/longpress-1000ms.png`.

The server-owned DVD seek and on-the-fly Active Player Adjustments gates pass
on the commissioned non-Pro Fire TV (`.25`). The submenu applies safe controls
immediately and uses a bounded server-owned same-position reload only for
decoder construction changes. Subtitle `+500 ms`, 29.970-to-59.94 Hz matching,
active AC-3 track selection, hardware decoder retention, and diagnostics export
were physically verified. Aladdin's HDMI output at 8:00 matches the raw VOB's
authored 3:2 film cadence and has no sustained freeze or decoder drops, so no
destructive timestamp change was made. The latest deterministic authored-DVD
matrix passes menus, title, chapters, audio, subtitles, pause/resume, STOP, and
teardown; the missing-disc safe-failure gate also passes. The stock-JAR caption
audit is complete: the original protocol does not publish the STV checkbox
state, while proprietary extenders returned decoder-extracted caption packets
through callback 225. Android now implements that callback for extractor-backed
players and retains explicit Off/CC1/CC2 controls only for IJK or failed
negotiation. The optional Vibe `VIDEO_CC_STATE` extension remains accepted.
All bounded legacy-extender semantics currently implementable and physically
testable in the commissioned environment are complete. The active local work
is the final manifest/test/validation/build refresh, followed by GitHub
remote/tag approval and, only after explicit authorization, publishing the
already prepared source and APK artifacts.

Capability-safe Media3 file switching is complete. Retained completed-file
Pull and SMB Direct replacements preserve the player/Surface and now have an
eight-second first-frame watchdog in addition to the existing asynchronous
error fallback. Either path makes exactly one normal full-player fallback;
success, release, or a superseding OPENURL cancels it. Exact APK
`c5658c7d0036107e0b30b4eaecdf6514bcec2cdc21d02e7c7b59ebf1fc739605`
passed same-fixture and distinct-file switches over both transports on `.25`
with `OMX.MTK.VIDEO.DECODER.MPEG2`, one attempt/one success, and zero fallback.
Core JUnit and the clean 60-task Android build also pass. The stale active
entries for this work, already-commissioned Home/background recovery, and
already-commissioned paused frame step were removed from `TASKS.md`.

Audio capability reporting is now device-derived and truthful. MediaCodec
decoder support, the currently connected encoded AudioSink formats, and the
combined ability to play a codec are separate MCP fields; the app never calls
a compressed stream "passthrough" merely because of its MIME type. SageTV
`AUDIO_OUTPUTS`/`AUDIO_OUTPUT` remain empty and
`audioPassthroughAdvertised=false`. The generated AC3/EAC3/DTS matrix passes on
AFTMM/API-25 `.25`: AC3 and EAC3 play directly over Pull, while DTS has no
decoder or encoded-sink support and is excluded from direct Pull. Evidence is
`artifacts/firetv/audio-capability-media3-pull.json`; the exact installed APK
is SHA-256
`04f6d5106d3043c93163cd1af390027e3cfd8d072190aa869a17f07f26d90c1d`.

MPEG-2 interlace reporting is also complete without inventing a desktop-style
Android deinterlacer. A bounded H.262 header scanner observes sequence and
picture-coding extensions in ordinary Media3/legacy-Exo playback and the native
DVD extractor. It reports the bitstream classification and frame/field counts;
`codecDeinterlaceControl=not_exposed_by_android` remains explicit. Media3 and
legacy Exo hardware Pull both physically report
`interlaced_sequence_interlaced_frames` for the canonical 1080i fixture.
Native DVD passed with the same classification, 172 interlaced frame-picture
headers, hardware MTK MPEG-2, real-time A/V progress, and zero drops. Evidence
is `artifacts/firetv/codec-capability-media3-pull.json`,
`codec-capability-exoplayer-pull.json`, and `dvd-interlace-observation.json`.
The exact installed APK is SHA-256
`7bcf83da0967785cf283eb60c0a042fa7f27084cce6caaa7b597a5a628cd8a58`.

Bounded GFX image-allocation recovery is complete. A failed bitmap/texture
allocation may evict exactly one ordinary LRU UI image and retry once; surfaces
are never candidates, and a missing candidate or second `OutOfMemoryError` is
re-thrown. Invalid/overflowing image dimensions fail before allocation, and a
closed or superseded connection is never sent an unload event. MCP exposes
attempt/eviction/success/failure counters. Core, protocol, and MCP tests pass.
The exact APK `58d8affb6d41ce6e1c1166cf9daa9af8c156f16bc0e2473ad54c77bc4af37efd`
passed hardware Media3 Pull on `.25`; an in-session snapshot recorded 2,577
rendered MPEG-2 frames, zero drops, zero recovery counters, and no attached
Android caption overlay. Evidence is
`artifacts/firetv/20260905-222630_caption-media3-pull-legacy-callback.png`.

That extension now includes live Media3/legacy-Exo text-caption safe area,
size, and style. The latest physical `.25` Pull session applied a 25% bottom
safe area without reloading the decoder; MCP confirmed the new value, active
hardware MPEG-2, advancing playback, and zero dropped frames. DVD bitmap SPUs
remain intentionally unaffected. It also includes a compact, opt-in 30-second
process overlay with deterministic MCP show/hide control. Physical `.25`
evidence proves the overlay reports live player/buffer/subtitle state without
reloading the decoder, then removes itself while playback remains active. A
0-1500 ms HDMI settle setting is also live and bounded; it delays only a
client-local Media3 Surface refresh after a real display-mode change. The
player, datasource, server stream, DVD clock, audio, and play/pause intent are
retained; no server seek or generic local pause/resume is used. PCM
gain/downmix/audio delay is not exposed
until an output-sink implementation can prove correct clock accounting;
encoded AC-3 and unsupported outputs continue to fail closed.

## Standard takeover

Read `AGENTS.md`, `README.md`, `TASKS.md`, `WORKFLOW.md`, and playback diagnostics
before work. Use the root dev/update/package commands from any CWD. Update ZIPs
live in `artifacts/downloads`; install remains guarded to the Dev package.

This file records only the current takeover state. Historical release details
belong in `CHANGELOG.md`; open work belongs in `TASKS.md`.

## Current state

- Checkout version: `0.5.85`.
- Machine metadata: `release.properties` with `REQUIRES_BUILD=true`.
- Incremental update preflight/resume gate: PASS (19/19), including forced
  validate failure, first-incomplete-step resumption, strict Windows
  CRLF-equivalence acceptance, and real-content-drift rejection.
- Independent v0.5.75-to-v0.5.85 update workflow: PASS. The runner applied the
  changed-files package in a detached worktree, canonicalized 483 proven text
  equivalents, removed 355 obsolete paths, passed 438 project and 57 MCP tests,
  passed Core/validation, completed a clean 60-task APK build, and
  installed/launched the Dev package on `.25`. The unified container mounted
  the independent checkout itself; it did not test the canonical tree.
- Final canonical gate: 445 project tests, 57 MCP tests, and Core Gradle tests
  pass, including Git-less GitHub-bundle provenance coverage.
- Active source: `source/dev`.
- Frozen comparison source: `source/existing`.
- Protected external reference: `../../SageTV-MiniClient-Dev` (read-only).
- Normal development image/container:
  `opensagetv-vibe-build-env:u26-j11` / `opensagetv-vibe-dev`.
- Canonical artwork is owned by sibling `opensagetv-vibe-logo`; unified Android
  gates regenerate and SHA-verify its 29 launcher/banner/in-app/store resources before
  Gradle runs. `config/logo-assets.sha256` records installed provenance.
- Android production/development IDs are `opensagetv.vibe.miniclient` and
  `opensagetv.vibe.miniclient.debug`; both labels are `OpenSageTV Vibe`.
- Every active Java package and component is under the independent
  `opensagetv.vibe.miniclient.*` root. The established launcher class endings
  remain `android.phone.ServersActivity` and `android.tv.MainActivity`; only
  frozen `source/existing` retains `sagex.miniclient.*` for comparison.
- Fire TV builds now produce one client APK with both standard `LAUNCHER` and
  TV `LEANBACK_LAUNCHER` activities. The unsuccessful API-29 companion launcher
  and its install/launch automation were removed. Launcher resource precedence
  matches the working APK: the standard launcher inherits the application
  square/adaptive icon, while the Leanback activity explicitly declares the
  320x180 banner as icon, banner, and logo. No TV-module mipmap overrides
  remain. The protected JVL package was not modified.
- Fire OS launcher-cache recovery and package identity are characterized.
  Normal launcher-artwork gates use a clean Dev-package install and identify
  the package/component rather than inferring ownership from similar artwork.
  On the commissioned AFTMM/API-25 Fire OS launcher, a newly sideloaded package
  is intentionally presented with its square application icon even though its
  Leanback activity exposes the correct 320x180 banner. Rapid update installs
  can show a temporary blank tile; a version-code change followed by library
  refresh/restart restored the visible Vibe artwork. Evidence is
  `artifacts/firetv/appsgrid25-final-vibe-focus.png`; selecting the card launched
  `opensagetv.vibe.miniclient.android.tv.MainActivity`.
- The logo pipeline also emits validated Amazon 114x114/512x512 tablet icons,
  an opaque 1280x720 Fire TV app icon with critical artwork inside the 882x448
  safe area, and a title-free opaque 1920x1080 Fire TV background under the
  Android TV module's `store-assets/`. Three to ten reviewed 1920x1080 application
  screenshots and catalog publication remain release tasks.
- Default scripted test identity: `44:45:56:30:30:31` (`DEV001`).
- Default player remains Legacy ExoPlayer.
- Native packaging is now release-consistent: only paired ARMv7/ARM64 ABIs are
  shipped, each with the same five required libraries. The rebuilt pinned
  ExoPlayer FFmpeg AAR is 16 KB ELF-aligned (SHA-256
  `e9e34c833298c1177247b3f7cfef8e8be45035ff4f8076d667b8f5c9dc9c4b12`).
  The clean 60-task APK (`5538372d6431f6419a8d152d97072c7b6142cfb80b8bb569631be56cda07cdb4`)
  passed strict ABI/alignment inspection, APK ZIP alignment, in-place install,
  and hardware MPEG-2/AC3 Pull playback on `.25`.
- Connection/UI configuration and bounded keyboard telemetry have explicit
  owners. `ConnectionCapabilityProfile` owns negotiated capability/profile
  configuration, `UiSessionConfiguration` owns the immutable background
  policy loaded for one Activity session, and `UiKeyboardDebugState` owns only
  the debug IME observation/control state. Full host gates pass. Physical
  `.25` evidence is
  `artifacts/firetv/connection-ordering-20260905-082026.json`; the companion
  retained HOME/return lifecycle gate also passed exact connection identity,
  Surface recreation, auto-resume, manual-pause preservation, and teardown.
- Android event ownership is explicit and Otto-free. `VibeEventBus` dispatches
  the typed `VibeEventListener` callbacks synchronously on the posting thread
  in registration order; `docs/EVENT_OWNERSHIP.md` is the publisher/subscriber
  inventory. The full host gate and physical `.25` connection/lifecycle gates
  pass, and direct physical probes also proved the navigation overlay,
  video-info display/refresh, and native keyboard event. The commissioned APK
  SHA-256 is
  `96074525bc2136f107e1138881dc6008c9279665f98e820090ee0898344db16a`.
- Media3 supports conservative fast replacement of compatible completed Pull
  and SMB Direct files while retaining the player and Surface. Eligibility is
  fail-closed; Push, Fixed, live/growing, circular, HTTP/external-link, DVD,
  uninitialized, and legacy-unknown loads use the established full-load path.
  Setup or asynchronous failure makes exactly one full-load attempt. The
  `mcp-fast-switch-test` physically passed on `.25` over both SageTV Pull and
  SMB Direct with hardware MPEG-2 decode, one attempt/one rendered-first-frame
  success, and zero fallbacks. Missing-file injection proved fallback without
  process death. The exact final clean APK SHA-256 is
  `15a28b08c7c3febe6e08b7ff6519ca375110c30bb3e7282ed10b0ee67b7d7ae8`;
  it repeated both physical gates after an in-place install. Manual evidence is retained under
  `artifacts/firetv/fast-switch-*-20260905.txt`.
- Negotiated command 30 now provides modest native forward playback rates
  (0.5x-2x) and seek-based forward/reverse scan (4x-256x) for completed Pull
  and SMB Direct media on Media3, legacy ExoPlayer, and their GSY delegates.
  Unsupported transports and GSY/System do not advertise the feature. A
  three-second scan interval is required to let the physical SMB path recover
  a rendered frame between seeks. Hardware-only `.25` gates passed both Exo
  engines over Pull and SMB, both GSY delegates over Pull, pause/resume, STOP
  reset, and server-driven Smooth FF/REW. The commissioned test server runs
  `Sage.jar` SHA-256
  `32563ce0ae9e174b1212a9c7fa0bb4255483bc81410276ab78e3e2d311683c48`.
  The final host gate passed 423 project/static tests, 56 MCP tests, Core JUnit,
  validation, and a clean 60-task build. The exact clean APK SHA-256 is
  `8500c503b79869bfaafa3e012916972e95c4b75fb2d6a5b0ed050898b1d10a3f`.
  That exact artifact was installed in place on `.25` and repeated both the
  server-negotiated Media3 Pull gate and the Media3 SMB Direct gate using
  `OMX.MTK.VIDEO.DECODER.MPEG2`.
- GSY/System is physically resolved rather than left as an ambiguous backend.
  Its commissioning-only real `MediaDataSource` probe fails on AFTMM/API 25
  with Android MediaPlayer error `1/-2147483648`; the new bounded fail-safe
  falls back once to Media3 and restores hardware MPEG-2 A/V in the same
  SageTV session. Normal users never enter the failing System path because the
  probe gate defaults false. Debug state records `gsyResolvedEngine`,
  `gsySystemFallbackCount`, and `gsySystemFallbackReason`.
- Preferred audio/subtitle language and CEA-608/708 service selection are
  implemented under Audio and Caption Track Settings. SageTV/STV remains the
  caption Off/On authority; there is deliberately no Android enable gate.
- Unmodified servers that do not publish `VIDEO_CC_STATE` are supported by the
  long-press CC submenu (`STV`, `Off`, `CC1`, `CC2`). A renderer-state defect
  that required restarting video after Off-to-CC1 was fixed in both Media3 and
  legacy ExoPlayer. The deterministic caption fixture passed same-session
  Off-to-On without restart on both engines; visual evidence is
  `artifacts/firetv/20260904-235030_caption-media3-dynamic-visible.png` and
  `artifacts/firetv/20260904-235234_caption-exoplayer-dynamic-visible.png`.
  The follow-up eight-second Media3 continuity gate produced 183 more non-empty
  cues with a longest progress gap of 1.691 seconds; its final screenshot is
  `artifacts/firetv/20260904-235525_caption-media3-dynamic-visible.png`.
- The bounded MediaCodec capability profile is complete. It inventories the
  platform decoders on request and both primary selectors use its hardware/
  software classification; it deliberately does not install a continuous
  analytics listener or infer deinterlace quality Android does not report.
- The generated Kodi-derived codec matrix is complete on the normal
  AFTMM/API-25 device with Media3 Pull and hardware video decoding. Eleven
  positive formats/profile/bitstream cases pass, including a real H.264
  resolution transition; malformed H.264 startup is contained. The separate
  MPEG-4 Part 2 fault plan uses eight reordered MP4 packets with independent
  PTS/DTS and passes controlled PTS-unset/DTS-fallback injection without a
  production rewrite. Canonical evidence is
  `artifacts/firetv/kodi-codec-matrix-media3-pull-aftmm.json`.
- The GitHub publication dependency/license gate is complete.
  `third_party/RUNTIME_DEPENDENCIES.csv` fail-closed maps all 122 selected
  runtime coordinates to packaged notices and full license texts;
  `third_party/source-offers/README.md` records exact native AAR hashes and
  pinned LGPL rebuild sources. The project-owned Apache-2.0 bounded circular
  buffer replaces the former Ostermiller GPL runtime dependency. The inspected
  review bundle contains hash-verified source, APK, manifests, notices,
  licenses, and source-offer material. Its clean APK also passed physical
  Media3 hardware Push playback on the normal AFTMM/API-25 device.
- Commissioned SageTV test target: Unraid container
  `sagetv-vibe-server-u26-gpu-j11` at `192.168.10.232`.
- The Android 11/API-30 Amazon AFTKRT at `192.168.10.29` is now a commissioned
  compatibility device for launcher, Settings, discovery, and connection
  lifecycle checks. Fire OS's unattached-decor `WindowInsetsController` crash,
  early error-view null dereference, restart-after-shutdown discovery rejection,
  MCP focused-window omission, and background-receiver Activity-launch failure
  are fixed. Three Settings reopen cycles, discovered `.175`/`.232` servers,
  GDX connection, MCP smoke, and OpenGL hardware Media3 Pull with pause/play,
  HOME reconnect and teardown pass without a fatal exception. Evidence includes
  `artifacts/firetv/api30-mcp-smoke.log` and
  `artifacts/firetv/connection-ordering-20260904-120843.json`. Its retained-
  session matrix passed on incremental APK SHA-256
  `3295d35f427ae895ee66ea6474b4061375f3270fce5b5192a693508659094a12`;
  Pro testing is paused at the user's request after that PASS.
  The device is currently ADB-authorized. Its independent Vibe launcher/icon
  and STV-controlled CEA-608 caption fixes are owner-verified working. Native
  hardware DVD cadence is also commissioned: the exact clean `0.5.85` APK held
  1.0217x real time on `.29` and 1.0131x on `.25`, with zero drops, invalid
  release intervals, or long gaps, and every pause/play, 2x FF/RW, and chapter
  recovery passed. The authored DVD
  menu/audio/subtitle/chapter regression also passed.
- Normal ongoing physical automation should return to the configured
  `192.168.10.25` Fire TV after the API-30 compatibility gate; use `.29` only
  when explicitly repeating the newer-platform check.
- The current logo-integrated debug client and compatibility launcher are
  installed on that normal AFTMM/API-25 device. Saved development preferences
  were restored after the client identity migration. The client reports
  `1.14.0-DEV-DEBUG`/code `2101102`, resumes `MainActivity`, and has SHA-256
  `269b4425218d055ac26c175a521de7b347ddb18e2d429c325917b090b4d4cf92`.
  The API-29 launcher SHA-256 is
  `c0f10f80b7dd09a7cafeb0daa03572fd1870c7dce9b34999c7544c1b73d9db36`.
- The deterministic regular-video fixture now carries forward the authored-DVD
  synchronization contract: burned PTS/frame, synchronized visual/audio pulses,
  dual AC-3, CEA-608/708, and a Comskip sidecar. Unified image contract
  `u26-j11-release-v7` was rebuilt as image `27acc132879e...`; its single
  reusable container generated and probed a real 1920x1080i sample and passed
  the 14 focused regular/authored fixture tests.
- Home/background recovery is opt-in and implemented behind a dedicated Options
  submenu. Media3 hardware Pull passes same-session recovery on both the API-25
  and API-30 Fire TVs with auto-resume on and off, preserves a user pause,
  honors the configured timeout, and tears down explicitly. Automatic PLAY is
  emitted only for media the app itself paused while entering background.
  Legacy Exo now binds its `SurfaceView` instead of retaining a released raw
  `Surface`; two hardware Pull HOME/return cycles pass with advancing A/V,
  user-pause preservation, and teardown on API 25. API-30 Fire OS's early
  MediaSession pause is coalesced into application ownership, and resume repaint
  is routed through the ordered event worker; the former main-thread socket
  write caused `NetworkOnMainThreadException`, duplicate reconnects, and stale
  playback teardown. The tested incremental API-25/API-30 APK SHA-256 is
  `3295d35f427ae895ee66ea6474b4061375f3270fce5b5192a693508659094a12`.
  The final clean-build artifact SHA-256 is
  `c18cfdee04868b250b99381f85d45c00b6c5e2bd8fbf1e499fbe5fa27a78351b`
  and repeated the exact-session auto-resume, user-pause, replay, and teardown
  gate on API 25.
- Remote DVD playback is commissioned and its active implementation task is
  closed. Native remains the stable default; Hybrid/MIM remains opt-in and
  experimental, but its authored-fixture title/control matrix and explicit MIM
  main-feature policy physically pass on the commissioned Fire TV. Blu-ray/
  BDMV was separately `SKIPPED` at that revision; EXT-002 later completed the
  generated-fixture Vibe-Core main-title path in revision366.
  Updated Core selects `MiniDVDPlayer` when this client advertises
  `DVD_REMOTE_NAV`; Android implements commands 32-37 and a DVD-only Media3
  MPEG-PS/AC-3 path. DISC policy/menu/preview/fallback preferences are queried
  by Core for each client. Unsupported Hybrid/MIM fails closed when requested,
  or falls back to Native without corrupting the session when allowed.
- Native MPEG-2 DVD on the API-30 AFTKRT now carries a Kodi-derived guarded
  missing-PTS repair. At the identical 61.795-second input point the repair
  reduced recurring frame-release gaps from 31 to 10 while both sides used
  `OMX.MTK.VIDEO.DECODER.MPEG2`, consumed 47,417,344 Push bytes, and reported
  no player error. `Auto` targets MediaTek OMX/Codec2 and NVIDIA OMX, and the
  Disc submenu plus MCP expose `On`/`Off` for A/B testing. The final clean
  workflow APK installed on `.29` has SHA-256
  `d8bec749d33eb5331a5d046ac5638297a52266780808400d828b714efa6c1bb0`
  and passed exact-path native hardware start, pause/play recovery, advancing
  A/V, and STOP teardown.
  Evidence: `artifacts/firetv/dvd-firetv-pro-29-repair-off-state.json`,
  `artifacts/firetv/dvd-firetv-pro-29-repair-on-state.json`, and
  `artifacts/firetv/dvd-firetv-pro-29-native-kodi-rules-controls.json`, plus
  `artifacts/firetv/dvd-firetv-pro-29-kodi-rules-clean-build.json` for the
  exact clean artifact.
- A true mid-session MIM failure after Hybrid negotiation now falls back to
  native hardware MPEG-2 with advancing A/V and no player error. Android
  exposes `discMimRuntimeFallback=true`, retains Core's fallback URL, and shows
  a bounded user message. Evidence is
  `artifacts/test-results/vibe-authored-dvd-mim-runtime-native-fallback.json`.
  The explicit `mim_main_feature` authored-disc policy gate also passes with
  hardware startup, command recovery, and STOP/teardown on `mcp-disc-test` with
  evidence `artifacts/test-results/vibe-authored-dvd-mim-main-feature-policy-gate-attempt2.json`.
  Test-server `ffmpeg` was restored executable at SHA-256
  `8d031f6cad22867ca2b912a73cdb8695dcbc11247d10c2461462594a26b83e9c`.
- The deterministic authored fixture exposes synchronization in the picture:
  every English/Spanish normal SPU cue prints its cue number, authored PTS,
  nearest video frame, and chapter against a video-burned live PTS/frame clock.
  DVD `SetSTN` values 64/65 enable English/Spanish and 63 disables normal
  subtitles. Strict physical English and Spanish selector tests pass after the
  fixture correction; `vibe-authored-dvd-v6-spanish-subtitle-title-retry.json`
  and screenshot `20260901-134510_screen.png` are the current sync evidence.
- The same installed APK passes the preserved pre-DISC Core binary with normal
  Pull, SMB Direct, Fixed/MIM, Native DISC, and safe Hybrid-to-Native behavior.
  Old Core cannot query the new per-client DISC policy, so the client now
  exposes `discOldServerNativeFallback` plus a concise compatibility reason
  instead of claiming Hybrid. Updated Core explicit Hybrid/no-fallback fails
  closed. The updated test JAR was restored afterward at SHA-256
  `89d77793830d954ef187318246030910462075e0917abfdefa3735c40319994b`.
- Backward-compatible optional-extension fallback is now a permanent
  `AGENTS.md` playback rule rather than an open one-time task. The physical
  preserved/current Core, missing/old/current MIM, FFmpeg runtime failure,
  explicit fail-closed, Native/Pull recovery, and SMB Auto-fallback evidence
  must be rerun whenever their boundaries change.
- Missing MIM and preserved MIM 0.4.5 fault injection both prevent explicit
  Fixed startup without crashing SageTV; ordinary Pull remains recoverable.
  The exact current MIM 0.4.7 `ffmpeg`, `ffmpeg_MIM`, `ffmpeg.real`, and INI were
  restored from the test backup and all four SHA-256 checks pass.
- Hardware embedded preview now physically passes Legacy Exo Push, Pull, SMB
  Direct, Fixed/MIM and Media3 Native DISC. The evidence includes a screenshot
  after a bounded settle and a second A/V state verification, so a green/blank
  Surface cannot produce a false pass. See the `embedded-preview-*` JSON and
  PNG files under `artifacts/firetv`.
- The Apache-2.0 DVD Presentation Engine v2.1 handoff archive was verified
  source-by-source, test-by-test, and document-by-document. Vibe imports only
  its bounded platform-neutral SPU/audio presentation primitives and wraps
  them with the existing Android overlay/STV policy. The archive's complete
  bridge, input/drain gate, timestamp rewriter, Surface view, and forced-only
  stream selection were intentionally rejected because they overlap the
  physically proven Vibe path or conflict with STV subtitle-off authority.
  Imported self-tests, a 5,000-fragment malformed-SPU stress test, focused
  static tests, Core JUnit, and debug APK compilation pass.
  `docs/DISC_PLAYBACK_DISCOVERY.md` contains the final component-level merge
  table, including every intentionally retained Vibe equivalent and the reason
  it is safer than replacing the physically proven path.
- Physical hardware decoding now crosses the 159,199,232-byte Scooby title
  boundary without the former audio-stop/READY-BUFFERING deadlock, then renders
  the authored root menu and buttons with continuing audio. Generation-scoped
  Push EOF is driven by MiniDVDPlayer's actual `0x100` drain protocol, and only
  complete one-picture menu sequences receive bounded 500 ms readiness samples.
  The menu remained READY/playing beyond 130 seconds and drained normally with
  no player error. Menu-less ALADDIN also has earlier bounded A/V evidence, but
  these observations do not commission the complete DVD workflow. Re-run every
  remaining gate listed in `TASKS.md`. Do not replace the DVD extractor
  with stock Media3 `PsExtractor`: it merges DVD private AC-3 substreams and
  crashes this Fire TV's Dolby decoder. No BDMV fixture was found, so physical
  Blu-ray commissioning remains SKIPPED rather than reported as passing.
- A read-only Unraid scan found 52 `VIDEO_TS` directories: 51 populated DVD
  structures and one empty invalid structure. No `BDMV` directory was found.
  Use the entire indexed set for bounded start/STOP/crash screening and retain
  the deeper representative menu/stream/chapter matrix in `TASKS.md`.
- The post-presentation-engine representative hardware matrix passes menu-less
  ALADDIN, authored LEGO, Polish/PAL, and the largest five-IFO/fifteen-VOB
  fixture. The empty `ROGUE_ONE` structure fails startup safely with no Android
  crash signature. Independent HDMI evidence captures the authored Scooby root
  menu at 1920x1080/~29.75 fps with stereo audio; see
  `artifacts/firetv/dvd-presentation-v21-hdmi-av-15s.mp4` and
  `artifacts/firetv/dvd-presentation-v21-hdmi-frame.png`.
- The first complete populated-disc sweep found three video-only starts. Raw
  telemetry proved AC-3 samples were advancing but Media3 had no audio
  TrackGroup: SPU-only `private_stream_1` had caused premature `endTracks()`.
  Track discovery now waits for a physical AC-3 substream, and retained audio
  selection is committed on the player looper only after the replacement group
  exists. All three affected titles pass the focused hardware regression in
  `artifacts/firetv/dvd-late-ac3-three-disc-regression.json`.
- The corrected extractor then passed the final bounded inventory sweep on all
  51 populated Unraid DVD structures. The empty ROGUE_ONE directory is an
  expected safe failure; no BDMV existed in that inventory, so Blu-ray was
  SKIPPED in that run (later generated-fixture commissioning is revision366). See
  `artifacts/firetv/dvd-presentation-v21-all-unraid-dvds-final.json` and
  `artifacts/firetv/dvd-empty-structure-safe-failure.json`.
- The exact final installed APK/current-Core rerun also passes all 51 populated
  structures in `dvd-all-unraid-final-latest-apk-current-core.json`; the empty
  structure fails safely in
  `dvd-empty-structure-final-latest-apk-current-core.json`. Fresh HDMI evidence
  is `dvd-final-current-apk-current-core-hdmi-18s.avi` plus its ffprobe JSON,
  frame, frame hashes and volume analysis. It contains 1920x1080 moving video,
  stereo 44.1 kHz audio, 29 sampled unique frames, and non-silent audio at
  -22.5 dB mean / -3.7 dB maximum.
- The strict transport gate found that Core passed a negative time to its DVD
  VM when Skip Back crossed the beginning of a title. Vibe Core now clamps disc
  seek time to zero before `MiniDVDPlayer.seek()`. Core also selects the longest
  authored VM title for skip-menu startup, treats skip-preview as a root-menu
  jump, and enforces negotiated fail-closed/fallback policy. The latest
  rebuilt/deployed test server `Sage.jar` SHA-256 is
  `89d77793830d954ef187318246030910462075e0917abfdefa3735c40319994b`;
  the prior JAR is retained on Unraid as
  `Sage.jar.backup-before-disc-seek-20260901`. The exact strict sequence now
  passes, as do five stop/restart cycles and the ALADDIN/RAYA/SOUL/
  SAVING_PRIVATE_RYAN/F9/POLAR_EXPRESS representative control matrix.
- Physical policy evidence is retained in
  `dvd-hybrid-no-mim-no-fallback-safe-failure.json`,
  `dvd-hybrid-no-mim-native-fallback.json`, and
  `dvd-scooby-native-final-strict.json`. Direct legacy Exo passed only two of
  six representative discs, so DVD now resolves to Media3 with a bounded user
  message; this is a safe compatibility fallback, not a legacy-Exo PASS.
- Final independent HDMI evidence is
  `artifacts/firetv/dvd-presentation-v21-final-hdmi-av-18s.avi`: ffprobe finds
  1920x1080 MJPEG and stereo 44.1 kHz PCM, and
  `dvd-presentation-v21-final-hdmi-frame.png` visibly confirms clean title
  video. `capture_hdmi_validation.cmd` makes this check repeatable without
  depending on PowerShell script execution policy.
- The final clean-source APK after policy/backend integration is
  `artifacts/firetv/OpenSageTV-Vibe-Android-Client-debug.apk`, SHA-256
  `d0735a0da6e6413d13194daafda108e066cef2efee21ddbefb441080daffc110`.
  It passed 365 project/static tests, 53 MCP tests, validation, a clean Gradle
  build, exact package install, the complete strict Native DVD command matrix,
  and MCP discovery. Independent evidence
  `dvd-clean-apk-final-hdmi-av.avi` contains 1920x1080 MJPEG plus stereo 44.1
  kHz PCM; `dvd-clean-apk-final-hdmi-frame.png` visibly confirms clean title
  rendering. The final strict MCP record is
  `dvd-scooby-clean-apk-native-final-strict.json`.
- Current headless gate: PASS on 2026-08-31 with 298 project/static tests, 49
  MCP tests, Core JUnit, full validation, clean debug APK, debug and release-
  candidate AABs, lint/signing, bundletool validation, and universal APK-set
  generation. The current transport-ownership clean APK is
  `cb57f588955b07bd18a310e8de8ef20a151861f48a3ca568b50d3cd548e733e4`;
  the 289/47/Core/validator headless gate passes against that source tree. Its
  exact-install physical ordering gate passes as
  `artifacts/firetv/connection-ordering-20260831-005301.json`, including A/V
  recovery, HOME teardown, newer-generation reconnect, and explicit close.
  The preceding lifecycle clean artifact was installed and passed physical
  ordering and teardown. The preceding backend-neutral clean APK was installed and
  passed a final Media3 hardware Pull smoke with
  advancing 1080i MPEG-2/AC-3 output, captions, full-screen 1920x1080 surface,
  typed Pull counters, and no player error.
- The current preferred-track clean APK is
  `b9ee3c91ca3ad74b15bfe74efe3f6592aebbf885af9b458993f8eb99fd647841`.
  Its exact in-place install passed Media3 hardware Pull with STV-owned
  CEA-708 Service 1, 43 rendered cue updates, and 498 ms caption/timeline
  drift. Evidence is
  `artifacts/firetv/20260831-022831_caption-media3-pull-visible.png`.
- The current capability-profile clean APK is
  `ad7e89e3ec92c9116b61e39ce887706069edc6c820e8cfc29d2436172d64f005`.
  Its exact in-place install passed hardware Pull on Media3 and legacy Exo;
  both selected `OMX.MTK.VIDEO.DECODER.MPEG2` with no player error. Evidence
  is `artifacts/firetv/codec-capability-media3-pull.json` and
  `artifacts/firetv/codec-capability-exoplayer-pull.json`.

Connection startup now has bounded payload-free diagnostics and a lifecycle-
owned single-thread executor/Future rather than an unretained activity thread.
Pause/destroy invalidates the request generation, cancels the Future, and
rejects/closes a late exact connection before it can publish stale UI state.
The post-change Amazon AFTMM gate passed media-before-GFX ordering, protocol
replies, FIFO drain, all-worker HOME teardown, newer-generation reconnect,
three hardware Pull replays, surface recreation, and final no-process
teardown. Evidence is
`artifacts/firetv/connection-ordering-20260830-230236.json`. Connection-owned
worker/socket state, bounded idempotent close, explicit Media readiness, the
single event FIFO, one-frame GFX handoff, and cancellable named remote file
transfers now pass that same gate. Reconnect eligibility/event suppression and
replaceable GFX/event protocol streams are also extracted and passed the
physical gate using the canonical captioned/comskip fixture; evidence is
`artifacts/firetv/connection-ordering-20260830-231530.json`. Split `GFXCMD2`
then completed behind a stable family map. Lifecycle/frame, drawing,
image/cache, font, surface/video, and transform/batch handlers retain one
serial dispatcher and shared handle namespace. The exact split passed OpenGL
on the final clean APK as `connection-ordering-20260830-235310.json` and GDX as
`connection-ordering-20260830-235518.json`, both using the canonical
captioned/comskip fixture. Renderer, keyboard, player scheduling, Push, SMB,
and overlay ownership were subsequently completed behind the same gates.
Further large-class splitting is maintainability work and must not be mixed
with unrelated player behavior.

OpenGL and GDX renderer initialization now share `RendererReadinessGate` rather
than polling a plain boolean every 100 ms. Resize marks the one-shot gate ready;
close/deinit cancels it and releases the GFX initializer; interrupt status is
preserved. The post-change physical gates pass as
`connection-ordering-20260830-235947.json` (OpenGL) and
`connection-ordering-20260831-000156.json` (GDX).

Delayed keyboard work is now held by an explicit main-looper owner and removed
on pause/destroy. Media3 and legacy Exo progress plus seek-recovery scheduling
share one explicit main-looper handler per player; release/replacement removes
  the progress callback. Both hardware Pull lifecycle gates pass with the
captioned fixture after the change. The final OpenGL connection run passes as
`connection-ordering-20260831-002155.json` from the exact clean-installed APK,
and direct preference inspection on
the commissioned Fire TV confirms `use_opengl_ui=true`.

Push back-pressure is now notification-driven rather than sleep-polled. Core
open/data/EOS/close/release signals wake Media3, legacy Exo, GSY-adapter, and
IJK waiters; IJK additionally has release-aware datasource creation and a
correct unconditional zero-length seek probe. Hardware Push playback passes on
Media3, legacy Exo, and IJK; the IJK gate includes exact-file startup,
pause/play recovery, no crash signature, and clean exit. SMB cleanup is owned
by one retained idempotent per-session executor. Post-change Pull/SMB seek A/B
passes on Media3 at 415/772 ms and legacy Exo at 333/1013 ms, with SMB media
bytes at 92,425,984/86,396,672 and MediaServer media-read bytes at zero. Do not
remove `SimplePullDataSource`'s bounded 100 ms remote SIZE retry unless the
SageTV protocol gains an explicit growing-file notification; it is the only
intentional production transport sleep left by this pass.

The serialized `PlaybackSessionController` now owns monotonic load/session and
operation generations. Base, Media3, and legacy ExoPlayer reject delayed
listener, progress, seek-recovery, queued UI, and surface work from replaced or
stopped players. The reviewed `BaseMediaPlayerImpl` SHA-256, including its
bounded DVD presentation diagnostics accessor, is
`63fc269f13e7e5a75f4e55b8e3b39016e9056ffc6c71baf117e6c8b596ebc9dd`.
Hardware physical gates pass on both Exo backends for Pull lifecycle/surface
replacement and repeated loads, Pull and Push FF/REW with caption retention,
clean exact EOF, and a real 2.1 to 5.1 live-TV transition. Evidence is under
`artifacts/firetv/session-controller-*-20260830.log`; the accompanying caption
screenshots begin `20260830-20` and end `caption-*-visible.png`.

The proven Media3/legacy-Exo common behavior is now expressed through typed
backend-neutral components rather than duplicated policy or debug reflection:
an immutable `PlayerRuntimeConfig`, pure-Core `PlaybackSyncPointPolicy`,
generation-safe `PullSeekRecoveryMonitor`, `PlaybackHealthSnapshot`, and
`PlaybackDataSourceTelemetry`. Player creation, decoder integration, and
backend-specific reprepare actions remain separate. Hardware device gates
passed Media3 and legacy Exo Pull frame/seek behavior plus Media3 Push
rejection. Pull/SMB Direct A/B passed on both backends; SMB source counters
showed 94,508,032/95,556,608 SMB bytes, zero MediaServer media bytes, and the
expected 23-byte shadow reply. This closes the narrow backend-neutral
configuration/seek/recovery/health/telemetry extraction; do not broaden it by
merging the player implementations.

MiniPlayer protocol command 28 now has a real dispatcher, explicit result,
and backend contract. Media3, legacy ExoPlayer, and IJK support bounded signed
frame stepping only while paused on a random-access Pull/SMB source; Push,
playing, stale-session, zero-count, and GSY System cases fail safely. The
repeatable `mcp-frame-step-test` physically passed Media3 and legacy ExoPlayer
hardware Pull with a 33 ms advance, one newly rendered frame, retained pause,
and exact command/invoke/return events. It also passed playing and physical
Media3 Push rejection. The clean installed APK repeated the Media3 gate.

The canonical v0.5.85 fixture is
`VibeSeekTest-1080i-MPEG2-AC3-CC.ts`: 900 seconds of 1080i MPEG-2, dual AC-3,
burned-in time/frame markers, actual in-band ATSC A/53 GA94 CEA-608 CC1 and
CEA-708 Service 1 payloads every 0.5 seconds, plus a matching Comskip `.edl`.
The generator verified 26,971 final pictures and exactly 26,971 GA94 payloads;
the owner also user-verified working captions on 2026-08-30. Automated
Android/STV transport and retention tests remain distinct physical gates. The
commissioned canonical file now uses CEA-608 row 14 and has SHA-256
`b54b5475e4edce1dd248d263e04e54721a01d3dc4ab5b7f41ec125dc692a473e`.
The preferred-track physical gate passed on Amazon AFTMM/API 25 with hardware
Pull: Media3 rendered explicit CEA-708 Service 1 and legacy Exo2 rendered
explicit CEA-608 CC1 while the STV remained authoritative. Screenshots are
`artifacts/firetv/20260831-021518_caption-media3-pull-visible.png` and
`artifacts/firetv/20260831-021650_caption-exoplayer-pull-visible.png`. The
settings page itself is captured as
`artifacts/firetv/track-selection-settings.png`.
Hardware Fixed/MIM and Push screenshot gates pass at
`artifacts/firetv/20260830-190054_caption-media3-fixed-visible.png` and
`artifacts/firetv/20260830-190557_caption-media3-push-visible.png`: the stable
middle cue is within one second of the STV timeline and clears the time bar.
The test-only PAUSE keepalive now provides a default 12-second inspection
window without changing normal application/STV timeout behavior. The stable
middle cue is authoritative and the automated cadence tolerance is one second.
The same harness now accepts repeatable server-owned seeks. Fixed/MIM FF, REW,
and FF_2 recovered A/V and stable captions in 328-331 ms, then passed a 4 ms
cadence-drift gate; post-seek evidence is
`artifacts/firetv/20260830-191129_caption-media3-fixed-visible.png`.
Hardware Push passes the same sequence with its automatic 3,000 ms
replacement-stream settle; evidence
`artifacts/firetv/20260830-191636_caption-media3-push-visible.png` shows stable
cue 3:37.0 versus STV 3:38 and 4 ms cadence drift. Do not reduce Push to the
failed 300 ms window, which races the server's second FLUSH.

The unknown-duration buffered live-edge fallback is commissioned on both Exo
backends. On real channel 2.1 hardware Pull, a request to 86,400,000 ms emitted
`seek_clamped_live_edge`: Media3 reached 9,174 ms and recovered A/V in 9,491
ms, its independent repeat reached 5,734 ms and recovered in 6,262 ms, and
legacy ExoPlayer reached 8,643 ms and recovered in 9,222 ms. Core/static tests
prove completed media and unknown/no-buffer cases retain old behavior. The
installed APK SHA-256 is
`4f3cd3653ed7c0cf62b0ce692da88762cacf67563de7758e4f114b9089044983`.
The same seek-policy build uses a five-second completed-tail guard. A 500 ms
guard physically landed inside the final MPEG-2 GOP and caused repeated
Media3 timeout/recovery cycles. With five seconds, both Media3 and legacy
ExoPlayer hardware Pull reach the canonical fixture's natural 899,959 ms EOF,
report a clean ended state, show no delete prompt, and keep the process alive.
Evidence is `artifacts/firetv/eof-media3-tail5s-20260830.log` and
`artifacts/firetv/eof-exoplayer-tail5s-20260830.log`.

The v0.5.84 fullscreen race is closed in both runtime behavior and test
instrumentation. The Android compatibility fallback waits 2.5 seconds and
checks SageTV `MENU_HINT` before sending the toggle-style `TV` command; it
cannot undo an existing OSD or act through a popup. Debug status version 18
reports SageTV's requested video destination and UI dimensions, and MCP no
longer mistakes the full-size Android SurfaceView for full-screen video. The
physical pre-fix screenshot shows Main Menu plus preview; the post-fix initial
and three repeated starts all report `MediaPlayer OSD`, destination
`0,0,1920,1080`, advancing A/V, and no crash. The installed APK SHA-256 is
`2e6ceab87dfd17d032e10701131b0db167587a4d6638b11634c8548a6faf3451`.

GSY's unconditional Media3 Cast/Session dependencies are now excluded. The
previously selected non-Cast AndroidX/Kotlin versions are pinned explicitly so
this removal cannot silently downgrade the tested graph. Cast, MediaRouter,
DataTransport, `BluetoothValidationActivity`, and ProfileInstaller initializer/
receiver entries are absent from debug and release-candidate manifests. The
release APK inspector rejects their return. Debug/release bundles and the
release-candidate APK pass their content gates; the candidate remains
non-publishable only because the approved production identity/key are absent.
The physical API-25 Fire TV passes generated-fixture hardware Pull start,
fullscreen, ordinary FF/REW, pause, and resume with APK SHA-256
`7b90ccd6d3574213340b28827e3512f9c29721c60d55be8ef5f73635fc5efbf4`.
A 16-command rapid mixed FF/REW stress produced one intermittent active-audio/
playback-state failure; its diagnostics remain under
`artifacts/firetv/20260830-080924_mcp_rapid_output_health_*`. The harness now
supports `--rapid-only`, `--rapid-repeats`, and `--rapid-reset-ms`. Subsequent
zero-delay testing passed three fixed-position repeats on each of Media3 Pull,
legacy Exo Pull, Media3 SMB Direct, and legacy Exo SMB Direct using
`VibeSeekTest-1080i-MPEG2-AC3.ts`. Pull recovered in 0.906-1.662 seconds; SMB
Direct recovered in 2.541-3.636 seconds. Treat this gate as passing but retain
the old artifact for future soak comparison.

The generated fixture's 120-180 second marker now passes the repeatable
server-owned Comskip gate on Media3 and legacy ExoPlayer over Pull and SMB
Direct. All four runs observed SageTV requesting exactly 180000 ms, then
recovered fullscreen hardware-decoded A/V. First source-read/first-frame timing
was 625/799 ms (Media3 SMB), 539/728 ms (legacy Exo SMB), 911/1112 ms (Media3
Pull), and 2483/2560 ms (legacy Exo Pull).

The repository currently has reviewed and host-validated API 36,
FileProvider/logging, launcher branding, deterministic launch, update workflow,
dependency-locking, and documentation changes. Commissioned exact-path
prerecorded playback and background/reconnect/repeated-start/teardown are now
proven. Completed-file exact EOF and genuine growing live-TV also pass on
Media3 and legacy ExoPlayer. Ten authoritative alternating 2.1/5.1 changes per
backend passed with advancing A/V; the final exported server image then passed
two more transitions per backend. GSY Auto/Media3/legacy Exo passed four each,
and a deliberately last GSY System run passed two without crashing. Explicit
HOME surface release/hide and foreground surface recreation now pass on both
Exo backends. Audio-focus loss/recovery now passes on both Exo backends;
real CEA-608/708 caption discovery, selection, visible rendering, disable, and
crash checks now pass in Push/Dynamic and Pull on both Exo backends. Caption
On/Off is owned by the SageTV STV; there is no separate Android navigation
gate. Core sends `VIDEO_CC_STATE`, and the default physical caption test proves
visible captions without calling Android's debug track selector. Real
Meet-the-Press `.edl` marker coverage now passes over SMB Direct: Media3 RIGHT
lands at 985.220 seconds and legacy Exo LEFT lands within 22 ms of that prior
marker endpoint, with a new server seek sequence and sustained A/V.

Fixed/FFmpeg-MIM commissioning uses the server's Intel VAAPI backend and
retains machine-readable evidence in `artifacts/firetv/fixed-mim-*`. Legacy
Exo hardware/software/fallback and Media3 hardware/software/fallback pass.
GSY Auto/Media3/legacy Exo also pass; GSY System is a bounded Media3 safety
fallback rather than native System evidence. A deliberately missing render
device selected reported server software/libx264 and passed Media3 completed/
live playback. Intel Fixed is supported as an opt-in configuration; MIM
remains disabled by default and AMD/NVIDIA remain physical-hardware skips.

The latest exact 0.4.7 hardware-only all-selection rerun is
`artifacts/firetv/fixed-mim-20260830_180555/FIXED_MIM_MATRIX.json`. Legacy Exo,
Media3, IJK, GSY Auto, GSY Media3, GSY legacy Exo, and the bounded GSY System
safe delegate passed prerecorded controls and real 2.1/5.1 live gates. Every
job reported fresh Intel VAAPI/`h264_vaapi`, stopped state, matching input, and
zero orphans. Do not rerun Android software-decoder cases unless the owner
changes the current hardware-only commissioning scope.

The final supported Media3 hardware rerun used the exact deployed FFmpeg/MIM
0.4.6 artifact and is retained at
`artifacts/firetv/fixed-mim-20260829_234208/FIXED_MIM_MATRIX.json`. Both
prerecorded and four-change live gates passed. Status evidence reports fresh
`vaapi`/`h264_vaapi` jobs, `hardwareEncode=true`, matching source input,
`state=stopped`, and `activeJobs=[]` after each gate. Temporary SSH test keys
were removed from Unraid after evidence collection.

On 2026-08-30 the active appdata wrapper was found to have drifted back to MIM
0.4.5. Exact 0.4.6 Linux output was restored after backing up the mounted files
under `.commissioning-backups/mim-before-046-20260830`. With that verified
artifact, legacy Exo software decode passed the full generated prerecorded
Fixed controls/restarts. IJK passed generated prerecorded controls plus four
2.1/5.1 live changes in three consecutive runs:
`fixed-mim-20260830_085919`, `fixed-mim-20260830_090300`, and
`fixed-mim-20260830_090610`. Status was fresh VAAPI/h264_vaapi with matching
input and zero orphan jobs. The matrix's new `--caption-gate skip` is used only
because the synthetic fixture has track metadata but no non-empty cues; real
caption retention remains established by the captioned recording.

The restart persistence defect is now closed. The isolated container's active
`/opt/sagetv/server/ffmpeg`, appdata wrapper, and image-pinned `ffmpeg_MIM`
all report 0.4.6 after restart. The wrapper SHA-256 is
`668c056eb05c77e2ad3303ac1b351103f7367a93a44904e7b430b971da724f80`;
`ffmpeg.real` is
`fc36882f4c0bfd94910f15cc285c0daf29b31b11598bc3e2df9f089fb3578519`.
The matching container build context was refreshed through
`stage-artifacts.sh`. The post-restart Exo software/Intel VAAPI Fixed run is
`artifacts/firetv/fixed-mim-20260830_132155/FIXED_MIM_MATRIX.json` and passes.

Exact-path events 230/232 now enter the Core's canonical `MediaPlayer OSD`
directly after `Watch`; event 232 additionally queues the first-segment time.
MCP waits for this asynchronous STV transition before attempting its stock-
server `TV` fallback and requires 750 ms of stable fullscreen state. This
removes the observed OSD-to-Main-Menu double-toggle. Physical evidence is
`artifacts/firetv/fullscreen-regression-20260830/passive-grace-stable-2.png`.
The currently deployed isolated-server `Sage.jar` SHA-256 is
`89d77793830d954ef187318246030910462075e0917abfdefa3735c40319994b`.

SMB Direct/Shadow Pull is implemented for Media3 and legacy ExoPlayer. It keeps
normal MiniPlayer control and codec declarations, negotiates ordinary Pull,
and replaces only the byte source with Apache-2.0 SMBJ. The shadow port-7818
session sends OPEN/SIZE/CLOSE plus one counted byte at the same position for
each non-sequential SMB access; physical A/B testing proved OPEN/SIZE alone and
a byte-zero-only probe do not keep stock SageTV's STV seek/Comskip position in
sync. Full generated-fixture matrices, explicit failure, Auto fallback,
60-second playback, repeated start/stop, cleanup, and real marker tests pass.
Named SMB configuration profiles are implemented with a checksummed schema,
atomic rename, credential exclusion, overwrite confirmation, and separate
duplicate-Client-ID confirmation. Physical commissioning against
`smb://192.168.10.175/sagemedia/config/` passed save/list/load/overwrite/delete,
valid-checksum schema and credential rejection, partial/corrupt file rejection,
missing-share failure, concurrent-write exclusion, credential redaction, UI
selection, and the two-step warned Client-ID replacement path. The device was
left on `DEV001`; the remote test profiles were removed.

Large-jump Pull/SMB timing and byte-ownership A/B tests use the deterministic
`VibeSeekTest-1080i-MPEG2-AC3.ts` fixture on the same Fire TV, decoder, and
player backend. Legacy Exo and Media3 both pass. The evidence correlates the
exact server seek command, first physical source read, first observed decoder
input (100 ms observation precision), exact rendered-frame callback, and
sustained recovery. Pull reports positive SageTV MediaServer media bytes; SMB
reports positive SMB bytes, zero ordinary MediaServer media bytes, and only 17
bounded same-offset shadow bytes. See the two
`artifacts/firetv/generated-pull-smb-seek-ab-*.log` files.

The generated fixture now includes deterministic `.edl` intervals at
120-180, 360-420, and 660-720 seconds. Automatic STV skipping is observed but
is not deterministic after every artificial reposition, so the harness
requires the actual server-requested marker target and does not infer a pass
from elapsed timeline alone. Pull and SMB Direct automatic-marker recovery
passed on Media3 and legacy ExoPlayer. Push must be positioned through SageTV
commands; a client-local seek is intentionally not accepted as Push evidence.

The MediaServer NIO A/B is complete. With all other variables fixed,
`use_nio_transfers=false` produced 340/434 ms sustained recovery and
`use_nio_transfers=true` produced 447/638 ms. The corresponding evidence is in
`artifacts/firetv/generated-pull-smb-nio-*.log`. No missing/partial transfer was
observed and NIO did not improve the case. The isolated Unraid test server was
restored to `use_nio_transfers=false`; a recovery copy is retained under its
`.commissioning-backups` appdata directory.

Genuine server-driven Push reposition/flush/anchor ordering is captured in
`artifacts/firetv/recovered-container-artifacts/20260830-070947_mcp_comskip_right_fail_state.json`
and the adjacent checkpoints. Multiple sequences show server flush, anchor,
backend reprepare, first video frame, and resumed A/V. These files were
recovered after correcting the stale direct-MCP artifact path; all active
configuration now writes to the bind-mounted Android repository.

Media3 Push codec-queueing commissioning is complete using exact path
`/var/media/videos/VibeSeekTest-1080i-MPEG2-AC3.ts`. Three isolated repeats are
stored as `artifacts/firetv/generated-push-codec-repeat1.json` through
`repeat3.json`. Sync recovered in 7196/6477/7418 ms. Auto recovered in
8752/4236 ms and timed out once at 50650 ms. The Sync default is retained for
its two-of-three advantage and bounded variance, but this does not reclassify
Push seek recovery as fast.

The default, explicit override, and direct Leanback-launch client-ID paths pass
physically and the test device was restored to DEV001. A current Play audit
confirms target SDK, paired ARM native contents, 16 KB ARM64 ELF alignment, and
APK ZIP alignment pass. Store publication remains blocked by production
identity/signing and Play Console policy/listing setup. Debug and development-
signed release-candidate AABs now build and validate with bundletool 1.18.3;
the debug APK set physically installs while preserving app data. This proves
the bundle pipeline but is not a production-signed artifact. The publication
gate must be checked against Google's current
[target API policy](https://support.google.com/googleplay/android-developer/answer/11926878),
[Android App Bundle requirement](https://support.google.com/googleplay/android-developer/answer/2481797),
[16 KB page-size guidance](https://developer.android.com/guide/practices/page-sizes),
[TV quality requirements](https://developer.android.com/develop/adaptive-apps/quality-guidelines/tv-app-quality),
and [Data Safety requirements](https://support.google.com/googleplay/android-developer/answer/10787469).

## Work completed in the current review

- SageTV Core forwards the STV caption state to supporting Vibe MiniClients
  after media load, Android retains the request until tracks are ready, and
  both Exo backends passed visible CEA-608/708 hardware Push/Dynamic tests
  without invoking `dev_set_subtitle_track`. This true STV authority requires
  the Vibe-patched `Sage.jar`, because stock SageTV does not publish
  `VIDEO_CC_STATE`. For IJK or failed callback negotiation, the long-press MiniClient CC
  submenu and Audio and Caption settings expose explicit `Off`, `CC1`, and
  `CC2` compatibility choices. A later received STV state always overrides
  that fallback.
- Added root `bundle`/`bundle-install` commands backed by the unified image's
  pinned bundletool 1.18.3. Both AABs validate, the debug universal APK set was
  physically installed on AFTMM/API 25 after an exact package check, and the
  two configured servers remained present. Current hashes are debug AAB
  `6c29d43089fa7a442c2ebb57b49c10e142e7aa899da20ef0cc5ba0d7c99b950b`,
  release-candidate AAB
  `2b8570577ba0c09c10df76eb29315a0616b157fb268cc7a4802499dd35500cf1`,
  and debug APKS
  `ed0c8a99efc897ff5e1236dcc33c8d136c601521f2eafc4ab706165d9017044a`.
  The release candidate uses the development identity and key and must not be
  uploaded to Google Play.
- Restored broadcast CEA-608/708 captions in Push/Dynamic and Pull MPEG-TS. Media3 declares
  caption formats through its default extractor factory; legacy ExoPlayer 2.18
  preserves its normal extractor set/order and replaces only the TS extractor
  because that version lacks `setTsSubtitleFormats`. Added null-safe track
  reporting, SageTV disabled-track sentinel translation, MCP current-cue and
  overlay state, and `mcp-caption-test`. Caption views attach to the Activity
  content root above the SageTV GL surface. The gate now captures the Fire TV
  screen while a current cue is non-empty and the overlay is attached. Both
  backends passed Push/Dynamic and Pull with visibly rendered Meet the Press
  captions on Amazon AFTMM/API 25 without a crash. GSY System was deliberately
  not invoked. One brief user-observed runtime-check message was not reproduced
  in a subsequent 120-second recording and had no fatal logcat signature.
- Replaced `AudioUtil` with a lifecycle-owned `AudioFocusController`, with
  modern `AudioFocusRequest`/media attributes on API 26+, the required API-25
  fallback, explicit transient/duck/permanent behavior, user-pause protection,
  idempotent abandonment, and stale-callback generations. Added debug-only MCP
  focus contention plus `mcp-audio-focus-test`. Media3 and legacy ExoPlayer
  hardware Pull both passed the complete physical focus gate with advancing
  A/V recovery and no crash signature. GSY System was deliberately excluded
  and remains last in future full player matrices.
- Added negotiated SageTV Core media-state metadata and Android parsing without
  changing older-client URLs. Physical server logs prove `active=0` for Meet
  the Press and `active=1` for live 2.1/5.1 files; format/encoder hints are
  retained by the backend-owned media context.
- Added opt-in exact-channel MiniClient event 231 plus MCP
  `dev_set_live_channel`. Unlike legacy numeric UI input, it preserves dotted
  ATSC channel numbers. The negotiated URL also carries authoritative channel
  identity, so the gate distinguishes an already-active healthy channel from
  a failed transition and confirms the destination after a real switch.
  Media3 and legacy ExoPlayer hardware Pull each passed 10 alternating 2.1/5.1
  changes. GSY Auto, Media3, and legacy Exo passed four each; GSY System passed
  a bounded two-change crash-checked run on the commissioned Fire TV. After
  the exact final server export was installed, Media3, legacy ExoPlayer, and a
  deliberately last GSY System run each passed fresh A/V plus exact 5.1/2.1
  transitions again.
- Correlated successful live starts with OpenDCT. Its embedded FFmpeg probing
  completed in roughly 0.4–1.8 seconds despite transient incomplete-frame
  warnings. This path is independent of SageTV MIM; MIM remains disabled until
  its own physical tests pass.
- Added and passed `dev mcp-eof-test` on the commissioned Fire TV for Media3
  and legacy ExoPlayer using the exact 2.1 GB Meet the Press MPEG-TS recording.
  Pull sources now bound completed-file reads, recheck potentially growing
  SageTV boundaries, and report confirmed Media3 tail EOF without a crash or
  permanent buffering loop. FFprobe evidence ruled out a damaged recording
  and FFmpeg/MIM involvement in this direct Pull path.
- Added and passed `dev mcp-lifecycle-test` on the commissioned Amazon
  AFTMM/API 25. It proves advancing A/V before HOME, process survival in the
  background, a stable foreground reconnect, three repeated exact-path starts,
  crash-free operation, and final no-process teardown. The gate passed all
  four Media3/legacy-ExoPlayer and Push/Pull combinations; server logs show no
  new 30-second media-command timeout after the correction.
- Fixed the physical failure uncovered by that gate. SageTV was waiting in
  `MiniPlayer.DVDStream` for a four-byte reply that Android omitted when Media3
  rejected audio-track selection from the network thread. Media3/Exo2 track
  selection is now marshalled to the main/player thread and
  `MEDIACMD_DVD_STREAMS` replies on every branch.
- Made MiniClient connection shutdown ownership-aware so a reconnect finishing
  after close cannot publish its socket or clear a replacement session.
- Added `docs/CONNECTION_PROTOCOL_LIFECYCLE.md` and executable
  characterization for Media-before-GFX startup, GFX reader/dispatcher buffer
  ownership, serialized event replies, reconnect conditions, connection close
  order, renderer dispatch, and activity startup/pause behavior. Structural
  extraction remains physically gated; no production connection or playback
  behavior changed.
- Migrated all settings fragments and host activities to AndroidX/AppCompat,
  moved the codec dialog to the AndroidX fragment manager, and added a static
  regression guard. Remaining platform fragments are outside the settings
  package and remain an explicit task.
- Centralized fullscreen control in `AppUtil`; ConnectingActivity now uses a
  main-looper Handler and cancels delayed work during destruction.
- Removed the unused `RECORD_AUDIO` permission/feature after confirming there
  is no active microphone implementation.
- Added `scripts/inspect_apk.py` and root `inspect-apk` workflow support. The
  release content boundary passes; strict release inspection correctly blocks
  the development-signed candidate until a production key is supplied.
- Completed the `DevTestReceiver` split. The receiver is now only a debug
  broadcast dispatcher; session/UI, synchronous player, asynchronous health
  checks, executor ownership, parsing, client ID, tuning, configuration,
  snapshots, and response formatting have separate debug-only owners with
  unchanged wire strings and targeted characterization/compilation gates.
- Replaced anonymous discovery threads and the TV background Timer with named
  or explicit-main-looper lifecycle owners. Core tests now use modern
  Mockito/JUnit and pass under the unified JDK 17 toolchain.
- Hardened playback startup so expected video/audio output, surface validity,
  player errors, and `AskToDeleteRecording`/EOF generate a structured verdict
  before any tuning/player-matrix operation.
- Added `dev_play_server_path` and the debug-only MiniClient event sender for
  deterministic playback of an exact indexed server file without Search UI
  navigation. Restored the omitted stream-expectation helper that had caused
  a false MCP tool error after successful startup.
- Commissioned `/var/media/tv/MeetthePress-65149351-0.ts` against the final
  Unraid image at `192.168.10.232`. Media3 Push/Dynamic hardware mode entered
  `MediaPlayer OSD`, exposed a 1920x1080 surface, advanced MPEG-2 and AC-3
  output counters, and passed FF/REW recovery.
- Captured the resolved dependency graph under `artifacts/reports`. A trial
  removal of unused Cast dependencies was rejected because it also changed 28
  aligned AndroidX artifacts; do not retry it without explicit constraints and
  the physical playback/UI matrix.
- `docs/DEPENDENCY_AUDIT.md` records the direct families, license-review gaps,
  Cast/exported-surface finding, and an OSV scan of all 342 locked Maven
  coordinates. The 14 advisory-bearing Protobuf/Netty coordinates are absent
  from the captured application runtime graphs and belong to build/test paths.
- Started physical commissioning on the configured Amazon AFTMM/API 25 Fire TV.
  The guarded clean install touched only
  `org.opensagetv.miniclient.dev.debug`, discovery showed servers at
  `192.168.10.175` and `192.168.10.232`; the commissioned Vibe test server is
  container `sagetv-vibe-server-u26-gpu-j11` at `192.168.10.232`. The
  installed APK was pulled back and verified
  byte-for-byte against the built artifact. The protected
  `jvl.sage.miniclient.android.tv.debug` package remains installed and was not
  mutated.
- Disabled automatic sleep/screensaver on the test Fire TV for long physical
  runs. The device reported `mStayOn=true`, plug modes `7`, display timeout
  `2147483647`, sleep timeout `0`, and screensaver disabled.
- Added `docs/ANDROID_FRAMEWORK_MODERNIZATION.md` and an executable inventory
  guard covering all active raw scheduling owners, legacy Fragment/settings
  owners, permission surface, audio focus, fullscreen, and dependency
  boundaries. The completed inventory item was removed from `TASKS.md`.
- Fixed raw dash-prefixed ADB argument forwarding in `dev.ps1` and added a
  regression test using the real Windows/WSL path.
- Converted the previously undiscovered pytest-style API-36 checks to
  unittest. The current host gate passes 222 scaffold/static tests, 41 MCP
  tests, and full validation in the existing unified container.
- Reviewed the other-AI changes without modifying the protected original tree.
- Consolidated task tracking into `TASKS.md` and moved durable playback rules to
  `docs/PLAYBACK_DIAGNOSTICS.md`.
- Consolidated release history into `CHANGELOG.md` and removed version-specific
  update/review/prompt documents.
- Replaced per-version update metadata with stable `release.properties`.
- Hardened changed-files ZIP preflight with path, duplicate-entry, manifest,
  payload-hash, and untouched-baseline validation.
- Added restart coverage for interrupted extraction/preparation plus corrupt,
  unsafe, duplicate, mismatched, drifted, build-required, host-only, and
  package-selection update cases.
- Added `dev.ps1` and `update.ps1` so Windows uses the sibling unified build
  environment reliably; the component-owned standalone image path was removed.
- Added `update.sh` as the clean cross-platform update entry point.
- Preserved Android's fully tested self-contained updater and guarded DEV001
  commissioning launch while aligning its root commands, metadata, package
  directory, manifests, and four resumable preparation gates with the shared
  contract.
- Locked the Gradle distribution checksum, Gradle dependency resolutions,
  artifact verification checksums, the exact Python/MCP environment, and the
  Android platform-tools revision. The unified Dockerfile keeps authoritative
  version metadata after the large SDK layer so source/metadata-only changes do
  not invalidate that toolchain layer.
- Passed the Android suite through both the component root entry point and the
  unified build-environment `android-all` entry point. The latter now exports
  its mounted build-environment root to component tests.

## Validation status

The consolidated workflow was run from Windows through `dev.cmd`, which
explicitly selected `/workspace/android-client` in the one
`opensagetv-vibe-dev` container:

```text
./dev test (Windows):           445 project/static + 57 MCP + Core JUnit PASS
./dev validate:                 PASS
./dev build:                    BUILD SUCCESSFUL, 60/60 tasks
./dev mcp-lifecycle-test:       PASS (API-25/API-30 auto-resume on/off,
                                      manual pause, timeout, replay, teardown)
./dev mcp-eof-test (Media3):    PASS (real Fire TV, exact server path)
./dev mcp-eof-test (Exo2):      PASS (real Fire TV, exact server path)
./dev mcp-audio-focus-test (Media3): PASS (real Fire TV, exact server path)
./dev mcp-audio-focus-test (Exo2):   PASS (real Fire TV, exact server path)
./dev mcp-caption-test (Media3 Push/Pull): PASS (visible CEA-608/708 cues)
./dev mcp-caption-test (Exo2 Push/Pull):   PASS (visible CEA-608/708 cues)
debug APK inspection:           PASS
release content inspection:     PASS
strict production signing:      FAIL (development signer; expected blocker)
```

Current clean debug APK SHA-256:
`92b92345ecd3328a41f917bf232a65006af8e0532770b97e94b5686fefd0a5ff`.
This long-press repair APK is installed on the non-Pro `.25` control device;
an injected Fire OS hold opened the complete navigation/player overlay. The
refreshed 1,340-file source archive passed all 445 tests, then a separate build
from that extracted source using an empty Gradle cache executed all 60 tasks
and reproduced this APK byte-for-byte. The Pro `.29` retains the physically
passing incremental lifecycle build
`3295d35f427ae895ee66ea6474b4061375f3270fce5b5192a693508659094a12`
and is paused from further testing by user request.

Built artifact:

```text
artifacts/firetv/OpenSageTV-Vibe-Android-Client-debug.apk
SHA-256: 92b92345ecd3328a41f917bf232a65006af8e0532770b97e94b5686fefd0a5ff
package: opensagetv.vibe.miniclient.debug
min SDK: 23
target/compile SDK: 36/36
```

APK inspection confirmed the expected adaptive/legacy/round Vibe launcher
resources across all five densities, the separate TV banner, non-exported
`${applicationId}.fileprovider`, and app-private internal/external file paths.
Requested Android permissions are `INTERNET`, `ACCESS_WIFI_STATE`,
`ACCESS_NETWORK_STATE`, and `WAKE_LOCK` plus Android's
generated not-exported receiver permission. `RECORD_AUDIO` and the optional
microphone feature were removed because the active source has no recording
implementation. Merged third-party exported components remain an explicit
audit task.

The local GitHub release bundle and changed-files handoff package have been
regenerated and inspected. The final 1,340-file source ZIP was extracted into
an isolated Git-less directory and passed all 445 project/static tests. Its
60-task debug-APK build used a new Gradle user home and reproduced the canonical
APK byte-for-byte after the dependency-verification repair. Git-less bundles
record `project-manifest` provenance;
Git checkouts retain exact revision/dirty-state enforcement. Strict production
signing remains intentionally unsatisfied; no production-signed APK is claimed.

The seven new connection/protocol characterization tests also pass directly on
the host. The full root count above must be reconfirmed after the manifest is
refreshed.

Physical Fire TV commissioning has started but is incomplete. The current APK
(`393c3b0557642fb07fb7ec8a5cda145b2149139f31e858dcbcd62189c5cdc279`)
was clean-installed on Amazon AFTMM/API 25 to invalidate Fire OS launcher
artwork, after backing up and restoring the Dev-only preferences.
The installed target-SDK-36 package no longer requests `RECORD_AUDIO`; the
71-tool MCP smoke test passes, and discovery displays servers
`192.168.10.175` and `192.168.10.232`; the intended commissioned test server is
Unraid container `sagetv-vibe-server-u26-gpu-j11` at `192.168.10.232`.
Screenshot evidence includes
`artifacts/firetv/20260829-044949_mcp_smoke.png`. Direct MCP connection to
`192.168.10.232` and exact-path prerecorded playback now pass without manual
server or Search-result selection. Exact EOF, teardown, genuine growing live
playback, repeated exact channel changes, and HOME/foreground surface
recreation and the Media3/legacy-Exo audio-focus matrix pass. GSY System was
not invoked by the focus or caption gates. The real CEA-608/708 Push/Pull caption matrix
passes visibly on Media3 and legacy ExoPlayer. Automated screenshot evidence is
stored under `artifacts/firetv/*_caption-*-visible.png`. Subsequent real `.edl`
marker tests pass on SMB Direct for both Exo backends; see the current-state
summary and compatibility evidence above.

The API-36 storage/share flow is physically commissioned. App-private file
logging creates `Documents/logs/sagetv-miniclient.txt`, Share Log selects the
newest file, FileProvider grants it to X-plore without storage permission, and
the test restored file logging to off. Evidence is retained as
`artifacts/firetv/share-log-chooser.png`. The generated seek fixture also fills
the Fire TV's calibrated display viewport with 1920x1080 surface telemetry;
see `artifacts/firetv/vibe-generated-fullscreen.png`.

Upgrade and cleanup are also physically commissioned. Disposable internal and
app-specific external sentinels survived an exact in-place `adb install -r`;
uninstall then removed the Dev package's entire external Android/data tree.
The exact clean APK was reinstalled after the test. This was isolated to
`org.opensagetv.miniclient.dev.debug`; no production package or media path was
used.

Centralized fullscreen is physically complete on the commissioned Fire TV.
Repeated exact playback, calibrated 1920x1080 video/destination telemetry,
OpenGL/libGDX overlays, Help/Video Info dialogs, system overlays, HOME/return,
and teardown pass. The Fire TV IME was shown over active playback without
resizing the calibrated window and was then hidden successfully; screenshot
evidence is `artifacts/firetv/keyboard-fullscreen.png`. Production system-UI
flags remain centralized in `AppUtil`.

The target-SDK-36 launcher and settings flow also passes physical navigation:
Settings opens from the Leanback Configure row, the default-player preference
dialog opens and cancels, HOME/relaunch returns without a fatal exception or
ANR, and both original server records remain. The Add Server dialog now handles
Fire OS API 25's `EditText` D-pad behavior explicitly; Server Name -> Server
Address -> Add passes using only D-pad Down. No test server entry was saved.

The Leanback launcher/server-browser batch is now AndroidX-based:
`MainActivity` and `ServersActivity` use support fragment managers,
`MainFragment` uses `BrowseSupportFragment`, Add Server and Auto Connect use
support `DialogFragment`, and the launcher layout uses
`FragmentContainerView`. Static checks and compilation pass, and the migrated
launcher, Add Server D-pad path, and temporary Auto Connect path were exercised
on the commissioned Fire TV without a fragment/runtime failure. Auto Connect
was restored to its prior `false` value after validation.

The playback overlays were then removed from the framework FragmentManager
entirely. `NavigationDialog`, `VideoInfoDialog`, and `HelpDialog` are retained
by `UIActivityLifeCycleHandler`, dismissed together during pause/destroy, and
work unchanged from both the plain OpenGL `Activity` and libGDX
`AndroidApplication`. OpenGL physically rendered all three over the canonical
fixture; libGDX rendered navigation, and overlay-visible HOME teardown had no
window/fragment/runtime failure. The exact clean APK SHA-256 is
`ef16e5a24cb1d6cb41e7aaa160bdb559cf7dec3055746adb25366d7c8056a398`;
its final ordering evidence is
`connection-ordering-20260831-013302.json` (OpenGL) and
`connection-ordering-20260831-013520.json` (GDX).

All root CMD, PowerShell, and shell entry points were audited. PowerShell and
Bash syntax pass, and `dev.cmd`/`update.cmd` resolve their own project directory
and the sibling build environment correctly when launched from outside this
repository. Normal work uses the installed
`opensagetv-vibe-build-env:u26-j11` image and existing
`opensagetv-vibe-dev` container; it does not create an Android-specific image.
The shared wrapper now detects a changed sibling-workspace root and rebinds the
same named container instead of executing against stale mounts.

An independently committed temporary sibling layout passed its own root
`test`, `validate`, and clean `build` commands without the protected original
workspace. It generated a fresh private debug key as expected, then the single
container was rebound to this real checkout and the temporary tree was removed.

## v0.5.89 release-candidate state

The SageMC interoperability gate is complete on the commissioned non-Pro
Fire TV (`192.168.10.25:5555`) against isolated Vibe server `.232`. The exact
`/var/media/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts` path passed initial
playback, same-connection HOME return and Surface recreation, manual-pause
preservation, three consecutive exact-file watch cycles, and teardown with the
staged Core redundant-watch correction active. The lifecycle runner now clears
the Android crash buffer before evaluating the current process, matching the
other physical runners and excluding stale-PID failures.

The v0.5.89 Android candidate also fixes the Media Keys settings
`SwitchPreference`/`SwitchPreferenceCompat` mismatch and applies one bounded
error-presentation rule to Media3 and legacy ExoPlayer: a transient
`ERROR_CODE_PARSING_CONTAINER_UNSUPPORTED` remains logged and recovered but is
not shown after the current load has already rendered its first frame. Startup
container errors, other errors, and maximum-retry failures stay user-visible.
The package version is sourced from root `VERSION`; both `dumpsys package` and
the physically rendered Settings screen confirmed the version name rather than
the inherited upstream `1.14.0`. The final clean APK reports
`0.5.89-DEV-DEBUG`, has SHA-256
`6a9fe6f7a416d4f7a42de103a0a84319372794a5e6835fdce712978344b944d6`, and is
installed on the Fire TV Pro (`192.168.10.29:5555`). Against the unmodified
`.175` server, Media3 hardware MPEG-2 Push passed seek, large-jump,
pause/resume, and six rapid FF/rewind cycles with 821-2,093 ms recovery. The
user then passed the same remote operations manually with legacy ExoPlayer
hardware Push. The captured trace contained no player error, crash,
maximum-retry failure, or visible unsupported-container warning.

Release `v0.5.89` is published at
<https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.89>.
Commit `c37e4a46bc41112b39bebc52c28e4197773f29af` passed GitHub's
`source-contracts` workflow. The manifest-exact source ZIP independently
passed all 496 project/static tests, all 70 MCP/workflow tests, Gradle core
tests, project validation, and a clean 60-task APK build from a separate
extracted checkout. All five public assets were downloaded into a fresh local
directory and matched GitHub's SHA-256 digests; the published APK retains the
physically tested SHA-256 above.

## Exact resume sequence

### Same-file MPEG-TS seek investigation (2026-09-12)

ONN v1 hardware/Pull testing with `MeetthePress-65149351-0.ts` confirmed the
video decoder remained `c2.amlogic.mpeg2.decoder` with one initialization and
zero releases across repeated seeks. The remaining delay is Media3's repeated
PCR binary search over SageTV Pull, not repeated container/track or decoder
selection. The new retained Pull session and bounded completed-file probe cache
compile and are active. Do not reduce the TS timestamp-search multiplier: the
controlled multiplier-4 run took 29,597 ms versus 8,396 ms at the proven
multiplier-16 default. A prototype that inferred a cached byte position from
the first post-search extractor read took 11,583 ms on repeat and was removed;
only an extractor-validated PCR position is acceptable for the unfinished
same-file hint task. Runtime tuning was reset to compiled defaults afterward.
The tuning runner now also accepts `--video-name` and passes the selector to
the shared startup path; its focused 14-test suite passes.

Media3's current `TsBinarySearchSeeker` reads up to the configured timestamp
search window for each probe and reports the exact successful byte position
only through `BinarySearchSeeker.onSeekOperationFinished`. The TS seeker is a
package-private final implementation owned by `TsExtractor`, so Vibe cannot
safely consume that callback through the public extractor API. Do not restore
the discarded SeekMap-wrapper experiment: `TsExtractor.seek()` starts its own
global PCR search regardless of the initial SeekMap byte estimate. The viable
next choices are a bounded cache of the real probe bytes or a narrowly tracked,
Apache-2.0-derived TS seeker/extractor implementation with explicit upstream
diff tests; reflection and guessed byte offsets are rejected.

A follow-up controlled block-size run used the same ONN v1, Vibe server,
`MeetthePress-65149351-0.ts`, Media3 Pull/hardware decoder, 985220 ms target,
and 16x PCR search window. A 128 KiB Pull block recovered in 7612 ms while the
normal 256 KiB block recovered in 6296 ms; both retained
`c2.amlogic.mpeg2.decoder` and completed without a player error. Smaller reads
therefore increase MediaServer round-trip cost and are not a safe optimization.
The report is
`artifacts/firetv/onn-meet-the-press-pull-read-128-256.json`. All Dev runtime
tuning was reset afterward; Media3 is back to 256 KiB/16x and legacy Exo to
512 KiB/16x.

Fire TV Pro testing on `192.168.10.29` was resumed by the user on 2026-09-05.
Its ADB transport is authorized. Launcher/icon, captions, Native hardware DVD
cadence, A/V progress, transport/chapter recovery, and authored-disc transitions
pass. The affected cadence/control gate was repeated successfully on `.25`.
Resume with the remaining ordered items in `TASKS.md`; do not reopen DVD
cadence unless a reproducible physical regression appears.

From Windows Command Prompt or PowerShell:

```bat
dev.cmd test
dev.cmd validate
dev.cmd build
```

From Linux/WSL:

```bash
./dev.sh test
./dev.sh validate
./dev.sh build
```

Then record the APK SHA-256 and inspect package ID, target SDK, permissions,
exported components, FileProvider authority, and launcher resources. Only after
that should a guarded physical install/launch and the first-time setup/device
matrix proceed.

## Completed EXT-004 legacy-extender audit

EXT-004 checksum-verified the archived HD200, HD300 release, and latest HD300
beta images. The HD200 ROMFS was extracted read-only and inventoried, but its
MiniClient is inside an encoded `FNIB` kernel payload rather than a separately
inspectable executable. That limitation is recorded as a clean-room evidence
boundary. Both HD300 roots contained non-stripped MIPS MiniClient binaries, so
their symbols and properties could be compared with the surviving Apache-
licensed MiniClient/Core source and public SageTV release/firmware reports.

The completed domain and server-branch disposition is in
`docs/PLAYER_SERVER_COMPATIBILITY.md` under **EXT-004 completed evidence
ledger**. No new runtime capability was justified. The 512 KiB HD300 Push limit
remains deferred because stock Core clamps it and there is no reproduced client
defect; HDMI/HBR, RC5, unified-YUV, advanced-deinterlace and Sigma DCC/STC
implementation details remain rejected. Existing targeted reconnect, detailed-
buffer, seek-generation, caption/DVB, aspect/interlace, input, fast-switch and
DVD behavior remains independently gated rather than enabled by extender
identity.

The closing affected physical gate used non-Pro `.25` against stock `.175` on
`VibeSeekTest`: Media3 hardware playback remained fullscreen; seek, FF/REW,
large jump and pause/resume all recovered healthy A/V; no crash signature was
present; and all 103 settings were restored. Dynamic negotiation selected
stock MediaServer Pull, and the record says so rather than claiming forced
Push. The firmware extraction and generated inventories are disposable audit
data and are not project inputs. Workspace safety policy blocked direct
recursive deletion after completion, so the verified generated-only tree was
moved out of `artifacts/temp` to the recoverable
`artifacts/cleanup-quarantine/ext004-firmware-audit-20260930` location.

## Invariants

- Never modify `SageTV-MiniClient-Dev` during this migration.
- Never mutate a `jvl.sage.miniclient*` package.
- Do not make Media3 the default or change the frozen base player contract
  without explicit evidence and authorization.
- Do not enable continuous player telemetry; use bounded/on-demand diagnostics.
- Do not call a watchdog an Android/server/FFmpeg failure without correlated
  evidence.
- Do not create another task list, per-version update note, AI prompt file, or
  review document. Update the existing durable files.
- Do not claim a physical-device PASS from host-only tests.

## Known remaining gates

See `TASKS.md`. Its feature-expansion foundation is complete on the
commissioned API-25 Fire TV. Matching-device checks (adaptive icons and API
33+ predictive Back) still block release sign-off when their hardware is
unavailable, but do not block unrelated feature development. Dependency churn,
  remaining large-class splitting, signing, and publication
remain deliberately deferred. The
host-only unified workflow and deterministic clean APK gate are complete.
