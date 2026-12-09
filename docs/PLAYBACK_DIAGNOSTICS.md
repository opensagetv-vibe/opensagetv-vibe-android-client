# Android playback diagnostic standard

External MCP native Push seek verification can use a fresh actually rendered
first frame tied to exactly one new FLUSH, committed timestamp-anchor event
and epoch payload. This applies only to selected Push (`dynamic`), detailed
Push statistics and an unchanged connection, never basic Fixed, Transcoded
Push, DVD, HLS, source changes or stale/unknown evidence. The actual observed
anchor plus the frame's local position identifies the presented point; the
requested target is not an input to that witness. Existing2s tolerance and
independent subsequent A/V health remain. This is test-tooling only: it does
not modify playback clocks, retry Seek or require a new APK/server feature.

TRANSPORT-035: an HLS seek can start ahead even when the provider correctly
publishes segment0 at the requested source position. Compare burned-in source
time, actual decoder time, provider segment0 and the bounded
`direct_source_initial_position` event; API200/zero setup alone is not proof.
Upstream [MaskingMediaSource](https://github.com/androidx/media/blob/1.11.0/libraries/exoplayer/src/main/java/androidx/media3/exoplayer/source/MaskingMediaSource.java)
documents substitution of a placeholder zero with a new live default. Only
owned-HLS zero initialization uses the1ms disambiguator. Do not add a guessed
recording offset, replay Seek, shift timestamps or change an actual positive
quality join to mask this. HTTP/WS and ordinary live defaults are unchanged.

TRANSPORT-032 GPU field startup: retain `videoGpuFailureWitness`, including
input/output counts, oldest-field lateness and source/metadata cadence. A first
rendered field does not end decoder/GL startup. Candidate1232 uses the existing
two-second epoch deadline to discard expired original fields even after a few
initial outputs; the deadline is never renewed by a discard. It does not shift
timestamps or synthesize fields. Candidate1241 separately tests <=1.5s total
expired-field lateness per fixed10s window after measured >=90% field cadence
and1.5s worth of real outputs. It does not renew the window on each discard.
The first unpublished window uses outputs-1 intervals since the first actual
swap, not pre-first-output queue age; subsequent omissions/stalls still count.
Never infer healthy cadence from nominal track FPS. Only expired fields are dropped, with a separate
`lateFieldsDiscarded` counter; the sustained budget is never reset by recovery.
Unknown/slow/exhausted-budget/long stalls retain fallback. This is not yet a physical
acceptance claim; see TRANSPORT-032 evidence.
Verify startup AND post-seek/resume HDMI with original field IDs. Encoded60fps,
GPU submission counts or a30fps capture alone do not prove full field retention.
Use `scripts/analyze_field_id_capture.py` only with the explicit commissioned
fixed fixture/TV rectangle and an independently owned HDMI receipt. It does
not auto-crop/rescale/interpolate. Pair it with a native60Hz control; Frame mode
intentionally selects one parity, Field needs distinct consecutive original
fields before and after seek/pause. Retain malformed/frozen results honestly.
The explicit `720-pal` preset is narrower than the NTSC preset. PAL BFF fixture
pairs are[1,0],[3,2], so chronological bottom-first IDs are even; do not reuse
the TFF fixture's bottom/odd expectation on BFF.

## Stock Pull growth metadata (TRANSPORT-027)

Stock MediaServer `SIZE` supplies available bytes and a total: equal nonnegative
values identify a completed file; a larger total preserves the growing source.
Use only an immutable matching pair from the current OPEN/refresh, never a
cross-source cache or a new main-thread query. The client formerly discarded
the total and waited750ms even for completed files. `legacy_growth_declared`
now records an unambiguous pair with probeMs=0. Unknown, malformed, old single-
number or mismatched pairs retain `legacy_growth_classified` and the750ms
probe. Explicit OPENURL metadata still wins. No buffer/seek/clock change or
server plugin is required. See upstream [MediaServer.sizeFile](https://github.com/google/sagetv/blob/master/java/sage/MediaServer.java).

SMB consumes its existing shadow connection's pair only if it matches the
independently opened SMB length. SMB length alone is not completion proof;
release clears the declaration and fallback uses its own MediaServer metadata.
There are no extra shadow probes, new byte caches or changed decoder flushing.

`mcp_other_path_latency_test.py` uses exact Non-Pro/stock232 identity, current
trace-clock fences and actual new frame callbacks for native/optional paths.
Request bracket/verifier wall is not frame latency. Clear only the canonical
fixture bookmark after the previous connection has retired, immediately before
Watch; an earlier clear can be overwritten by the previous Stop's bookmark.
Copy without remux deliberately uses original SageTV Pull, not an optional-
provider failure. Preserve disconnected foreign UI state; zero connected clients
is not server-idle/restart proof. A rejected caption reservation is a real
failed seek, never a successful old-stream recovery or an inferred codec fault.

## Exact initial-startup fence (TRANSPORT-024)

Take `playback_trace_status.traceCapturedMonotonicMs` immediately before the
one public Watch. This uses the trace's `System.nanoTime` clock even when no
player exists. A health snapshot uses elapsedRealtime and can be zero without
a player: neither is an interchangeable startup fence. The snapshot-to-OPENURL
delta is an upper request bracket, not an exact server invocation timestamp.

`push_startup_phases` sorts bounded asynchronous events and binds ownership at
new payload/render callbacks, not an OPENURL's possibly absent/old player.
Allow one initial stock FLUSH before payload; refuse subsequent seek/FLUSH,
supersession, duplicate payloads and cross-owner/unrendered frames. Report
OPENURL-to-payload, payload-to-picture, creation/load and decoder-init intervals.
`audio_position_advancing` is the owned SDK callback arrival on this same trace
clock, not measured loudspeaker sound. Do not subtract its SDK wall-clock
argument or another machine's timestamps. These hooks add no periodic polling,
playback waits or release-build instrumentation. Sustained health-verifier wall
time is a separate witness and must not be labeled first-picture startup.

## Transcoded Push phase analysis (TRANSPORT-017)

`scripts/summarize_seek_phases.py <latency-receipt> --output <active-report>`
uses identity-fenced device callbacks to separate FLUSH-to-first-payload,
source-preparation and first-payload-to-frame. Reject duplicate/superseded
payloads, absent ownership and cross-generation frames. Missing preparation is
unknown, not zero. No new video-decoder initialization event means none was
observed in that interval; do not claim a hardware API reuse guarantee from it.
RPC/verifier wall time includes discovery and stable-clock observation and is
not the seek latency. Keep slow outliers and explicit terminal-file boundaries.

Optional MIM logs additionally provide bounded per-job `startup-phase` records:
caption-reservation wait, argument rewrite, and observed input/output stderr
headers. Header observation is NOT first encoded byte/frame. MIM elapsed clocks
are local to that producer; do not subtract them from Android's monotonic clock.
There is no stdout proxy, packet polling, buffer reduction or extra encoder.

## Transcoded startup and seek phases (TRANSPORT-002)

Action-only debug events distinguish `transcode_open_provider_begin/return`,
`direct_seek_provider_begin/return`, `direct_seek_backend_begin/return`, actual
first video frame and `video_decoder_initialized` with initialization duration.
They add no polling timer and contain no URL/token. A diagnostic verifier also
does discovery, round trips and stable-output checks; its total/recoveryMs must
not be reported as exact user-visible recovery. Cross-device wall clocks have
unknown skew; within-device monotonic phase deltas are the preferred evidence.
`direct_http_startup` observes only the first eight real media requests per
factory/source, separating headers/open, first byte and total time. Its closed
playlist/segment vocabulary contains no path; UI snapshots are posted, never
waited on by the HTTP loader. It does not change timeouts or retry traffic.

An approximately8000ms open is a timeout clue, not proof of HLS segment latency.
TRANSPORT-002 found the Non-Pro attempting TCP connects to a retired external
test proxy at PC66:31911 while all eight server HTTP workers were idle. The
deprecated `http_proxy` key was absent, but `global_http_proxy_host/port` still
selected that route. Clearing the exact owned stale proxy on the same1188 APK
removed the wait: three initial first-frame deltas3165/3295/3432ms from provider
begin, with first playlist opens21/21/42ms. This corrects the test environment,
not an encoder/decoder defect or all-device latency guarantee. The JSON-only
Connection-close experiment did not fix it and was removed; normal media and
control keep-alive remain. Keep timeouts unchanged rather than masking it.

`direct_hls_buffered_forward_seek` means the confirmed completed responsive HLS
source retained its producer, epoch, backend and future caption packets. The
target must be forward and at least250ms inside the actual buffered edge, mapped
using the real playlist-window offset. Requested marker is still pending intent,
not a frame witness. A current first-frame callback ends the hold and restarts
adaptive warmup. Backward/out-of-buffer/live/unknown and quality-in-progress
retain the provider replacement path. Discovered raw Teletext also retains
replacement: its independent framing/cue queue is not replayed by Exo's buffer.
No cache-seek claim applies to basic Push.

Explicit Transcoded Push uses250ms start/1000ms rebuffer reserves in the supported
Exo families while retaining their ordinary50s buffer ceiling/refill behavior.
Other Push/Pull/DVD modes remain unchanged. Lower reserve is not a guarantee
against producer, network or cold-codec delay; do not manufacture a zero clock.

## Buffer-health graph target (DIAG-017)

TRANSPORT-005 development1197 removes the graph's Free receive-capacity field.
Health uses one shared unit, e.g. `Health: 49.9/50.0s`. Graph-only mode shows
the accepted bitrate/ceiling when negotiated; otherwise explicit Transcoded
Push says `Bitrate: Set 4000kbps`, not a measured encoder rate. Information
adds signed **Buffer Rate**: reserve gained/lost per wall second (`+0.5x`,
`0.0x`, `-1.0x`). Thus draining is negative, not zero. It is neither incoming
network throughput nor FFmpeg speed. Existing visible-only samples own this
calculation; seek/FLUSH, owner changes and invalid clocks reset it to unknown.
No playback/background poll or buffering-policy change is introduced. Older
Free-field descriptions below document the superseded DIAG-017 build.

Development1184's owned-transcode label is **Bitrate: active/ceiling**, e.g.
`Bitrate: 3750/4000kbps`. Values are the accepted encoder target and session
ceiling, not measured wire throughput; omit `(presented)` from this graph.
Shared four-character fields/common-unit scaling retain fixed-column padding.
Transcoded Push reports its actual Push/basic Fixed state; it does not invent
an owned MIM bitrate/controller merely because a maximum preference is saved.

For an owned HLS seek, STV wire media time temporarily holds server-requested,
then provider-accepted/clamped pending intent. That is NOT a presented frame.
Compare raw backend/frame evidence and `direct_seek_first_frame_complete`;
old/duplicate frames cannot complete another generation. Rejection cancels the
pending marker and retains the old source. Ordinary basic Fixed still uses
Core's private file epoch; never add this pending HLS intent to its decoder.
Adaptive reports exclude ten seconds after a new initial/seek/quality frame,
so expected warmup is not a network-pressure signal. Existing callback-only
observation, real starvation afterward and per-load handoff limits remain.

Ordinary Push in Media3/legacy Exo (including GSY delegates) uses its library's
existing DefaultLoadControl maximum as the graph ceiling. Pull/responsive HLS
keeps the configured maximum and Media3 native DVD keeps its DVD-specific
maximum. This is reporting only; it does not increase the buffer or change
startup, refill, byte thresholds or transport. Previously a valid50-second
Push reserve could display an empty bar because the target getter returned-1.
The separate Free byte label is unused receive-buffer capacity, not queued media
or another measure of buffered duration. Omit missing target text rather than
displaying "target unavailable". Video bitrate target is shown only for the
owned transcoding session, never native Push/Pull/Copy. The same buffer-target
query covers Push, Pull, ordinary Fixed, owned HLS/Direct and SMB delegates.
Unsupported targets remain unknown internally;
never substitute the saved Pull maximum for ordinary Push.
Graphs fit the longest visible fixed-column row plus a modest24dp margin
(minimum240dp); information remains900dp, both capped at65% of screen width.
Fixed-width numeric/unit slots prevent width changes with readings; adding
longer semantic fields can expand the graph panel when needed.
All title/label/detail text is start-aligned. Actual viewport changes may
resize the panel; changing a bitrate/percentage cannot.
Keep the original three single-line graph rows (Network, Buffer and CPU),
their inline separators and CPU colour breakdown. Headings use a dash.
Vibe: and its value are blue; Other: and its value are orange. Keep the CPU
heading, separators and Total neutral; colour must not change typeface/padding.
Network metrics are labelled Active: and Peak:, buffered time Health:.
Show current / ceiling times, omitting only the redundant Target: label.
Separate metrics with bullets, not vertical bars. Do not add rows.
Use space-bullet-space separators and one delimiter space after each colon,
followed by a right-aligned four-character numeric field. Leading digit padding
is intentional: `: 99.9%` and `:  9.9%`. Never insert space between number/unit.
Unit slots are fixed:4characters for rates,2for bytes,1for percentages/time.
All graph-row text uses a fixed-width monospace font. Both units and following
labels stay anchored across digits/unit changes. Free capacity starts in decimal
KB (1,000bytes) and scales to MB/GB as needed, never binary KiB relabelled KB.
Unknowns reserve their full slots with an em dash and no invented unit.
Buffer time uses one decimal, s through99.9s then m for minutes; larger times
can rescale to h rather than widening. CPU100.0% becomes truthful100% so the
percent column stays put, not clamped99.9%. Larger rates/bytes rescale similarly.
This implements the user's clarified padding requirement, superseding1180's
unpadded fields. The original three-row layout is retained.

## Automatic incident uploads (DIAG-015, development117)

In main Settings > Diagnostics enable **Automatically upload abnormal playback
reports**. This is a separate default-off opt-in, with its own status, from
**Send diagnostic logs to server** (periodic/session checkpoints), SMB and the
client web server. Updates preserve the prior settings; missing new preferences
default off. Client Extension0.1.30+ must have **Receive Client Diagnostic Reports**
enabled on the connected server. No MCP or running PC is needed for uploads.

Client ZIPs contain client evidence and any available MIM status. The0.1.30
receiver does not automatically collect server conditions. Development
Extension0.1.31 adds optional **Attach Server Evidence to Automatic Reports**:
a separate paired -server.zip, same base timestamp/incident ID/parent SHA, with
bounded redacted server-log tails, JVM threads, CPU/memory/disk and public
activity. It runs independently after client storage and never makes receipt
success depend on server capture. See Extension docs/DIAGNOSTIC_SERVER.md for
limits and qualification. Physical175/Pro installation/enablement is qualified
in artifacts/results/DIAG-016/RESULT.md; other servers still require their own
enabled setting, not implied by the presence of Android's upload switch.

Paired metadata separates client-bundle createdUtc from actual serverCaptureUtc.
Queued uploads cannot reconstruct historical CPU/threads; clock skew is unknown.
Incident-time server TCP/source-growth correlation can still use the separate
optional PC observer below. No claim of guaranteed complete crash/fault evidence.

Existing completed Push-stall captures and reported player error/timeout/fatal
events request a bounded redacted report. Healthy frames, normal stop/pause,
ordinary startup and periodic callbacks do not create incident-only reports.
The existing healthy Push/growing-Pull timeout-relaxed startup policy notices
are excluded explicitly; a message containing "timeout" need not be a failure.
This is not new detection of every silent video/audio fault or a freeze fix.
Save useful file logging separately; the incident records are included even
when file logging is off. Group repeated callbacks within30s to avoid flooding.

An app-private durable outbox retains8reports/32MiB; oldest owned queued reports
expire at that bound. Queue writes/upload work use the existing I/O executor,
never a playback wait. Reattempt pending reports on foreground housekeeping
(at most once/minute) and when the opt-in is enabled. Preserve the original
server and upload port: do not send a previous server's evidence after a switch.
Disable stops new incident capture/transfer and retains pending copies; local
stall capture has its separate switch. Retry after reconnect/restart while the
app is running; force-stop/power loss cannot guarantee a final pre-crash capture.

The server advertises automaticIncidents before accepting typed incident
metadata. Old/absent/off services leave reports pending instead of silently
uploading a misleading generic name. Accepted files are named, for example,
`AUTO-push-stall-20261127-163000Z-<diagnostic-id>-<incident-id>.zip` under
SageTV's `vibe-client-logs`. UTC in the filename is server receipt time; actual
incident/capture time remains inside the report. AUTO-test identifies a DEBUG
commissioning request, not a real player failure. The server assigns paths;
client headers accept only closed reason/ID fields, never a filename/path.
Lost-receipt retries of the same retained incident return the existing filename
and require identical bytes. Server retention remains64reports/256MiB, not an
indefinite archive. Receipt confirmation removes only the outbox copy; ordinary
local diagnostic retention and existing manual/SMB options are unchanged.

Bundle entries are bounded after redaction/UTF-8 encoding, since replacing
addresses with redaction labels can expand a512KiB source tail. Truncate only
at valid UTF-8 boundaries and calculate checksums over those final bytes; do
not increase the receiver's512KiB per-entry safety limit to hide that defect.

`scripts/commission_automatic_incident_upload.py --enable-on-pro --output
<unique-active-DIAG-015-file>` uses the real MCP client tools to qualify opt-out,
AUTO-test upload, receiver-unavailable retention and reenable/retry while A/V
advances. It induces no player fault and restores receiver/periodic settings.
It leaves the requested Pro incident option on, never restarts SageTV, and
requires the exact commissioned Pro/stock175 identities.

## Automatic Push-freeze evidence (STALL-003, development116)

The existing automatic Push-stall setting now records schema3. There is no
new healthy-playback timer. Once previously playing ordinary Push buffers,
capture at onset,1.5/4/8/16s and once on recovery, with a maximum of six
off-main environment probes within the existing30s/140sample/fourfile budget.
Missed timer intervals do not produce catch-up bursts. The existing local
buffer/media-stage samples add scheduler gaps and shared renderer progress.

On API29+ a public ParcelFileDescriptor duplicate of the exact owned socket
allows read-only TCP_INFO, receive/send queues and buffer-option inspection.
Never read/write the descriptor, change options, or close the original socket.
Pre29's borrowed-descriptor behavior is deliberately unsupported; native/kernel
failures and absent tail fields are reported, never inferred as zero loss.
Every probe is tied to its connection/socket generation. TCP counters are for
the client's side: they cannot directly measure server-side retransmissions.
Compare incident-time deltas rather than attributing lifetime totals to a freeze.

Network capability/signal, app-wide traffic, power state, bounded main/media
stacks and memory counters help separate a scheduling stall from delivery loss.
App-wide counters are not media-only throughput; power/interactive state does
not prove ownership of Media3's private wake locks. No addresses, SSID/BSSID/MAC,
payloads, media paths or credentials are added to the incident. Existing ZIP,
SMB, server upload and Web diagnostic exports include it automatically.

The debug-only `dev_push_stall_evidence` MCP tool runs one off-main read-only
probe without manufacturing a stall. Optional PC script
`scripts/mcp_push_stall_watch.py --output <unique-active-task-file> --seconds 120`
reuses the existing stock MCP `diagnostics.threads` action on a detected stall.
One read-only capabilities preflight labels old/absent plugins explicitly;
it does not repeatedly call an unsupported action. At most four server thread
requests, at least3s apart, follow a previously ready Push stream's empty-buffer
rebuffer. The server snapshot is limited to128threads/24frames; truncation can
omit the current producer, so verify actual Pusher/PusherReply presence.
Its optional commissioned `--ssh --source-path /var/media/tv/<exact-current.ts>`
adds synchronized server TCP/source-length observations. Run in the SDK
container with the commissioned device/server aliases and persistent keys.
Optional SSH needs `scripts/requirements-stall-observer.txt` in an isolated
test virtual environment and an existing verified `--known-hosts` file. Do not
install it into the persistent SDK Python or auto-enroll an SSH host key.
It never sends Play/Pause/Seek/Watch, changes settings or restarts a server.
This external observer is finite/optional; ordinary playback and local incident
capture have no MCP/Extension/SSH dependency. Replaced source paths must be
updated explicitly; a fixed-path growth witness does not follow another show.
Development116 and manager MCP0.1.23 are qualified on Pro/stock175 in
artifacts/results/STALL-003/RESULT.md. The optional PC observer is not left
running automatically. Automatic local reports still record the next incident
without it; server-side incident correlation requires starting that observer.

Reference: Android's public ParcelFileDescriptor.fromSocket documents its
[API29 duplication boundary](https://developer.android.com/reference/android/os/ParcelFileDescriptor#fromSocket(java.net.Socket));
[Linux TCP_INFO](https://man7.org/linux/man-pages/man7/tcp.7.html) is not a
portable Java or a remote-server acknowledgement API. These are diagnostic
observations, not a guarantee of root-cause attribution or a stall fix.

DIAG-014: Server video encoding and Server decoding describe only the exact
owned MIM producer, not the Android decoder or selected preference. Effective
Transcoding Output uses observed stream metadata; absent declared bitrate is
Unknown, never the requested target. Source/stop/reconnect retire observations.
Use the explicit bounded status refresh or source-commit callback; do not add
diagnostic polling. Stock/native paths remain Unknown unless they report their
own actual execution. Do not claim original stock FFmpeg merely from the
Stock SageTV Pipeline selection when a legacy MIM launcher is installed.

HLS-005 supersedes the measured-delivery decision policy below. The current
client supplies min/max at start and reports current owned buffer reserve from
existing affinity-thread progress callbacks at most once per3s. Shared MIM
ADAPT-001 owns hysteresis/cooldown/producer checks and bitrate decisions. No
bandwidth estimate or diagnostic polling is required. Reports/late advice are
owner/generation/eligibility guarded; losses hold bitrate and do not replay
mutations. Current on-demand quality observation names MIM's closed reason.
Fixed (Adjusted) is UI-only: stock protocol still receives Fixed. Plain Fixed
uses Maximum; unsupported providers preserve the stock path.

EXPERIENCE-002 development exposes closed directQualityState/target-kbps fields
through existing on-demand diagnostics; never tokens/URLs. Handoff preparation,
frame proof and commit are distinct. commit_unconfirmed means a reply was lost:
do not blindly roll back to an old producer that may already be retired. Native
seek/commit lineage must resolve atomically in the negotiated provider before
device qualification. Existing Push/Pull/Copy/DVD remain outside adaptation.
Default-off segment observations exclude HTTP open/first read and consumer gaps,
require EOF/minimum bytes/read time and recent buffering; they do not measure
WAN speed by sending test streams. Manual reductions are not bandwidth evidence.

Development0.5.115 exposes `playbackExperience` through the existing on-demand
client diagnostic snapshot. Common player lifecycle callbacks record bounded
source/operation generations, requested/local acceptance and a prepared Direct
producer's actual offset. Renderer first-frame callbacks lacking tagged source
PTS are explicitly unattributed: `presentedPositionMs` and stock UI processing
time remain null. Sampled decoder position is still separate, not landing proof.
There is no new timer, network request, player getter or clock/key/buffer change.
GSY reports its actual delegate's trace. Free/source replacement retires custody;
ordinary Pause/Play does not invent a successful seek. EXPERIENCE-001 owns
focused test/build/device qualification, not a blanket completed matrix claim.

## Bounded ordinary-Push parser recovery (ISSUE-004)

The per-source Exo/Media3 factory remembers a TS/PS container only after a
successful sniff. A fatal retry may recreate that reader at the current FIFO
packet boundary without requiring the consumed file header. Native packet
validation, retry limits and session guards remain active. Unknown formats,
DVD and Pull/Direct/HLS keep their separate recovery policies.

A new decoder starts at zero; `PushRecoveryClock` retains only observed elapsed
decoder epochs within the same Push stream. Stock SageTV still owns the file
offset. Real FLUSH/OPENURL reset the epoch sum; no wall-clock extrapolation,
guessed file target, private command or server plugin is involved. This preserves
the displayed clock, not proof of frame-exact content continuity after discarded
decoder read-ahead. Pending CEA text is cleared for the new extractor epoch.
The same-stream cached-seek target is translated back to the active decoder
epoch; a target before that epoch is refused, never clamped into an unrelated
buffer location. The physical runner's optional `--forward-cache` seam check
is distinct from its subsequent stock public seek/FLUSH acceptance.

`scripts/mcp_push_parser_recovery_test.py` uses an explicit debug-only
`dev_player_control(inject_push_parser_error)` action on the playback thread.
It refuses DVD and non-Push players and never runs automatically. Qualify
actual A/V, no server FLUSH, server-visible clock continuity, pause intent,
subsequent public seek/FLUSH and a Pull control. Distinguish this synthetic
fatal-error regression from the unavailable reporter recording/timestamp
trigger; a passing injected error is not confirmation that issue4 is solved.

## Focused startup profiling (STARTUP-001)

Use scripts/mcp_startup_profile.py only with exact Non-Pro25/stock232 and owned
artifacts/active/STARTUP-001 output. It checkpoints/restores preferences and an
automated awake lease in finally; no APK defaults or Core change. Forward the
full direct-Python environment documented in TEST_ENVIRONMENT.md. Normal mode
compares actual selected/negotiated Push, Pull and MIM Direct separately; the
events mode reads existing callback traps after a bounded run, not background
production instrumentation. State-snapshot RPC can itself take~2s: distinguish
first observed output from exact callback time and from broad helper prompt/
fullscreen/verification waits. Current OPENURL-to-frame control1339ms Push,
2663ms Pull versus2691ms250ms Pull trial does not justify cutting buffering.
Keep500ms startup/1000ms rebuffer and existing forward reserve. No frame-exact
HDMI, audible-sync or universal-device claim from this generated fixture test.

## Server-connected parity follow-ups (EXT-009..017)

EXT-018..022 are separate, user-authorized attempts to implement the remaining
disabled paths, not a retroactive claim that009..017 implemented all hardware
features. The first IJK hardware-step trial uses a nonpersistent debug receiver
switch, separate native option and actual MediaCodec decoder-type guard. It
must not enable software-only FIFO flush or software AVFrame CEA extraction.
Default-off build/ABI success is not physical step success. Measure exactly one
new visible frame, held pause/audio, source serial/clock and clean A/V resume;
keep general FRAME_STEP/cache flags false until the complete contracts qualify.
The replacement test must distinguish native and rebased clock origins. With
an unknown retained origin, verify equal step deltas, then independently check
burned file time against stock UI; passing deltas alone can hide a timeline
offset. EXT-01806 exposed~2.4s undercount despite successful steps. Corrected02
trusts normalized native time only for hardware trial/basic/current-serial
output proof, never detailed originals or PREPARED.07 passes; retain38ms native
versus burn and441ms stock UI lag rather than calling server time frame-exact.
Fallback/format/track and other renderer paths remain unqualified/default off.

TASKS.md4B is authoritative. No standalone media shell is being implemented.
114's native-clock arithmetic rejects backwards monotonic samples, bounds
counter discontinuities and saturates additions; actual native progress still
owns time. Regression tests cover pause/unknown/epoch/reset/long-running input
and 33-bit MPEG PTS wrap. Do not infer all-device physical qualification from
these deterministic tests or replay GROW-002's completed matrix unnecessarily.

`PUSH_BUFFER_SEEKING` describes command29 inside a decoder cache, not server
FLUSH seeking or the4MiB ring.114 withdraws the claim for all current backends:
IJK ignores command29; Media3 accepted53572->53605ms but its TS period then
adjusted the position to0 (EXT-016 probe03), despite105344ms buffered. Stock
MiniPlayer's Fixed in-buffer seek branch does
not consult the stored flag, so false advertisement and runtime compatibility
are different gates. Record actual transport and target coordinate explicitly.

114's buffered-seek step prototype was withdrawn after that actual failure.
EXT-016 now supplies real ARM Software IJK forward stepping through normal
repeated Pause, verified with actual displayed frame IDs/clock, pause holds
and A/V resume in Push and Fixed. Hardware/DVD/reverse remain unavailable.
Pull retains its existing path and can use already parsed MPEG source FPS.
Enqueued acceptance is not completed-frame proof. FRAME_STEP stays false for
Push because stock Core bundles an additional unqualified raw-PTS decode-to
command29 requirement. Do not fake a seek map or conflate local normal-Pause
support with that bundled negotiation. Probe02's passed=true
was a helper bug after a late assertion: it is FAIL, not physical acceptance.
The helper now clears provisional success on every exception; the raw original
and corrected verdict remain distinguishable in the task record.

Classic Fixed/Always/remuxOff/DirectOff alone negotiates basic buffer replies:
this avoids stock Core's transcoder cache branch and leaves producer seeks to
Core. Basic GETMEDIATIME is raw MPEG PTS; restore the first actual received PES
origin to the normalized decoder clock. Detailed mode retains calibrated file
anchors. DVD VM timing is exempt; unknown origin has no guessed constant.
`pushWirePtsOriginMs` and `pushLastWireMediaTimeMs` distinguish raw wire from
local `mediaTimeMs`; Core mediaTime minus seekStart is a third, file-relative
coordinate. Do not compare a transcode epoch directly with the recording target.

WhenNeeded/copy/unknown retain detailed stats to preserve source/fast-load
anchors. Stock Core may ignore PUSH_BUFFER_SEEKING there. Android guards actual
ordinary Push command29 instead of seeking an unseekable period back to zero;
Detailed ordinary Push in Media3 and legacy Exo (including both GSY delegates)
uses separate pinned selected-queue sources, not upstream unseekable file-period
seeks. Forward targets inside the real A/V queue window move atomically, keeping
the FIFO/loader and caption read-ahead. Failed transactions restore read indices;
sparse text cannot rewind silently and loader EOF retains unread samples.
Default source, track, caption, negative and epoch gates are complete in
EXT-010's compact result. Basic/classic Fixed keeps producer fallback.
This is not general backward seeking or FRAME_STEP raw-PTS decode-to; broader
protocol capabilities remain false. IJK/System keep safe unsupported handling;
their WhenNeeded cache target limitation is not a passed seek. Pull/Direct/DVD
retain existing paths. Legacy MP2 MIME canonicalization fixes missing incoming
Teletext/extra audio before seeking, not a new decoder or server dependency.
Unsupported requests produce
`server_seek_unsupported` and bounded local feedback, no automatic replay,
transport change or fake target. Command29 returns ZERO bytes: stock Core reads
no status, so a four-byte rejection corrupts subsequent protocol framing.
Safe rejection is not proof the desired target landed. That remaining stock
cache-branch limitation on unsupported backends must stay explicit in EXT-010
qualification. `pushForwardCacheState` reports actual ready/position/buffer/
transaction count/last target on demand; a zero producer-FLUSH delta and an
exact queue transaction distinguish a cache seek from normal producer seeking.
Physical debug input is labelled explicitly, never claimed as Core choosing
the cache branch. Preserve old crash logs and compare a run's PID/signature
checkpoint; do not fail a healthy new run solely on the old reproduced crash.

Rate callbacks now carry a local generation. Reset/pause/new rate invalidate
dequeued scan/native-rate callbacks as well as removing pending Handler work.
Test replacement driver, opposite direction, endpoint, pause/resume and return
to1x. This controller is shared by extractor-backed players, not the separate
DVD remote-gesture controller; DVD defaults/keys are unchanged.

Stock OPENURL's extension-based active hint is not authoritative live proof.
For extractor rate ownership reuse only the SAME opened loader's finite/non-
growing contract. Explicit active/circular/unresolved sources and Push/DVD
remain protected; do not issue an extra UI-thread network probe. EXT-011's
Media3/legacy positive rate gates and growing negative close at revision420.
A finite preparation snapshot is not a stopped-writer witness. Negative tests
must independently observe writer byte growth and distinguish an old completed
segment of a recording-in-progress from its current writer. Test preparation
can use one public media-relative seek derived from the current extent; normal
production must never depend on that MCP seek. Source-oracle mistakes and
their corrected verdicts are retained in the compact EXT-011 result.

Optional refresh matching owns the Window preference, not the active physical
mode. Preserve Auto0 and the exact prior preference; repeated Off, new Activity
or an external preference change must not restore a stale global mode. The
debug-only dev_display_refresh tool is an explicit one-shot inspect/off/
seamless/always action on the resumed Activity, never a saved setting, background
poller or server control. Its caller restores Off before session teardown.

## Ordinary Push recording handoff (GROW-002)

Stock MiniPlayer may fast-load a new file without OPENURL or FLUSH. Android
must not retain the old file's epoch anchor/decoder position when the incoming
detailed mux clock changes to the new file's timeline. An implausibly large
client clock can be clamped to live/file-end by Core, corrupting STV position
and the next skip even while new recording bytes begin near zero.

113 detects a data-bearing ordinary-Push mux regression of at least10seconds
without an explicit boundary and flushes only the local player before admitting
that packet. It rebuilds the anchor from supplied mux/PES timestamps, never a
guessed target or extra server seek. Explicit FLUSH/OPENURL resets the observer;
DVD, empty/EOS packets, trick playback and small timestamp jitter are excluded.
The bounded `push_stream_handoff` event records previous/replacement mux clocks;
do not misreport it as an incoming `server_flush_command` or reconnect.
IJK separately maps its retained native presentation counter into each new
Push epoch. Native counter jumps reset the origin, not the server target;
observed native progress advances time and a paused counter stays frozen.
Wall time is only a discontinuity plausibility bound, never simulated playback.

`scripts/mcp_push_handoff_test.py` requires the idle non-Pro25/stock175,
explicit existing old/new MediaFile IDs and a seed position in the OLD file.
It uses normal Watch for the new recording with no STOP or follow-up seek,
then checks the actual Push clock and advancing A/V. Settings, CC and temporary
power controls restore. Never retune, alter watched history or force seek0 to
manufacture a handoff pass. Test initial Watch separately from later rewinds.
Core's fastLoad requires contiguous TV recordings on the same station/capture
device, not arbitrary imported fixtures. Validate the time-pair first and
require no post-Watch OPENURL plus exactly one local handoff event. A full
reload correctly resuming a nonzero fixture bookmark is not this reproduction.
IJK has no Exo renderer counters: use its native playing/render-start/FPS
and independent HDMI picture/audio, not unsupported health_isPlaying=false
as a stalled decoder verdict. Original growing CBS/Face the Nation rows pass
Media3/legacy/GSY; IJK's remaining fast-load row used completed adjacent PBS TV
after the original destination disappeared. No broad firmware/device matrix
or 24-hour rollover claim follows from these bounded gates.

HD300 reference: archived beta Media_GetMediaTime at0x42a090 calls getFixedTime
at0x429450. Its PLT call0x4056a0 loads GOT0x4649bc, resolved by readelf's PLT-GOT
table to DCCSTCGetTime; the correction call0x404a10/GOT0x464698 resolves to
DCCSTCSetTime. Thus the hardware-STC clock read is direct binary evidence,
not merely a guessed association of imported names. The surviving older Apache STB clock reads
decoder PTS rather than adding an Android-relative position to a file anchor.
These observations corroborate distinct hardware-clock ownership, not an
exact HD300 discontinuity algorithm. HD200's encoded payload does not permit
that binary claim. See the EXT-004 evidence ledger in PLAYER_SERVER_COMPATIBILITY.
No vendor implementation is copied or new extender identity advertised.

## Growing recording cannot rewind from live edge (GROW-001)

Community356 is not a confirmed instance of RESUME-001 or RESTART-001. The
reporter already tried Vibe but supplied no version, actual transport or
diagnostic/sample.112 packages the existing unreleased105 explicit-Push
negotiation correction: selected Push (`dynamic`) hides ordinary Pull formats
so stock Core owns seeks instead of silently selecting Android range reads.
This applies before backend selection; MIM Direct precedence and Pull/SMB/
Fixed paths remain unchanged. Never force every user to Push or label a local
test as proof that the reporter's unsupplied file is fixed.

Run `scripts/mcp_growing_rewind_test.py` on the exact idle non-Pro25/stock175
with an explicit current MediaFile ID, player, Push/Pull and new output under
`artifacts/active/GROW-001/`. It Watches only an already-recording single
segment; it never tunes, creates, pins or cancels a recording. Independent
public metadata must show the same writer and increasing byte size. It seeks
near the current edge, then0,60s,15s and requires actual advancing A/V plus
the correct clock/transport, not a public Seek ACK. Preferences, captions and
temporary awake settings are restored even on failure. `--hold-seconds 30`
publishes an identity/expiry marker for an independent host HDMI capture.

Get the affected user's diagnostic ZIP immediately after a failed rewind and
compare that same file during recording and after completion. Preserve original
TS bytes when inspecting timestamp faults: remuxing/re-encoding can remove the
fault. Do not modify stock Core, history or recording schedules to mask it.

## Retained-player restart (RESTART-001)

After ordinary Push Stop/EOF, stock FastMpeg2Reader can retain an earlier
pending target when asked to seek0. This is separate from a hidden video
surface.111 retains110's PLAY visibility repair and adds a shared, one-shot
reconnect only for a stopped/ended retained Push player receiving FLUSH.
The reply is completed first; negotiated stock type5 reconnect lets VideoFrame
capture its own reload position and recreate the reader. The client never
guesses zero or sends a replacement seek. MCP/Client Extension is not required
for normal recovery; test automation alone uses the existing public bridge.

Require selected Push (`dynamic`) AND actual Push. Normal playing/paused seeks,
Pull/SMB, Fixed and DVD are excluded. No timer/retry or continuous monitoring;
an expired250ms local dispatch or unsupported/encrypted reconnect leaves the
existing path unchanged. Correlate `retained_push_restart_reconnect` with the
server reload/new reader, resulting actual A/V and position, not merely ACKs.

`mcp_push_restart_reconnect_test.py` targets an idle commissioned device and
the exact original recording. Its local STOP/PLAY seam qualifies the retained
decoder path; `--natural-stv-restart` separately selects the known SageMC EOF
popup's Restart entry. Natural Restart can already open a fresh reader, so
that control alone does not prove the new reconnect ran. Capture its event.
Do not use public Play after local debug STOP as proof of a PLAY wire command:
Core can already be in PLAY and legitimately do nothing. A manual Stop popup
depends on STV settings; missing popup is an unqualified setup, not a failed
decoder. Never alter settings or approve channel/tuner interruption to force it.

## Ordinary Push cached duration and minute-period skips (PUSH-001)

`Player stuck playing without ending for 60000 ms` is not an I/O timeout.
Compare the actual decoder epoch duration/position, server FLUSH and output
events before attributing it to a decoder or network. The Pro175 report retained
a2512ms progressive duration after seeking away from a short tail, rendered
healthy media beyond it and repeatedly triggered reprepare. Ordinary Push must
create a fresh ProgressiveMediaSource on FLUSH, retaining the server-owned byte
pipe and caption/offset wrappers. Its duration is not the recording's timeline.
Only the inappropriate playing-not-ending detector is relaxed for non-DVD
server Push; real no-progress/buffering/suppression and server EOS remain active.
Growing Pull retains its separate proven-growth policy; DVD and HTTP are excluded.

Stats, diagnostic web and debug position checks use the Android MiniClient's
`MediaCmd.getMediaTimeMillis()` — the same calibrated anchor as wire replies.
`getLastServerStartPosition()` is the raw mux-write-end diagnostic, not a decoder
epoch base. Do not add decoder position to that raw value to verify landing.
This changes no Sage.jar or server API and does not manufacture a corrective seek.

Run `scripts/mcp_push_epoch_timeout_test.py --force-push --install-apk <APK>
--output artifacts/active/PUSH-001/<unique-run>.json` in the standard SDK container
with paired workspace/env, commissioned device/server aliases and an explicit
`SAGETV_ARTIFACT_DIR` under that active task. Start with an affected long recording.
The existing real-MCP tools scope installation, context and playback; public
Core MCP handles media-relative seeking. The helper fills a short final epoch,
seeks back, compares advancing A/V and client/server timelines for150seconds,
requires a real decoder ENDED event at final EOF and restores exact settings and
the prior recording position. It never tunes, clears history or restarts a server.

The saved Push selection remains historically `dynamic`. From candidate105,
ordinary Push suppresses Pull-container advertisement so stock Core cannot
silently prefer file-range reading. MIM Direct keeps its earlier ownership
override; Pull/SMB/Fixed retain separate policies. Explicit Push may require
stock server remux/transcode for unsupported source containers; it is not a
promise of zero server work for every format. The helper selects real Push with
the original backend throughout connection and Watch, never spoofing a different
engine's capabilities. Require actual Push; a Pull fallback is not a pass.
`--seek-latency` additionally measures four forward/back targets, real FLUSH,
first-frame/READY events and target continuity, separately from request ACK.
Restore exact preferences and reconnect their original mode afterward.
Unique failure evidence stays active until its correction and written result.

For an intermittent ordinary-Push seek, use
`scripts/mcp_push_seek_delivery_test.py --media-file-id <exact-id> --output
artifacts/active/SEEK-002/<unique-run>.json` through the commissioned SDK
container. It refuses an already-connected test device, verifies exact client/
UI/source and actual Push, issues each target once, and compares fresh FLUSH,
frame/READY and settled clocks. Settings and power restore independently of
session-exit failure. This is a bounded same-source baseline, not proof that a
rare failure is fixed. Do not interrupt an active viewer on another device or
infer historical storage/network health from later successful reads/counters.

Candidate108 additionally bounds ordinary Push **wire credit** to128KiB after
the first real payload. This is separate from `PUSH_BUFFER_LIMIT` (maximum
packet size), the physical4MiB receive ring, and the backend's decoded buffer.
Stock MiniPlayer drains pipelined replies under its decoder lock; a matched
Pro175 witness caught that lock blocking seek while TCP had477702B queued.
Smaller credits bound outstanding work but do not eliminate network loss or
prove that every starvation incident has the same cause. All backends inherit
this shared MediaCmd policy; DVD, Pull/SMB/Direct, startup probes and EOS retain
their original behavior. A server-forced payload larger than128KiB becomes
the credit floor once observed, and that floor survives FLUSH to avoid a poll
deadlock. INIT/OPENURL resets it. Diagnostics report completed local wire
credit separately from `playerBufferFreeBytes`; neither is a remote TCP ACK.

When relaxing Media3 stuck-duration detection, explicitly retain ordinary-Push
network wake ownership. Media3 1.11 otherwise chooses WAKE_MODE_NONE when a
detector is MAX. Candidate109 uses player-owned WAKE_MODE_NETWORK, with the
normal WAKE_LOCK permission, only for ordinary server Push. Verify playback
acquires and pause/Home/free release the Wi-Fi lock; the system broker's UID
can be1000, so identify the application by its WorkSource UID. Do not add an
Activity-wide lock or change saved Android power settings. This fixes the
verified configuration side effect, not a proven cause of all TCP loss.

Explicit `--current-playback` compares the selected connected Push session
without reconnecting or changing preferences. `--switch-recording` temporarily
Watches the exact supplied recording then restores the original file/position.
Use only within an authorized test on that selected device, never another UI.
`--input remote` exercises actual Android Left/Right key dispatch rather than
only public Seek. Bound repeats with `--cycles 1` through `--cycles 4`.
Idle-device `--player exoplayer`/`media3`/`gsyplayer` comparisons checkpoint and
restore the backend preference; current-playback mode rejects backend changes.
The helper refuses a changed external source during restoration. It measures
landing from the device's first frame; time spent waiting for a seek cannot
be counted as decoded playback. Excessive request-to-frame delay fails as a
separate latency gate. A slow marker permits external bounded read-only JVM/
TCP capture; do not infer a disk or network cause from a client header wait.

## Initial scheduled start and watched-position resume (RESUME-001)

SageTV owns the requested start, including pre-padding and its saved watched
position. Do not add a fixed skip, rewrite watch history, or issue a corrective
seek after Watch to manufacture a passing startup. Record the initial
MEDIACMD_SEEK target, actual data-source/transport, first advancing position,
and an independent picture where available. A saved Pull preference is not
proof that Core actually selected Pull.

For a growing TS, Media3/legacy Exo must obtain the temporary finite-length
seek map before attaching a nonzero initial position. The snapshot is for
extractor preparation only: subsequent reads must remain open-ended so appends
continue. Test this separately from a completed-file bookmark. Native IJK and
System must retain seeks received between synchronous LOAD and deferred UI
setup/preparation; zero is a valid request and a new LOAD clears the old one.
GSY delegates retain their independent engines; System fallback is not a
native-System pass.

A late initial seek can arrive after the first source is already attached.
Growing reprepare must construct a fresh ProgressiveMediaSource, not reuse
its cached non-placeholder unseekable timeline: that can clamp the new start
to zero before the replacement extractor publishes its seek map. Preserve the
same MediaItem, Pull transport and caption/offset wrappers. A public Seek
acknowledgment or briefly advertised media time is not landing evidence;
verify the actual player clock after advancing output has recovered.
Each replacement progressive loader also needs its own mutable Pull datasource.
Fork the same host/growth/SMB/read-size policy, then retire the old session on
its loader's close (including an already-closed load). Do not let an old
loader's close or range probe change the new loader's socket or length. Normal
range opens within one active source still reuse that source's connection.

`scripts/generate_resume_fixture.py` creates a copyright-free timed AVC/AAC
control. Remux with `ffmpeg -i control.mp4 -map 0 -c copy control.ts`, commission
the exact test-tree path, then use `scripts/mcp_initial_resume_test.py` with
an explicit new `artifacts/active/RESUME-001/<run>.json` output. It seeds only
that generated fixture through public server Seek, stops, reopens with normal
Watch and verifies the server target without another positioning request.
It restores private preferences/captions and never clears real-recording
watched state. Run device-mutating gates serially and wait for final process
completion, including restoration, before starting the next gate. A generated
completed fixture cannot qualify the genuinely growing/padded recording gate.

`scripts/mcp_growing_initial_source_test.py` uses the existing public TV/tune
and active audio-output controls to exercise source recreation at a nonzero
position in a real live recording. It requires an idle-recording guard before
tuning, actual Pull, an actual recording, a new source-open witness and later
advancing A/V beyond the preparation snapshot. This is deliberately labeled
decoder recreation, not proof of initial Watch of a padded scheduled recording.
For segmented TV recordings, compute a server-relative target from the public
full-window media time and seek-start anchor; keep the decoder's segment-local
clock separate. Require the same hashed segment identity before/after the
seek and continuity interval. A completed older segment reaching EOF is not
a live append failure. `--capture-hdmi` captures at the final verified live
stage; independently review the picture before calling it a visual pass.

Pass `--shared-capture-server` for every other server sharing the encoder.
Before tuning require recording/client/UI counts zero for all owners, not
merely the selected playback server.175/232 originally fought over one OpenDCT
encoder; their halted files must not be blamed on the client snapshot boundary.
`--normal-reopen` instead pins an owned test recording with the stock SageTV7
Record UI. Visually verify Record this show -> Cancel this Recording before
proceeding. Stop must leave the recorder active; ordinary Watch must request
and retain its nonzero bookmark without a corrective seek. At cleanup cancel
only that owned manual flag and visually verify Record this show returns.
Both drivers accept `--server <commissioned-alias>`; pass
`stock-compatibility` for175 and `vibe-test` for232 without editing the TOML.
For a recorder already running, growing `--existing-recording-path <exact-path>
--normal-reopen` independently verifies public GetCurrentlyRecordingMediaFiles
metadata, then only watches that file. It never tunes, pins or cancels its
recording. Normal playback/seek history can advance; never clear/reset it.
Other capture owners must still be idle. Do not run a second device driver
until the previous process has finished its private settings restoration.
IJK can reset its native clock to segment-relative after a growing-file seek.
Keep raw position and traps in the result; use the production mapped clock
only with the actual IJK class and its existing
`growing_pull_seek_relative_clock` callback witness. A low raw clock alone is
not proof of restart-to-zero. Never replace observed output with an advertised
seek target. Other engines retain the independent raw-position oracle.

For actual scheduled pre-padding use `scripts/mcp_scheduled_resume_ui_test.py
--air-start <ISO8601-with-timezone> --shared-capture-server <other-owner-address>
--output artifacts/active/RESUME-001/<run>.json`. Repeat the required
`--shared-capture-server` for every other encoder owner; the selected server is
always guarded too. Read target addresses/serials from commissioning rather
than embedding lab addresses in the helper or HDMI readiness marker.
Begin at least10 minutes before the programme, schedule a new test airing via
Guide/Record and set start padding through its per-recording options. Inspect
each screenshot and explicitly mark owned-recording-created. Leave playback
closed during padding so it cannot create watched history. Once the programme
starts, choose its normal Watch action and mark watch-verified; do not seek.
The gate compares the actual initial server seek with programme start minus
public available-file start, then requires advancing A/V and independent HDMI.
Late UI setup without actual earlier captured bytes is invalid fixture setup,
not a player failure. Cancel the owned recording flag and restore preferences.
Default setup lead is10minutes. An explicit `--setup-lead-minutes` can shorten
the preparation window, but cannot waive the independent actual-padding/start
assertions; a late file still fails fixture qualification. Inspect the selected
STV's actual menus: SageMC's entry navigation is not the stock SageTV7 sequence.
When another recording is running, declare exact independently idle configured
`--reserved-capture-device` names and `--test-airing-id`. Require their schedules
empty before setup, the owned padded airing assigned to one of them before
capture, and the existing recordings still active. Never force a busy tuner.
Sagex may wrap a single object as `MediaFile` instead of collection `Result`;
normalize only these proven typed shapes and still require the exact ID/writer.
SageMC's Record during playback opens Save Partial and pauses. Inspect the UI;
do not replay the stock SageTV7 Record-menu sequence. Saving a partial shortens
its owned schedule to now while retaining a historical manual flag. Verify the
exact file stopped and schedule ended rather than re-starting or deleting it
merely to force that flag false. Restore the driver's private settings/power.
If an initial observation stops only on that proven response-shape oracle,
`mcp_padded_watch_continuation.py` can finish observing the SAME session. It
must never Watch/Seek/reset history or take over settings cleanup; the original
raw failure remains visible, with the independently corrected result separate.

## AutoAspect/Comskip OSD reproduction

Use a marker-bearing long recording with both STVIs verified in the selected
UI, and independently capture the timeline becoming visible AND clearing or
remaining. Record the actual STV and aspect rule, renderer, public APK hash,
transport and complete client/context identity. Input during AutoAspectDebug
is a separate gate from an ordinary skip after startup. A Source-to-Source
callback is not proof of a changed aspect rule.

Anchor away from the final Comskip marker before replay: a real marker can
seek to EOF and return to Recordings. Exclude that run from OSD persistence
claims. On Fire OS use the existing Sage Info command rather than physical
Android KEYCODE_INFO, which can open Amazon's remote-pairing activity and
background playback. Neither harness event proves a Vibe crash. Restore the
exact saved APK/preferences after published-build comparison and verify the
installed APK by independent readback/hash, not the local build artifact.

## Stock diagnostic-upload qualification

Native Windows can run scripts/mcp_server_diagnostic_upload_test.py with
--server windows_fixed or stock and a new explicit active/DIAG-002 output.
It speaks real MCP stdio to the persistent SDK container; paired -w/environment,
device/server aliases and keys remain authoritative, never host adb. It reads
the receiver's archive through commissioned SSH for independent checksum/
privacy evidence, not an extension browser/download route. Paths come from
enabled fixture modes and configured generic path/share mappings, not an ID.
Bracket Windows testing with a task-scoped awake request and restore it.

Use --reconnect-only/--exit-only for an unfinished affected sub-gate, not a
full replay after an oracle fix. Idle archives have no active backend, and
valid bundle entries include bounded nested logs/traces/checksum text. Don't
reapply unchanged CC to a context intentionally closed by the exit test.
Existing GPU/native driver --server-upload adds one confirmed opted-in receipt
during matched HDMI playback; it independently restores receiver/preferences.
Completed DIAG-002/VCE-011 stock175/185 results are in the ledger; don't rerun
them unless a new change affects upload, session, archive or playback behavior.

## Finite decoded-field qualification

Generate copyright-free per-field IDs with scripts/generate_field_id_fixture.py;
the IDs precede tinterlace, unlike labels stamped after field weaving. Configure
the fixture in firetv.toml/example before testing. scripts/mcp_decoded_field_probe.py
samples64frames/8x4pixels through a DEBUG-only observer; explicit --probe-fields
in the GPU driver arms one measurement before Watch. Production never installs
that observer or reads video pixels on the CPU. This finite readback perturbs
timing: geometry/selected-field proof is separate from unprobed cadence and
independent physical scanout. Don't apply it to arbitrary user recordings.

On AFTMM/API25,64input samples retain woven pairs despite half-frame codec
timestamps.64output IDs match mapped source fields; source-PTS association,
not callback counting, owns parity. Half-rate metadata is not evidence of a
deinterlaced texture. The one-shot videoGpuFailureWitness retains bounded
counts/rates after native fallback without keeping the failed GPU resources.
See results/INTERLACE-004/decoded-field-geometry.md for the exact geometry
proof and its final qualified boundary.

Use generator --standard pal --order bottom for50Hz/BFF, or --progressive
for independent native59.94p capture qualification. Commission generic paths
and enabled modes before Watch. The720p60 capture path preserves input timing;
an encoded60fps count alone proves nothing. Read both barcode bands with
an independently verified full-video rectangle, not an adaptive crop.
Current non-Pro rectangle135,24,1010,672 includes existing underscan.
Native picture-ID control proves59.899 distinct images/s/zero source skips.
The final exact API25/mantis presenter retains positively mapped original
fields in four GPU slots and transfers ownership with standard EGL fences;
NTSC and PAL full-field runs pass without skipped source IDs. See
results/INTERLACE-005/nonpro-original-field-queue.md. This remains a narrowly
qualified renderer, not a universal Android path. Report any omitted expired
startup prefix, and never relax steady late/backpressure failures or infer
geometry/timing from finite DEBUG readback.

Use `--resolution hd --fast-stamps` for1920x1080 TFF original-field geometry.
Fast stamps use per-field drawbox enables before interlace rather than
per-pixel arithmetic; decode source barcode rows and verify SHA before copy/
public scan/exact resolution. Never qualify a partial generated file. Default
SD/geq generation is unchanged. PAL720x576's independently inspected full
video rectangle is219,24,844,672, NOT the NTSC rectangle above; register HD
separately. In Frame mode the PAL HDMI counter advances~25pictures/s with
delta2IDs despite~50GPU submissions/s: that is expected omission of the other
field for Frame mode, not full50Hz motion or a Field-mode PASS.

The failed/withdrawn pair-preparation trial admitted at most one coded-picture period only
for positive mapped woven input/actual qualified decoder/normal playing speed.
Native/Frame/unknown/progressive/trick/finite-probe input retains its original
one-field admission rule. Actual output deadlines, queue size, late bounds and
audio/master/source clocks were unchanged. It did not solve the deficit;
the one-field admission rule is restored everywhere. The later retained-field
qualification did not relax this rule: it separated decoder acquisition from
final display submission and required physical source-ID evidence.

The qualified split presenter preserves GLES2 image input. Earlier GLES3 and
immediate-acquisition comparisons failed, so API version was not treated as
the cause. Decoder acquisition remains deferred and independent from display
submission; the input tick cannot clear the display queue merely because its
context intentionally has no final display window.

`GpuEglFence` is an owned, codec-independent JNI shim for the standard
[EGL fence](https://registry.khronos.org/EGL/extensions/KHR/EGL_KHR_fence_sync.txt)
and [server wait](https://registry.khronos.org/EGL/extensions/KHR/EGL_KHR_wait_sync.txt)
APIs absent from Android25's Java EGLExt. Require both EGL declarations,
GL_OES_EGL_sync, loaded functions and the matching current display. It requests
no CPU wait/readback and changes no audio/source timestamps. Gradle builds it
with the pinned NDK21 for ARM32/64; both LOAD alignments are16KiB. This does NOT
qualify the older bundled codec libraries for every16KiB device or close store
signing/inspection tasks. Actual paired-field HDMI and lifetime gates passed
on the exact AFTMM scope; do not infer support on another device from nominal
GLES version or native packaging.

## MPEG-2 combing: verify fields and actual decoder

Revision349 corrects Shield SD submission timing with bounded one-field
admission, replacing5ms in independent Media3/legacy. SD50.027/50.020fps
fresh/repeat, legacy49.990 and HD59.937 qualify measured output budgets with
zero measured drops, seek/pause0ms/resume and advancing HDMI. Compact
results/INTERLACE-005/shield-timing.md supersedes the old budget failure below;
field-retention/geometry/IJK/remaining lifecycle/caption/device gates stay open.
30fps HDMI is not every-field scanout proof. MCP's coalesced-notification/
readline-prefetch timeout is reproduced/corrected (CONTROL-003); don't attribute
an Android shell timeout to it without proof. New runs qualify real MCP,
not implicit SDK substitution.

Revision350: unsupported AVC's50fps native counters initially concealed a
frozen HDMI image. Matched Off advances; an AVC-layer-refresh trial fails and
is withdrawn. Final9521F142 defers the EGL display window until first-frame
classification, restoring native before unqualified input changes BufferQueue
format. Media3 fresh/repeated same-Activity and independent legacy pictures/
controls qualify; SD Motion/Field50.007/49.980 repeats remain active. Compact
results/INTERLACE-007/unsupported-input.md records builds/cause/limits. No new
NVIDIA AVC codec-release/workaround is retained. Unavailable is not GPU support;
counter-only AVC remains a failed picture gate even when the driver says pass.

Shield Tube/.68/sif/API30/stock175 focused007 result is recorded in
artifacts/results/INTERLACE-007/shield-tube.md. Frame-mode coded budgets and
native bypass/control picture gates qualify in Media3, independent legacy and
both actual GSY delegates. Scoped Frame interval0 and GPU->native display-layer
refresh correct observed failures without a Core/audio-clock/seek change.
The NVIDIA codec-recreate-only experiment failed and was withdrawn. Native
counters advanced while HDMI was frozen; compare actual burned source PTS.
SD Field fails on repeat with BOTH Fast and Motion, while native fallback now
visibly moves. Frame SD29.62fps is only a coded25fps pass, not perfect50 fields.
The exact performance-drop cause/decoded-texture retention remain open; no
new full-field or absent-football-sample claim. Preferences/CC/power restored.

ONN non-Pro/.141/API34/stock175 focused007 result:896shader/OES pixels pass,
native60.03fps, GPU Frame Media3/legacy/both actualGSY and SD Motion meet
coded-frame budgets with moving HDMI and seek/pause/resume. Progressive native
bypass qualifies. GPU Field fails repeatedly; two EGL pacing experiments are
withdrawn after repeat failure. This is not proof of perfect50/59.94-field
retention or resolution of an unavailable football bitstream. Compact
artifacts/results/INTERLACE-007/onn-non-pro.md retains rates/builds/limits.
Fresh harness sessions must wait for a stable STV menu before caption queries;
public Pause must settle before paused drift is measured. A changed GPU mode
fails its requested gate explicitly even when native fallback is playable.
No production renderer/audio/Core change survived this focused session.

INTERLACE-004..007's opt-in GPU path retains hardware decoding and never reads
production frames back to CPU. On non-Pro25/stock175,896 synthetic/OES pixels,
NTSC59.8459 and PAL49.9052 original-field output, independent legacy actual
Push59.9099, controls, HOME/surface recreation and affected CEA captions pass.
The final driver proves selected serial/client/context before Watch, uses
device monotonic time for cadence, and restores preferences/server CC. HD
full-field, native DVD source phase, IJK hardware and Android System remain
explicit unavailable/native boundaries; see results/INTERLACE-006/backend-
coverage.md and results/INTERLACE-007/nonpro-acceptance.md. Do not claim the
absent ONN football sample fixed. No stock Core change is needed.

Select **Client GPU** (`client_gpu`) explicitly in startup settings or the
compact active Video / Deinterlace menu. **Client** retains backend software
or device-controlled fields; it no longer implicitly selects the unreleased
GPU experiment. **MIM** appears only with Fixed. GPU disables server/software
filtering and reports actual active/unavailable hardware processing, not just
the saved preference. Changes apply on next playback; live session/device
scope and parent navigation remain. The candidate detects three sustained
two-second output-budget deficits and requests native output with
`gpu_presentation_budget`; the qualified native-recovery scope and remaining
physical boundaries are listed below.

The frozen native-picture fallback is now corrected on the observed API25 MTK
boundary: display-EGL release alone was insufficient, while an opaque display-
layer refresh restores moving HDMI in Media3/legacy and both GSY delegates.
Positive progressive/film/separate-field evidence returns to native output,
not a slow GPU copy. Progressive and three same-Activity handoffs qualify on
non-Pro/stock175. The final supported Field, Home, actual Push and affected
caption rows are in INTERLACE-005/007; authored DVD remains native because its
source-field phase is unavailable. See the compact INTERLACE-004 native-
fallback and progressive-and-repeat result records. Native counters can
advance while HDMI is frozen: require burned source frame/PTS progression,
not only the Android overlay. A30fps capture cannot prove60-field retention.

The unreleased INTERLACE-002 candidate replaces the duplicated live controls
with **Deinterlace: Auto / Off / Client**, plus **MIM** only when Fixed is
configured. The value includes the observed processing path/implementation;
the stats overlay and bounded MCP snapshot expose it too. IJK's native
interlaced-only YADIF activation is an actual callback, not the saved preference.
Its progressive input bypasses the filter. The initial HD YADIF attempt was
visibly comb-free but not real-time: enabled decode18.18/output9.09FPS,
versus Off output27.59FPS and normal timeline speed on AFTMM. Do not count
that candidate as passed. The corrected HD candidate uses bounded first-field
spatial interpolation for 8-bit planar420 above720p; SD retains YADIF.
Its tradeoff is reduced vertical detail, not altered PTS or encoded audio.
  Final non-Pro/stock175 qualification reaches HD Pull30.77FPS/0.9972x and
  Push29.63FPS/1.0005x; SD25FPS/0.9992x. Independent final HDMI advances
  180burned source frames in6seconds. Do not confuse progressive59.94p's
  roughly20FPS legacy software capacity with a deinterlacing regression or
  claim full field-doubled cadence from a30fps capture. See the compact
  artifacts/results/INTERLACE-002/qualification.md for controls and limits.
  Video filters is a separate compact child of the long-press Video menu.
  IJK Auto retains adaptive HD/SD, Fast forces first-field interpolation on
  supported planar420 frames, and YADIF requests temporal frame-rate processing.
  Forcing YADIF on HD can reproduce the documented CPU bottleneck; no2x-output
  mode or unrelated effect is enabled. The actual native algorithm is reported
  independently of the requested default. Unsupported device/server algorithm
  selection is read-only, not a selectable no-op. Child Back retains its parent.
  Overlay transport labels use actual ownership/push state, not a dynamic
  preference that may actually deliver Pull. Display Software/Hardware casing
  is independent of the lowercase machine fields used by automation.
Media3/legacy Exo and GSY delegates
use device-controlled MediaCodec output; explicit Client for MPEG-2 requires
that hardware path instead of silently accepting unfiltered software fallback.
Auto preserves the existing codec policy; Off disables optional app/server
filters, not vendor field processing that Android cannot switch off portably.
Do not describe Device (Hardware) as proof of a particular deinterlace algorithm.
Android System does not expose a reliable decoder identity; show Unknown when
needed. MIM status retains the producer's accepted request, not a changed
preference awaiting reload, and does not infer a GPU filter from GPU encoding.
Changing a startup-dependent policy applies on the next playback/reload.

IJK statistics now read its native MediaInfo instead of reporting Decoder
unavailable just because it has no Exo renderer. Decode/output FPS are existing
native counters read on demand, not continuous new instrumentation. A 1.0x
audio/timeline clock and 50-80% total CPU do not prove video meets its frame
budget; compare FPS, original source cadence, and independent picture output.
The software filter currently produces one progressive frame per coded frame,
not one per field: it preserves PTS/speed but need not match 50/59.94-field
hardware motion. Do not mistake this limitation for a proven slow clock.

INTERLACE-001 on non-Pro AFTMM/mantis/API25, stock175 native Pull, candidate
99f5ee19: the generated 1080i motion source is genuinely temporally interlaced
(FFmpeg idet moving ROI:61TFF/0BFF/0progressive multi-frame detections).
IJK selected `mpeg2video` software despite the Hardware preference; the existing
known-broken AFTMM MPEG-2 MediaCodec guard intentionally prevents that IJK path.
Media3 selected `OMX.MTK.VIDEO.DECODER.MPEG2` hardware. Independent live HDMI
showed pronounced horizontal comb teeth with IJK and a substantially smoother
moving band with Media3. This is observed output, not proof of the vendor's
internal deinterlacing algorithm or perfect motion/detail preservation.

Combing means alternating horizontal teeth/displaced lines on moving edges.
Diagonal pixel stair-steps, softness and temporal blur alone are not combing.
Do not equate the requested Hardware preference with the actual decoder, or
assume all software decoders comb. Inspect fields, decoder identity and output.
That diagnostic baseline configured no explicit IJK filter; INTERLACE-002 adds
the narrow source-reproducible software-only hook described above.
FFmpeg documents separate deinterlacing filters such as
[bwdif](https://ffmpeg.org/ffmpeg-filters.html#bwdif).

Capture without deinterlacing/scaling filters; supply explicit output paths
under artifacts/active/INTERLACE-001. Stable USB1920x1080/30fps captures cannot
prove59.94Hz field cadence. idet on the scaled/re-encoded HDMI output is not a
reliable negative-combing oracle: visual teeth remained when its classification
was progressive. Compare burned source PTS/FRAME; the reviewed IJK20.020s/600
and Media3 20.053s/601 images are adjacent source frames, not identical frames.
This does not reproduce the absent user's football bitstream or ONN Pro SoC.

The progressive negative control is configured by `combing_control` mode,
not a required literal fixture ID. VibeCombingControl-720p-MPEG2-AC3.ts is a
visibly labeled approximately60s/1280x720/60000/1001 MPEG-2/AC-3 source. Recreate
only that file with the existing generate_hardware_codec_fixtures.py
`source_inputs('1280x720','60000/1001',60,500,filename)` helper and FFmpeg options
`-c:v mpeg2video -profile:v main -bf 2 -g 15 -b:v 12000k -c:a ac3 -b:a 384k
-f mpegts`; use `-n` to refuse overwrite. Do not invoke the full matrix generator
in an existing fixture directory, since it replaces its canonical outputs.
Its original8s progressive matrix clip is too short for the normal live-ready
capture budget. New media needs stock library indexing through the existing
MCP `library.scan` action before exact-path Watch; no server restart/Core patch.
An asynchronous scan returning does not prove indexing completed.

For the clearer configured `combing_scroll` local comparison, use the public
[FFmpeg BUROSCH sample collection](https://samples.ffmpeg.org/MPEG2/interlaced/)
and its [field notes](https://samples.ffmpeg.org/MPEG2/interlaced/burosch.txt).
The prepared local 576i scrolling-text fixture loops burosch1.mpg for about90s,
adds a visible VIBE source label and silent AC-3, and encodes interlaced MPEG-2
without deinterlacing during preparation. Keep the source brand/copyright;
this is local evaluation media, not permission to bundle/publish it. The
recorded BFF metadata and idet phase classification disagree, so do not use
idet alone as a field-order oracle. Inspect actual comb teeth before/after.

The non-Pro control passed actual IJK software playback8,219→22,110ms with
no reported error; independent live HDMI showed no pronounced comb teeth.
Resolution/rate differ from1080i, so this is a progressive negative control,
not a frame-identical comparison or proof of every source/resize path.

Preserve saved preferences, sleep policy and public server CC state. The original
PBS recording was restored at1531936ms with CC1 after the first comparison;
the user subsequently explicitly permitted leaving the device in test playback.
Use media-relative coordinates for the default stock MCP seek, not UI epoch
timestamps (see TEST_ENVIRONMENT.md). A corrected harness coordinate/startup
error is not a production deinterlacing or seek fix.

## DVD test selectors and asynchronous cursor evidence

DVD audio/subpicture expectations use physical packed wire values (for example
AC3 `0xBD81`, enabled SPU `0x40`), not zero-based UI indexes. Confirm readable
SPU and the authored track's tone independently. `mcp_disc_test.py` offers
`--visual-title-hold-s 0..60` for immediate HDMI capture during a main title;
an ended finite title's root menu is not title/audio/subtitle proof.

The cursor test must wait for fresh FLUSH, decoded source anchor and A/V after
Center, not fail on the first stale server NAV response. Its default landing
allowance remains4000ms; explicit15000ms is used only for user-accepted approximate
DVD gates on MiniMX. Never redefine the requested target from its landing echo.
On slow Android6, synchronous `--capture-cursor` can outlast the stock STV's
cursor timeout before Center. Use independent HDMI capture without delaying
acceptance to distinguish that observer effect from a client playback fault.

Held-chapter testing may supplement the authoritative MCP controls with the
explicit `--chapter-index-witness` read-only Sagex `GetDVDCurrentChapter` API.
Require correctly directed authored ordinal changes; several rapid VM commands
can precede one delivered NEWCELL, so that decoder counter alone cannot prove
how many chapters were crossed. Unreadable API is a failure, never an implicit
fallback or reason to change Core. Short taps still must not trigger a seek.

Timed-skip clock verification trims only the initial post-FLUSH prefix before
the first <=2000ms server/decoded-clock agreement, then requires sustained
same-epoch advancing video, audio and clocks. The first ready frame can precede
Core seek-guess expiry; persistent mismatch or any divergence after convergence
still fails. Stock SageTV7 timed FF/RW must not be mislabeled SageMC smooth
scanning; preserve the user's STV/profile and report these as separate gates.

## IJK asynchronous Teletext selection

Before Off/On, continuity and pause gates, verify the fixture's duration and
captioned interval. Classic Holby is82.688s/23,569,848bytes: a late cue followed
by its commercial break and EOF cannot satisfy a new-cue gate. Increasing
the timeout does not create captions past EOF. Use the391.405s Breakfast
sample for this affected IJK sequence, and retain the failed run as inadequate
fixture evidence, not a proven renderer regression. Clock-only playback verdicts
also require independent picture review after HOME/Surface recreation.

For IJK/System, `health_probeSupported=false` means Exo renderer counters are
unavailable; its Exo-only `health_isPlaying` default is not the native playing
flag. The caption oracle uses the already exported `health_basicIsPlaying`
only for that explicit unsupported-probe case. It still requires new nonempty
visible cues, advancing media time, pause-clock stability and no player error.
Missing/false native playing fails recovery; supported Exo paths still require
their own `health_isPlaying`. This corrects the test, not native playback.

When a Teletext service is discovered but IJK still reports selected raw8192,
that is `DISABLE_TRACK`, not a CEA service or a decoder failure. Compare the
inventory event with native prepare: unlike extractor-backed players, IJK has
no native text onTracksChanged callback. MINIMX-IJK-CC-001's verified retry selects
the configured caption slot at those two events with readiness, player-identity
and playback-generation guards. The shared inventory hook is otherwise a no-op.
Do not fix selection by polling a diagnostic getter or advertise native CEA/DVB
support that this backend cannot expose. Require readable captions, Off/On
continuity, seek/pause and stock compatibility before physical closure;
source-contract tests alone are not closure.

Local Teletext Off/seek checks use teletextOverlayVisible/teletextCueUpdateCount;
IJK does not expose the extractor's generic text-overlay fields. An absent field
is not disabled-renderer evidence. Local --pause-resume must actually log the
paused clock hold and new cue progress after PLAY. Earlier local DVB reports
before revision246 did not execute that flag; four focused rows now replace
only those pause claims (MINIMX-CAPTION-TEST-003), not their valid other evidence.

## Restore server caption state as well as app preferences

SageTV VideoFrame.setCCState persists LAST_CC_STATE through uiMgr.putInt;
restoring Android preferences alone does not undo test Off/CC1/CC2 changes.
The caption runner captures the existing public server CC state after connect
and before its controls, restores/verifies that exact value before disconnect
on success/failure, and fails the gate if restoration fails. Do not assume Off
or claim an uncaptured historical baseline was recovered. This uses supported
caption API/MCP controls, not Core modifications or background instrumentation.

## Snapshots must not wait on network-owned monitors

MiniMX/API23 stock175 retained STOP/PLAY produced an ANR: main was waiting
in RetainedBufferedPullDataSource.getSessionReuseCount from a debug event
snapshot, while loader tid30 owned that monitor in a pending MediaServer SIZE
reply. Keep counter writers serialized, but publish these diagnostic-only longs
with volatile and read them without the I/O monitor (atomic on ARM32). Do not
add continuous instrumentation or infer that a readable counter proves source
I/O recovery. Blocked-monitor/publication JVM tests and actual128.306s STOP/PLAY
recovery/snapshot/preference-restoration pass under MINIMX-IO-001. This is an
observer-lock correction, not a general network timeout or decoder change.

## IJK first-frame evidence on the tablet

IJK's native audio/position clock can advance while its hardware video decoder
fails. New debug snapshots include `health_firstVideoFrameRendered` from the
existing real rendering-start callback. MCP rejects an IJK video startup with
that signal false even when its timeline advances. This is not an Exo renderer
counter or proof of sustained output; review bounded captures independently.
Older debug APKs without this field retain their weaker clock fallback, never
full visual proof. Audio-only IJK and typed Media3/legacy/GSY output gates keep
their existing behavior. TABLET-IJK-001 documents the SM-P610/API33 failure.

The SM-P610/API33 UK1080i IJK hardware row remains NOT_WORKING after bounded
client-side experiments. Some start-from-origin controls rendered pictures,
but saved-position startup still fails; all unqualified prefix/probe/native
seek/order/buffer-reset workarounds were withdrawn. Do not infer a general
Samsung/Exynos blacklist or a source-file defect: other client backends render
the fixture and same-coded clean stream-copy controls render in IJK.

One independent ordering defect was demonstrated: IJK rejected native seek0
with invalid-state -3 while the client already reported PLAY during prepare.
The client now queues the newest seek until playerReady, including zero, rather
than losing it and later applying an older bookmark. This does not claim to
fix the native UK hardware failure. Native/default source options and bytes
remain unchanged. Real first-frame/decoder diagnostics and opt-in lifecycle
phase images support future independent review, not automatic picture or
physical speaker/HDMI A/V-sync certification. See TASKS.md for provenance.

This document defines the evidence and experiment discipline for diagnosing
OpenSageTV Vibe Android playback. Active work is tracked only in `TASKS.md`.
Historical implementation results remain in `CHANGELOG.md`, `HANDOFF.md`, and
the versioned matrix-review documents.

The deterministic embedded/server A/V timing comparison and direct webcam
evidence procedure are defined in [AV_SYNC_PHYSICAL_GATE.md](AV_SYNC_PHYSICAL_GATE.md).

## HOME-return decoder output freeze

For generated native DVD lifecycle, use `mcp_lifecycle_test.py
--server-path /var/media/OpenSageTV_Vibe_Tests/OpenSageTV_Vibe_Test_DVD
--authored-dvd-title --player media3 --streaming dynamic --repeat 0
--report <active-task-report>`. The flag verifies the exact public MediaFile
and generated volume before activating its known Play button; it waits for a
new non-menu cell and real A/V. Ordinary file lifecycle remains unchanged.
A looping menu's pause/clock behavior is not main-title evidence. Similarly,
cadence requires actual playing title output before/after its window; a
requested skip-menus setting does not prove stock Core applied it.
Preserve opaque uiContextHint bytes (even scientific-looking hex/leading
zeros), but discover the actual public control context before fixture keys.

Distinguish decoder output from READY/isPlaying or a moving timeline. On ONN
sti6140d360/API34, stock175 UK AVC Pull returned from Home with advancing
audio but fixed video counters, no crash/error and a valid shown1920x1080
Surface. Repeated GSY legacy and direct Media3 gates reproduced it. Surface
attachment lifetime alone did not prevent Activity background Surface loss.
The independent MPEG-2 control froze both A/V after the same Surface switch;
its observed decoder is also covered, and the exact legacy gate passes after
correction. The evidence-scoped `VideoSurfaceCodecPolicy` uses each player's protected
`codecNeedsSetOutputSurfaceWorkaround` hook: codec release/reinitialization on
actual output replacement, keeping the player/source/audio queues and clock.
It does not install a watchdog, seek/reload, or claim every Amlogic codec fails.
Upstream behavior: [legacy Exo renderer](https://github.com/google/ExoPlayer/blob/r2.18.1/library/core/src/main/java/com/google/android/exoplayer2/video/MediaCodecVideoRenderer.java)
and [Media3 renderer](https://github.com/androidx/media/blob/release/libraries/exoplayer/src/main/java/androidx/media3/exoplayer/video/MediaCodecVideoRenderer.java).

Use `mcp_lifecycle_test.py --player media3` or `--player gsyplayer
--gsy-engine legacy_exo`, stock exact-path UK Breakfast, `--streaming pull
--decoding hardware --background-seconds 3 --repeat 1 --report <active-path>`.
Require same connection identity, advancing video AND audio after return,
user PAUSE still paused after a second Home/return, explicit PLAY recovery,
replay and teardown. Inspect decoder release/init counts, not just test exit.
Checkpoint/restore settings and bracket keep-awake as usual. Run only affected
device/codec rows; combinations outside the explicitly observed tuples retain
the players' upstream replacement policy.

ONN Pro SNA/API34 has a separately proven MPEG-2 video-only freeze: output
stays222/queued173 while audio advances after Home, despite a valid Surface.
The same replacement hook fixes its exact legacy and Media3 lifecycle gates.
Its AVC control passes with init1/release0, so AVC on SNA is not included.
The commissioned ONN tuples are sti6140d360/API34 AVC and MPEG-2, and SNA/API34
MPEG-2 (`c2.amlogic.*.decoder`). MiniMX AM2/API23 additionally reproduces
MPEG2-only output stall on OMX.amlogic.mpeg2.decoder.awesome after HOME/return:
audio advances, queued468/rendered386 remain fixed, valid Surface, no error.
Its exact-device codec-replacement candidate is tracked in MINIMX-SURFACE-001;
do not count the candidate as corrected before affected physical gates pass.
Read ro.product.device independently: AM2 is Build.DEVICE, gxbaby is board.
Revalidate these hooks on actual Home/return,
including manual pause preservation; a successful ordinary seek is not proof.

For an intermittent DVD held-scan failure, `mcp_dvd_scan_gesture_test.py`
retains the last full bounded probe plus per-sample decoder inputs/outputs,
byte/read/drain counters, UI context and acknowledged rate. On failure it
collects diagnostics before cleanup sends PLAY. A moving timeline or a later
passing retry does not establish a correction. Keep unique open evidence;
retire completed independent rows only after their compact result is recorded.
First-time SageTV STV setup is per client identity AND server: completing175
does not commission232. A wizard before Watch is setup-required, not a
Direct transport failure; finish manual setup before automated playback.

Include server capacity in stall triage: `.175` is the CPU-constrained stock
reference without hardware transcoding, while `.232` supplies GPU gates.
Record actual transport/transcode jobs and available container utilization/
throttling with decoder and Push-drain probes. Native DVD/Pull are not server
video transcoding; lack of GPU support alone is not fault attribution. See
[server capacity guidance](TEST_ENVIRONMENT.md#server-capacity-is-part-of-the-gate-not-a-client-verdict).

For native DVD scan drain waits, compare epoch-pushed bytes with bytes consumed
and the decoded-ahead value during `lastPushFlags=256` EMPTY polls. Free scan
capacity is intentionally capped at1MiB; do not mistake it for the normal4MiB
physical capacity. In the Pro9min reproduction all input was consumed while
declared decoded tail jumped to6.020s and the last preview froze. Concurrent
container sampling found no transcoder/throttling and modest CPU use.
[Media3 1.11.0 ProgressiveMediaPeriod](https://github.com/androidx/media/blob/1.11.0/libraries/exoplayer/src/main/java/androidx/media3/exoplayer/source/ProgressiveMediaPeriod.java)
derives an unknown EOF duration from queued timestamps including disabled
tracks. The scan-only audio-PES exclusion passes both full Pro scan rows,
including the same9min reproduction (54.901s, both256x, release A/V/PLAY/TS
controls); repeated EMPTY probes report0ms ahead rather than the prior6.020s.
Normal ALADDIN cadence/audio/pause and authored root/Languages/root/title
with visible SPU highlights also pass. This supports the bounded correction;
it does not prove every possible scan stall has the same cause. Preserve the
failure and exact candidate/settings/resource-window distinction in the
compact result. No normal-play clock, audio offset, Core, keys or CPU limits
were changed.

SageMC's `sagemc/default_DVD_FFREW=true` routes FF/RW to timed skips rather
than rate changes. The non-Pro user's deliberately selected profile is recorded
in the deferred DVD-003 handoff; do not change it to satisfy a2x-rate oracle.
Use `mcp_dvd_scan_gesture_test.py --decoder-only --output <active-report>` to
isolate extraction via the existing public SetPlaybackRate plugin boundary.
That API is capped at64x; this is not remote-key or256x evidence. Require
actual new video output at each positive/negative rate and restored A/V at1x.
Authored cell/decoder replacement can reset counters: rebase observations,
never synthesize cumulative output or treat an accepted rate alone as PASS.

## Direct/MIM subtitle selection and seek replacement

For stock ordinary Fixed Push recovery, the Android decoder epoch can reset to
zero at FLUSH while stock Core adds its transcode seek offset in public
GetRawMediaTime/GetMediaTime. A local epoch-only target poll is not a source
position oracle. Require fresh advancing decoded A/V, same typed MediaFile and
exact client context, public source time, and independently reviewed burned
PTS. For paused restoration, await a new FLUSH generation before checking
ready/paused and a held clock; an old ready player can reset during that sample.
The controlled tablet proof passes playing/paused public Watch/42s Seek. This
does not certify the unenabled plugin recovery HTTP candidate or automatic
owned-Transcode fallback. Public Watch launches AsyncWatch and returns a task
marker; defer exactly one Pause until independent replacement readiness,
then queue Seek. Never synchronously query decoder clocks/state from OPENURL
to implement initial-failure capture, or make MCP a runtime dependency.

A failed owned Direct restart must not fall through to an ordinary local
backend seek. The retained HLS representation has the preceding source-time
origin. Vibe keeps that producer/real current clock, clears the pending intent
and tells the user the seek failed. Diagnostic status distinguishes numeric
HTTP rejection and a closed known-code vocabulary from I/O failures without
exporting tokens/URLs/arbitrary responses. The strict ownership gate still
rejects retained failed-restart status as a seek PASS.

For a bounded negative gate, start an owned Copy fixture and run
`mcp_direct_rejection_test.py --output <active-task-report>`. The verified
four-slot provider must have exactly one owner before this gate. A public
60-second seek establishes a nonzero epoch; three gate-owned Copy sessions
force a real409 rejection. The150-second backend-isolation request must keep
the old clock and advancing A/V. The gate releases only its own three tokens;
never stop/prune unrelated sessions. Then prove a normal public seek succeeds
after those slots are free. This fault injection is not a claim about the
cause of an unrelated intermittent server rejection.

The canonical generated seek fixture changes CEA captions every 0.5 seconds;
use it for transport/seek stress, not as the sole visual STV-caption oracle.
For a copyright-free visual CC1/Off/CC1 control, generate a short separate
fixture with the compiled Vibe FFmpeg (set `FFMPEG` to its executable) and:

```text
python scripts/generate_a53_seek_fixture.py --duration 90 \
  --caption-interval 2.0 --cc both --caption-prefix PTS \
  --output <temporary-fixture-path>
```

Import the temporary file through the stock-compatible Core MCP plugin,
resolve its MediaFile ID, and run `mcp-caption-test --media-file-id <id>` with
`--legacy-server-caption-mode stv --authority stv
--legacy-extender-callback --cycle-stv-caption-states
--fixed-caption-side-channel on` for Fixed/MIM Direct. Inspect every
screenshot: event-225 counts alone prove transport, not visible captions.
The 2-second generated control passed stock Windows `.185`/non-Pro `.25` on
2026-10-03, and a real-broadcast CC1 control passed stock `.175`/Pull. Keep
private broadcast screenshots out of public reports. Remove the temporary
import and file after testing and restore all client/device settings.

Initially on2026-10-06, matched120s controls on modified `.232`/Stock STV and Non-Pro
`.25` confirmed readable2s CEA updates on Pull and Direct Transcode after
FF/REW, while freshly generated500ms updates produced empty/gray caption
regions on Pull. Use the command above with `--duration 120` and intervals
`2.0` and `0.5` for reproduction; record both hashes and enable only existing
temporary fixtures in the ignored TOML. The16-character `PTS 00:00:00.000`
row uses14 field1 pairs (six control/idle plus eight text), one pair per
29.97fps picture (~467ms). The500ms schedule gives almost no settled viewing
time and exercises the Core300ms roll-up animation. This explains why it is
a stress fixture, not a standalone normal-display oracle; it does not prove
which internal scheduling/render component is defective.

Fast captions appeared with the existing bounded Core MCP `captions.trace`
enabled, but repeating the same Off/On sequence with tracing disabled did not
restore them. Trace output proved decoded characters/layout and zero parity
errors, not a production fix. Always repeat a diagnostic result with tracing
off and restore the prior property in `finally`; trace logging can perturb
timing. Preserve the fast failure separately from passing2s visual controls.
The corrected client separates raw CEA presentation from 500 ms timeline
polling: Media3 and legacy Exo, including their GSY delegates, use a 33 ms
active/session-owned caption clock. Optional Fixed/MIM presentation has one
independent emitter; HTTP fetching retains its 250 ms budget and cannot block
already-buffered caption delivery. Focused loopback tests cover frame-paced
delivery, unchanged HTTP rate, a blocked poll, and pause/resume. Timeline,
audio, seek, decoder, server/STV and plugin policies are not changed.

Non-Pro .25 corrected fast-cue gates pass on stock .175 and modified .232 with
CC tracing off, including seeks, STV Off/CC1/CC2 transitions, pause/resume and
both GSY delegates. MIM Transcode USB HDMI capture also verifies real startup
and post-seek caption timing. Use `--pre-seek-hold-s 20` with a bounded external
HDMI recording before the harness takes Android screenshots. Android screencap
can hold a video frame while newer UI captions appear; do not infer a permanent
caption/audio offset from that capture alone. This flag defaults to zero,
is bounded to 30 seconds, and changes no runtime setting. The player's real
clock is recorded immediately around the Android capture for comparison.

For a normal-menu DVB/Teletext gate use `--track-codec DVB` or
`--track-codec TELETEXT` rather than assuming row zero. Raw extractor inventory
can include CEA compatibility formats before the real broadcast subtitle PID;
declaration is not proof of CEA payload. This selector only resolves the
expected discovered ID and prefers the matching track already selected by the
normal caption menu, preserving its language/service. It never invokes the
debug track selector or claims that stock CC1/CC2 controls local DVB bitmaps.
The existing ordinal flag remains available for explicit indexed diagnostics.

Do not use the short looping authored DVD for a long uninterrupted cadence
measurement. A natural title/cell transition may reset player counters and
the title clock, making an end-minus-start delta negative despite healthy
playback. Record the cell change and validate menus separately, then use a
long main feature such as the configured `dvd_motion` fixture for cadence.
Do not change production clocks to hide a fixture-boundary measurement.

For an owned HTTP caption gate, add `--require-mim-direct-owned` with
`--streaming fixed --mim-direct-mode copy|transcode`. The harness requires
the negotiated mode, an active owned session, `MIM_DIRECT`, and the matching
HTTP data source. A playable legacy Fixed fallback is safe compatibility
behavior, not proof that Direct or its caption side channel passed.
The check runs both at startup and after the control sequence. A retained
session after a failed restart remains a recorded failure of this strict
restart gate, even if its old HTTP stream and captions still play.

Legacy Exo and its GSY delegate must retain the actual factory-created HLS
child datasource in health snapshots, just like Media3. The ordinary retained
Pull datasource is null for HLS; an active controller flag alone is not enough
to certify transport ownership. The Direct-only HTTP observers also feed TS
segment bytes (never M3U8 text) to the existing Teletext engine without changing
HTTP retries or media bytes. MiniMX exposed this missing legacy diagnostic and
observation boundary; do not weaken the ownership gate to accept blank sources.

`health_directSourceSession` is an on-demand, token-free comparison between the
last requested Direct HTTP child and the controller's current owned session.
`retired` identifies a stale representation; `current` means the HTTP request
addresses the current producer, not that the producer is healthy. `foreign`,
`inactive`, and `unavailable` are explicit non-proof states. Correlate this tag
with the provider's current playlist/job status after a failed seek. The probe
does not subscribe, poll in the background, retry network requests or export
the private URL/token. A successful short seek cannot erase a failed longer
caption Off/On sequence: retain and investigate that separate result.

HLS can pre-create an unopened key/media loader, so the latest factory child
may legitimately be `unavailable`. `health_directMediaItemSession` separately
compares the actual player-bound MediaItem against current ownership. Do not
turn an unopened-child observation into a fake current-request result.

On a current Direct error, bounded snapshots additionally report
`health_directErrorSession`, `health_directErrorAsset` (playlist/segment/other),
`health_directErrorSegmentIndex`, and `health_directErrorCode`. Only the closed
provider codes `media_not_ready`/`unknown_media` and numeric HTTP status are
recognized; arbitrary response bodies and request URLs/tokens remain private.
These are read from the existing error on demand, not packet capture or an
extra background listener. Caption recovery rejects explicit errored/stopped
player health even if an old queued cue increments a counter.

Wait for a stable idle STV before exact-path Watch. UI readiness alone does
not mean the STV has finished asynchronously restoring its previous video.
The caption harness reuses `clear_restored_playback` from the lifecycle gate
to stop only its commissioned test client's restored playback through stock
commands. It also observes the one PAUSE request reaching the current player
within the existing observation budget, then verifies its clock remains held.
Do not replay remote commands, force a different transport, or count an
accepted command as completion to bypass these gates.

Configured SageTV/MIM endpoints commonly use trusted-LAN HTTP. Android 9+
defaults to rejecting cleartext traffic for current target versions; the
shared application manifest explicitly opts in for these user-configured
IP/hostname endpoints. This does not disable HTTPS certificate verification
or turn on optional MIM playback. Inspect the merged APK manifest as well as
source, then require actual ownership on a current Android device. On Shield
Tube/API30, the same `.232` Transcode case fell back before the opt-in and
verified owned HTTP plus active caption delivery afterward, without changing
Core, STV or plugins. See the
[Android network-security documentation](https://developer.android.com/privacy-and-security/security-config#CleartextTrafficPermitted).

The generated testsrc2 pattern includes moving gray rectangles. Decode the
same source frame with the compiled Vibe FFmpeg before treating those shapes
as a corrupt subtitle window. The original19.520s source frame matches the
gray region in the corrected HDMI capture. Partial newest roll-up text is
normal during character arrival; inspect stable previous rows as well.

See `artifacts/results/MATRIX-003/nonpro-affected.json` for measured before/after
rows and exact APK hashes. Original failures remain historical records, with
their corrective rows added separately; completed/corrected raw artifacts are
retired recoverably rather than retained as active failures.

An explicit subtitle/caption track chosen during an active session has higher
priority than a persisted CC/DVB default when Media3 or legacy Exo publishes a
new track map. On a Direct seek, the backend wrapper retains the requested
track but clears the released backend's applied selection. The replacement
backend must report the requested raw track again, recreate the overlay when
Android owns presentation, and resume non-empty cues.

The physical commissioning gate uses the generated timestamped CEA fixture and
requires all of the following: track discovery, raw-track selection, non-empty
cues, Off/On without restart, continuing cues, advancing A/V after seek,
post-seek cue updates, attached overlay, no player error, and settings
restoration. The debug seek sampler may wait through transient segmented-stream
BUFFERING only inside the existing recovery deadline; decoder/audio progress,
surface validity, and error checks are not relaxed.

## Safety boundary

- Test only `opensagetv.vibe.miniclient.debug`.
- Never stop, uninstall, clear, replace, or modify a package beginning with
  `jvl.sage.miniclient`.
- Complete first-time setup manually after a fresh install or cleared app data.
  Automated tests must not attempt onboarding.
- Normal app use keeps the generated and persisted client ID. Scripted launch
  and MCP/player tests default to `44:45:56:30:30:31` (`DEV001`); an explicit
  `--client-id` wins.
- Do not delete recordings or alter the SageTV media library during testing.
- Keep legacy ExoPlayer as the default until physical parity gates approve a
  replacement.

## Evidence-first rule

A timeline change is not proof of successful playback. A playback operation
passes only when the expected video and audio output counters resume advancing
and remain healthy through the observation window. Keep position, buffer,
surface, and wrapper flags as diagnostic context.

Before changing code after a failure, capture:

- player family and effective backend;
- Push, Pull, or Fixed streaming mode;
- hardware/software/fallback decode request and actual decoder;
- recording/container/codecs and completed-versus-growing state;
- requested action and requested target;
- visible symptom and screenshot where useful;
- Android player errors, renderer state, first-frame and audio counters;
- datasource open/read/wait/byte counters;
- SageTV server request, transfer, mux, and transcoder evidence;
- process/crash status and exact timestamps.

Debug APKs also maintain a persistent structured playback trace in app-private
storage. `playback-trace.jsonl` records exact event and wall/monotonic times,
connection and playback generations, requested/applied seek details, player and
buffer positions, decoder input/output counters, surface validity, and playback
state. It is written on a low-priority background worker, contains no media
payloads, redacts URI credentials and secret-like fields, and rotates at 2 MiB
with three retained files. It therefore survives player teardown and SageTV's
on-screen error dialog without growing without bound.

`./dev.sh player-diag LABEL` and MCP `collect_playback_diagnostics` export all
available rotations, oldest first, into `*_playback-trace.jsonl`. MCP also
provides `playback_trace_status`, `set_playback_trace_enabled`, and
`clear_playback_trace`. Tracing defaults on in debug builds, its enabled state
persists across app restarts, disabling preserves existing evidence, and clearing removes
only these bounded debug trace files. `analyze_playback_trace` exports and
summarizes DEINIT/reconnect/OPENURL cycles, requested/applied seeks, time to
first frame, generations, trace gaps, and error/timeout events. Release APKs do
not contain this recorder or its debug broadcast controls.

Release and debug APKs also provide a separate, bounded automatic Push-stall
incident recorder. It defaults on under **Settings > Diagnostics Settings >
Automatic Push-stall diagnostics** and can be disabled independently of file
logging and SMB export. It remains idle during healthy playback. After an
already-playing ordinary Push stream stays in BUFFERING for at least 1.5
seconds, it retains at most 30 seconds of incident samples and a three-second
post-recovery tail, writes asynchronously, and keeps four files. Pull, SMB
Direct, MIM Direct, DVD Push, initial startup buffering, and external players
do not qualify.

Each incident correlates Push arrival/completion and blocked-write time, ring
used/free bytes, decoder read/wait cadence, player position/buffer/state,
selected decoder, and connection generation/reconnect count. It contains no
media bytes, media path or URI, server address, credentials, or client ID.
Manual diagnostic ZIPs and Always-mode logs include the retained incidents.
This is evidence only: it does not change bytes, free-space replies, seek
destinations, buffering policy, or recovery behavior.

From106, schema2 also records an incident UUID, wall/monotonic start clocks,
selected mode (`dynamic` means Push) and actual Push transport. Each sample has
`mediaTransport`: waiting_header, reading_payload with expected/received byte
counts, dispatching, writing_reply, or a completed/closed stage. Separate ages
and counters distinguish real Push media from zero-byte polls. Last/max command
processing and reply-write times and the last encoded Push free-space value
show whether a delay is before input, inside dispatch, or while returning a
reply. Local write/flush completion is NOT a remote acknowledgment. Snapshots
mark concurrent transitions `consistent=false` instead of locking the socket.

Only a meaningful incident schedules one off-main media-worker stack (at most
16 frames); no whole-process enumeration or healthy-playback stack polling.
The existing diagnostics switch/default,30s/140sample/fourfile bounds and
manual/web/SMB/server export paths remain. The debug/MCP snapshot additionally
exposes `mediaTransportJson` on demand. Disabling prevents incident persistence
and turns off socket observations at the next loop boundary; no settings are
migrated. Payload bytes are counted, never retained by this observer.

`serverCorrelation=unavailable_client_only` and
`tcpMetrics=unavailable_no_portable_socket_api` are honest limitations, not
zero measurements. Correlate an incident ID/wall time with existing stock MCP
read-only UI state and external server/source/TCP observations where available.
No Core patch or new normal-playback MCP dependency is introduced. The106
diagnostic enhancement does not itself fix the13s upstream delivery gap.

The on-screen **Playback Stats** panel is the preferred first look during a
physical reproduction. Use compact mode while watching for a symptom and
detailed mode to correlate it with decoder, datasource, synchronization, and
transport counters. The three bars show measured media activity, buffered
playback time, and CPU. The CPU bar uses a fixed 0-100% scale with Vibe and the
remainder of device CPU in separate colors. The `Vibe` and `Other` label values
use those same colors, with a neutral `Total`. Values appear once above each bar;
duplicate detail rows and the invariant estimated link-capacity bar are omitted.
Detail rows use the same 10.5sp normal typeface as the graph labels.
Export produces a bounded redacted snapshot with no media path, server address,
credential, or client ID. Total-device CPU prefers aggregate `/proc/stat` and
falls back to `/proc/uptime` cumulative idle time, then cached read-only per-CPU
sysfs idle-state counters on Fire OS versions that restrict both proc sources.
A source change resets the interval instead of mixing units. The fallbacks need
no additional permission or service. CPU
sampling starts and stops with the overlay. Preserve the normal MCP/server
evidence as well when a root-cause claim depends on another process.

The long-press navigation panel's existing bar-chart icon toggles graphs; its
separate information icon toggles detailed text. Both are independent: graphs
only is a narrow three-bar view, information only hides the bars, and enabling
both restores full statistics. Neither toggle dismisses the navigation menu.
Each icon is white while disabled and green while enabled. These controls,
the submenu and MCP share one overlay controller. Use
`dev_set_active_player_overlay(mode="toggle")` for an interactive toggle, or select
`off`, `graphs`, `info`, `compact`, `detailed`, or `detailed_30s` when a test needs deterministic state.
The legacy MCP `visible` Boolean remains supported for existing automation.

Owned Fixed HTTP/HLS counts actual media-body bytes across segment datasource
instances; playlist requests are excluded. This is media transfer activity, not
available network bandwidth. The buffer bar scales against the active player's
configured maximum. Loading ahead is not labeled as a playback stall. Its video
target/adjustment label reports the producer's current encoding target, not a
measurement of buffered frames (which can still have the preceding bitrate).
An optional negotiated provider can produce a bounded completed-file reserve;
live/unknown-writer pacing remains unchanged. During an owned Direct seek the
client pauses old output, retains only the last confirmed file clock, and
replaces/releases the old player when the current response is ready. Repeated
seeks keep one active HTTP request and the latest pending intent, never an
unbounded worker per key. This does not prove a separate GFX socket error fixed.

The panel is a troubleshooting view, not a copy of YouTube's consumer-facing
"Stats for nerds" display. It deliberately excludes video/session IDs,
viewport-versus-optimal-resolution labels, normalized volume, generic color
labels, mystery text, wall-clock date/time, and other fields that do not help
isolate a SageTV transport, buffering, decoder, cadence, seek, caption, or A/V
sync fault.

### Audio output and synchronization

During playback, long-press Select/OK and choose the speaker icon with the cyan
underline. The dedicated **Audio settings** menu uses a compact two-column
layout inspired by Kodi while retaining Vibe's colors. It shows the effective
output, signed audio offset, selected track, and a separate **Set as default
for all media** action. Its nested choices return to the parent audio panel.

- **Decoded PCM stereo** disables encoded passthrough and downmixes decoded
  mono or multichannel audio to 48 kHz-capable stereo PCM. Media3, legacy
  ExoPlayer, and their GSY delegates rebuild once at the same active position;
  IJK already produces decoded PCM. GSY System remains a truthful unsupported
  native control and normal GSY Auto uses its supported Media3 delegate.
- **Encoded passthrough** restores sink capability negotiation. Media3 and
  legacy ExoPlayer then expose a separate, default-off **Passthrough offset**
  switch. Positive values delay encoded-audio presentation timestamps;
  negative values delay video presentation timestamps. The extractor adapters
  delegate encoded sample bytes unchanged. GSY inherits the active delegate;
  IJK remains unavailable.
- **Audio offset** opens a compact top slider bounded from `-4000` to
  `+4000 ms`. Left/Right changes it live in `25 ms` increments. Positive means
  audio later; negative means audio earlier. Back keeps the current-playback
  value and returns to Audio settings. It changes decoded samples only and
  never changes SageTV's timeline or video clock.
- **Set as default for all media** persists the current output choice and
  supported offset as this device's default. Resetting current-session
  overrides reapplies that saved default.
- **A/V sync test** opens a server-independent generated bouncing-ball clip.
  Its impact and dominant one-second click share an authored timestamp, while
  a quiet reference tone keeps external audio paths awake. The compact control
  panel stays in the lower-right side column, outside the ball path. Each
  settled change recreates the local source at the same playback position so
  already buffered samples cannot hide the new timestamp offset. Center resets
  to zero and Back applies the value to the active playback session.
- Encoded-passthrough offset remains an open physical gate. Its saved default
  stays off until Media3, legacy Exo, and their GSY delegates pass both signs,
  zero reset, seek, pause, track/format change, live transition, HOME/return,
  and teardown on a real TV/receiver/ARC encoded route.

The detailed Playback Stats view, MCP snapshot, and exported diagnostics report
the effective audio output, applied offset, and session override. Fire OS
**Best Available** can still add latency in a TV/receiver/ARC processing chain;
Vibe does not apply a model-wide automatic offset. Use decoded stereo first,
then set an offset only against the actual output path being watched.

### Export a support bundle from a TV device

The client can create a bounded, redacted support bundle without requiring an
email or file-manager app on the TV. The bug-icon chooser offers local sharing,
SMB, a confirmed one-report server upload and Android-owned Web download.
Web is gray unless its main-settings switch and actual listener are enabled;
the available Web child shows the current device IP/URL and offline QR.
Server export is gray without a connected, enabled Client Extension receiver.
Opening/Refresh only checks availability; it never enables services or sends.
Server Send once requires confirmation and leaves automatic uploads unchanged.
Back/cancel returns to the chooser. See `CLIENT_DIAGNOSTIC_WEB.md` for privacy
and configuration. Configure the separate SMB destination under
**Settings > Diagnostics Settings > SMB diagnostic export**. This destination and
its anonymous-or-credential authentication are independent of both media SMB
and configuration SMB.

Choose one mode:

- **Off** keeps diagnostic SMB disabled. Local **Create and share** remains
  available when Android has a suitable share target.
- **On request** uploads one ZIP only after the user confirms the request.
- **Always** maintains one bounded, rotated UTF-8 session log and refreshes it
  atomically at a limited interval and on STOP, errors, background, and exit.
  Failed uploads remain in the protected local spool and retry after launch.

Use **Test diagnostics SMB connection** before reproducing a problem. A pass
reports URL validation, DNS/connect, authentication, share-open, file
write/read/hash/delete, and total latency. The tiny uniquely named test file is
removed immediately. A failure identifies the exact stage without displaying
credentials.

During or immediately after the problem:

1. Long-press the remote Select/OK key to open the playback panel.
2. Select the bug icon beside the triangular **Video Info** icon.
3. Choose **Export to SMB** and confirm in **On request**, or checkpoint the
   session in **Always**. Alternatively confirm **Export to SageTV server >
   Send once**, use available **Download in web browser**, or choose **Create
   and share ZIP** when Android has a useful sharing destination.
4. In Settings, copy the displayed filename, byte count, SHA-256, last-update
   time, and result into the GitHub issue. Retrieve the matching file from the
   configured SMB directory on another computer and attach it to the issue.

![Long-press playback menu with the diagnostic bug icon beside Video Info](images/diagnostics-long-press-menu.png)

![Earlier SMB-only Export Diagnostics dialog; the unreleased chooser adds server and Web choices](images/diagnostics-export-dialog.png)

The ZIP contains bounded app logs, recent playback traces, a player snapshot,
redacted device/configuration metadata, and checksums. Review it before public
upload. It excludes credentials, client IDs, server addresses, and full media
paths; never attach a recording unless the user owns it and intends to share
it.

### Test the currently loaded video

The long-press playback panel has a separate **Test Current Video** icon: a
video rectangle with a play symbol and diagnostic pulse. It is independent of
the bug/export icon. With a video already playing, select the test icon and
confirm **Run test**. The bounded test:

- samples sustained playback position, rendered/dropped frames, buffering,
  source reads, decoder/output, display, sync, and transport state;
- while the test is active, inspects at most 64 MiB of MPEG-TS bytes for PAT/
  PMT Teletext descriptors, subtitle page/service metadata, Teletext PES and
  data units, PTS progression, and continuity. It reports the active Pull,
  Push, or SMB Direct source but retains neither payload bytes nor decoded
  subtitle text;
- verifies pause and resume when the stream was originally playing;
- seeks to a safe nearby position, returns, repeats the first target, and
  records recovery time, landing error, bytes/reads, and Pull probe-cache use;
- skips seek checks when a DVD menu is active or the media has no safe seek
  window; and
- restores the original position and play/pause state before showing results.

The test intentionally moves playback for a short period; it does not modify
the media file or SageTV metadata. A session/player replacement aborts the test
safely. Each result is redacted and stored under
`current-video-tests/` in the next manual ZIP, On-request SMB ZIP, or Always
session export. The client retains only the latest four reports. The completion
dialog can immediately view the report or open the normal export flow.

Use this action on the affected device and media before changing player
settings. It makes reports from Fire TV, ONN, NVIDIA, and other Android TV
hardware comparable without requiring MCP or ADB.

### Inspect captions in the current video

Open the long-press playback menu and select the CC icon. The top **Available
in current video (read-only)** section lists the broadcast-caption tracks the
active player has actually discovered, including codec, trustworthy language,
and service/page labels. It also shows the concrete service currently resolved
for virtual CC1 and CC2. Select **Refresh** when playback has only just started
and discovery is still pending. The five rows below change Caption authority,
CC1 Type/Language, or CC2 Type/Language; the inventory and resolved results are
never editable. `No matching service` means the requested combination is not
in this video, while `None detected yet` distinguishes late discovery.

The Teletext preservation result is a pre-decoder transport gate. `preserved` proves that
the selected stock-server/client transport delivered an identified Teletext
subtitle service with PES data units and timestamps to the Android client. It
does not by itself prove successful page decoding or rendering. `not-detected`
is an expected skip for recordings without a Teletext PMT descriptor;
`descriptor-only` or `pes-without-data-units` identifies the smaller transport
or parser boundary to investigate before implementing page decoding.

The commissioned stock-server controls are `Breakfast-26711345-0.ts` and
`ClassicHolbyCity-SinsoftheFather-26696712-0.ts` (Teletext page 888 present),
plus `Taskmaster-ThisIsFoodGlue-26714235-0.ts` (DVB bitmap subtitles only).
On non-Pro Fire TV `.25`, the two positives preserved timestamped PES/data
units with no PTS regressions or continuity errors, while Taskmaster correctly
reported `not-detected`. A valid run must use the original TS through Pull or
SMB Direct; a stock-server low-resolution Push transcode cannot prove source
Teletext preservation.

![Test Current Video icon selected in the long-press playback menu](images/test-current-video-menu.png)

![Test Current Video confirmation dialog](images/test-current-video-dialog.png)

All public workflow screenshots are tightly cropped captures made while the
project-generated Vibe fixture is playing. They contain no broadcast, movie,
or user recording frame.

Physical-test evidence must not remain in Android shared storage after it has
been pulled to the workspace. Use the MCP screenshot operation, which streams
PNG bytes directly through `adb exec-out`, and the MCP screen-record operation,
which uses `/sdcard/OpenSageTV_Vibe_Test_Temp` and removes its unique remote
file in `finally` handling. Ad-hoc `screencap`, `uiautomator dump`, trace, or
`screenrecord` commands must follow the same dedicated-directory and
pull-then-clean rule; never write test artifacts into `/storage/emulated/0`.

If one of these sources is unavailable, record it as unavailable rather than
inferring a cause from another layer.

### Long-recording OSD evidence

Recording length alone is not an accepted root cause for a persistent SageTV
timeline. The ONN v1 regression uses the completed 5.5-hour
`ReconstructionAmericaAftertheCivilWar-48000171-0.ts` fixture and covers
Wait-for-playback On/Off, smooth shuttle, Stop, restart, and an independent idle
observation. On 2026-09-12 the OSD cleared normally against both stock `.175`
and Vibe `.232`; server and client evidence also showed the shuttle rate return
from `4.0` to `1.0`. Preserve this as a non-reproduction. A fix requires an
affected-device trace that correlates GFX commands, remote repeats, playback
rate, and the visible HDMI result.

The affected user subsequently isolated the symptom to the third-party
Automatic Aspect Ratio STVI: disabling it clears the problem. Official
AutoAspect 1.3.4 patches `MediaPlayer OSD`, handles file-load completion, calls
`SetAspectRatioMode` and `Refresh`, and polls the STV's bottom-OSD/popup state.
The official plugin and dependency were installed and observed active on Vibe
`.232`; a Fire TV non-Pro negative control still dismissed a physical DPAD
Right timeline normally within ten seconds on the same 5.5-hour recording.
Correction: that run already included real `.edl` and `.txt` Comskip marker
sidecars and both STVIs were enabled. It is therefore a useful conditional
non-reproduction, but it did not reproduce the reporter's exact STV/per-UI
property state and cannot close ONN-003. The reporter's same-file success on the
old MiniClient and HD200/HD300 requires a state-matched Vibe comparison of
server popup state, advanced-aspect acknowledgement, and GFX clear/flip frames.
Do not add a blind forced-hide timer: Android cannot safely
distinguish a stale plugin OSD from a legitimate SageTV dialog. Disabling
Automatic Aspect Ratio is the current workaround while the client parity gate
remains open.

The2026-10-16 retry verifies exact UI444556303031 on232 with stock SageTV7,
real Comskip markers and actual AutoAspect imports/calls. Media3 OpenGL/GDX
Pull and IJK actual Push clear within the12s observation after physical
Right/FF/REW; Media3 stop/restart clears too. A selected Media3 Push/dynamic
test negotiated Pull, so it is recorded as Pull. The fixture's server log
reports mask=TV; AutoAspect's "non-MPEG TV files" reason is not evidence that
TV metadata is missing. Remaining evidence must include the affected STV
identity, AutoAspect version/rules/debug-display settings, all UI mods,
renderer and actual transport, plus a diagnostic export while stuck and
screenshots before and after Info clears it.

For STVI commissioning, use supported apiUI(context,...) for
IsPluginCompatible, EnablePlugin and IsPluginEnabled. The global enabled
query has no UIManager and returns false for STVIs; a global enable call can
return true without setting the selected UI flag. Require true after STV
reload. Library dependencies are passive and have no activation lifecycle.
Keep server-rendered popup state and client pixels distinct before changing
the OSD lifecycle.

Debug/MCP server switching must not reuse the old resumed player activity. The
debug receiver closes the prior session, finishes that activity, and applies a
bounded 750 ms teardown delay before launching the new connection. A switch
passes only when the replacement connection generation remains live after the
old activity has completed teardown.

### Stable reference-player comparison

For every reproducible DVD, video, audio, subtitle, demux, timestamp, cadence,
seek, or hardware-decoder defect, compare the same media and device with
current Kodi, VLC, and, when source or observable behavior is available, MX
Player. Inspect the relevant upstream demux, timestamp reconstruction, clock,
frame scheduling, decoder selection, bitstream-conversion, subtitle, and
platform-workaround code before inventing a Vibe-only rule.

Treat reference-player success as a diagnostic lead, not proof that one whole
engine should be embedded. Record the exact upstream behavior and license,
map only the smallest compatible rule into Vibe's existing player boundary,
and validate it with a one-variable before/after test. Never copy a global
device blacklist or codec workaround merely because it exists upstream; the
same failing fixture, Vibe telemetry, and physical hardware must demonstrate
that the rule applies. Preserve hardware decoding, stock SageTV compatibility,
and explicit fallback behavior.

For legacy event-225 captions, advancing protocol counters alone are not a
post-seek pass. Inspect the captured frame: CEA-608 lines must remain in
timestamp order, occupy the normal authored/STV lower-screen rows, and stay
within two seconds of the generated fixture's burned-in PTS. Malformed or
top-screen text with advancing counters indicates packet ordering or retained
decoder state and must fail the physical caption gate.

## Ownership model

### Pull

The Android client opens and reads the SageTV MediaServer stream. Diagnose the
complete chain:

1. SageTV receives the file open/read/seek request.
2. MediaServer reads the requested bytes and writes them to the socket.
3. Android receives those bytes through its Pull datasource.
4. Extractor/player consumes the data.
5. Decoder and renderer resume output.

Separate server starvation or short writes from client extractor preroll,
decoder backlog, surface loss, or stale callbacks.

### Push/Fixed

The server owns mux/transcode and feed timing. Distinguish a genuine
server-originated seek/flush/rebase sequence from a debug-only local player
seek. Do not generalize Push results to Pull-only buffer, read-size, timestamp
search, or seek-policy settings.

For legacy Push, Advanced Video exposes `Push buffer limit` as a bounded
next-connection diagnostic control. `Auto` leaves `PUSH_BUFFER_LIMIT` unset and
therefore retains stock Core's 32 KiB behavior; the explicit choices are 32,
64, and 128 KiB. Values outside that set are rejected back to Auto. The HD300's
historical 512 KiB advertisement is deliberately unavailable because stock
Core clamps the effective pusher size to 128 KiB. This setting changes the
maximum payload accepted by the server's Push command; it does not resize the
client's separate 4 MiB receive ring.

Measure only an actual Push session. Require `health_pushMode=true`, a nonzero
`health_pushLastWriteBytes`, and the expected `pushBufferEffectiveBytes` before
drawing a conclusion. Media3 commonly negotiates Pull for MPEG-TS and therefore
cannot prove this gate; the matrix defaults to legacy Exo. Run the repeatable
matrix with:

```text
dev.cmd mcp-push-buffer-matrix --server-path <exact-server-media-path>
```

The compact state reports the configured and effective limit, Java heap use,
Push buffer used/free bytes, write count, blocked-write count, maximum/last
write duration, and last payload size. The option is applied to the next media
connection, so each row reconnects before startup, steady-state, FLUSH seek,
pause/resume, and recording-to-Live-TV checks. EXT-005 found exact 32/64/128
KiB payloads and lower command cadence as the limit grew, but no startup
improvement; Auto consequently remains the recommended default.

### Optional MIM Direct Fixed

MIM Direct is an explicitly selected, capability-negotiated Fixed transport
owned by the optional stock-compatible FFmpeg Standard plugin. `Direct Copy`
must report no video/audio decode or encode; `Direct Transcode` must report its
actual full-GPU, mixed, or software stage. The plugin API is tokenless and
LAN-scoped, but source starts remain SageTV-authorized and later operations use
opaque bounded session handles.

The Direct playlist contains MPEG-TS segments so CEA, Teletext, DVB bitmap,
language, and timing metadata survive. Media3 observes only the bytes read from
those Direct `.ts` segments and feeds them to the existing bounded Teletext PES
probe/local caption engine. It does not inspect M3U8 bytes or instrument Push,
Pull, SMB, or ordinary Fixed playback. Diagnostics identify the source as
`MIM_DIRECT`.

Fixed/MIM exposes `Auto`, `On`, and `Off` deinterlacing because the optional
plugin owns that server-side filter stage. This is not an Android MediaCodec
deinterlacer. Record the plugin's actual execution path: on the commissioned
hosts, Linux VAAPI is full-GPU for all three policies, while Windows Haswell
QSV is full-GPU with Off and truthfully falls back to a mixed path for Auto/On
when its VPP deinterlacer rejects the input surface contract.

In STV caption authority, an active Fixed caption side channel is the sole
producer for SageTV event 225. The same Direct transport may preserve a CEA
track for explicit Android-local modes, but that track must remain disabled
locally while the side channel is forwarding. A physical gate must require
advancing event-225 counters, detached local subtitle and Teletext overlays,
visible CC1, clear Off, and zero active sessions after teardown. Merely seeing
a caption track in Media3 is not proof of correct single-renderer ownership.

When the plugin is absent, old, disabled, or unreachable before capability
negotiation, the client must report the Direct state and retain ordinary stock
Fixed without losing the SageTV session. A stock fallback gate must prove
advancing A/V and lifecycle recovery, not merely the expected diagnostic
string.

A failure after Direct negotiation is a different phase. SageTV has already
been told that the client can Pull the original source, so a failed plugin
session currently reports `start_failed_pull_fallback` and opens that source
through ordinary `SAGETV_PULL`. This is physically proven for a playable H.264
TS source, including FF/REW and pause recovery. It is not equivalent to
renegotiating Fixed: when the original source cannot be decoded directly, the
client still needs a bounded reconnect/re-watch with Direct disabled. Keep that
case open and never report the late-start gate as ordinary Fixed/Push.

The frozen IJK 0.8.8 backend is physically supported for `Direct Copy`, but not
for `Direct Transcode`: its MediaCodec path enters a repeated illegal state on
the proven Transcode output. The client therefore reports
`unsupported_player_stock_fixed` and keeps ordinary Fixed/Push for that one
combination. Media3, legacy Exo, and the GSY Media3/legacy-Exo delegates are
physically proven in both Direct modes on the non-Pro reference device. Do not
classify the IJK fallback as a server or device-profile failure.

## Source audio versus copied HLS decoder tracks

Stock STV audio commands name source tracks, not necessarily decoder groups.
Native Push identifiers257/258 map to source ordinals0/1; native Pull keeps its
ordinal contract. An owned encoded output has one decoder track even when the
source has two languages. Queue its negotiated source selection for Core's one
subsequent Seek; do not issue a duplicate client Seek or select decoder group1.

Copy/remux can also expose only one audio group through the HLS extractor even
when FFmpeg maps both original AC-3 tracks. Retaining decoder selection alone
was insufficient in the reproduced Non-Pro case. When the existing provider
advertises audioSelectionRevision1 and output settings, request that source
inventory for Copy too: replacing the selected remux uses `-c:v copy -c:a copy`,
not an extra audio/video encode. Without that optional revision, Copy retains
decoder selection where its inventory permits it; never manufacture a missing
group or claim that a stock menu acknowledgement proves audible selection.
IJK's unavailable decoder inventory requires physical tone/output evidence.

Encoded IJK Direct/HLS remains independently unsupported by its existing guard;
successful IJK Copy audio is not permission to enable that disabled route.

## Timeline fields

- `serverRequestedSeekMs`: most recent SageTV protocol seek target.
- `serverAnchorMs`: server-provided Push timeline anchor.
- `health_playerPositionMs`: backend-local Android playback position.
- `sageTimelineMs`: value returned to SageTV by the MiniClient protocol.

Never compare these as if they were interchangeable. Every seek report should
record the requested target, actual backend landing position, applicable server
anchor, duration/live edge, and timestamps for invoke, return, discontinuity,
READY, first frame, and resumed audio.

### Ordinary Push FLUSH continuity

For ordinary Push playback, SageTV can issue FLUSH before the replacement mux
timestamp reaches the client. A backend position of zero during that short
interval is transitional and must not become the basis of a second remote skip
or Commercial Skip request. The client therefore retains the last
backend-proven media time until playback supplies a replacement time. A
`push_media_time_held_during_flush` trace event is emitted once per hold
interval; repeated `GETMEDIATIME` polling must not flood the trace.

This policy is deliberately narrow. A new OPENURL and initial playback still
report zero until their new player is established. Pull/SMB retain datasource
timeline ownership, and DVD Push retains its VM timeline. Do not infer an
absolute program landing from Fixed-transcode backend positions because each
replacement stream can restart its local player clock; use the server target
and mux anchor when they are available, plus advancing A/V and the visible
program position.

### Ordinary Push mux-end calibration

Stock SageTV's detailed PUSHBUFFER timestamp is the mux time at the end of the
bytes currently being pushed. Media3 and legacy ExoPlayer positions are
relative to the start of the byte epoch created by OPENURL or FLUSH. The
client therefore subtracts a proven, bounded first-to-last MPEG-TS PES-PTS
span before supplying the anchor to a player. This keeps SageMC's next/previous
commercial-marker calculation on the same timeline as the recording.

`server_anchor_set` records both the raw `anchorMs` and effective
`timelineStartMs`. `server_push_timeline_calibrated` records the mux end,
effective start, PTS span, and sample count once per epoch. If the payload is
not recognizable 188-byte MPEG-TS, has fewer than two timestamps, or has an
implausible span, the historical raw anchor is retained. The estimator resets
on OPENURL and FLUSH and never applies to DVD Push, Pull, or SMB playback.

### One-shot post-Comskip Push recovery

A long-Right command only arms observation; it does not transfer the seek or
commercial-marker destination to Android. The recovery gate requires the next
ordinary-Push FLUSH and the first non-empty payload in that replacement byte
epoch. A positive detailed-stat mux time remains the absolute timeline anchor,
but stock Fixed may validly report zero; in that case the payload confirms only
the new epoch and must not be promoted to an absolute program position.

After confirmation, Media3, legacy Exo, IJK, and their GSY delegates observe
first-frame and buffering callbacks. Five seconds of stable playback completes
the gate with no action. A missing first frame or a post-frame stall permits
one local Push-reader flush/reprepare only; a second server seek is never sent.
The gate expires when any required event is absent. It does not run for Pull,
SMB Direct, plugin-owned MIM Direct, DVD Push, or external/system players.

Retain these bounded trace events when diagnosing a report:

- `post_seek_push_recovery_armed`
- `post_seek_push_server_flush`
- `post_seek_push_server_anchor`
- `post_seek_push_recovery_healthy` or `post_seek_push_recovery_started`
- `post_seek_push_recovery_expired` when the event chain was incomplete

An ordinary healthy gate must show advancing audio/video after the anchor and
must not contain `post_seek_push_recovery_started`. A forced-stall/unit gate
must prove at most one start and continued server ownership of the target.

For a same-file MPEG-TS cache comparison, keep one player session alive and use
the tuning matrix's `--check absolute_seek --repeat-count N` mode. It seeks to
`--target-ms`, moves `--repeat-away-ms` away, then returns to the identical
target. Compare each `repeatObservation` rather than treating an immediate seek
to the already-current position as a cache hit. Record Pull-session reuse,
probe-cache hit/miss/resident bytes, network reads/bytes/wait, decoder
init/release counts, recovery time, and landing sanity. Reset runtime tuning
after every physical experiment.

## Controlled-experiment rules

- Change one behavioral variable at a time.
- Keep recording, target, backend, decode mode, streaming mode, and observation
  window fixed unless one is the variable under test.
- Use a fresh player/session for settings applied at player construction.
- Run controls before and after the candidate when practical.
- Repeat a candidate at least three times before promoting a default.
- Record invalid startup, EOF/delete-prompt, transport, or ADB failures as
  infrastructure failures, not player results.
- Do not start a measured operation until playback is safely before EOF and
  both expected A/V counters are advancing.
- Preserve contrary evidence; do not select only the fastest observation.

## Current evidence baseline

For a client without HDMI capture, the hardware codec harness offers
`--capture-each-case`. It streams a composited Android screenshot before
cleanup/next Watch replaces that Surface. Review the generated fixture's
burned filename, image and PTS independently; PNG creation is only
`PENDING_VISUAL_REVIEW`, not an automatic visual PASS. Correlate actual
`playerClass`, selected hardware decoder and advancing A/V output, not the
stored default-player preference after settings restoration. This software
capture does not measure physical HDMI/display presentation, speaker sound
or A/V sync. Keep speaker/receiver timing unmeasured without physical capture.

Tab S6 Lite SM-P610/API33 inventory has hardware AVC/HEVC/VP8/VP9 but no
advertised Android MPEG-2 decoder. Run the available hardware cases and
separately record unsupported native hardware/safe handling and any measured
software/owned Transcode alternative; never count software decoding as a
hardware PASS or change Core to manufacture that missing platform capability.
Its stock175 normal first-run profile is verified SageTV7.xml, not the older
non-Pro client's SageMC. STV setup is per generated identity and server.

The `20260828_034725_player_tuning_matrix.json` results showed that the tested
Media3 Pull timestamp-search, read-size, seek-policy, buffering, and codec-mode
combinations did not fix long Comskip recovery. Eight-times TS search was the
more stable baseline, 512 KiB reads did not improve the case, `NEXT_SYNC` did
not beat `CLOSEST_SYNC`, and asynchronous MediaCodec queueing trended worse.
Do not run another broad sweep of the same knobs without new evidence.

Media3 Push Sync versus Auto has now been repeated three times on the same
generated fixture. Sync recovered in 7196/6477/7418 ms. Auto recovered in
8752/4236 ms and expired once at 50650 ms. Sync remains the saved default
because it won two runs and avoided the unbounded stall, although neither mode
is considered a fast Push-seek solution.

On the Cast/Session-pruned v0.5.83 APK, the generated fixture passes hardware
start, fullscreen, single FF, single REW, pause, and resume. One legacy Exo
Pull 16-command rapid mixed FF/REW run recovered video within 314 ms but then
reported `playback_did_not_stay_active,audio_stalled_after_recovery`; preserve
`artifacts/firetv/20260830-080924_mcp_rapid_output_health_*` as the intermittent
baseline. The harness was extended with rapid-only repeats and a fixed fixture
reset. At zero inter-command delay, three subsequent fixed-position repeats
passed on every combination of Media3/legacy ExoPlayer and Pull/SMB Direct.
Pull recovery ranged from 906-1662 ms and SMB Direct from 2541-3636 ms, with
sustained hardware-decoded video and audio after every repeat. No speculative
player sequencing change was made for a failure that could not be reproduced.

The same generated fixture's 120-180 second `.edl` interval passes a strict
server-owned marker test on both backends over Pull and SMB Direct. The test
requires `serverRequestedSeekMs=180000`, fullscreen playback, and sustained
hardware-decoded A/V; an advancing client timeline alone is insufficient.
Measured first physical source read / first rendered frame deltas were:

| Backend | Source | First read | First frame |
| --- | --- | ---: | ---: |
| Media3 | SMB Direct | 625 ms | 799 ms |
| Legacy ExoPlayer | SMB Direct | 539 ms | 728 ms |
| Media3 | SageTV Pull | 911 ms | 1112 ms |
| Legacy ExoPlayer | SageTV Pull | 2483 ms | 2560 ms |

The first two setup attempts were correctly rejected because their narrow
pre-position tolerance expired while playback continued advancing; they were
not product crashes or false passes. The passing command allows bounded elapsed
playback around the marker while still requiring the exact server seek target.

The active technical investigations are maintained in `TASKS.md`. A possible
partial socket write in SageTV `MediaServer.java` was tested with a controlled
NIO/non-NIO A/B and server/client byte correlation. Both paths delivered
consistent positive byte counts and recovered A/V; NIO was slower in the
measured case, so this experiment does not support the partial-write hypothesis.

## Minimum current experiment set

1. Verify current APK/API/branding/client-ID behavior and establish a fresh
   physical baseline.
2. Fix or verify the matrix startup gate so EOF and `AskToDeleteRecording`
   cannot enter a measured case.
3. Preserve the captured server-driven Push seek/flush/anchor ordering while
   investigating the remaining slow recovery; do not transfer seek ownership
   to the local Push backend without new protocol evidence.

## Server partial-write hypothesis

For the non-NIO MediaServer path, record the requested offset/length, disk bytes
read, socket bytes written, connection identity, and whether the normal,
read-ahead, remux, or transcoder path was used. A single `SocketChannel.write`
is not proof that the entire buffer was sent.

If a short write is observed, the server fix must drain the buffer without
advancing the file position prematurely. Blocking and non-blocking socket modes
need correct, separate backpressure behavior. Repeat the same client case after
the correction and compare byte counts and first-frame recovery.

Evidence supporting the hypothesis would include an observed short write, a
repeatable improvement with NIO transfers, or a corrected full-drain path that
removes the stall. NIO merely being faster is insufficient by itself.

The completed generated-fixture A/B produced non-NIO recovery of 340/434 ms
and NIO recovery of 447/638 ms. First physical reads were 85/167 ms versus
558/178 ms; first rendered frames were 621/692 ms versus 728/828 ms. Because
all four runs recovered with consistent MediaServer bytes and NIO did not win,
do not patch Core transfer loops without new direct evidence of a short write.

## Growing live-TV source contract

When `OPENURL` identifies an active/growing recording, every local random-access
adapter must report an unknown total length to its player. The SIZE value seen
at open is only the current readable edge; presenting it as a final content
length can freeze the player timeline while the SageTV file continues growing.
Media3 1.11 may then report `StuckPlayingNotEnding` after 60 seconds. A recovery
must capture the current position before changing player state and must not
silently reopen at zero.

Media3 configures that detector only on its builder, before its normal
datasource OPEN can verify whether an ambiguous stock-server recording is
still growing. Prebuild classification must therefore never perform network
I/O: player setup runs on Android's UI thread, where a MediaServer connection
raises `NetworkOnMainThreadException`. Explicit Vibe active/completed metadata
may resolve the policy synchronously. A legacy SageTV source is only prepared
as a conservative growth candidate so the builder can relax the inapplicable
playing-not-ending detector; every other stuck-player detector remains active.

The retained playback datasource performs the bounded SIZE-growth proof from
its real Media3 loader-thread OPEN. It reports unknown length only after growth
is observed and otherwise publishes the finite completed-file size. Do not use
a separate prebuild MediaServer connection and do not open/close the retained
datasource as a probe: both approaches can corrupt or prematurely resolve the
real playback source. Completed files must retain duration and random access.

For a live-program transition, a new `OPENURL` owns a new playback generation.
Media3 fast replacement is prohibited when the current item is growing, and
late prepared/completion/error/seek callbacks from IJK or Android System must
be ignored when their player or generation is no longer current. The native
bridges use a bounded ten-second SIZE wait at the live edge; this tolerates
tuner/HDD write gaps without creating an uninterruptible read.

The strict channel-change gate must use a server that implements the Vibe
debug channel-set event. A stock server can validate sustained live playback,
but accepting the Android broadcast does not prove that SageTV changed the
channel; `channel_identity_not_confirmed` on that server is an automation
limitation rather than evidence of a decoder failure.

## Active-player controls derived from Kodi

Kodi's current player settings and Android display implementation were reviewed
as behavior references, not as code to copy. The Vibe control surface uses the
following narrower mappings:

| Kodi behavior | Vibe behavior |
| --- | --- |
| Adjust display refresh rate: Off, Always, On start/stop, On start | `Off`, `Seamless`, and `Always`, plus an explicit restore-on-stop policy. Show content FPS, active display Hz, supported modes, selected mode, and reason. Preserve resolution by default. |
| Display refresh-change delay | Bounded HDMI-settle delay before decoder start/resume. It is not a general playback sleep. |
| Exact and multiple refresh-rate matching | Prefer an exact fractional match (for example 23.976/59.94), then a clean integer multiple. Never invent a mode the display does not report. |
| Audio passthrough toggle and audio information | Current-session passthrough toggle plus resolved codec/output/channel status. Unsupported backends report `unsupported`; a change requiring recreation uses one controlled same-position reload. |
| Audio amplification and centre-channel downmix | Offer only when the active backend is producing decoded PCM and can prove the adjustment is applied. Hide/disable during encoded passthrough rather than silently changing the output path. |
| Video stream selection | Enumerate actual alternate video streams or DVD angles only when both Media3 and the SageTV DVD session expose them. Never present a synthetic selector. |
| Video cache/read-ahead sizing | Source-scoped `Low latency`, `Balanced`, and `Resilient` presets. Raw unbounded byte/time controls remain debug-only. |
| Deinterlace | Fixed Transcoding Settings stores the `Auto`, `On`, or `Off` baseline for new plugin-owned Fixed/MIM sessions. The active-player Video menu can override it for only the current playback. The server filter stage and its GPU/mixed/software result must be proven; other Android transports remain diagnostic/read-only. |
| Preferred/default audio language | Preferred language plus prefer-authored-default behavior, without overriding an explicit SageTV track command. |
| Subtitle language/forced-only and subtitle style | `Off`, `Forced only`, preferred language, and authored/default selection. Position, size, background, and opacity apply only to text captions/subtitles. Authored DVD SPU and PGS bitmap overlays retain their authored geometry and palette. |
| Player process information | Live audio/video queue, datasource rate/wait, bitrate, A/V correction, decoder, dropped/rendered frames, content FPS, display Hz, transport, and buffering state, with an export action. |
| View mode/aspect controls | Preserve the existing SageTV aspect commands and bounded Source/Fit/Zoom/Stretch behavior. |

Kodi options deliberately not exposed are its local subtitle browser/search,
brightness/contrast/gamma without a controlled shader path, stereoscopic and
orientation controls, desktop display calibration, desktop software post-processing,
noise/sharpness filters, arbitrary codec parameters, decoder filters, and
Android-side deinterlace modes the platform does not reliably control.
Interlace and HDR state remain diagnostic/read-only outside the verified
plugin-owned Fixed/MIM filter stage.
Kodi's speed-based sync-to-display remains experimental because it changes
program speed and conflicts with encoded-audio passthrough. SageTV/STV
continues to own skip intervals and the caption on/off state.

References: [Kodi player/video settings](https://kodi.wiki/view/Settings/Player/Videos),
[Kodi settings definitions](https://github.com/xbmc/xbmc/blob/master/system/settings/settings.xml),
and [Kodi's Android display-mode implementation](https://github.com/xbmc/xbmc/blob/master/xbmc/platform/android/activity/XBMCApp.cpp).

## Result format

Every device or integration run should report:

1. environment, APK version/hash, device/API, server version, and recording;
2. exact configuration and command;
3. startup verdict and whether the case was eligible for measurement;
4. per-operation A/V recovery verdict and time;
5. datasource/server byte and wait evidence;
6. player/decoder/surface/error evidence;
7. likely ownership with confidence and alternatives;
8. files and settings changed;
9. repeatability status;
10. next smallest controlled experiment.

## Validation before delivery

Run, in order:

```bash
./dev.sh test
./dev.sh validate
./dev.sh build
```

Device changes additionally require guarded Dev-only install and launch,
followed by the relevant physical matrix. A build without physical evidence
must say that device gates are pending.
### Unified graphics A/B check

For a stock-server comparison, leave the setting off, reconnect, and capture a
baseline. Then enable **Playback Settings > Use unified HD media-player
graphics (experimental)** and reconnect the same client to the same server.
The debug snapshot reports `unifiedGraphicsSurfaces=true` and the connection
log records the `GFX_YUV_IMAGE_CACHE='UNIFIED'` reply. Disable it and reconnect
to restore the pre-existing handshake.

The equivalent MCP calls are:

```text
dev_set_unified_graphics(enabled=true)
dev_player_state()
dev_set_unified_graphics(enabled=false)
```

The debug APK also accepts the existing `dev_set_player_config` control with
`unified_graphics_surfaces=true|false`. This is a capability setting, so a
currently playing item is not renegotiated in place. Compare the same
MPEG-TS/DVB recording in both sessions and retain the logs; the option is not
intended to change fixed/transcoded playback or replace Media3's clock.

### Native DVD Push buffering check

Do not diagnose a native DVD cadence failure from player position alone. For
main-title playback, compare wall time with both `mediaTimeMs` and
`health_playerPositionMs`, and retain rendered/dropped audio and video counts,
`health_isLoading`, AudioTrack underruns, reconnect counts, and the DVD frame
release histogram.

Compare captured output counters/positions against the matching device-side
`health_capturedMonotonicMs` interval. ADB/MCP can deliver a snapshot seconds
after that capture; including delivery delay creates a false slow-playback
ratio. `mcp_disc_test` retains `hostDeliveryElapsedMs` separately and labels the
older-APK host-clock fallback explicitly. A correct clock ratio alone does not
prove visual telecine/field cadence or successful menu/seek recovery.

For a menu-to-title stall, distinguish an empty buffer from a blocked native
codec lifecycle and from queued-input/no-output. A verified development-app
thread dump reproduced a MediaCodec.flush block during renderer disable on
OMX.MTK MPEG-2. The scoped native-DVD renderer uses Media3's protected codec
release hook before disable and an affected keyframe position reset; it does not replace ordinary-TV rendering or its
clock. See [Media3 renderer lifecycle](https://github.com/androidx/media/blob/release/libraries/exoplayer/src/main/java/androidx/media3/exoplayer/mediacodec/MediaCodecRenderer.java).
The disable-only correction recovered once but failed on repeat. Releasing at
the supported position-reset hook as well passed three real menu/title cycles.
Media3 1.11's video flush-policy methods are final; do not override those methods,
fork the library or use reflection to implement this scoped correction.
Retain real A/V output evidence; buffering or an accepted command is not PASS.

`Settings > Playback Settings > DVD Playback > Native DVD decoder recovery`
controls the scoped native decoder lifecycle/recovery path. Off uses Media3's
original renderer; changes apply at the next DVD start/rebuild. The one-shot
startup restart requires eight queued inputs, no decoder output after four
seconds, additional locally ready samples and a valid real Surface. It never
changes queueing, decoding mode, stream/period, source clock or server position.
It resumes at the next queued key picture, so the unrendered startup prefix may
be skipped; it must not claim exact replay of those consumed inputs.

Debug APKs record one first-input/output metadata pair per codec, without encoded
payload. Distinguish a decoder with no output from an output held by scheduling.
`dev_set_native_dvd_codec_fault` arms one local debug-only output-withholding
experiment; always disarm it in finally. It validates the recovery boundary,
not a real firmware failure's cause. Stock `sage.SageTV.api/apiUI` cannot alter
Android MediaCodec callbacks; stock Core MCP still owns Watch/menu/seek, and the
local debug receiver adds no Core patch, private event or GFX/socket fault.

For DVD seek precision, distinguish requested cursor time from the server's
actual destination NAV/STC. Stock DVD VM Seek interpolates sector count against
elapsed time, so VBR discs can land away from the request. In the 2026-10-06
ALADDIN gate, requesting 698170ms produced STC 31909878/45 = 709108ms; decoded
source anchors near 709166ms agreed with that server destination, not the
request. Do not hide the gap with a fabricated client clock or count a late
GetMediaTime seek-guess/landing echo as an exact-target oracle. Preserve the
key-down cursor intent, fresh FLUSH and decoded-source anchor. See
[stock DVD VM seek](https://github.com/google/sagetv/blob/master/third_party/Ogle/java/sage/dvd/VM.java).

Media3 DVD Push intentionally uses two buffering behaviors:

- normal title playback starts and resumes after rebuffer only after building
  `5,000 ms` of media (with a `12,000 ms` maximum), avoiding a rapid
  READY/BUFFERING loop when stock DVD Push arrives close to authored bitrate;
- an ended reader generation or pending DVD reprepare bypasses that reserve so
  a short menu/navigation cell can drain and the next VM cell can render.

A title gate must include a sustained motion observation and a nonzero seek.
A menu gate must separately prove root-menu rendering, a submenu transition,
and return/re-entry. Never raise the title reserve globally without checking
the authored short-cell fixture, and never restore a zero rebuffer threshold
merely to make menu cells drain.

### SageMC DVD timed-skip timeline checks

Preserve the user's SageMC Default DVD FF/REW profile. Timed SkipForward/
SkipBackwards and rate scanning have different contracts; do not remap keys
to make a test pass. With an advancing native title loaded, run
`scripts/mcp_dvd_timed_skip_test.py --input remote --observe-s 20 --show-info
--pause-resume --output artifacts/active/DVD-003/timed-remote.json` through
the commissioned container and settings-restoring gate wrapper. `--input
public` independently uses the stock-compatible Core MCP public skip API.

Require a fresh FLUSH and sustained decoded audio/video output with
`health_flushed=false`. Draining frames from before a FLUSH are not landing
evidence. Compare source/server clocks in the same final FLUSH epoch using
device capture times, not host RPC delay or the server's initial seek guess.
Review an independent HDMI elapsed-label crop after one ordinary Info key;
do not repeatedly Refresh or keep the OSD alive. Normal auto-hide is not a
frozen label. Pause/resume and STOP/exact-path rewatch are separate controls.
Approximate DVD landing remains accepted, not a frame-exact precision PASS.

On2026-10-07 the current381ae608 candidate on stock175/non-Pro passes actual
remote and public timed skips with advancing clocks/A/V and visible elapsed
labels. This does not establish the original historical failure's root cause
or justify restoring the reverted64-to1024 clock-history experiment. No new
production playback/Core/STV/key patch was needed for this regression check.

### Native DVD scan and jump checks

The DVD arrow preset now uses stock Time Scroll rather than an FF/RW pulse:
Left/Right enters/adjusts the STV cursor, Center commits, Back/Play cancels.
Dedicated FF/RW keeps scanning and deliberately held Up/Down repeats chapters.
Run `scripts/mcp_dvd_cursor_test.py --output artifacts/active/DVD-002/cursor.json`
for cursor/cancel/dedicated-key gates and `scripts/mcp_dvd_held_arrow_test.py
--phase chapters --output artifacts/active/DVD-002/chapters.json` for the chapter
gate. The installed MCP bridge may lack Time Scroll; the explicit
`--client-events` mode of `mcp_dvd_timescroll_test.py` sends existing MiniClient
event 10 through the debug command tool, with no runtime-plugin dependency.
Do not silently switch transports or blindly replay a TS command.

The STV's accepted cursor destination/Core time echo is an expected-target
oracle only. Require a real FLUSH, fresh decoded A/V counters and an independent
source-anchor check. Playback continues while the UI handles TS, so a snapshot
from before key DOWN is not an exact cursor-position oracle. TS intent fields
are not acknowledgement that the STV has processed the command. Current forward
source-anchor precision remains imperfect despite valid cursor/control
interaction. For DVD-002, the user accepts approximate DVD destinations:
functional skipping and resumed A/V are the closure gates, not exact landing.
Retain the observed source-anchor error in diagnostics; do not relabel it as a
precision PASS, fake the clock or relax an independently requested precision
test. Frame-exact HD200 presentation parity is likewise not certified by the
current30fps capture. DVD-003's SageMC timed-skip timeline has separate settled
source/server/visible-label acceptance, completed on the current candidate.

Use `scripts/mcp_dvd_remote_test.py --output artifacts/dvd002/scan.json` through
the commissioned MCP container environment with a native DVD title loaded.
The bounded gate checks every forward/reverse 2x/4x/8x/16x rate, source-time
advance and decoded output, opposite-key decrease, and Play/Pause cancellation.
Decoder counters reset at cell transitions; the harness sums bounded samples
rather than declaring negative frame progress. Selected rate is not measured
speed, and `sageTimelineMs` in the client snapshot is not independent proof of
the STV's visible timeline. Correlate public server state and screen evidence.

Stock DVD VM navigation distances are approximate authored VOBU-table choices:
integer `abs(rate)/3`, clamped 1..14, based on half-second units and six
previews/second. Preview pacing uses actual source distance when available;
normal authored 1x timestamps and A/V remain separate. Independently verify
return to Play at the displayed source position, especially after reverse
scan crosses a cell boundary. Short skip, chapter jump and menu navigation
are separate gates. A short FF/RW burst may approximate a skip but cannot
prove an exact requested-time landing without a server seek operation.
