# OpenSageTV Vibe Android Client tasks

> **Pre-commit task maintenance:** Immediately before every repository commit, move
> completed `[x]` items out of active sections and into
> `## Checklist change ledger`. Preserve IDs, evidence, and context; never
> discard completion history. Active sections contain unchecked work only.

This is the only authoritative task backlog and durable master checklist for
this subproject. Active sections contain unchecked work; completed work remains
checked in `## Checklist change ledger`. Release-relevant evidence is also
recorded in `CHANGELOG.md` and `HANDOFF.md`.
Workspace-wide dependencies and release ordering may also be mirrored in the
parent workspace `task.md`, but Android-only work must remain current here so
the repository can be developed independently of Codex.

Checklist revision: **686** (2026-12-19 UTC)

- [ ] **RELEASE-118 - qualify and publish Android 0.5.118.** The candidate
  negotiates 500 ms HLS segments and a confirmed completed-file 30-second
  reserve only with a capable MIM provider. Run affected JVM/source/APK checks
  and actual Non-Pro HLS playback/seek/buffer validation, preserving existing
  settings. Publish only after exact-head CI and independent APK checksum;
  skipped physical iPhone/Safari applies to Web, not this Android gate.

PUBLISH-002 (Web owner) prepares the tested0.5.117 release. Pre-publication
validation reconciles stale source assertions with cached capability lookup,
configurable buffer targets and extended safe task allowlists; selected-server
test controls use the enrolled alias rather than a literal LAN address.
Scheduling inventory now includes ContinuousPushClient. No APK playback code
changes or renewed STOCK-016/017 WSL qualification are implied. Both orders
reviewed682; prior scoped physical evidence remains unchanged.

TRANSPORT-045 is scoped complete2026-12-09; see artifacts/results/TRANSPORT-045/RESULT.md
and parent STOCK-015 for exact acceptance, builds, final preservation and limits.

TRANSPORT-044 is scoped complete2026-12-08: see artifacts/results/TRANSPORT-044/RESULT.md
and parent STOCK-013 for installed builds, actual affected consumer/output
proof and final preservation. Explicit unsupported/unexplained observations
remain non-PASS; no other-card/platform, Pro or publication inference.

TRANSPORT-043 is scoped complete on Non-Pro1259: full Media3/legacy HLS/Push,
focused GSY delegates, native rates, captions/HDMI, final portable-package smoke
and site-Off pass.213 preferences, stock/settings/ownership and power restore.
See its ledger/result; unsupported GPU paths remain explicit. No Pro/publication.

TRANSPORT-042 is scoped complete: eight Non-Pro native AMF HLS/Push rows,
real slow-link recovery/site-Off and final stock/settings/ownership proof pass.
Existing1255 suffices; see its ledger/result for exact scope and limitations.

TRANSPORT-040/041 are scoped complete. RX5500 native first and WSL recorded/
growing consumers, final1255 caption handoffs on all four delegates, scaled
growing/HDMI and213141Z stock/settings/ownership preservation pass. Unsupported
GPU/API paths and unresolved host/driver observations remain explicit in results.
No executable row remains in this batch; no Pro update or publication.

TRANSPORT-039 is scoped complete; its ledger/results retain actual native185
GPU/Non-Pro/delegate/ordinary-route/audio/EOF/fallback and real tuner3 growing
qualification.213 settings/power restore; final stock36/engines/setup/idle and
owned-task release verify. Driver and older-browser limitations remain explicit.
No Pro update, repeated completed matrix, WSL inference or publication.

TRANSPORT-036 requested Windows scope is complete in its ledger/results:
actual optional NVENC HLS/stock Push, original214 preferences and independent
server restoration. No new APK, Pro update or unrelated matrix is queued.

TRANSPORT-035 is scoped complete: exact installed1246 preserves the owned HLS
epoch origin in both Exo implementations. Actual automatic handoff/forward/back
seeks, captions/A-V and214 preferences/power restoration pass on Non-Pro226.
See its ledger/result; the parent Windows commissioning continues separately.

TRANSPORT-034 is scoped complete:1244 fixes both owned-HLS loaders' temporary
outage exhaustion, with actual Non-Pro HLS/Push concurrent owners/rates/A-V
and affected seeks/restoration passing. Final1245/08ae505e replaces the API24
interface reference, repeating both HLS/package/restoration gates. See results.

TRANSPORT-033 is scoped complete: actual Non-Pro HLS/Transcoded Push NVENC
down/up retains encoder PID/startTicks, A/V/captions/seeks and restored settings.
Final installed1243 exact APK verified; see ledger/results for distinct runs.

TRANSPORT-032 is scoped complete in the ledger. No selectable NVIDIA/filter
qualification row remains executable in this batch. Historical native-driver
and timing outliers retain their exact limitations; future field evidence or
other hardware is not silently promoted to PASS.

## Shared buffer settings

TRANSPORT-030 is scoped complete on Non-Pro1231/fb98b95f and stock232 shared
provider063925/JAR39f7299c: Media3 actually confirms seven automatic steps to8000;
legacy Exo confirms three past the old cap. Both pass A/V/pause/42s seek and
settings/power restoration. Actual2Mbps shaped delivery retains1000 through
seek and recovers1250 after capacity restoration. See its compact result;
no physical WAN/Pro175 or inherited browser/all-vendor certification.

SETTINGS-006 is scoped complete: shared profile/startup/target controls and
30s/Auto/Unified On defaults preserve saved choices. Local/unit/compile/UI
and actual Non-Pro1231 Push/Pull/explicit3-segment responsive HLS startup,
six ordered seeks, pause/resume/advancing A/V/settings/power pass. Existing
legacy adaptive HLS qualifies the second load-control family; GSY delegates
share compiled policy, not a new separate device matrix. DVD/IJK retain their
buffers and source/provider/RAM limits remain. See its compact result.

## Current reported playback regressions — Non-Pro only

AUDIO-008/009 field follow-up is scoped complete in the ledger. Final129 is
installed only on Non-Pro; native/owned source state, actual1000/440Hz output,
seek/source-reset, disabled-hook fallback and normal Copy EOF pass. Exact scope,
per-build identities and earlier false gates: artifacts/results/AUDIO-009/FIELD_FOLLOWUP.md.
Pro124/stock175 deployment is unchanged; optional source-menu plugins/hooks
are not silently enabled there. Sampled NBC ES data is itself silent, not proof
that all language sources work. Independent028 below still needs field evidence.

- [ ] **TRANSPORT-028 - Live-to-recording Transcoded Push handoff.**
  Reproduce first recording failing after live while a second recording plays;
  fix source/producer/profile ownership using the stock protocol, and verify
  repeated live→recorded→recorded transitions, A/V, clocks and cleanup.
  Current1222 fixed and adaptive250–4000 Non-Pro sequences pass. Two adaptive
  rounds/four first-request recording transitions have fresh FLUSH, independent
  QSV producer epochs, actual A/V advancement and live/recorded HDMI evidence;
  original settings/power/site restore. The reported field failure is not
  reproduced on this build, so its historical cause is not claimed fixed.
  Remaining item is new failure evidence/field confirmation, not another blind
  replay of passing Non-Pro rounds. See artifacts/results/TRANSPORT-028/.

Playback qualification remains Non-Pro; the subsequent user request authorizes
Pro APK deployment only, now recorded in AUDIO-009's ledger. The scoped
audio/source/graph and shared buffer batch is complete in the ledger. Remaining
028 work requires new field evidence. Web startup/seek follow-up WEB-142 is
independently qualified, not an inherited Android PASS.

## Other-path startup and seek comparison

TRANSPORT-027 is scoped complete in the ledger/results.1219 removes redundant
Pull/SMB growth probing from matching stock metadata. All affected Exo/GSY and
other-path comparison rows retain their exact clocks/transport/limitations;
an unlocalized Direct409 reservation observation is not claimed fixed. No Pro,
server/plugin mutation or external GPU promotion.

## Transcoded startup and persistent-seek investigation

TRANSPORT-024/025/026 are scoped complete in the ledger/results. Non-Pro1217
exact startup/seek callbacks and external keyframe/GPU experiments are tested,
including four actual hardware output consumers. These are NOT an installed
persistent route: production custody/profile/consumer transitions remain
unqualified. A non-repeated CPU/QSV comparison exit remains an unproven
observation in native003, not a corrected defect or silently passing run.

TRANSPORT-021/022 are qualified to the Non-Pro/stock232 scope in their ledger
and compact results. TRANSPORT-023/MIM-SEEK-002 external readiness study is
complete with production NO_GO: CPU-filtered worker is slower than the current
full-GPU path and lacks production policy/custody/consumer qualification.
No persistent route was enabled or claimed PASS. Preserve those limitations;
conditional integration was not an instruction to bypass failed readiness.

TRANSPORT-017/018/019/020 are scoped complete in the ledger. Exact results:
artifacts/results/TRANSPORT-017/RESULT.md and QUALIFICATION.json. The external
persistent-seek experiment ends with an explicit production NO_GO, not a shipped
persistent transport. Preserve the recorded startup variability and platform
limits; no Pro/publication or unrelated matrix is implied.

## Remote/VPN startup and seek parity - authorized Non-Pro work

Selected-only audio AUDIO-007/provider AUDIO-SELECT-001 and Web WEB-140 are
ledger-complete to their recorded scopes. Preserve their consumer evidence;
independent transport/remote/cache acceptance below is not automatically PASS.

User2026-12-01 explicitly starts all Android tasks and requests missing Web
parity plus full affected Non-Pro qualification. This supersedes the earlier
task-only holds for TRANSPORT-007 through012. Preserve independent physical
device/remote/field prerequisites; do not inherit Web PASS or publish releases.


## Native continuous web transport - authorized Non-Pro work



TRANSPORT-014/PUSH-START-001/MIM-PUSH-START-001 are scoped complete in the
ledger/results: actual Media3 and legacy Push start1000, retain250 on seek,
recover300 and reset1000 on source change. SDK receipts verify applied rates;
the initial secondary-output option-placement defect is corrected, not hidden
by planned-rate status. Remaining native refusal/current-build matrix stays open.

User2026-12-01 explicitly authorizes starting the three previously held tasks.
Existing playback/defaults stay unchanged unless a qualified opt-in is selected.




## Shared startup and seek findings

TRANSPORT-006 is ledger-complete to the applicability/source-review scope.
Every F01-F08 has a separate Web/Android disposition; shared wins are already
qualified in TRANSPORT-002/003/005, new MSE/WS details are browser-specific,
and no unsafe probe/reserve/default change is justified by the comparison.
No Android binary/device or Pro change; see results/TRANSPORT-006/RESULT.md.

## Full-GPU Transcoded Push and bitrate graph

TRANSPORT-005 affected implementation/Non-Pro gates and requested Pro1197
installation are complete in the ledger and artifacts/results/TRANSPORT-005.
Three Push GPU/caption/seek rows plus HLS control pass; stock20 unchanged.
All211 Non-Pro preferences/power/CC restored. Pro exact APK/16 natives and
advancing175 playback verify, but its270-entry settings checksum changed during
overlapping activity: full preservation is unqualified, not proven loss/PASS.
Keep minimal original comparison active; do not restore old232 playback or
overwrite current settings. No publication or unrelated matrix claim.

## Requested Pro deployment — complete

TRANSPORT-004 installs exact qualified1195/61c02d21 on Pro29/AFTKRT, preserving
270 existing settings,16 natives and original power policy. Startup foreground
passes; app left disconnected at startup, as before. No transport selection,
server control, new playback matrix or publication. See compact result/ledger.

## Continuous Transcoded Push — scoped completion

TRANSPORT-003 is ledger-complete to the requested Non-Pro/stock232 scope.
1195/61c02d21 passes six affected rows, current-generation Push seeks606–1097ms
from FLUSH to fresh rendered frame, same-process QSV output changes, captions,
HDMI and disabled-provider fixed-rate fallback.211prefs/16natives/sitefalse/
power restore;20 protected stock files unchanged. See artifacts/results/
TRANSPORT-003/RESULT.md and VALIDATION.json. Qualified optional control is Linux
H.264 QSV completed-file only; no all-vendor/live/WAN/Windows/Pro claim or
publication. Generic MCP installation is qualified in MCP-PLUGIN-INSTALL-001.

## Transcoded startup and skip latency — scoped completion

TRANSPORT-002 is ledger-complete to the requested Non-Pro/stock232 affected
scope.1190/d6f93cc7 is installed with211 preferences and16 natives preserved.
Both Exo families pass actual-frame buffered HLS seeks199–275ms, pause/resume,
4000kbps warmup protection and continuous Push. Eight-second HTTP timeout was
our retired external test proxy; same-APK before/after proves its removal.
No Pro/server/Core change or publication. See artifacts/results/TRANSPORT-002/
RESULT.md for measured vs verifier timing, delegates, raw Teletext fallback,
continuous-Push control limits and recoverable raw retirement.

## Continuous Push and HLS seek correction — scoped completion

TRANSPORT-001 and HLS-008 are ledger-complete to Non-Pro/stock232 affected scope.
Final1184/22c26f2a adds independent experimental continuous Transcoded Push,
qualifies actual VAAPI/MPEG-TS/basic Push/45.169s reserve/stock-owned seeks and
fixes pending HLS backward-Comskip marker plus seek-warmup adaptive pressure.
At that initial milestone runtime bitrate changes were unavailable; the scoped
TRANSPORT-003 completion above now qualifies exact-generation QSV control. Existing HLS control
and the per-load two-handoff budget remain unchanged. Initial HLS start latency
is a retained unproven performance observation, not a fabricated fix.
See artifacts/results/TRANSPORT-001/RESULT.md and HLS-008/RESULT.md.
Pro was approved/installed/resumed with270preferences preserved, then the user
changed/stopped it. Latest direction: use only Non-Pro; do not resume Pro again.

## Automatic freeze evidence

DIAG-016/VCE-025 is ledger-complete: actual paired server evidence enabled on
stock175 with Pro1172/b4436623, manager Extension31/MCP24,26 protected hashes
unchanged. Paired metadata/logs/pusher/metrics/checksums/privacy/duplicate and
six upload/off/retry/A-V rows pass. See artifacts/results/DIAG-016/RESULT.md.

Earlier DIAG-015 is ledger-complete: development117/code2101171/fd22e27b qualified
on Pro29 with automatic uploads, Push capture and file logging enabled.
Six actual upload/off/retry/A/V rows and stored ZIP bounds/checksums/dedup pass
against manager Extension30 on stock175. See artifacts/results/DIAG-015/RESULT.md.
At that stage only client evidence was transferred; DIAG-016 adds the paired
server evidence above.1172/Extension31 supersede those installed versions.

STALL-003 is ledger-complete: development116/bfae25f6 installed and physically
probed on Pro29/stock175, with user settings preserved. The separately approved
MCP manager upgrade/restart adds optional server correlation, never a playback
dependency. See artifacts/results/STALL-003/RESULT.md. Parent STALL-001 remains
open: these gates do not establish or fix the original delivery-gap cause.

## HLS refill and statistics layout

HLS-007 is ledger-complete to affected Non-Pro/Linux scope. Final115/e8f7ec12
passes four HLS delegates/refill/seek/pause/remote FF and statistics, preserving
all210original preference keys/configuration and stock20. See owning compact
RESULT/VALIDATION. Earlier isolated actual drain remains unproven, with minimum
active evidence retained; it is not a fixed-bug or all-platform claim.

## Pro deployment complete

HLS-006's requested Pro deployment is complete at ledger540. Exact installed
bytes, all263 preferences and foreground startup pass. This is not a Pro playback
matrix or proof of the original GFX incident's correction; retain PRO_INCIDENT.md.

## Hardware encoder selection

SETTINGS-005 is complete to the available Non-Pro/Linux affected scope. See
its ledger and artifacts/results/SETTINGS-005 for evidence and platform limits.


## Fixed regression and inline headings — complete

FIXED-001 / SETTINGS-004 are complete to the Non-Pro25/stock232 affected scope.
Final115/92df378a passes18processing/delegate routes, actual QSV/software
controls, explicit failure/compatibility and inline/HLS session-default gates.
See artifacts/results/FIXED-001/RESULT.md and VALIDATION.json. Stock20 and
all210preferences/power/CC are preserved; no Pro/Windows/publication claim.

## Transcoding settings qualification

SETTINGS-003 / DIAG-014 are complete to the affected development scope in the
ledger and artifacts/results/SETTINGS-003/RESULT.md. Final115/05697001 is on
Non-Pro25; shared main/runtime/persistence/reset, actual software/QSV output,
HEVC motion/status/export and native-Pull clearing pass with203preferences
restored. Stock232/Core/INI/engines remain unchanged. Two non-repeatable
observations retain minimal evidence and are not claimed fixed: initial provider
startup502 and a brief HEVC repeated frame. No publication/all-device claim.
Per-client original-stock routing remains explicitly deferred MIM-STOCK-001;
preserve legacy clients and explain non-TS/Source-audio transport limitations.

## Settings reorganization

SETTINGS-001/002 are complete in the ledger. Their prior115/22763ef7 candidate
passed on Non-Pro25; all189 original preferences and power restored. Shared main and
playback controls, gear hub, session/default isolation, reset and affected
stock232 Pull/HLS gates pass. No publication; preserve unrelated matrices.

## Current buffer-driven adaptation — HLS-005

HLS-005's available Non-Pro/stock232 HLS scope is ledger-complete. All four
supported delegates pass actual automatic down/up/seek/pause/resume and full
restoration on the unchanged APK. Direct Auto uses VAAPI handoffs, not Android
QSV in-place qualification. Preserve the documented non-repeatable GSY startup
outlier; no speculative playback change or new physical WAN/Windows claim.

## Current reported Push recovery

ISSUE-004's bounded recovery repair and exact Non-Pro qualification are
complete in the ledger. The original ONN Pro audio-timestamp trigger remains
unproven; GitHub issue4 stays open and the original ZIP is retained. See
artifacts/results/ISSUE-004/RESULT.md; no publication or unrelated matrix.

## Current Windows consumer dependency

HLS-004 is complete in the ledger. Windows Non-Pro affected playback and
caption-reservation gates pass; all136 original preferences and the awake
lease are restored. Parent MIM-WIN-001 retains the Windows Web consumer and
final server restoration, not another Android matrix.

## Current shared runtime bitrate control

HLS-003 and the newly authorized HLS-001/002 physical scope are complete for
Non-Pro25/stock232; see their ledger entries and compact results. Linux-QSV
eligible profile only. Publication and unrelated field/platform tasks remain
separate; no repeated completed matrix is required.

## Approved shared playback-experience work

- [ ] **EXPERIENCE-002 - Network-aware Fixed quality.** Depends on004/001 and
  shared WEB-052 policy. Default-off adaptation/recommendation for supported
  MIM-owned transcodes only; preserve Push/Pull, Copy, settings, captions and
  pause/position. Require sustained measured delivery limitation, hysteresis,
  cooldown, bounded changes and missing-provider fallback. Test affected modes
  and Non-Pro/stock232; no blanket device matrix replay.
  **Current500:** implementation and recorded Non-Pro/Linux affected measured
  down/up, failure/supersession/fallback/settled-caption/seek/pause gates are
  complete. Shared003 previews/005 applicability and Web measured-browser
  prerequisites are also complete. Remaining is distinct physical remote/WAN
  acceptance, not another provider/backend replay. Dynamic resolution and
  unknown/growing-writer adaptation are explicitly unavailable, not certified.
  The revision-by-revision paragraphs below preserve historical findings;
  their earlier 'remaining' wording is superseded by this current checkpoint.
  Latest user2026-11-15 allows a temporary second producer for an owner-managed
  handoff, superseding strict stop-before-start. No permanent rendition ladder
  or bandwidth-test encodes. Negotiate optional prepare/presented-commit/abort,
  preserve old on failure/timeout, cancel superseded source/seek/STOP and apply
  capacity limits. Evaluate existing Placeshifter live bitrate control only
  with actual output proof. Current installed shared revision1 is
  downshift-only; two-way ramp-up needs sustained-headroom/ceiling/budget gates,
  not an unsupported claim of seamless adaptive playback.
  Installed115 APK82ceb4ef + manager21/stock232 pass bounded completed-file
  manual reduction6000->4200 on exact Non-Pro25 in Media3/legacy/both GSY
  delegates: actual new-renderer ACK, independently correct burned content,
  readable captions, retained quality on42s seek and pause/resume. Client
  ahead-preroll corrects real-time readiness; provider public writer truth
  corrects stale active hint unavailable to reliable client-only classification.
 136prefs/captions/power restored; stock20/INI/engines unchanged. Compact
  results/EXPERIENCE-002/PROGRESS.md. Real/unknown writers safely refuse new
  adaptive handoff pending qualification. Remaining actual failure/supersession,
  missing/old/off/Copy fallback and measured-WAN/default-off policy gates,
  two-way shared quality and affected-only rows. No Web/MCP dependency.
  Revision479 candidate adds negotiated saved Fixed initial bitrate/immutable
  session ceiling, optional manual/automatic25%-bounded recovery and fresh
  reserve from existing backend callbacks. Ten spaced headroom samples and
  15s reserve gate automatic increases. Provider22 independently enforces the
  ceiling/step/cooldown/budget and exact-PID execution attribution. Local tests
  run; normal-manager installation, affected physical two-way/failure/network
  acceptance continue. Do not count source implementation as device approval.
  Revision480: provider22 now manager-loaded and passes11 API rows plus
  independent exact-wrapper/child VAAPI decode/filter/encode overlap witness.
  Androida6486a64 proves saved4000 initial/2800 actual frame/seek/pause, but
  recovery remains refused: focused actual first-frame state proves stale
  health_seekPending=true. Client-only generation-fenced replacement-frame
  correction now precedes remaining two-way/network/failure acceptance.
  Revision481: installed8609b66c actual Media3 post-seek44.132s/current frames
  now has seekPending=false; downshift/seek/pause still pass. Recovery then
  reaches preparation but one publication GET times out. Client retries only
  that idempotent read within the original20s deadline; persistent failure
  retains original without replaying prepare/seek or allocating more producers.
  42focused JVM tests pass. Direct's real-time1.122s measured reserve cannot
  use Web's15s requirement; candidate policy uses fresh1s publication reserve,
  ten spaced headroom samples and unchanged cooldown/budget. Rebuild/device/
  shaped-network/affected backend/fallback checks continue; parent remains open.
  Revision482: installed8fc2829d candidate has known-length HLS completion
  handling (HLS can finish without read(-1)) and closed observation counters;
  45JVM/39MCP tests pass. Prior real reverse-shaper203108Z proves limited bytes
  but no automatic action; current-build correction remains under physical
  qualification. Use existing Python only in verified232 network namespace,
  restore optional port/prefs/CC/power and retire listener. Do not load missing
  host tc modules, alter network policy or rely on FireOS's ignored global
  proxy. All20stock files verified unchanged; no parent completion claim.
  Revision483: real8fc run now observes7samples/~2420kbps but low=0 while
  continuously buffering. A bounded live snapshot confirms playbackState2;
  the10s timestamp aged out despite buffering continuing. CLIENT source now
  retains current buffering state and prepares at current position if genuinely
  stalled, rather than requiring an unreachable five-second future clock.
  Moving playback retains ahead preroll; current frame still gates commit.
 46focused JVM/58backend/6quality checks pass; normal build/physical retest
  continues. Actor listener retired/qdisc unchanged/stock20 verified and all
  user settings restored on failure. No Core/provider workaround or new poll.
  Revision484: c71 real210408Z still loses evidence when a slow transfer closes
  at READY and gaps exceed10s. Transfer-scoped transition stamps now retain the
  actual buffering interval; low history allows30s, healthy up stays10s.
  Current-position warmup follows sustained measured limitation, not a single
  instantaneous callback.50JVM/58backend/6quality pass; normal build and exact
  Non-Pro25/stock232 constrained-network retest continue. Parent stays OPEN.
  Revision485: installed7b3 actual213019Z measured4000->1500 rendered commit
  and advancing A/V PASS. Network restores at rendered commit, not an arbitrary
  two-second resume check. Public42s acceptance precedes decoder output; the
  gate now requires actual seek frames/pending completion before proceeding.
  Client seek previously reset adaptive cooldown/budget unlike the provider;
  seekSource retains both for verified same-source lineage.52JVM/6quality PASS,
  normal build and measured recovery/failure qualification continue. Parent OPEN.
  Revision486: c90 installed,52JVM/58backend/6quality/39MCP checks PASS.213454Z
  prior7b3 passes actual seek/pause; apparent recovery stall traced to test
  delivery. Same fixture/no intermediate polling: HTTP1.0 reverse3465ms/14713ms,
  native13537ms/14763ms. Corrected known-length HTTP1.1 reuse gives reverse
 13583ms/14921ms with20stock hashes/complete cleanup. Keep production safety
  thresholds; full constrained down/up rerun now uses validated forwarder.
  Revision487: c90 actual215855Z Media3 full measured down/up PASS:
 4000->1800->2250, actual frame commits, stock42s output/seekPendingfalse,
  pause/resume and readable98/98.5/99s captions at burned99.433s.66TS bodies/
 52,932,748bytes,20protected hashes unchanged,136prefs/CC/power restored,
  final1794780169087ms UTC0activity/0Direct. Legacy network now runs separately;
  remaining delegate/failure/supersession/fallback/parent gates stay OPEN.
  Revision488:220349Z legacy measured4000->2000->2500 functional rows PASS;
  first-frame caption screenshot is not settled-display proof.221218Z GSY/
  Media3 and221916Z GSY/legacy manual4000->2800->3500, actual seek/pause/recovery
  and production diagnostic traces PASS. Same generation,42s then5s requested/
  accepted/prepared; exact displayed/UI timestamps correctly remain null.
  Settled GSY/legacy caption22s at burned23.957s is readable; GSY/Media3 early
  capture needs a settled follow-up.222354Z prepare503 retains original4000
  actual advancing A/V,1producer; full cleanup/stock20 PASS. Candidate-render
  failure, superseding seek/STOP, optional capability/native/Copy checks now
  run with bounded external faults, never fake frame ACK/Core changes.
  Revision490: prepare503 and exact candidate-media503 retain/restore actual
  original playback in both HTTP families. Pending two-producer seek42s and
  STOP cancel the candidate without late resurrection. Old quality API,
  missing capability API, Fixed-Off and actual active_copy all retain native
  playback/seek/pause; missing API is NOT whole-plugin-uninstall proof.
  Native basic Fixed is verified using existing MCP server-file-relative
  clock/new FLUSH/recovered A/V, not a false decoder-relative42s comparison.
  Copy uses actual client file time.136prefs/CC/power restore and final zero
  activity/Direct; reverse fault actors retire and20stock hashes verify.
  Settled GSY/Media3 and legacy500ms-caption captures remain in progress.
  Revision491: settled fast-caption follow-ups230959Z GSY/Media3 and231349Z
  legacy PASS after actual4000->2800->3500/42s and5s seeks/pause, readable
 24/24.5 and23.5/24/24.5s cues at burn25.092/25.058s. Manager23 duration-cache
  update passes API and affected metadata/seek/content/caption rows without
  replaying completed network matrix. Remaining: physical phone/WAN/shared
  preview and explicitly unavailable growing-writer adaptation boundaries;
  do not call bitrate-only handoff automatic resolution adaptation.

## Stable checklist rules

- Every task has a permanent ID. Status updates change only `[ ]` to `[x]`;
  immediately before commit, checked items move to the change ledger.
- Completed tasks are never silently removed. They remain checked in the
  change ledger. A user-requested removal is retained there with its former ID
  and reason.
- New findings are appended with a new ID under the appropriate phase; they do
  not silently replace an existing task.
- Reordering keeps the same ID and is recorded in the change ledger.
- Every status/add/remove/reorder change updates the revision and ledger below.
- Status reports reproduce this file rather than reconstructing a new list from
  chat history.

Before playback work, read `docs/PLAYBACK_DIAGNOSTICS.md`. Do not use historical
version checklists as current instructions.

Tasks are ordered by executability. Work that can be completed with the current
unified container, test server, generated fixtures, and commissioned non-Pro
Fire TV (`192.168.10.25:5555`, AFTMM/API 25) comes first. Tasks needing another
device, fixture, credential, signing decision, or external account are grouped
separately and must not block available work.

## Suggested execution order (avoid repeated matrices)

TRANSPORT-045 and parent native/WSL172 RTX2060 batch are scoped complete.
Supported recorded/growing/rate/delegate/audio consumers, final stock/settings/
tuner/exclusive-owner checks and owned cleanup pass. Preserve D3D12/VAAPI
failures and unexplained observations; no executable row remains in this batch.
Review independent deferred/field/publication prerequisites only when their
required input is available. Do not replay completed unrelated matrices.

TRANSPORT-044 and parent native225 batch are scoped complete, including actual
native-rate output, affected Non-Pro consumers, corrected growing content seeks
and final restoration. No executable gate remains in this batch. Preserve
explicit unsupported/unexplained observations; do not replay completed Windows/
Intel/NVIDIA or unchanged-source player matrices. No Pro or publication change.

TRANSPORT-043 and parent WSL002 are scoped complete, including final portable
package, browser/native output and restoration. No executable gate remains in
this batch. Preserve explicit driver/platform limits; do not replay native042,
Intel/NVIDIA or the unchanged-source player matrix. Independent deferred/field
and publication prerequisites below retain their own scope/input requirements.

GFX-003 and TRANSPORT-039/native185 qualification are scoped complete on1251:
recorded/delegate/audio/EOF/fallback plus approved real tuner3 growing capture,
12 ordered Android seeks, affected Chrome/WebKit and final stock/setup/tuner/
zero-owner/power-task restoration. No executable gate remains in this batch.
Preserve both Intel adapters' separate native API evidence and explicit driver/
older-browser limitations; no repeated matrices, Pro/publication or WSL inference.

FIXED-AAC-001 and owning FFMPEG-FALLBACK-001, TRANSPORT-038 WSL restoration,
TRANSPORT-037 native acceptance and WEB-161 changed-browser checks are scoped
complete. Preserve separate native/WSL results and final native-disabled/
WSL-active deployment. Next work is only independently open field/platform/
publication scope below; no Pro update or replay of completed matrices.

TRANSPORT-031 is scoped complete. No executable Android row remains in the
authorized225 commissioning batch; retain independent028 field and deferred
platform/publication requirements without repeating healthy matrices.

Current621: AUDIO-009 and AUDIO-008/PUSH-AUDIO-002/VCE-028/MCP-AUDIO-002 are
scoped complete on Non-Pro/stock232, including final129 Copy/normal EOF and
independent restoration. No executable gate remains in this audio batch.
Do not repeat unrelated matrices. Earlier WEB-142/143, audio fixture dependencies, DIAG-018 and TRANSPORT-029/
ADAPT-005 requested scopes are complete, including final124 Copy/encoded control;
TRANSPORT-028's current rounds pass but original field failure needs new evidence.
User-requested Pro124 update/launch is complete, not a Pro playback matrix; no unrelated
matrix repeat or inherited browser PASS. DIAG-018's requested ACT/AVG/PEAK Web
counterpart WEB-143 and native DIAG-018 both pass independently; do not repeat
completed browser or native rows.

TRANSPORT-027 is scoped complete; remove it from executable priorities. Preserve
its comparison, impacted-only1219 SMB/Pull qualification and unknown reservation
observation. No repeated unrelated matrix or external GPU promotion.

**Authorized2026-12-01: Non-Pro implementation and affected physical gates.**

The requested007-026 batch is scoped complete, including affected Non-Pro
consumer gates. No current-batch executable gate remains. Preserve the external
worker's unqualified production integration and unproven comparison exit;
do not promote them to production PASS or replay unrelated matrices.
Independent field/device/account rows remain. No Pro/publication/Core authority.

Keep implementation/focused gates before the final affected Non-Pro matrix.
Independent field/device/account prerequisites remain honest pending rows.

WEB-136/137 and TRANSPORT-006 applicability review are complete to their scoped
results. Preserve TRANSPORT-002/003/005 device evidence; no new Android runtime
change or repeated broad matrix is justified by browser-only IO findings.

SETTINGS-005 is complete to available Non-Pro/Linux affected scope; preserve
its encoder/seek/negative/default/HDMI evidence and unrelated completed matrices.

FIXED-002 is ledger-complete to requested Non-Pro/Linux affected scope:
11routes/33reported-source seeks and remote FF, with HDMI/settings/stock guards.
Do not replay unrelated matrices or weaken explicit transcode-failure handling.

Current Fixed-route/inline-menu qualification is complete. Preserve its18route
and focused failure/compatibility/HLS evidence; do not replay qualified rows.
Original stock-engine routing, independent platform/vendor work and publication
remain separate from the completed affected Linux/Non-Pro scope.
SETTINGS-003 / DIAG-014 affected development scope is complete; do not replay
their passing controls/output/status gates. Preserve the documented unproven
observations and completed unrelated matrices; publication remains separate.
Per-client stock routing MIM-STOCK-001 is explicitly deferred; preserving the
legacy launcher is not an executable current-batch prerequisite.
Shared startup/playback settings acceptance is complete. Preserve its evidence
and unrelated playback matrices; independent authorized work remains below.

Current518: HLS-005 available Non-Pro/stock232 acceptance is complete; no
automatic down/up device replay is a next step. Shared ADAPT-001 / WEB-127
continue only their remaining browser rows. Preserve completed HLS/Push and
new automatic evidence, with no bandwidth prerequisite or broad matrix replay.

Current514: ISSUE-004's bounded recovery, cached-seek/clock/paused gates and
Non-Pro qualification are complete; remove it from both orders. Original
field-trigger confirmation is separate, not a new repeat matrix or release.

Current512: HLS-004's focused race/build and Windows Non-Pro acceptance are
complete, settings restored. Remove it from both orders; MIM-WIN-001's Web
consumer/final server checks continue independently. Keep completed Linux
scopes and publication hold intact.

Current510: HLS-001/002/003 available Non-Pro25/stock232 qualification complete:
four supported responsive-HLS/handoff/in-place delegates, two automatic
controlled-delivery down/up rows, Media3 EOF, captions/seek/pause and optional
missing/old-provider fallback pass. Final APK291eee40 installed; original
Auto/sitefalse and client settings/power restored. Shared settings test/Web
Chrome/WebKit QSV output/GPU/PID proof and affected local/package gates pass.
No unrelated matrix replay or publication. EXPERIENCE-002 physical WAN and
independent platform/vendor/backlog scopes below are not inferred complete.

Current500:003 source previews and005 applicability audit are complete to
recorded Non-Pro/Linux scope and moved into the ledger. Actual Direct first
segments independently decode/full VAAPI GPU at2219/2437ms; Web-specific QSV
options are not blindly ported. Web050..055 affected browser batch now passes,
including actual measured down/up/six negatives and17-row DVD/settled subtitle
timing in Chrome/WebKit on manager042532. Android115/8f runtime is unchanged.
Next is user-owned iPhone HDMI acceptance, then distinct002 physical remote
acceptance and independently authorized historical follow-ups. Keep optional
Extension/native fallback and stock Core. Do not replay completed shared
provider, network, quality-seek, backend or device matrices. Web owns browser
controls; shared services remain in FFmpeg/MIM/Extension, not a Web dependency.

STOCKSTATE-001/STOCKDVD-003 Linux integration and exact restoration COMPLETE.
Affected preflight passes; publication is separate and has not occurred.
Windows stays deferred. Continue only independently authorized follow-ups below;
do not replay completed Linux playback gates or unrelated matrices.

This ordering supplements the task sections below; it does not move, rename,
duplicate, or replace their stable tasks or acceptance criteria. Review this
section whenever a task is added, completed, removed, deferred, unblocked, or
changes dependencies. Change it only when the dependency graph or matrix timing
actually changes.

Order reviewed against checklist revision **686** (2026-12-19 UTC).
BUFFER-WINDOW-001 is active for Transcoded Push. Its first source/protocol
feasibility gate found no safe client-only pre-landing range in Basic Fixed;
select a stock-compatible delivery/clock design before implementation or
affected physical gates. This focused work precedes a broad matrix and is
independent of EXT-019's IJK packet-cache investigation. Other order is unchanged.
TRANSPORT-040/041 and STOCK-012 are scoped complete: native-first and WSL
supported consumer matrices, final1255 four-delegate caption handoffs, actual
scaled-growing/HDMI, stock/settings/ownership verification and temporary-resource
restoration pass. Combined timings retain exact vendor/platform/clock boundaries.
No current-batch gate remains; independent field/deferred work is not PASS.
TRANSPORT-039 and native185 parent qualification are scoped complete after
real growing HLS/Push/HTTP/WS,12 ordered seeks and final restoration. No
current-batch device gate remains; preserve unsupported GPU/network results.
FIXED-AAC-001 / TRANSPORT-037 / TRANSPORT-038 and parent STOCK-011 are
scoped complete with final native/WSL acceptance and restoration. No
current-batch executable gate remains; driver/hardware limits are explicit.
TRANSPORT-035/036 and parent STOCK-010 scopes, storage/guide and final
restoration are complete. Independent field/platform/publication prerequisites
remain distinct. An unclassified earlier forced-stop HLS startup observation
is retained honestly in036, not a proven fix or a reason to rerun every matrix.
034's compatibility-only1245 build/both HLS/package/restoration checks pass;
prior1244 behavioral/load/concurrent evidence retains its exact scope.
Extended MIM/provider003, Web158/Android034 are scoped complete; final
restoration/stock/idle and corrected-raw retirement pass. No current-batch
executable gate remains; keep independent field/hardware/publication limits.
TRANSPORT-033 native/provider and actual Non-Pro gates/restoration are complete.
The
selectable NVIDIA/filter batch is scoped complete, including1242's two GSY
physical repeats and final stock/prefs/power audit. Earlier1241's degraded
capture remains false, not overwritten by the new affected qualification.
No replay of completed matrices, Pro install or publication is queued by this
request. Independent field/deferred platform/account work below stays separate.
prior transport coverage stays scoped complete. The field
audio follow-up is scoped complete, not the next gate. Earlier WEB-142/143,
AUDIO-008/009 dependencies, DIAG-018 and029/ADAPT-005 are scoped complete.
No executable gate remains in the prior audio batch;028 field evidence remains
distinct. SETTINGS-006 and TRANSPORT-030 are scoped qualified, not next work.
No current Android buffer/ramp gate remains; Web150 has independent HTTP checks.
AUDIO-007
and its shared provider/Web dependencies are scoped complete; cache/feedback
and final constrained-link/transport qualification remain independent work.
TRANSPORT-005
affected Non-Pro qualification and requested Pro installation are complete,
not next actions. Preserve its explicit Pro settings-comparison limit and
independent open observations; do not replay completed matrices.
Requested
TRANSPORT-004 Pro installation is complete, not a next action; no new matrix.
MCP-PLUGIN-
INSTALL-001 and TRANSPORT-003 affected qualification are complete, not next
actions. Preserve their compact results and the independent backlog. A completed
sub-gate must disappear from the next-action wording even when its parent task
remains open; the next unfinished gate takes its place.

During implementation, run only focused tests and physical smoke gates affected
by each change. Broad compatibility matrices run once after all release-bound
client changes are stable. If a late shared-code change invalidates evidence,
rerun only the affected rows and final matrix portion, not every completed
device/player combination.

Current389: user reboot clears GREEN-001, including exact7.1 small preview in
independent HDMI06 at the same452x254 geometry/1280x720 buffer. Failed preview
dropped257/rendered13 across4815ms; working full-screen drops0/renders258.
Transient native decode/presentation state is demonstrated, trigger unproven.
Keep task open for bounded trigger/recovery diagnosis; no speculative code fix,
server/settings/decoder preference change or unrelated matrix. Order unchanged.

Prior388: GREEN-001 confirmed on non-Pro25/stock175: Vibe0.5.103 GSY/
Media3 hardware MPEG-2 Pull has a green small SageMC preview in actual HDMI.
Full-screen renders normal video/CEA with the same backend; user and independent
HDMI agree. Preserve both states for windowed surface/compositing diagnosis;
no exact faulty path or fix claimed. No playback/settings/server mutation.

Prior387: RELEASE-003 complete. Android0.5.103 source0f4c269 has green
CI39324804279; public APK17dc88c5/sourceZIPe393d510 and all four downloaded
assets verify.1692-file source archive matches its manifest. Release/tag stay
immutable; this is documentation-only closure. Both orders remove publication;
next conditional ONN-003 evidence remains open, no broad matrix replay.

Prior386: RELEASE-003 is authorized for Android0.5.103 publication. Preserve
the exact tested APK17dc88c5; local CI-equivalent source checks, clean commit/
audit, exact-HEAD green GitHub CI, package/source manifest and independently
verified public assets precede closure. No unrelated physical matrix replay.

Prior385: RESUME-001 closes after stock175/SageMC/non-Pro real padded first
Watch, independent resume/growth and affected gates pass. Private preferences
and power restored; compact evidence retained and completed raw retired.
No publication requested. Next conditional work remains below.

Prior381: user freed the shared tuner;175/232 independently idle. RESUME-001
Media3/legacy Exo live recreation and growth beyond preparation duration pass;
normal growing Stop/Watch also passes on Media3 (101048ms requested), with
only its owned recording flag cancelled and136 preferences restored. Next
qualify actual scheduled pre-padding through stock STV UI. No APK change since
17dc88c5; preserve completed player matrices.

Prior380: RESUME-001 implementation and completed-file normal-resume gates
are complete on232/non-Pro25 across Media3/legacy Exo/IJK and GSY delegates
(System uses its declared Media3 fallback, not native TS support). Fixed-extent
Media3/Exo source recreation retains nonzero targets; continuation encounters
independently logged encoder halts/shared175 capture ownership. Final candidate
Media3 normal-resume HDMI passes; power/preferences restored. Next reserve an
isolated tuner or explicit idle recording window before a genuinely advancing producer
and qualify scheduled padded initial Watch/growing reopen. Do not replay completed-file or
unrelated matrices. Preserve136 preferences/power and server watch decisions;
no stock175, Core/plugin change, restart or publication.

Prior376: companion0.1.0 beta is published with verified assets and SageTV
catalogPR130 submitted/open. Native VCE-002/005/007 complete; future owned-DVD
provider remains separate. Remove VCE-006 from the execution order. Android
release/tag/APK stay unchanged; ONN-003 needs affected-user stuck-state data.

Prior375: RELEASE-002 is complete: publishable source repos are synchronized,
Android0.5.102 and MCP0.1.6 are public with independently verified assets.
MCP catalogPR129 has merged; generated regular/Beta catalogs still have no MCP
entry, so plugin-manager availability is not claimed. Companion source is
public/green CI; its unqualified DVD binary/catalog gates remain VCE work,
and the archive stays private. ONN-003 still needs affected-user evidence.

Prior374: RELEASE-002 is authorized: push changed Vibe repositories, publish
Android0.5.102 and qualified plugin updates. Use pilot-first exact-HEAD CI,
affected local contracts/build/package and focused final-APK smoke, then verify
public downloads/catalog submission. Archive stays private; companion source
may publish but its unfinished DVD gates still block catalog release.

Prior373: published0.5.100 HDMI comparisons on non-Pro25/232 are complete
for Media3/Pull and IJK/Push. Both clear the OSD after actual startup input
during AutoAspectDebug, shuttle and pause/resume. No persistent timeline or
client correction is proven. Exact original APK8faa1880,136prefs and power
restored/verified. Next is the affected user's exact STV/plugin/rule state and
a stuck-state diagnostic, not another replay of these passed observations.

Prior372: ONN-003 is active again for published0.5.100 physical HDMI
reproduction on non-Pro25/232, including an actual Right during AutoAspectDebug.
Saved APK8faa1880 and136prefs permit exact restoration after the temporary
signed/package-verified downgrade; no clear-data or protected-package mutation.
Review the independent capture before assigning any OSD result. The prior
development-build non-reproductions remain valid for their recorded scope.

Prior371: ONN-003 remains open after a new non-Pro232 reproduction attempt.
MCP-PLUGIN-COMMISSION-002 corrects UI-scoped STVI activation and now verifies
enabled=true after reload. Media3/OpenGL and GDX Pull plus IJK actual Push
all dismiss the marker-bearing long recording's timeline after physical keys.
Need the affected installation's exact STV, AutoAspect rules/settings and a
diagnostic report while stuck before choosing a client correction. Prior
EXT-001/002/003 and EXT-007 closures remain in their ledgers; no replay.

EXT-005 is complete. A new Advanced Video preference negotiates
the legacy stock-Core `PUSH_BUFFER_LIMIT` as Auto/32/64/128 KiB; Auto remains
the stock-compatible default and 512 KiB is rejected because Core clamps at
128 KiB. Shield Tube/stock175 actual Exo Push measured exact payloads, cadence,
free-space replies, startup, heap, FLUSH recovery, pause/resume and recording-
to-Live-TV transitions for every value with zero sampled A/V drops, no player
error/crash, and full settings/power restoration. Larger writes reduced command
cadence but did not improve startup, so they remain troubleshooting options.
CODEC-001 remains complete. The exact stock175/non-Pro IJK hardware
Taskmaster failure was valid Annex-B SPS/PPS demuxer extradata omitted from
MediaCodec `csd-0`, not a surface or universal MTK decoder failure. The bounded
native correction and exact physical reproduction pass without a blacklist,
packet rewrite, server/Core/FFmpeg/SDL change, restart or broad matrix replay.
INTERLACE-004..007 remain complete for their affected supported scope. The
final API25/mantis MPEG-2 presenter passes original NTSC/PAL field cadence,
Media3 Pull, independent legacy actual Push, controls, Home/surface recreation
and affected CEA. Existing Teletext/DVB native-bypass rows remain valid. IJK
hardware, Android System, HD full-field and authored-DVD source phase are
explicit unavailable/native boundaries, not false passes. Compact004..007
records supersede raw trials. Windows is not needed; do not replay completed
4A, diagnostics or historical device matrices. Next work begins below.

Current460: Linux stock migration's targeted implementation/affected gates and
exact restoration are complete. Windows stays deferred. Continue independently
commissioned follow-ups below; do not rerun completed Linux or unrelated device
matrices. Original175/Pro restart field confirmation is deferred separately,
not a request to replay passing232 gates or modify protected Core.

Historical456: user requests completing remaining Linux Core-capability migration.
Extension VCE-015 audits historical private-Core gaps and reactivates VCE-013
TS restart Linux qualification using existing stock MCP controls. Preserve
client-first RESTART-001 engineering and unrelated matrices; test232/Non-Pro25
only, no Windows/Pro/175 or Core mutation. Actual source/runtime evidence must
separate replaced behavior from retained stock or unavailable private API.

Historical455: STOCKDVD-002/VCE-014 extended Linux acceptance is COMPLETE: PAL,
sparse SPU, genuine three-angle picture switching, measured directional scan,
fallback/lifecycle and final client13 Native/Copy/Transcode preview plus ordinary
Push PASS. Exact136prefs/options/hook/power restored; final0activity/protected
hashes/no child. Compact Extension results/VCE-014/RESULT.md records limits.
Windows185 remains DEFERRED in parent VCE-003/STOCK-004, not executable work.
Remove this completed Linux gate from next actions; later EXT trials stay
conditional on their own evidence/resources. No broad matrix replay/publication.

Historical454: user rejects omitting extended Linux DVD qualification. Prior453
completion is bounded NTSC/ALADDIN only. STOCKDVD-002/VCE-014 now precede future
EXT trials: independently valid PAL576i/25, sparse physical-SPU IDs, actual
multi-angle switching and measured scan presentation. Investigate client first,
then necessary owning plugin fixes, preserve unrelated completed rows, restore
settings/power. Windows185 stays DEFERRED; do not substitute fake fixture flags.

Historical453: STOCKDVD-001 bounded client acceptance and VCE-003 Linux scope
are COMPLETE; Windows185 remains DEFERRED in the owning Extension/container
parent, not an executable Android prerequisite. Client07 empty-PES menu-end
correction/preview, genuine reload, lifecycle/failure and public114 no-ack
Native fallback pass to recorded scope. Actual DVD is Media3, not selected Exo.
All borrowed settings/power restored, final0activity/stock hashes/no child PASS.
No broad matrix replay or publication. Resume future authorized EXT work only
under its existing prerequisites; PAL/angles/sparse-SPU are unqualified limits.

Historical451: client/companion public releases retain their recorded gates.
the user resumed VCE-003, with STOCKDVD-001's bounded Android capability
handshake/source-NAV clock as its dependency. Both targeted JVM suites,81 DVD
source contracts, strict APK inspection/build and Copy/Transcode forward-seek
HDMI corrections pass to scoped evidence. Development03 now passes Media3
Transcode-to-Native and Exo Copy-to-Native fallback plus ordinary Push seek/
pause/resume on both. Client05 palette/bitmap-track fixes plus FFmpeg1.11 SPU
ordering now show Native English, Copy English/Spanish and Transcode English.
Original hook/options/136prefs/power restored; final server idle. Finish affected
legacy-Exo subtitle, provider/old-client/lifecycle/format gates before future EXT
trials; Windows stays PENDING by user direction,
not a blocker for independent Linux work. Do not replay completed matrices.

RELEASE-005 publication and Community356 reply are complete; retain immutable
source/APK and public-download proof. Do not repeat publication or its gates.
The administrative stderr-test race is corrected: main1204ce5 exact CI42631739100
passes after7 host/7 Linux harness checks and50 repeated sentinel tests. No
runtime/APK/release change; no remaining RELEASE-005 implementation work.

All nine scoped EXT-009..017 tasks are complete to supported scope; see the
ledger and compact reports. No additional standalone work or broad matrix is
implied. The user now authorizes trying the remaining disabled capabilities:
HLS-006 deployment and HLS-007 affected Non-Pro scope are complete; no unrelated
matrix replay or inferred Pro qualification/deployment.
**RELEASE-118** is the release-bound gate before unrelated historical work:
validate the negotiated HLS change on Non-Pro, build the exact APK, then
publish only after exact-head CI. BUFFER-WINDOW-001 remains open; its
two-sided Transcoded Push delivery/clock design is separate from this release.
1. **RELEASE-118** - affected Non-Pro HLS/seek/buffer, APK and publication.
2. **EXT-018** - hardware fallback/format/track/lifecycle cancellation and
   Media3/legacy renderer stepping. IJK initial/ordinary Push/software control
   and corrected Fixed producer replacement07 pass; do not replay them unless
   later changes invalidate their exact paths. Trial remains default off.
3. **EXT-019** - investigate a bounded native IJK forward packet-cache transaction.
4. **EXT-020** - investigate reverse-frame retention/decode-forward feasibility.
5. **EXT-021** - assess Android System seekable-buffer support without replacing its engine.
6. **EXT-022** - qualify full raw-PTS/seek/step capability contracts only after implementations pass.
7. **RESTART-001** - user confirmation of the original Pro Stop/Restart on
   installed113 (retaining111), after completed reader/UI/seek/install gates.
   Do not repeat those prerequisites or add a server dependency.
   VCE-013/MCP-COMPANION-TS-001 deferred, not required commissioning gates.110
   surface before/after Media3/legacy and Pro install gates are complete;
   do not repeat them as the next prerequisite or change protected175 Core.
8. **SEEK-002** - collect recurrence feedback on installed113 (retaining109's
   credit/wake corrections) after completed
   Pro175 remote/public/150s/EOF/wake-lifecycle and non-Pro Media3/legacy gates.
   Preserve keys/settings/targets; do not claim every rare stall eliminated.
   Original post-FLUSH gap remains distinct from the captured pre-FLUSH lock.
9. **STALL-001** - correlate the captured Pro175 incoming-Push delivery gap
   with producer/server/network evidence; diagnosis only, no blind recovery.
10. **GREEN-001** - diagnose the confirmed windowed-preview failure using the
   captured non-Pro/stock175 green-preview versus working-full-screen evidence.
11. **ONN-003** - reproduce the affected STV/plugin/rule state from the user's
   stuck-state diagnostic; published0.5.100 HDMI startup-overlap/Pull/Push
   observations clear normally and do not justify a speculative hide timer.
12. **DEVICE-001** - proceed when the affected tablet evidence/hardware exists;
   complete any release-bound capability correction before code freeze.
13. **STORE-001 through STORE-004** - perform production signing, inspection,
   listing, and publication only after external ownership/prerequisites are
   approved.

## 1. ONN hardware MPEG-2 and long-recording UI regression

- [ ] **STALL-001 - Correlate Pro ordinary-Push delivery starvation.** User
  reports long stopping on2026-11-03. Read-only Pro29/stock175/SageMC105 trace
  captures07:40:56.943..07:41:13.695 CST BUFFERING, automatic16753ms incident,
  no seek/FLUSH/error/reprepare. Actual Push agrees with selected dynamic/Push.
  Empty byte pipe,4MiB advertised free,13.139s no new arrival, no active blocked
  Push write; recovery follows delivery without intervention. Today66270563
  is growing. Existing server/tuner/WLAN logs do not prove the source of the
  gap. Correlate recurrence with source growth, server send/ack and receive
  progress before any bounded correction; preserve settings/offset-375 and
  stock files. Diagnosis-only scope; no restart or speculative recovery.
  Compact artifacts/results/STALL-001/RESULT.md; minimum active failure retained.
  User-requested remaining AUTO-report review/deletion completed2026-11-27:
  three schema3 stalls show same-socket TCP retransmission/backoff and stopped
  receive/ack progress, then recovery; exact faulty hop/cause remains unproven.
  Reviewed two server ZIPs removed after verified recoverable backup; original
  open-failure evidence preserved. See results/STALL-001/AUTOMATIC_REPORT_REVIEW.md.
  Separate user live-to-live non-start2026-11-27 on1182 is capture-side:
  own UI waits for new The Doctors/66.6 data, no active Android player/new load;
  OpenDCT EOF/probe errors/no video and zero packets, actual programme list
  lacks66.6 while cached HDHR lineup still listsRetroTV. Suspected stale or
  unavailable service, not a proven client/statistics regression or resolution
  of the original network gap. Read-only evidence/review in
  results/STALL-001/LIVE_SWITCH_REVIEW.md; minimum unique raw retained. No
  rescan/retune/restart/mapping/transport changes; both orders560 unchanged.
  Recurrence2026-11-27 on installed115/Pro29/stock175:13.611s BUFFERING,
  at least16.172s completed-payload gap; media worker awaits header with free
  capacity/no pending reply or blocked Push write. Delivery resumes naturally.
  Existing source/server/OpenDCT logs do not localize the upstream pause.
  artifacts/results/PRO-FREEZE-001/RESULT.md retains exact evidence/limits;
  no runtime/settings/server change. Both orders546 reviewed, graph unchanged.
  Follow-up674 cumulative media-TCP retransmissions and continuous DTS in a
  bounded estimated-position recording excerpt favor transport/reply delay,
  not proof of the06:52 cause. Current ExoPlayer wake locks are held. Collect
  synchronized source/TCP/Pusher evidence; do not reapply the old wake fix.
  Second08:47 recurrence captures13.730s BUFFERING/at least14.449s no incoming
  payload, same free-pipe/header-wait signature and natural recovery. User
  Pause08:48:03 follows READY08:47:42, not its cause; no automation playback
  commands. TCP1250 is lifetime/post-recovery, not incident-synchronized proof.

- [ ] **RESTART-001 - Restore video after retained-player restart.** Parent
  SEEK-002. User109/Pro175 restarts Law & Order66300914 after end: black,
  timeline beyond1h; later audio-only. Snapshot27 proves BUFFERING/0position,
  invalid hidden surface,65KB new payload/no socket error. Server6:47:12
  explicitly seeks0, then FastMpeg2Reader's stale target3598 reseeksEOF.
  Client FLUSH has no target, so do not infer restart intent or blindly seek.
  Existing public Seek1ms clears parser stale target and resumes audio, but
  surface stays hidden; public Close/Watch restarts near19s with real video/
  audio/valid surface and-450ms unchanged. Raw27..30 retained.
  Shared Base.play candidate110 restores only STOP's View.GONE, not background
  INVISIBLE, with current-session/PLAY guard. Fixes IDLE-only backend handling
  missed when FLUSH already prepares to BUFFERING/READY. Build passes; hash
  52FEF47DB9527089010D1C2270A5DCDB43F283F857378C08ED4657CDC8FCF93B.
  Two source contracts pass; Pro install/smoke and non-Pro before/after actual
  lifecycle seam gates pending. First baseline31 stops on an oracle mistake
  (READY is also prepared, not only BUFFERING); corrected32 runs. Ordinary
  zero-restart parser bug remains separate; evaluate stock-compatible player
  hook before Core, ask before any175 restart. No plugin/Core change yet.
  New404:110 installed Pro, exact installed hash matches52FEF47D; actual Push
  smoke/249 settings/-450ms preserved. Corrected109 baseline32 reproduces
  READY/audio639 but video0/hidden surface.110 Media3 gate34 and independent
  legacy35 pass with valid/shown surface, independently reviewed program
  picture and advancing video/audio;136prefs/power/disconnected state restored.
  VCE-013 prepares default-off per-UI stock MiniPlayer zero->1ms wrapper;
  stock JAR javap confirms shortcut gap. MCP-COMPANION-TS-001 fixed TS Boolean/
  hook commissioning controls local tests pass; normal playback needs no MCP.
  No plugin install/restart/publication.232 activity/status time out, not idle
  proof;175 restart question pending. Compact results/RESTART-001/RESULT.md.
  New405 supersedes the plugin-first next action above: user requires client
  fixes at highest priority. Investigate the existing stock media-only
  reconnect/reload behavior, preserve the server-owned target and GFX/UI,
  avoid blind FLUSH-triggered reconnect or guessed seek. VCE-013 and its MCP
  controls are deferred last-resort candidates, never deployed; earlier175
  restart question is superseded. Pro110 surface fix remains installed and
  qualified; this policy update does not claim the zero-restart defect fixed.
  New406: user clarifies that snapshot36 was not a new reproduction; it is a
  read-only healthy Sunday Today observation, not another field failure.
  Candidate111/code2101120 uses one negotiated stock reconnect immediately
  after stopped/ended ordinary Push FLUSH acknowledgment. Stock VideoFrame
  owns the reload target; no guessed seek/MCP runtime/plugin/Core dependency.
  Selected dynamic and actual Push required; playing/paused seeks, Fixed,
  Pull and DVD excluded. One-shot per reader,250ms local dispatch budget,
  no timer/retry. EOF masks debug STOP as EOS_STATE: include both explicit
  wire STOP and ended-state witnesses. Five policy JVM/compile/build and
  focused host contracts pass. Physical candidate39 active. Earlier37/38
  local-STOP seam incorrectly used public Play (a no-op while Core already
  reports PLAY); correct to local PLAY, do not call those output failures a
  proven before/after product reproduction. Original27 remains authoritative.
  No Pro111 installation, server mutation or release yet.
  New407: client-only111 final APK FEA83AE48DA6CDD42661CF884E5B75AA12B9F5FCE4EAFF68CD6D93F9F8BAB412
  installed Pro/non-Pro, Pro installed package hash/version independently match.
  Retained Media3 seam39 and final GSY System->Media3 seam43 prove actual
  reconnect/new-reader zero and advancing A/V, then120933/120506ms positive
  seeks with no second reconnect. Natural SageMC EOF Restart Media340 and
  independent legacy41 show real program picture/CC and correct near-zero
  time; these fresh-reader controls do not prove the retained trigger alone.
  Stock log45 independently witnesses old seek0/reconnect/new reader seek0
  within201ms. Configuration-null mock failure corrected with eligibility
  short-circuit,41 distinct affected JVM/99 host/build/source checks pass.
  Pro44 install/playback passed but ChannelChangePrompt blocked fullscreen;
  cancelled only that prompt.46 confirms original source/position restoration.
 47's Full Screen On was a window-state oracle error, not playback failure.
  Guarded TV48 returns1920-wide/no-popup real picture and16.001s advancing
  clock/video13763->14695/audio7332->7818, preserved249 preferences/-450ms.
  Non-Pro preferences/power and server CC restored.42 manual StopPopup setup
  unqualified, not production failure. No full IJK/device matrix claim or
  server/plugin/Core/config change/restart/publication. Engineering gates done;
  parent stays open solely for original-user Pro confirmation. Compact result
  records all scopes; corrected/completed raw36..48 retired recoverably.

- [ ] **SEEK-002 - Honor Push selection and qualify Pro skip latency.** User reports
  slower skipping after104. Read-only Pro29/AFTKRT/API30/stock175/SageMC evidence
  confirms actual GSY/Media3 hardware MPEG-2 Pull, not Push. Last forward request
  reaches backend in16ms but first picture/READY take7888/8021ms with17 range
  opens; backward13ms ->4890/5088ms with11 opens. Buffered example recovers in
  205/220ms. Targets are applied correctly and no corresponding player error
  appears. Isolate TS binary-search/probe/read latency with a matched source/
  transport comparison before choosing a bounded correction. Do not change
  keys/targets/audio offset, silently force another transport or remove PUSH-001.
  Actual transport changed across reconnection, but container capability source
  is identical in100/current; no specific update-induced cause proven yet.
  No playback/settings/APK/server mutation during diagnosis. Preserve active/
  SEEK-002 evidence; compact result in artifacts/results/SEEK-002/RESULT.md.
  User authorizes correction: legacy dynamic is explicitly labeled Push in UI.
  Candidate105/code2101114 suppresses ordinary Pull advertisement for that mode
  after MIM Direct's ownership override, without migrating preferences or
  changing Pull/SMB/Fixed, keys, targets or audio offset. Qualify real same-engine
  negotiation (no backend capability spoof), matched seek timing,150s continuity
  and finite EOF on Pro175 before closure. Preserve earlier PUSH-001 fix.
  New397 diagnostic witness106/Pro175 actual Push: SNL66330911 completed7GB
  file, server accepts FF/seek02:08:47.872..48.101 but next epoch arrives03.085,
  then first frame174ms/READY286ms later. Client spends14.833s waiting_header,
  all46557 replies complete/free4MiB, max dispatch167ms/write52ms. Server
  Pusher seek/read preparation implicated, exact disk/parser/lock delay unproven.
  postSeek=false is a heuristic miss; explicit FLUSH proves seek. Preserve new
 20261108 evidence and investigate source path before choosing a correction.
  User requested check only; no controls/settings/APK/server changes. Both
  orders reviewed unchanged; actual Push witness supersedes any assumption
  that the new delay was Pull, but does not close old Pull timing or landing gates.
  New398: user explicitly requests a client fix, cites working HD200 and
  clarifies most seeks work. Keep stock175 unchanged. Idle non-Pro25/AFTMM
  updated to existing106; actual GSY(System)->Media3 Hardware Push against
  exact66330911/context444556303031 passes six forward/back seeks including
  4613031: FLUSH->frame301..720ms/READY495..812ms. Clock error -463..-3584ms
  stays inside existing5s tolerance; this does not reproduce/fix the rare15s
  Pro pause.136 preferences/power/disconnected state restored. Pro remains
  playing with offset-450ms, no playback controls; permission requested before
  its matched interruption. Read-only source/legacy negotiation comparison and
  bounded SMB reads8..19ms now cannot prove the historical delay's cause.
  Comskip overlaps but is unproven causal. Preserve active baseline01 and
  failure evidence. Both orders398 prioritize this user-requested client work.
  New399: resumed bounded Pro tests restore their original recording/position/
  state.18 same-file seeks pass, then SNL matched test reproduces a long wait
  BEFORE FLUSH. Synchronized JVM: VideoFrame seek blocked on decoderLock,
  Pusher holds that lock in FastPusherReply.checkLazies, reply worker in socket
  read; TCP Send-Q477702/unacked330/RTO4112ms. Fresh frame313ms/READY464ms
  after FLUSH. Different stage from original397 post-FLUSH gap; do not conflate.
  Candidate107/code2101116 caps shared ordinary-Push wire credit512KiB after
  real data, retaining4MiB ring/decoder buffers, bootstrap, larger forced
  payload floor, DVD/Pull/Direct/EOS semantics and user keys/offset. All
  engines inherit the same MediaCmd reply policy. Build/focused tests and
  Pro175 matched public/remote, throughput/continuity/EOS gates required.
  Harness now separates request/FLUSH latency from device-first-frame-based
  landing; historical -14621ms was wait included in expected playback, not
  proof of a wrong destination. No server/Core/plugin/restart/publication.
  New400:107 built/installed/readback66F0F52F,35 JVM/77 host checks and20s
  smoke pass (wire cap524288,249 preferences restored). External restart of
  stock175/OpenDCT/several unrelated containers interrupted next run; no agent
  restart. After boot settlement,12 SNL public seeks pass but third remote
  skip repeats15.220s before fresh frame. JVM same pusher-lock/reply-drain;
  TCP Send-Q393138/lost272/backoff3/cwnd1/RTO1920ms. Correct landing+457ms;
  no blocked client reply (max38ms).512KiB is insufficient, not a qualified fix.
  Candidate108/code2101117 reduces credit128KiB;33 focused JVM/build pass,
  Pro installation and matched remote/throughput/continuity/EOS gates active.
  New401:108 installed/readback B97D3395,24 remote/6 public SNL seeks pass
  (remote frame266..609ms/READY444..934ms, request-to-frame1019..1542ms).
  Offset-450/settings249 retained.150s continuity stopped at121.96s: A/V
  advances but server/client clock gap4954ms with3.16s no media header;
  no EOS gate reached. Do not call this fully fixed. Exact Media3 1.11.0
  source proves disabling any stuck detector implicitly changes default wake
  ownership to NONE; observed Pro Wi-Fi lock acquired/released counts equal,
  no active lock.109/code2101118 explicitly sets NETWORK for ordinary Push
  only, normal WAKE_LOCK permission, player-scoped release on pause/free.
  Retain128KiB; build/tests and physical lock acquire/pause/Home/release,
  matched remote/continuity/EOS and non-Pro legacy smoke remain required.
  Source https://github.com/androidx/media/blob/1.11.0/libraries/exoplayer/src/main/java/androidx/media3/exoplayer/ExoPlayerImpl.java
  Verified configuration side effect, not proof that it caused packet loss.
  New402:109 build/installed Pro SHA E6D819F66C4CC148B3550C6CD62848070422C290214024A351D32CA1600FD827.
  Wake acquire/pause/resume/Home/release passes.24 remote+6 public SNL seeks
  pass(frame237..1086ms/READY436..1309ms). Same Ask60581821 sustained gate
  passes150.1s, clock gap2178..2410ms, real EOF. Old helper cleanup accepted
  Seek without A/V after EOF; exact-source close/Watch/seek/advancement
  verification now restores original1291805ms/-450ms. Two helper tests pass.
  Non-Pro109 Media3 six seeks309..576ms/READY444..753ms and independent
  legacy six251..337ms/516..1060ms pass,136 settings/power/disconnected state
  restored. Pro249 preferences retained.33 Core+3 Media3 JVM/80 host/build
  pass. No full HDMI/IJK/receiver rerun or all-stalls-fixed claim. Current
  installed candidate is ready for field recurrence feedback; original
  post-FLUSH cause remains unproven. Stock175 hash unchanged/no restart;
  no commit/publication. Compact result captures trials, limits and cleanup.

- [ ] **GREEN-001 - Diagnose green windowed live-TV preview.** Published
  Vibe0.5.103/code2101112 on non-Pro25/AFTMM, stock175/SageMC, actual Pull,
  GSY resolved Media3, OMX.MTK.VIDEO.DECODER.MPEG2 Hardware. Independent HDMI
  confirms solid green Program Info preview for7.1; valid452x254 surface and
  advancing player835390->840205ms/video908->921, repeated decoder flushes.
  User reports full-screen works; independent HDMI03 confirms normal broadcast
  picture/CEA. Same backend1920x1080 surface,968050->972331ms/video2890->3148,
  no player error. Original MiniClient1.14.0 shows the same preview symptom;
  this does not exclude a Vibe defect. Determine whether windowed composition,
  resizing or decoder presentation is responsible; counters alone are not
  visible-picture proof. No new code/settings/server change or playback control
  was made for diagnosis. Compact artifacts/results/GREEN-001/RESULT.md; keep
  minimum active A/B evidence until the cause/correction is established.
  User reboot restores exact7.1 preview, independently verified HDMI06/same
  geometry. Failed02 dropped257/rendered13 across4815ms versus working03
  full-screen258rendered/0dropped across4281ms. Current background property
  black, not green. Postboot07 normal~59.7fps is explicitly FULL-SCREEN, not
  preview-cadence proof. This transient state is not a demonstrated deterministic
  shader defect; next identify its trigger and safe targeted recovery.

Start after the current non-Pro Fire TV build and HDMI closure. Use the V1 ONN
Android TV 4K UHD Streaming Device (model `100026240`) and move the commissioned
USB HDMI capture only when requested. Keep this phase hardware/native-transport
only; software decoding and Fixed/MIM transcoding are outside this gate.

Progress: ONN ADB/MCP commissioning is complete. The stock-server `Meet the
Press` AC-3 silence was traced to invalid vendor raw passthrough and corrected
for Media3 and legacy ExoPlayer with hardware video plus decoded PCM audio.
Media3, legacy ExoPlayer, IJK, and both GSY delegates now have physical audio
evidence and applicable seek/pause recovery passes. Stock-server OTA MPEG-2
startup and controls are now reproduced through Media3, legacy ExoPlayer, and
both GSY extractor delegates. The exact legacy-GSY failure was an active TS
timestamp search being replaced by the seek watchdog; recovery now defers
while physical Pull reads are advancing. A completed 5.5-hour
recording cleared its OSD normally on both stock and Vibe servers after
Wait-for-playback On/Off, shuttle, Stop, and restart tests; recording duration
alone therefore does not reproduce the affected Fire TV report. MPEG-2
seek-hint optimization, cross-player comparison, universal correction,
Stop-key, and affected-device OSD reproduction remain active. Diagnostic
export and all three SMB destination tests are complete.
- Same-file investigation confirms that ordinary seeks retain the selected
  MPEG-2 hardware decoder and audio renderer; the delay is repeated PCR
  time-to-byte search, not repeated codec discovery. A physical multiplier-4
  search experiment regressed recovery from 8.4 seconds to 29.6 seconds. An
  inferred-byte shortcut also regressed a repeated seek and was removed. A
  controlled 128 KiB versus 256 KiB Media3 Pull comparison recovered in 7.612
  versus 6.296 seconds, proving that smaller probe transfers lose more time to
  MediaServer round trips. Keep the proven 256 KiB/16x search and accept only
  extractor-validated hints.
- A release-safe **Test Current Video** action is complete. Its separate
  play/pulse icon runs cadence, pause/resume, reversible first/away/repeat seek,
  decoder, buffer, source-read, landing, and recovery measurements against the
  already loaded stream. Unsafe checks are explicitly skipped, the prior
  position/state is restored, and the latest four redacted results are included
  in manual and SMB diagnostic exports. Physical ONN v1 Media3/Pull/hardware
  validation completed 6/6 checks in 9.889 seconds and the exported ZIP was
  inspected for the expected report and absence of media/server paths.
- The bounded same-file Pull probe cache is complete for Media3 and legacy Exo.
  It retains exact bytes only for stable completed files, is scoped to one
  player/file session, and clears on path, size/growth, disable, or release.
  Physical ONN testing proved a nearby repeat hit 524 KiB and recovered in
  362 ms without recreating the decoder. A controlled 8 MiB versus 16 MiB
  distant seek-away/return comparison showed no material recovery/read benefit
  from the extra memory (about 6.1--6.2 seconds), so the safer 8 MiB bound is
  retained. Video/audio decoder init remained one with zero releases; the
  remaining distant-seek cost is TS timestamp/demux discovery, not codec setup.
- [ ] **ONN-003 - Persistent long-recording OSD with AutoAspect and Comskip.**
  Reproduce the affected 2018 Fire TV Stick 4K (`AFTMM`) path with the official
  Automatic Aspect Ratio and Comskip Playback STVIs active, a completed
  three-hour-or-longer MPEG-2 TS, and an actual `.edl`/commercial-marker
  sidecar. Compare the same server/STV/plugin/file sequence with legacy
  MiniClient/HD200/HD300 aspect-property acknowledgements and GFX clear/flip
  behavior. Separate a server-owned popup-state loop from stale client pixels;
  fix only the proven shared client parity defect without a blind forced-hide
  timer, and verify Info, shuttle, stop/restart, both Android UI renderers and
  settings restoration. Revision369's negative control had both STVIs enabled
  and the fixture already carried `.edl` and `.txt` marker sidecars, but it did
  not reproduce the reporter's exact STV/per-UI property state or the failure.
  Treat it as a conditional non-reproduction, not closure evidence.
  Revision371 repeats on non-Pro `.25`/Vibe `.232` with verified UI-scoped
  AutoAspect activation, stock SageTV7 STV and visible Comskip markers:
  Media3/OpenGL and GDX Pull, physical Right/FF/REW, stop/restart, and IJK
  actual Push clear the timeline within the observed 12-second interval.
  Selected Media3 Push/dynamic still negotiated Pull and is not a Push gate.
  No Android runtime correction is proven. Need the affected STV/rules/settings
  and a report captured while stuck; keep this task open. Result:
  `artifacts/results/ONN-003/RESULT.md`. Revision373 additionally verifies
  published0.5.10004276b8d with independent85s HDMI on Media3/Pull and
  IJK/Push, actual Right during AutoAspectDebug, shuttle and pause/resume.
  Both clear normally. IJK's final-marker/EOF trial and Amazon-reserved Info
  key are invalid test portions, not client failures. Original installed
  APK8faa1880 was reinstalled and independently pulled/hash-verified;136app
  settings and prior power restored. Exact affected rule changes remain
  unqualified; do not label this a reproduced or fixed defect.

## 2. Kodi/VLC/FFmpeg-derived hardware-decoder stability phase

Status: **active after the completed audit-first review**. The complete pinned
Kodi/VLC/Media3/legacy-Exo comparison and its license boundary are in
`docs/DECODER_STABILITY_SOURCE_COMPARISON.md`. No reference player is launched;
MX Player is closed source and remains user-reported capability evidence only.

**Shared physical A/V evidence for AUDIO-001, AUDIO-005, AUDIO-006, and
DVD-001:** a baseline-calibrated Logitech C920 (`V-U0028`, P/N `860-000334`)
may record the displayed calibration fixture and the final TV/receiver speaker
output in one USB audio/video capture. Its 30 fps video provides approximately
33 ms measurement resolution, which is sufficient to prove or reject the
reported roughly 500 ms route delay and other large regressions. Pair every run
with the matching diagnostic bundle and ADB audio-route/EDID state. This webcam
evidence does not certify 25 ms adjustment accuracy or 50/59.94 fps cadence and
does not replace HDMI/client telemetry for decoder, frame, seek, or protocol
results.

The reproducible physical path now includes matching embedded H.264/AC-3 and
stock-server 1080i MPEG-2/AC-3 common-clock fixtures, smooth outlined-ball
motion with a measurable impact hold, direct C920 capture without Logi Capture,
and an offline analyzer that
reports signed ball-impact/click offset from the same Matroska clock. Generator
self-tests measure the authored fixtures within one capture frame. Direct C920
video and microphone capture now passes together at 1920x1080/30 through the
Vibe FFmpeg DirectShow path. Opening the DirectShow graph was reapplying stale
Zoom 144, Pan 1, and Tilt -10 controls after an earlier reset, making a complete
physical view look cropped. The capture helper now resets Zoom/Pan/Tilt both
before opening and again after the graph owns the camera. All four authored
registration corners are visible and the analyzer accepts the resulting
complete-TV recording as primary physical evidence.

The 2026-10-03 cropped diagnostic run nevertheless proves the implementation
direction and scale on Pro `.29` / stock `.175`: direct Media3 Pull measured
`-416.667/+410.000 ms` for requested `-400/+400 ms`, retained `+389.333 ms`
after pause/resume and `+382.667 ms` after seek; GSY Media3 measured
`+430.000 ms`; direct legacy Exo Pull had a 1.016 endpoint-to-endpoint slope;
and GSY legacy Exo measured `-389.333 ms`. The embedded test measured
`-370/+410/+4034 ms`, decoded PCM zero remained stable, and HOME stopped later
clicks. Legacy Exo Dynamic negotiated actual Push and correctly reported its
live offset change as deferred. Direct Media3, direct legacy Exo, GSY Media3,
and GSY legacy Exo then each passed a real stock-server `2.1 -> 5.1` live
source/channel replacement with advancing hardware A/V, visible full-screen
playback, no crash signature, and all 234 settings restored. The same four
backends passed the generated PMT/audio-format transition fixture; the focused
matrix now ends after its selected evidence instead of allowing unrelated AV1
or malformed-input rows to turn that result into a false overall failure. The
Pro HDMI audio path remains the closure target; the non-Pro zero case is not a
prerequisite for these Pro-only audio tasks. Selectable-track lifecycle is complete on all four Exo
paths: the generated dual-AC-3 fixture switched 5.1/stereo in both directions
while retaining encoded `-400 ms`, and the UK Breakfast AC-3/MPEG-L2 pair
separately passed decoded-mode fallback through Media3's FFmpeg audio decoder.

A later same-day recheck identified and fixed the apparent framing failure.
DirectShow changed the camera controls only after FFmpeg opened the graph; an
in-graph reset restored Zoom 100, Pan 0, and Tilt 0. A full-frame zero-offset
capture measured a stable `+611.333 ms` physical route baseline. Moving the
same open encoded calibration dialog to `-400 ms` measured `+251.333 ms`, or a
`-360 ms` baseline-corrected effect with a `40 ms` residual. This proves the
offset direction and route-scale behavior within approximately one 30 fps
camera frame. AudioFlinger also showed an active DIRECT AC-3 output thread on
the Pro: `FORCE_NONE` does not disprove encoded passthrough. The earlier cropped captures and
endpoint stress remain diagnostic history rather than primary evidence.

The user confirmed the centered C920 was filming the original TV/surround
route. Full-frame stock `.175` fixture captures now pass the four-corner gate
for direct Media3, direct legacy Exo, GSY Media3, and GSY legacy Exo at
`0/-400/+400 ms` encoded offsets. Direct Media3 decoded PCM zero and a live
encoded zero reset also passed. At the PBS NewsHour 23-minute speaking
interval, source-matched webcam speech yielded about `662 ms` audio-after-
picture at encoded zero, `288 ms` at encoded -400, `119 ms` at encoded -650,
and `730 ms` at PCM zero. That matcher has 200 ms temporal-video resolution,
so the authored fixture remains the primary physical timing gate. See
`docs/AV_SYNC_PHYSICAL_GATE.md`.

- [ ] **DEVICE-001 - Android tablet compatibility report.** After D6, diagnose
  the reported Android 8.0.0 tablet (Linux 4.4.23+) intermittent MPEG-2/H.264
  Colossus 2 capture stutter and Dolby Digital audio silence. Capture codec,
  audio-route/passthrough, renderer, frame-cadence, and diagnostic-bundle
  evidence; apply only capability-based corrections that preserve TV devices.
  Separately verify why the APK cannot install/open on an Android 5 Galaxy Tab,
  document the actual minSdk/API or ABI constraint, and either restore safe
  compatibility or provide an explicit supported-version/install message. Do
  not claim a physical pass without the affected hardware or its diagnostics.
  - [ ] Obtain the affected Android 8 tablet bundle and physically resolve or
    characterize its intermittent cadence and Dolby Digital silence.

## 3. Final physical playback matrix and release gate


- [ ] **PULL-003 - Generated long-TS startup after stock resume/zero seek.**
  New354 witness on stock Windows185/non-Pro25/Media3/Pull/GPUOff: registered
 900second MPEG-2/AC-3/CEA fixture resolves exactly, Watch/fromBeginning applies,
  initial231153ms resume then0 reprepare reaches near-EOF1123159376 byte offset
  and ERROR_CODE_PARSING_CONTAINER_UNSUPPORTED before any upload. Fresh SD
  field-ID fixture on the same Windows client plays/uploads normally. Preserve
  startup witness; reproduce same fixture on stock175, classify fixture/source/
  extractor/initial-seek cause before a bounded client fix. Do not blame uploads,
  hide the failure or change stock Core. No new Windows power dependency unless
  the defect proves Windows-specific. Run only affected startup/seek gates.

Run this only after the targeted ONN work and Kodi/VLC/FFmpeg-derived player
corrections are stable. Focused smoke tests still run immediately after each
fix; this phase is the single comprehensive rerun that prevents repeated full
DVD/video matrices during implementation.

## FEATURE-EXPANSION BOUNDARY

The commissioned foundation above is complete. New features must retain the
established player, lifecycle, caption, fullscreen, compatibility, and teardown
gates. External-device-only checks block release sign-off, not unrelated work.

## 4. GitHub source and APK refresh after active phases

Amazon Appstore and Google Play publication are not part of the current release
scope. Do not commit, push, tag, or replace a GitHub release until the user
explicitly approves publication after the active hardware phases.

## 4A. Active post-release feature work

User requests completion of this entire section2026-10-12. Do not close a
parent from a sub-gate or substitute Shield results for required non-Pro rows.
INTERLACE-004 through INTERLACE-007 are complete with explicit per-device,
backend and media boundaries. Their detailed acceptance criteria and evidence
were moved to checklist revision363 and compact result records. No active4A
item remains; do not repeat these matrices unless a later shared renderer
change invalidates a specific row.
  Current350: unsupported-input freeze corrected without a new vendor scope:
  pending texture/pbuffer defers EGL display creation until format evidence.
  Final9521F142 fresh/repeated same-Activity Media3 and independent legacy AVC
  have advancing HDMI/native~50fps/controls; explicit GPU Unavailable is honest,
  not AVC GPU support. Failed AVC-refresh-only trial is withdrawn. SD Motion
  Field50.007/49.980fps repeat, zero measured drops, controls/picture qualify.
  All45prefs/CC1 and original0+300000 power restored; owned client stopped/
  disconnected, awake checkpoint inactive. Compact007/unsupported-input.md;
  no Core/Pro/server restart/publication. Remaining field geometry/IJK/Home/
  DVD/Push/caption/affected-device rows stay open. Latest351:25 ADB readiness
  and185 SSH/MCP recover; no playback or upload acceptance is inferred.

ADB-003 standard MCP operational qualification is complete; see ledger for
its exact scope and the explicitly unproven historical device-side root cause.

DVD-002 is complete under the user's revised functional acceptance
(playback and skipping, not exact destination or frame-exact HD200 parity).
Its observations and accepted limitations remain in revision148 of the
checklist change ledger and artifacts/results/DVD-002.

Diagnostic server-upload acceptance is complete; DIAG-002 is in the ledger.

Android-owned diagnostic web and its seven enhancements now qualify in their
scoped gates; original acceptance and DIAG-011 investigation are in the ledger.

## 4B. SageTV server-connected HD300 parity improvements

User authorizes adding and completing the following2026-11-08. These are
server playback tasks, not a standalone extender shell. Existing completed
gates remain valid unless changed code invalidates their specific scope.
Use original Apache/public protocol and clean-room observations only. Do not
copy vendor code, advertise unsupported features or require MCP in production.
Re-use existing RESTART-001/SEEK-002/STALL-001/GREEN-001 evidence rather than
creating duplicate recovery tasks. A proven Android/stock-protocol limitation
must be documented as such, not represented as implemented or physically PASS.

Revision437: all nine tasks below are completed in the change ledger to their
documented supported scope; compact results retain physical evidence and
unsupported boundaries. No standalone features or additional broad matrix.



## 4C. Remaining disabled-capability implementation trials

- [ ] **EXT-018 - Try hardware forward frame stepping.** Follow-up to qualified
  EXT-016 Software ARM IJK, authorized by the user's "Okay try". Start with an
  isolated nonpersistent debug trial in the actual MediaCodec IJK output path,
  independent of raw software CEA and software-only Push flush. Preserve audio
  pause, one request/one real newer frame, serial/generation fences and bounded
  cancellation. Verify actual hardware decoder, visible frame IDs, paused clock,
  resume and settings on Non-Pro/stock175 before any production enablement.
  Assess Media3/legacy renderers independently; GSY inherits qualified delegates.
  Current439: candidateCE3CFE64 local114/code2101141, Non-Pro25/stock175,
  actual OMX.MTK.VIDEO.DECODER.AVC. Fixed01 command28 PASS visible223->224->225,
  33/34ms, logical/native error0ms, paused holds, no29/FLUSH, A/V resumes.
  Native positions7495/7528/7562 versus burns7441/7474/7508 retain54ms
  transcode offset; internal error0 is NOT source-frame absolute-time proof.
  Fixed02 normal repeated Pause PASS 34/33ms with held clock and resume;
  independent6s HDMI reviewed burn23257/frame697, audio-17.7/-5.1dB.
  Software ordinary Push03 PASS, mpeg2video, real302 frame/readable CEA.
  Hardware ordinary Push UK04 PASS20/20ms, visible BBC video, no29/FLUSH,
  pause/resume. All136prefs/CC/power restore and trial disabled. ARM32/64
  native build/ABI712/714/non-player/dependencies pass; ARM64 not physical.
  Isolated option does not enable software FIFO flush or raw CEA on hardware.
  Default-off trial only: remaining lifecycle/other backend/full contract gates
  are OPEN, not another blanket completion. See compact EXT-018 result.
  Current440:05 failed an invalid absolute native-versus-rebased-clock oracle;
  correct retained-delta comparison, not production code to satisfy that check.
 06 passes stepping but independent burn158091 versus logical5678+150000
  exposes ~2.4s undercount after retained hardware Fixed FLUSH. Actual native
  counter8129 correctly tracks the new output; unknown-origin accumulator drops
  first progress. Candidate02/8F31F6F7 trusts a normalized origin ONLY for
  explicit hardware trial + basic replies + actual current decoder-serial
  output. Detailed ordinary Push/software paths unchanged, no hardcoded offset.
 07 PASS all6 initial/replacement normal-Pause steps,34/33ms, holds, no29/FLUSH
  during each step, A/V resumes. Reviewed final burned158725/frame4757 versus
  native8763+150000 (38ms); stock paused UI158284 lags441ms, not frame-exact.
  Independent6s HDMI169703/frame5086/audio-17.7/-6.7dB.136prefs/CC/power restore,
  trial disabled. Build49s/strict/release compile34s/18 focused JVM pass.
  Five hardware-oracle/four native source contracts pass. Remaining negative
  fallback/format/track/lifecycle and extractor renderer implementations stay
  unchecked; this is still NOT a production-enabled or all-backend feature.
  User-requested Pro29 installation: candidate02/8F31F6F7 version0.5.114,
  code2101141 installed and full APK readback hash matched.249 private settings
  restored; idle before/after, GSY/selected Push (`dynamic`)/hardware unchanged.
  Nonpersistent hardware-step trial stays off. Installation does not qualify
  Pro/ARM64 stepping or close EXT-018; remaining gate order is unchanged.
- [ ] **EXT-019 - Try native IJK forward in-buffer seeking.** Follow-up EXT-010.
  Design a bounded timestamp/GOP packet cache with atomic selected A/V changes,
  retained captions, actual normalized/raw coordinate distinction, no FIFO/file
  seek or producer replacement masquerading as cache success. Positive/negative,
  paused, epoch/track/caption and resource gates precede enablement. Client-first.
  Read-only439 source evidence: IJKPushMediaSource.readAt ignores requested
  byte position and consumes the same blocking FIFO; zero-size reads only
  acknowledge buffer cleanup. Native PacketQueues are separately locked
  destructive linked queues and decoded video history defaults to3 with only
  the last shown frame retained. No existing indexed transactional seek API
  can safely be enabled by flipping a flag. Implementation remains OPEN.
- [ ] **EXT-020 - Try reverse-frame presentation.** Depends on a proven retained
  frame/GOP history, not guessed timestamps or unsupported reverse decode. Measure
  memory/latency and exact displayed previous frame, audio pause/resume and
  lifecycle fencing. Qualify backend/device/transport separately; unsupported
  sources remain unavailable, not falsely completed implementation.
- [ ] **EXT-021 - Assess Android System client-cache feasibility.** Investigate
  public MediaPlayer plus a bounded seekable client spool for SageTV Push. Do
  not relabel replacement with Media3 as System support. Prove position/source,
  EOF/growth, seekability, disk/memory limits and settings preservation. Record
  an evidenced boundary if its opaque API cannot satisfy the runtime contract.
- [ ] **EXT-022 - Qualify complete extender seek/step capability contracts.**
  Depends on EXT-018..021 per supported backend. Trace stock raw-PTS decode-to,
  normalized forward targets and normal Pause routing. A local successful step
  does not authorize FRAME_STEP/PUSH_BUFFER_SEEKING. Enable only exact supported
  negotiated combinations after stock175 physical gates; no Core/plugin fix
  merely to simplify tests. Keep older clients and default playback unaffected.

## 4D. Transcoded Push seek-window investigation

- [ ] **BUFFER-WINDOW-001 - Retain playable media around a seek landing.**
  User resumed this task for **Transcoded Push** on 2026-12-18. The first
  feasibility gate is complete; implementation remains open. Stock Basic Fixed
  seeks restart the producer at the requested destination and send FLUSH,
  without a client-visible absolute target or pre-landing packets. The current
  MIM MPEG-TS pre-roll decodes before the target but drops that output. Thus a
  client-only cache cannot provide an immediate two-sided landing window.
  See [feasibility result](../../workspace/opensagetv-vibe-android-client/output/results/BUFFER-WINDOW-001/RESULT.md).
  Investigate a bounded, two-sided playable window before and after the actual
  seek or SageTV-owned Comskip landing point, so a user can adjust an inaccurate
  marker backward or forward without another producer replacement when those
  frames are already retained. Thirty seconds on either side is an example,
  not a required size or default. Measure suitable limits per transport/player
  and distinguish published server reserve from actually playable client ranges.
  First compare existing Media3/legacy HLS buffered-forward behavior, Push,
  Pull, Fixed/Transcoded Push and the Web Client's HLS back-buffer; document
  backend-specific feasibility before proposing shared or separate changes.
  Preserve the STV's destination, accurate keyframe/preroll and file clocks,
  audio/track/caption continuity, live/growing-source safety, seek generations,
  memory and producer/backpressure limits, and stock-server compatibility.
  Require measured backward/forward landing and A/V recovery against the
  current single-window path before enabling any production behavior. Do not
  enable a post-landing-only cache as a claimed two-sided window. Select and
  qualify a stock-compatible pre-landing delivery/clock contract first;
  account for seek delay or additional producer cost. No undo control.


## 5. Cross-device evidence synchronization

MATRIX-003 affected physical rows and MATRIX-004 evidence sync are complete;
stable tasks and detailed
device/result context are retained in the checklist ledger and compact reports.

## 6. Deferred Amazon Appstore and Google Play work

- [ ] **STORE-001 - Production APK inspection.** Run the production-APK inspector with the approved production signing
  key. Debug/MCP code, disallowed permissions, actions, and secret scans pass;
  the local release candidate correctly fails because it uses the development
  certificate.
- [ ] **STORE-002 - Signing ownership.** Approve the upload/signing key, version policy, and Play App Signing
  ownership. The application ID `opensagetv.vibe.miniclient` and visible name
  `OpenSageTV Vibe` are already selected and enforced by tests.
- [ ] **STORE-003 - Console and listing readiness.** Complete Play Console readiness: Android TV opt-in, privacy-policy URL,
  Data Safety declaration including third-party SDK behavior, app-access
  instructions, high-resolution TV screenshots/listing assets, content rating,
  target audience, and required testing track. Validate against the official
  [Android TV quality requirements](https://developer.android.com/develop/adaptive-apps/quality-guidelines/tv-app-quality)
  and [Google Play Data Safety requirements](https://support.google.com/googleplay/android-developer/answer/10787469).

## 7. Future store release and publication after prerequisites

- [ ] **STORE-004 - Production store bundle.** Convert the validated development-signed release-candidate AAB into the
  approved production AAB and add its strict signing/content gate. Debug and
  release-candidate AAB generation, bundletool validation, universal APK-set
  generation, guarded physical debug installation, and preserved app data
  already pass. Google Play no longer accepts APK-only Android TV releases.

## Checklist change ledger

| 686 | 2026-12-19 | Added RELEASE-118 ahead of unrelated historical work for the negotiated short-HLS/confirmed-reserve Android candidate. Source-contract assertions and selected-server latency harness are being reconciled; no APK, physical pass, CI or publication is claimed yet. Both execution orders reviewed; broad matrices remain deferred. |
| 685 | 2026-12-18 | User resumed BUFFER-WINDOW-001 for Transcoded Push. Source/protocol feasibility found Basic Fixed FLUSH has no pre-landing media/absolute target, current MIM pre-roll discards earlier output, and detailed client cache is forward-only. Kept implementation OPEN; no false client-only two-sided claim or physical pass. Focused design gate precedes affected tests/broad matrix, independent of EXT-019. See output/results/BUFFER-WINDOW-001/RESULT.md. |
| 684 | 2026-12-18 | Added deferred BUFFER-WINDOW-001 at the user's request: investigate a bounded playable window on both sides of the seek/Comskip landing point; 30 seconds per side is illustrative only. No implementation or testing authorized yet. Both Android/workspace orders reviewed; executable order unchanged pending explicit resume. |

| 683 | 2026-12-18 | [x] DIRECT-SEEK-003: optional provider 500 ms/30 s negotiation, completed-HLS-only near-ceiling refill in Media3/Exo, and bounded preseek comparison tooling. Focused JVM and package build pass; stock `.232`/Non-Pro A/V and buffered-seek gates pass. >20 s ahead targets took 335 ms Media3 and 168 ms Exo to first video; farther targets still replace the producer. Legacy fallback, live no-burst and final idle state preserved. Order reviewed: no dependency or broad-matrix change. [Result](../../workspace/opensagetv-vibe-FFmpeg-Plugin/output/results/DIRECT-SEEK-003/RESULT.md). |

| 682 | 2026-12-09 | PUBLISH-002 release preparation: reconcile cached-capability/buffer source contracts, record ContinuousPushClient ownership and use enrolled server aliases in physical tooling. Both orders reviewed; no APK runtime change or new WSL qualification. |

| 681 | 2026-12-09 | [x] TRANSPORT-045 scoped complete with parent native/WSL172 batch: actual packet rates, Non-Pro/browsers/growing/audio and final stock/settings/tuner/owners/cleanup pass. Both orders remove completed batch; explicit GPU failures/unexplained observations remain non-PASS. No Pro or publication. |

- [x] **TRANSPORT-045 - RTX2060 Windows172 affected MIM40 consumers.**
  Parent MIM-WIN-004/providerWIN004/native first then dedicated WSL STOCK-015.
  Non-Pro1259 only: current MIM40 four supported transcoding paths with actual
  source-content/growing byte-window and new A/V past prior write head, caption
  ownership/Off, selected source audio, pause/seek/stop and affected native-rate
  continuity/site-Off. Exact stock/current user preferences/power/network/idle restore.
  Keep prior full native/WSL matrices; no Pro175/232 or publication. Preserve
  failed requested paths honestly and fix bounded client/dependency defects.
  Completed2026-12-09 to the recorded scope.
  Scoped complete2026-12-09: native Windows172 first, then dedicated NVIDIA
  WSL113; supported Non-Pro1259/Chromium/WebKit recorded/growing/source/audio/
  caption/seek/pause and same-process packet-rate gates pass. Final native37/
  Linux20 stock, current215 preferences, settings, exact tuner and exclusive WSL
  ownership verify. Old unused image and finite awake lease retired; permanent
  plan/WSL keeper preserved. D3D12/VAAPI failures and unexplained host/browser
  observations remain non-PASS. No Core/Pro175/232/publication change.
  Evidence: artifacts/results/TRANSPORT-045/RESULT.md and parent STOCK-015/QUALIFICATION.json.

| 680 | 2026-12-09 | Native affected follow-ups complete: legacy/GSY/site-Off, both actual HDMI EN1000/ES440 selectors after seeks, four real growing routes/new write-head A/V and matching primary-caption preroll. Exact tuner restored, owned recording removed,021947Z stock37/settings/zero owners pass. Both orders advance to WSL staged manager update/affected consumers then final cleanup; earlier whole-host outage remains unexplained. Current215 preferences preserved, not overwritten with historical213. |

| 679 | 2026-12-09 | Retry recovers172; actual new01:49Z boot has unclean-shutdown events but no new bugcheck attribution. WSL auto-started, fresh idle observed, then guarded native ownership selected and existing unexpired awake lease resumed without changing permanent power plan. Native follow-ups run; both orders679 reviewed. Earlier failed host-network row remains separate, no blanket PASS. |

| 678 | 2026-12-09 |172 becomes ping/SSH/MCP unreachable after native legacy-HLS seek, before Pause response. ADB stays healthy; device exit/current215 preferences/power restore, server caption restore/final activity unavailable. Preserve failed row/HDMI/trace; no replayed Pause or later case. Both orders678 now require host/owner/activity recovery before native follow-ups and staged-but-uninstalled WSL packages; no parent closure, tuner loan, Core change or publication. |

| 677 | 2026-12-09 | User requests retry/completion. Actual Non-Pro AFTMM ADB and MCP recover; native owner selected after independently idle WSL stop. Continue native delegates/audio/growing first, then staged normal-manager WSL40/current provider/Web and affected consumers. Both order mirrors677 reviewed; retained-stock manifest and older staged JAR oracle failures diagnosed without Core changes or false row closure. |

| 676 | 2026-12-08 | Native four-route/same-encoder Android rows and browser/source/growing sub-gates pass, but remaining Non-Pro rows are ADB-offline after readiness confirmation. WSL113 standalone checker complete with explicit CUDA14P/1U and VAAPI6P/4F/3U; plugin startup bind recovery needs requested restart. Both orders676 advance to unfinished gates, no parent closure or fabricated PASS; native owned recording/tuner restored. |

| 675 | 2026-12-08 | Add TRANSPORT-045 after user returns RTX2060 Windows172 and requests all affected tests. Pinned host/native-first MIM40/provider/output before Non-Pro/browser; then affected WSL and final ownership/settings/tuner cleanup. Both order mirrors675 reviewed; prior AMD/Intel/NVIDIA matrices retained, no Pro or publication. |

| 674 | 2026-12-08 | [x] TRANSPORT-044 scoped complete: Non-Pro1259 native RX5500 routes/delegates/filters, both selectors12 HDMI tones, source/EOF, actual800kbps switching/native complete PID/start recovery and fresh MIM40 growing content/write-head pass.213 preferences/power/siteOff and final stock/tuner/zero owners restored. Both orders remove completed native batch; explicit browser/network observations and unavailable hardware remain non-PASS. Parent STOCK-013 compact results/retirement preserve scope. |

- [x] **TRANSPORT-044 — Native Linux225 RX5500 consumers.** Parent STOCK-013,
  GPU-CHECK-004/MIM-AMD-LINUX-001/FFMPEG-AMD-LINUX-001 output first. Non-Pro only:
  all supported HLS/Push/HTTP/WS routes and affected player delegates, actual
  hardware/selected transport, A/V/CC/audio selection, startup/unbuffered seeks,
  pause/source/EOF/growing/adaptation/site-Off and exact213-preference/power/
  stock restoration. Same-encoder output rates before advertising native control.
  New exact225 AMD scope must not weaken historical NVIDIA/WSL tests. No Pro.
  Include actual800kbps automatic native-rate recovery as the Android
  counterpart to Web168's old-rate producer-backlog investigation, separately
  from switching-only recovery and manual overrides. Retain the client buffer
  target/min-max/cooldowns; do not copy the Web-specific auxiliary-pipe gate
  into another transport without actual evidence that its pacing is affected.
  Completed2026-12-08 to the recorded native225/RX5500 scope. Final40 stock
  hashes, INI/engine/settings, exact tuner3 release and idle pass; compact
  results retain MIM40 source-frame proof and explicit browser observations.
  Raw completed captures retired recoverably; no Core/Pro/publication change.

| 673 | 2026-12-08 | TRANSPORT-044 growing clocks passed but HDMI/source hashes exposed MIM follow=1 silently ignoring input-ss. Require normal-manager MIM40 and actual byte-window/primary-caption preroll witnesses plus fresh growing consumers before closure; client cannot change the server-owned FFmpeg follow flag. Existing engines/recorded native-rate rows preserved. Both order reviews prioritize this bounded dependency fix. |

| 672 | 2026-12-08 | Clarify TRANSPORT-044 native800kbps automatic recovery as counterpart to observed Web168 queued old-rate backlog; manual rate and switching-only rows are not that proof. Qualify bounded owning Web pacing before final affected rows; both orders reviewed, other GPU/player evidence preserved. No automatic Web-specific gate transplant or Core change. |
| 671 | 2026-12-08 | STOCK-013 identifies RX5500 renderD129 versus onboard128. Add owning MCP-GPU-DEVICE-001/public FFmpeg typed node selection before TRANSPORT-044; both execution orders reviewed. No guessed device alias, manual INI/Core edit or normal playback dependence on MCP. |
| 670 | 2026-12-08 | Add TRANSPORT-044 for newly available native-Linux225 RX5500. Exact STOCK-013/GPU-CHECK-004/native provider/output gates precede Non-Pro/browser consumers and final restoration. Both execution orders reviewed; no inherited Windows/WSL/NVIDIA PASS, Pro or Core/publication change. |
| 669 | 2026-12-08 | [x] TRANSPORT-043 scoped complete:1259/41 JVM/build, full Media3+legacy HLS/Push12 normal seeks, focused two GSY delegates, same-encoder rates/fresh A/V/CC/HDMI, final portable3774 smoke and site-Off. Final112035Z stock20/112046Z native38/settings/213 preferences/zero owners pass;112100Z finite awake task released, permanent plan/WSL keeper preserved. Both orders remove completed batch; no other-vendor matrix, Pro or publication. See artifacts/results/TRANSPORT-043/RESULT.md/EVIDENCE.json and parent MIM-AMD-WSL-002. |
| 668 | 2026-12-08 | TRANSPORT-043 candidate1258 applies the same metadata-only timeout retry to Push;34 focused JDK17 tests pass. Full1257 HLS three seeks pass after correcting the test-only SSH DHCP adapter; Push/delegates/Web/final preservation continue serially. Both orders reviewed; production stock/ordered requests and task dependencies unchanged. |
| 667 | 2026-12-08 | TRANSPORT-043 now includes reproduced cold-provider pre-Watch rejection:900ms GET budget versus2.182s probe.1256 adds one timeout-only metadata retry; focused JVM/build, exact cold Non-Pro and delegate gates precede remaining Web/restoration. Both orders reviewed; no ordered-command retry/Core/Pro/publication. |
| 666 | 2026-12-08 | Add TRANSPORT-043 after actual external WSL native VAAPI rate control passes6056→1954→5986kbps, unchanged PID/clocks/clean decode. Qualified provider integration then affected Non-Pro rows/restoration; both orders prioritize this without replaying completed native042. No Core/Pro/publication. |

| 665 | 2026-12-08 | Close TRANSPORT-042: four delegates × HLS/Push, same encoder750→900, actual A/V/CC,24 ordered seeks, real800kbps250→300 recovery, site-Off and213 preferences restored on1255. Final native stock38/INI/boot/plan/zero Windows workers and WSL custody verify. Both orders remove completed native rows; separate Docker002 cannot inherit native qualification. See artifacts/results/TRANSPORT-042/RESULT.md. No client production change, Pro/Core/publication. |

- [x] **TRANSPORT-042 - Native RX5500 AMF in-place consumers.** Parent
  MIM-AMD-WIN-002/FFMPEG-AMD-WIN-002; completed2026-12-08 at the exact scoped
  result above. Preserve unclassified prior observer timeout and driver limits.

| 664 | 2026-12-07 | Add TRANSPORT-042 for the newly proven native AMF property bridge, parent MIM-AMD-WIN-002/FFMPEG-AMD-WIN-002. Existing1255 first; actual HLS/Push encoder identity, output/A-V/CC/seek and restoration only. Both order reviews prioritize after provider proof; no Core, Pro or publication. |

| 663 | 2026-12-07 | Close TRANSPORT-040/041 after native-first and WSL qualification. Final1255/764295e2 installed/hash-pulled with213 preferences unchanged;70 JVM/build/package and four automatic1000-to1250 caption delegates pass. Exact owner/bridge/pause retained, source-token claim atomic, new tap waits for actual new clock. Real800kbps reduced-rate HDMI/seek/recovery and final720x404 growing HLS/three seeks/new write-head A-V pass. Final213141Z stock20/native38/runtime/INI/WAR/tuner/zero owners and temporary awake release verify; combined timings/compact STOCK-012 summary retain scope and recoverable retirement. Both orders remove completed batch; no Core/Pro/publication or driver-limit PASS. |

- [x] **TRANSPORT-041 - Preserve captions across owned quality replacement.**
  Parent040: real800kbps physical CC1 loss was a detached tap after generic
  startClaimed reset, while Base retained attached=true. Client-only exact-owner
  replacement preserves bridge/pause; invalid/stale/detached claims refuse and
  old epoch clock is not reused. Final1255 unit/build/package, real constrained
  captions/seek/recovery, four actual automatic-quality delegates and scaled
  growing clock/HDMI pass. See artifacts/results/TRANSPORT-041/RESULT.md.

- [x] **TRANSPORT-040 - RX5500 native Windows and Docker Non-Pro acceptance.**
  Parent MIM-AMD-WIN-001/STOCK-012; native Windows first. Separate AMF/VAAPI
  output, all supported deliveries/delegates, audio/CC/three seeks/pause/source/
  EOF/fallback, actual bandwidth pressure/recovery and real tuner3 growing rows
  pass. In-place failure remains explicit; HLS switching is not its substitute
  PASS. Final213141Z stock/settings/tuner/owners preserve and owned disposable
  media/temporary awake cleanup verify. No Pro or publication. Detailed result:
  artifacts/results/TRANSPORT-040/RESULT.md; prior Intel/NVIDIA remain separate.

| 662 | 2026-12-07 | Add TRANSPORT-041: real800kbps scaled HLS now plays after MIM36, but physical CC1 is absent. Quality startClaimed clears playbackOwner/bridge while Base retains attached=true; clock updates no longer reach the replacement tap. Client-first bounded owner transfer plus stale/pause negatives and affected physical/delegate checks precede remaining STOCK-012 growing/final gates. Both orders reviewed; no Core/Pro change. |

| 661 | 2026-12-07 | TRANSPORT-040 Docker recorded/delegate/ordinary/fallback/source/PushEOF/manual-switch/audio and six HDMI tones pass. Real800kbps startup fails before media: MIM32 puts720x404 resize on scale_vaapi despite Software decode; actual child SIGSEGV139. Add owning MIM-AMD-WSL-001 before affected remote/growing gates; no client CPU-filter-placement protocol exists. Both orders reviewed; preserve unaffected native/Intel/NVIDIA and completed recorded rows. No Core/engine/INI change or failed row relabelled PASS. |
| 660 | 2026-12-07 | TRANSPORT-040 native sub-scope completes: seven ordinary paths/absent-provider/source/audio/CC/EOF, actual800kbps400->500 recovery and four true growing routes/12 seeks/HDMI/213 preferences/power pass. Native parent final152535Z stock38/runtime/INI/owners/tuner preservation passes. Task remains open only for STOCK-012 Docker consumers; both execution orders now start that phase. Exact AMD WSL/VAAPI tooling and7 AMD/15 WSL guards preserve native observers; no Docker PASS yet or repeated Intel/NVIDIA matrix. |

| 659 | 2026-12-07 | TRANSPORT-040 unblocked after native176 recovery: desktop-initiated restart/no new dump, earlier network-loss cause UNKNOWN. New HTTP/WS audio gate and four HDMI tone witnesses pass; no uncertain Seek replay. Five exact AMD harness guards include native source-switch fixture scope. Both orders reviewed, native first then STOCK-012 unchanged; no repeated Intel/NVIDIA or completed040 delegates/recorded matrix. |

- Revision658 (2026-12-07): add TRANSPORT-040 for user-requested RX5500 native
  Windows first and then Docker qualification; update both orders. No completed
  Intel/NVIDIA row is reopened or relabelled as AMD proof.

| 658 | 2026-12-07 | Add TRANSPORT-040 for RX5500 .176 native Windows first, then separate Docker gates under MIM-AMD-WIN-001/STOCK-012. Both orders reviewed; exact AMD/backend scopes and fingerprint trust preserve previous Intel/NVIDIA isolation. No prior result is AMD proof. |

| 657 | 2026-12-07 | [x] **TRANSPORT-039 - Native Windows185 Intel full Non-Pro qualification.** Parent MIM-INTEL-WIN-001 / FFMPEG-INTEL-WIN-001. Recorded selectable routes/delegates, menu/STV tone audio, CC/EOF/adaptation/provider-absent checks retain prior exact evidence.074211Z adds real HDHR tuner3 recording129697: Media3 HLS/Transcoded Push/HTTP/WS actual A/V,12 ordered seeks/pause/resume and213 preference/power restoration. Native Windows caption-safe policy reports Software decode/QSV encode, not full-GPU decoding. Both Intel adapters' external native output stays separately qualified. Final080108Z capture/setup/zero-owner,080112Z stock36/runtime and080238Z owned-task/power-plan release pass. Both orders657 remove the completed batch. See artifacts/results/TRANSPORT-039/RESULT.md and owning native CONSUMER_SUMMARY.json; no Pro, WSL, publication or unsupported-path PASS. |

| 656 | 2026-12-07 | User approves tuner3 loan;185 recovery proves sleep/hibernation with unchanged boot, no new crash. Exact native185 growing-job/source guards and negative tests prepared (14 Android custody,14 Web scope,7 Web recording guards PASS). Real MCP-owned recording129697 uses only tuner3 while232 idle. Both orders advance to its consumer checks/restoration, parents remain open. No APK/Core/Pro/publication change. |

| 655 | 2026-12-07 | TRANSPORT-039 available recorded-media scope passes: four routes/all selected delegates, seven ordinary routes, actual eight HDMI tone captures for menu/STV selection, EOF and absent-provider Push/Pull/Copy. Original terminal Pause/read-only connection unknowns stay distinct;28 evidence/12 custody tests pass. Stock36/engines/settings audit and compact native results retain bounds.156 reviewed raw exports retire recoverably. Both orders655 advance only to safe true growing/live after tuner3 authority; parents remain unchecked, no driver/network failure is relabelled PASS. |

| 654 | 2026-12-07 | [x] **GFX-003**: client-only glyph-atlas persistence exclusion corrects actual clipped/substituted captions on Non-Pro1251/native185 after Java11. Both actual OpenGL/GDX activities show clear PTS text, normal main UI, advancing HLS A/V and pause/resume;213 preferences/power and final independent zero recordings/clients restored. Three cache JVM tests, focused graphics JVM tests,26 protocol contracts and9 custody tests/build/package pass. Artwork/font streams/in-memory caching/old disk files/Core unchanged. Compact result artifacts/results/GFX-003/RESULT.md; raw corrected evidence retired recoverably. Both orders654 remove this completed prerequisite; remaining039 routes remain open. |

| 653 | 2026-12-07 | Add GFX-003 from039 physical caption corruption after Java11: stock glyphmap cache key omits rasterizer/JVM identity. Targeted client persistence policy/tests/build/Non-Pro caption acceptance precede remaining039 matrix; retain native GPU/healthy unrelated path evidence. Both orders653, stock/prefs/other devices preserved. |

| 652 | 2026-12-06 | Add TRANSPORT-039 for explicitly requested full Intel native185 tests, paired with MIM-INTEL-WIN-001 / FFMPEG-INTEL-WIN-001 / WEB-163. Native UHD770/ArcA750 QSV/D3D12/VAOn12 output proof and provider controls precede consumers; both orders652, no inference from226/NVIDIA/Linux, stock/prefs/other devices preserved. |

| 651 | 2026-12-06 | Complete FIXED-AAC-001 / TRANSPORT-037 / TRANSPORT-038 with actual Non-Pro1250 native/WSL stock fallback, enabled legacy/owned Push, all affected GPU/delegate/browser gates and restored preferences/power/stock. Both orders651 remove the completed batch; preserve explicit VAAPI failures, host unknowns and independent field/platform/publication gates. No Pro update or release. |

- [x] **FIXED-AAC-001 - Preserve stock AAC playback without modern MIM.**
  Parent TRANSPORT-038/037. Actual stock Fixed fallback produces no bytes:
  original FFmpeg rejects experimental encoder `aac`; `libfaac` is supported.
  Client-first: map only the legacy Fixed wire encoder name, preserving saved
  AAC, all player delegates and owned modern HLS/Direct/Push requests. MIM's
  existing legacy alias translation remains compatible. Require focused JVM/
  source/build and actual Non-Pro disabled-MIM Fixed startup/one ordered seek
  each direction, enabled-MIM legacy and unchanged owned Push checks. Stock
  binaries remain untouched; no Pro update or release.

  Completion2026-12-06: available Windows226 qualification is complete to the
  recorded scope, with unsupported/failed capabilities and host unknowns
  explicit. Earlier pending statements above are retained historical context,
  not remaining gates. [Final result](../opensagetv-vibe-container/artifacts/results/STOCK-011/RESULT.md); exact compact evidence and
  retirement references are recorded there. No publication or Pro update.

- [x] **TRANSPORT-038 - Windows226 WSL2 Docker GPU Non-Pro matrix.** Parent
  STOCK-011/MIM-WSL-001. Test all advertised Fixed/Transcoded Push/HLS/Direct
  delivery and affected Exo delegates on Non-Pro, separately for qualified
  NVENC/NVDEC and D3D12 VAAPI backends; actual frames/audio/CC/seeks/source/live/
  adaptation, fallback and settings/power restoration. Keep native Linux and
  no-plugin behavior, stock Core, Pro and unrelated servers unchanged.
  Manager1320/MIM0.4.29 fixes the proven runtime Auto NVIDIA-device heuristic
  (WSL exposes dxg, not native NVIDIA nodes). Actual1248 Media3 baseline HLS/
  Push start, three seeks each, CC/GPU ownership and scoped HDMI pass at
  active/TRANSPORT-038/20261206T132417Z-wsl29-nvenc-baseline.json;213 parsed
  user preferences/power restore, final idle0. Same-encoder down/up and Media3
  continuous HTTP/WS startup/three seeks now pass. Actual growing HLS and
 0.4.30 opt-in Push NVDEC/NVENC/CC/verified HDMI pass;213 preferences/power
  restore, owned stop/tuner release0/0/0 verified. Remaining delegates/filter/
  VAAPI/fallback rows stay open. Tooling changes do not imply a new APK.

  Completion2026-12-06: available Windows226 qualification is complete to the
  recorded scope, with unsupported/failed capabilities and host unknowns
  explicit. Earlier pending statements above are retained historical context,
  not remaining gates. [Final result](../opensagetv-vibe-container/artifacts/results/STOCK-011/RESULT.md); exact compact evidence and
  retirement references are recorded there. No publication or Pro update.

- [x] **TRANSPORT-037 - Complete Windows RTX2060 consumer follow-up.**
  Parent MIM-WIN-003: qualify additional negotiated Exo/GSY HLS and Push
  delegates on Non-Pro, reproduce the retained abrupt-stop transition/startup
  observation with exact native failure evidence, and test any qualified
  growing-Push correction. Preserve original preferences, actual transport,
  stock clock verifier, power and server state; no Pro or release implied.

  Completion2026-12-06: available Windows226 qualification is complete to the
  recorded scope, with unsupported/failed capabilities and host unknowns
  explicit. Earlier pending statements above are retained historical context,
  not remaining gates. [Final result](../opensagetv-vibe-container/artifacts/results/STOCK-011/RESULT.md); exact compact evidence and
  retirement references are recorded there. No publication or Pro update.

| 650 | 2026-12-06 | Add FIXED-AAC-001 before remaining038/037 acceptance: actual original FFmpeg rejects experimental aac with zero bytes; use the client's legacy Fixed libfaac wire alias, already understood by MIM. Preserve saved AAC and all owned modern routes; focused unit/build/non-Pro fallback and enabled-path checks, then affected native acceptance. FFMPEG-FALLBACK-001 separately owns disabled-MIM bridge selection. Both orders650; no stock replacement/Pro/publication. |

| 649 | 2026-12-06 | Resume recovered226: finish active TRANSPORT-038 fallback/filter/restoration, then native WEB-161 changed-browser confirmation before closing037. Existing native and WSL proof remain separate; no broad delegate replay or Pro/publication. Scoped stock-path harness, exact trace fence and detailed-native-Push actual-frame verifier pass25 evidence/46 health tests; physical fallback remains open. Both orders649 reflect that shared browser-fix dependency. |

| 648 | 2026-12-06 | Add TRANSPORT-038 / STOCK-011 WSL2 Docker GPU qualification after finishing037. Native backend/codec/rate proof precedes the affected Non-Pro/Web matrix. Both orders648 retain existing stock/restoration and no-Pro/publication boundaries. |

| 647 | 2026-12-06 | Add TRANSPORT-037 after user reopens Windows qualification: additional negotiated Non-Pro delegates, abrupt-stop startup investigation and growing Push following MIM-WIN-003. Both execution orders647 prioritize affected gates only; completed036 evidence, preferences and stock boundaries retained. |

| 646 | 2026-12-06 | [x] **TRANSPORT-036 - Windows NVENC in-place / Transcoded Push consumer.** Parents MIM-WIN-002/FFMPEG-WIN-002. Non-Pro1246/stock226021627/MIM0.4.26: actual CUDA/NVENC, HLS and stock continuous Push same-encoder1000→750→900, forward/back seeks, Pause/A-V/CC/source/EOF and scoped HDMI pass. Basic Fixed uses one ordered FLUSH/stock-clock verifier, not decoder/file clock comparison. Fixed-rate Push and controlled transition HLS automatic1000→1250 same encoder pass. All214 preferences/power/site restore; stock36/fallback/engines/INI and zero owners independently verified. Keep one earlier unclassified forced-stop HLS startup distinct from a fixed defect. Owning result/QUALIFICATION; both orders646 remove completed batch. No APK/Core/Pro/release. |

| 645 | 2026-12-06 | Add TRANSPORT-036 for explicitly requested Windows NVENC in-place and Transcoded Push, after MIM-WIN-002/FFMPEG-WIN-002 external native output/custody proof. Existing STOCK-010 and035 evidence stays scoped; both execution orders645 prioritize only affected consumers, no Pro/release/boot matrix. |

| 644 | 2026-12-05 | [x] **TRANSPORT-035 - Preserve owned HLS epoch origin.** Exact installed1246/5cf3ef76; both Exo implementations initialize owned-HLS zero at1ms, preserving actual file clocks and nonzero joins. Media3/legacy automatic1000→1250 handoff plus120s/45s seeks, decoded A/V/CC/Pause, scoped HDMI and214 preferences/power restoration pass.9 policy/18 source/compile/strict APK pass. No Core/provider change, Pro update or release. Results/TRANSPORT-035; both orders644 continue parent STOCK-010 only. |

| 643 | 2026-12-05 | Add **TRANSPORT-035**, parent STOCK-010: provider120.120s segment versus actual client127s picture proves owned-HLS placeholder-zero/live-default overshoot. Client-only shared policy and both Exo integrations, candidate1246, focused physical/adaptive/stock/restoration checks precede remaining Windows commissioning. Both orders643 reviewed; no completed Linux matrix reopened. |

| 642 | 2026-12-05 | [x] **TRANSPORT-034 - Final compatibility-only1245 follow-up.** Replace API24 Predicate with app-owned Owner; retry decisions unchanged. Final1245/08ae505e installed/pulled exact; compiled signatures, shared406/strict APK/15 source checks and both real40s HLS backend faults/same encoder/A-V/seeks/213 prefs/site/power/idle repeat pass. Fresh MIM003 FINAL_STATE_1245 verifies stock20/exact engines/INIs/provider/Web/healthy/zero jobs-clients-recordings. Retain1244's distinct full behavior/load/concurrent evidence; no unnecessary Push/full-matrix replay or physical Android6 claim. Both orders642 remove follow-up; corrected raw files retire via RETIREMENT_1245. |

| 641 | 2026-12-05 | Reopen034 for review's API24 Predicate reference: replace with app-owned interface for minAPI23, build1245 and affected HLS/backend/package checks. Prior1244 behavioral/concurrent results retain exact-byte scope; no full load/other-device/Push replay. Both orders641 reflect this bounded follow-up. |

| 640 | 2026-12-05 | [x] **TRANSPORT-034 - Extended NVIDIA concurrent/recovery/live gates.** Non-Pro1244/d5c8384f on stock225 fixes proven1243 HLS503/two-rebuild exhaustion in both current-owned Media3/legacy Exo loaders (GSY inherits). Real40s media outages, unchanged encoder PID/start/decoded A-V/seek, HLS/Push concurrent two-browser owner/rate/seeks and8s HDMI picture/CC/audio pass.912 JVM/strict APK/15 proxy/24 evidence gates pass.213 preferences/site/power and independent final stock20/engine/INI/healthy/zero jobs-clients-recordings restore. Warmup/count/read-timeout harness failures remain honest; only bounded reads retry. Generated growing/HEVC external proof is not new tuner/adaptive-client exposure. No Pro175/232/Windows/phone/other GPU/release. Results/TRANSPORT-034 and MIM003 FINAL_STATE/RETIREMENT retain custody; both orders640 remove completed batch, no broad replay. |

| 639 | 2026-12-05 | User starts all five extended Linux NVENC tests; add034 with owning MIM/provider003 and Web158. Both orders639 put independent external/growing/HEVC before affected concurrent/fault/load/live consumers. No Pro/175/Core/publication or repeated completed full matrix authorized. |

- [x] **TRANSPORT-033 - NVIDIA same-process bitrate playback.**
  FFMPEG-NVENC-002/MIM-NVENC-002 scoped Linux H264 RTX2060 proof: actual
  Non-Pro Media3 HLS/Transcoded Push1000→750→900 retain exact real encoder
  PID/startTicks and native avg+max/output confirmation. Actual A/V/captions,
  three ordered seeks per mode/Pause/Play pass1242; settings-label-only1243
  final installed/hash-pulled153574c7 and strict child-identity repeats pass.
  Compile/strict APK/24 evidence/16 shared settings/9 layout tests pass.
  Original213 preferences/site/power restored; independent final stock20/zero
  jobs/clients verify. No Pro/175/232/Windows/live/new player/publication claim.
  Exact provenance/timing caveats: artifacts/results/TRANSPORT-033/RESULT.md.

- [x] **TRANSPORT-032 - Selectable deinterlacing/filter paths (STOCK-009).**
  Scoped2026-12-05 completion: enumerate actual Android modes, Player Auto/Off/
  Player/GPU, Fast/Motion, field order/rate and IJK filters; prove requested
  versus actual backend/filter/output and supported refusals, not counters alone.
  Nine responsive NVIDIA policies/27 seeks, three legacy policies/nine seeks,
  updated Transcoded Push/three seeks, corrected classic/three seeks, six IJK
  choices and original-picture GPU selection evidence pass their recorded scopes.
 1241's five field-delegate/Push functional rows retain the earlier GSY physical
  degradation;1242's scoped input-display priority then passes two independent
  GSY repeats/four unchanged-threshold HDMI windows at59.96fps/234–236 distinct
  fields, actual nice-4 and ordered seek/pause/resume. Stock22520/stock232Jar,
  both idle, no encoders,213 preferences SHA714349bb/power and free tuner3 pass.
  All16 native libraries match canonical. No universal driver/other-device/
  every-resolution/Windows/iPhone/Pro175/publication claim; earlier failures
  remain failures. Compact exact scope: artifacts/results/TRANSPORT-032/RESULT.md.

| 638 | 2026-12-05 | Close scoped TRANSPORT-033 after external/native/provider and actual Non-Pro HLS/Transcoded Push gates.1243/153574c7 installed/hash-pulled; exact real encoder PID/startTicks down/up and213 preferences/site/power restore.1242 full seek/A-V/caption run remains separately attributed. Both orders638 remove completed batch; new GPUs require measured active-rate qualification. No unrelated matrix/Pro/publication. |
| 637 | 2026-12-05 | Add TRANSPORT-033 per user's same-process NVENC request. Existing optional HLS/Push protocol, native/provider qualification before Non-Pro A/V/captions/seeks and down/up; keep .225 stock and Pro untouched. Both orders637 reviewed; no unrelated matrix replay. |
| 636 | 2026-12-05 | TRANSPORT-032/STOCK-009 scoped complete.1242/E6BD7004 fixes the qualified MTK input GL scheduling imbalance: actual input/presenter nice-4, two fresh GSY/Media3 Field runs59.96fps and four HDMI234–236-original-field windows pass unchanged thresholds/seek/pause/resume. Earlier1241 degraded208/236 remains false.47 GPU/5 pixel/24 timing checks, core/shared/build/strict1156 inspection and final225stock20/232stockJar/both-idle/213prefs/power/free-tuner audits pass. Timings combine labelled Intel/NVIDIA; MIM growing branch passes separately. Both orders636 remove completed batch, retain independent field/platform/publication work. No Pro175 update or release. |

| 635 | 2026-12-05 | TRANSPORT-032:1241's fixed10s/1.5s cumulative late budget passes all five cold/delegate/actual-Push functional rows; physical9/10 pass, GSY/Media3 one208/236 field window is DEGRADED despite58.35fps aggregate, preserved honestly in GPU_FIELD_QUALIFICATION.json.1242 tests same display priority on the qualified MTK input GL looper as the existing presenter; no clocks/native/Frame/other devices changed. Two GSY physical repeats then final audit are next in both orders635. MIM0.4.24 installed growing active-file CPU/YADIF/NVENC output passes88 appended chunks/0 woven/finite cleanup without tuner/Core changes. Native47 source checks/core/shared/build/strict1156 inspection pass; publication/Pro175 unchanged. |

| 634 | 2026-12-05 | TRANSPORT-032:1237 remaining14 GPU rows/28 HDMI ID metrics pass; PAL BFF uses independently measured narrower ROI and chronological bottom/even IDs, not the invalid TFF parity/ROI oracle.1238 completed warming still failed; experiment withdrawn, all16 native libraries restored.1240/D5387552 measures initial cadence from first actual swap with outputs-1 intervals, keeping existing thresholds/deadlines. Cold Auto/Fast Field passes58.74fps, both original fields/seek/pause/resume; four affected field delegate/Push rows running. Updated225 MIM0.4.24 Transcoded Push passes actual NVDEC/NVENC, startup1.282s, three FLUSH/frame seeks0.656–0.732s, preferences restored. Both orders634 put remaining affected rows then final audit; no Pro/175 mutation/publication. |

| 633 | 2026-12-05 | MIM-DEINT-001/FFMPEG-DEINT-001 scoped complete: normal-manager225034317/69bac27c,53 guards/eight actual pixel cases/classic three ordered seeks/HDMI, stock20/INI/engines/Java intact. Classic startup1.336s/seeks0.406–0.508, prior landing-window failure retained unproven.1237/B9800B45 first-window cadence uses measured epoch output, not nominal rate; Fast Top/Bottom and Motion Auto Frame/Field functional rows pass, Top Field HDMI234–237 distinct original fields/4s. Auto Fast cold-run still failed repeated lateness; do not erase it.1238 bounded offscreen completion candidate is building, not installed/qualified; native EGL status query only, no CPU wait/pixels/clock shift. Both orders633 continue remaining local cases/affected startup, then final audit; no provider/54-browser replay/Pro/publication. |
| 632 | 2026-12-05 | TRANSPORT-032 responsive nine/27 seeks, legacy three/nine seeks and IJK six choices pass with exact ownership/filter/restore witnesses.1235 fixes Motion/Top Frame and GSY/Media3 Motion Frame repeats:118 original pictures/4s60Hz capture.1236 field probe has actual consecutive fields and passes once, then repeats stall; subsequent native MediaCodec creation blocks. Batch stopped after five rows, current child restores214 preferences; targeted lifecycle investigation, not a fabricated all-GPU PASS. MIM-DEINT-001 proves classic legacy flag loss16/16 woven versus0/16 explicit YADIF; client cannot fix a consumed plugin request. Wrapper-only2250.4.24 normal-manager update preserves stock20/engines/INI/Java; affected consumer/final audits pending. Both orders632 put this dependency/local GPU correction before final evidence, no Pro/175/232 update/publication. |
| 631 | 2026-12-05 | TRANSPORT-032 nine responsive NVIDIA policy/delivery rows and27 ordered seeks pass on1234;213 preferences restore, retained UI cleanup timeout is not labelled idle. Exact append checkpoints correct a post-reboot test-oracle mix with old persistent traces;21 timing evidence tests pass. Original-frame HDMI reveals Motion repeats and605ms acquisition, not proven shader limitation;1235 built/inspected for bounded late recovery and mapped duplicate suppression, physical acceptance pending. IJK software and GPU-unavailable gates progress; the existing AFTMM MPEG2 block is software fallback, not hardware success. Both orders631 retain targeted local/legacy checks before final audit, no unrelated replay/publication. |

| 630 | 2026-12-05 | TRANSPORT-032 remains open: original1231 selectable client batch completed with field/GSY failures retained; candidate1232 installs successfully, preserves settings/natives and passes focused/full core/shared tests, but one physical original-field startup still reaches its bounded deadline. WEB-156's54 strict browser rows and provider24 H264/HEVC output cases complete;225 is available for Android server-policy rows. Both orders reviewed630; no broad matrix, Pro update or publication. |

| 629 | 2026-12-05 | Added user-requested TRANSPORT-032 / STOCK-009 selectable deinterlacing/filter qualification and combined Intel/NVIDIA timings. Both orders reviewed629; focused output/provider gates precede final reconciliation, no publication or unrelated matrix replay. |

| 628 | 2026-12-05 | Completed TRANSPORT-031/stock225 RTX2060 with actual Media3 four transports, legacy Push/HLS, HDMI A/V/CC, qualified adaptive/EOF, real800kbps down/seek/recovery and live HLS/Push. Existing1231 APK unchanged; preferences/power/tuner restored, stock/idle audited. Both execution orders reviewed628; no unrelated matrix. |

- [x] **TRANSPORT-031 - RTX2060 stock Ubuntu225 playback qualification.**
  Parent STOCK-008. Completed2026-12-04/05 to explicit Non-Pro scope: actual
  recorded NVDEC/filter/NVENC, Media3 Push/HLS/HTTP/WS, legacy Push/HLS,
  startup/ordered seeks/pause/CC/audio/source/EOF and shaped adaptation pass.
  Live HLS full video GPU and live Push caption-safe decode/NVENC pass growing
  files/absolute clock/actual A/V. APK1231/fb98b95f unchanged; test-only strict
 225 guards/evidence/network checks pass. Borrowed tuner3 released, settings/
  power restored, stock20 and final idle verified. No Pro/phone/Windows/AMD/
  Pascal/in-place NVENC or publication claim. See
  artifacts/results/TRANSPORT-031/RESULT.md and parent STOCK-008 evidence.

| 627 | 2026-12-04 | Added TRANSPORT-031 for user-authorized stock225 RTX2060 commissioning. Explicit target guard reuses existing Non-Pro controls; prior232 gates remain unchanged. Both execution orders reviewed627. |

| 626 | 2026-12-03 | [x] **SETTINGS-006 - Buffer Profile, Startup Segments and Buffer Target.** Shared catalog/main/long-press controls reuse profile key;30s/Auto/Unified On defaults and explicit upgrade/reset preservation,402 JVM/70 Python/compile/strict APK/four idle UI rows retain their original1230 scope. Current1231 actual Media3 Push/Pull/explicit3-segment responsive HLS pass startup, six ordered seeks, pause/resume/advancing A/V and exact settings/power restore. Actual Push reserve30.634s; provider/RAM/source limits remain, never promised30s everywhere. Legacy Exo HLS ramp supplies the affected second-family A/V proof; GSY shares these compiled delegates, no fresh GSY matrix claimed. First-picture trace and sustained A/V verifier timings stay distinct. One disconnected UI briefly blocks next Web guard; independent read observes actual0/0/0 before retry, never overrides guard. Compact results/SETTINGS-006/RESULT.md records scope and old power-oracle correction. Both orders626 remove completed settings; current Android batch has no executable gate, no Pro175/Core/publication change. |

| 625 | 2026-12-03 | [x] **TRANSPORT-030 - Qualify shared ADAPT-006 healthy switching ramp.** Current Non-Pro1231/fb98b95f with normal-manager provider063925/JAR39f7299c actually confirms Media3 seven steps2000-to8000 and legacy Exo three to3850, sustained A/V/pause/held clock/resume/one42s seek. Separate exact-client2Mbps/100ms aggregate shaped delivery retains1000 through ordered/paused seek then recovers1250 at restored12Mbps; listener retired/network policy/stock20 unchanged. Preferences and matching power restored; temporary disconnected UI retirement is observed separately, not called idle from client0.403 JVM/19 custody/14 Python/strict APK prior gates retain scope; corrected keep-awake helper requires real restored receipt. Results/TRANSPORT-030/RESULT.md preserves exact builds, boundaries and intermediate failures. Both orders625 remove completed030; SETTINGS-006 remains focused next, no broad matrix/Pro175/Core/publication. |

| 624 | 2026-12-03 | User approves232 Web interruption; provider063925 and Web065732 are normal-manager installed with native/INI/stock20 preserved. Older Web WAR bytes did not prove loaded extraction; observed stale served HTML, timestamp preflight extended and fresh normal package now serves18 exact assets. Actual030/Web152 ramp gates are executable/in progress, not PASS. Matching automated keep-awake scope/restored receipt correction added to gate helper. Both orders reviewed624; focused settings/ramp rows remain before broad matrices. |

| 623 | 2026-12-03 | Add TRANSPORT-030 / ADAPT-006 / WEB-152 for confirmed healthy ramp beyond two changes. Shared policy/Direct/Web/Android custody all held lifetime caps; preserve cooldown/one-pending/failure bounds, verify each owner and actual consumers separately. Focused qualification follows SETTINGS-006 before broad matrices; both orders reviewed623. |

| 622 | 2026-12-02 | Added SETTINGS-006 and shared WEB-150:30s buffer default, profile/startup controls and saved-value preservation. Focused settings/load-control gates precede broad matrices; existing field prerequisites stay separate. Both orders reviewed622. |

- [x] **AUDIO-009 - Field EN/ES selection and long-press silence follow-up.**
  Reproduced124 local-menu EN1000Hz while Core remains ES/index1. Use bounded
  acknowledged stock audio commands/source inventory, learn omitted Pull selector
  from real replies, expose IJK audio ordinals, coalesce latest owned selection
  by revision, and fence only suspended Copy/IJK old-output EOF. Final129/336b9557
  Non-Pro install,899 JVM/one existing skip,113 Python,66-task clean build/strict
  1156-entry APK and actual per-build84 HDMI tones pass. Final129 Copy has seven
  tones, one225s seek and normal EOF/state5; native/HLS/other delegates keep their
  exact125–128 scope. Preserve original false receipts, including stale preparation
  snapshot and unavailable Fire OS hash utility; fresh state/SDK pull qualify them.
  210 preferences/raw hash/power/stock20/engines/INI restore; final0activity/encoders.
  Existing NBC ES sample is independently silent; no universal language claim,
  Pro update, publication or IJK encoded-Direct/HLS certification. See
  artifacts/results/AUDIO-009/FIELD_FOLLOWUP.md and FIELD_FOLLOWUP.json.
- [x] **AUDIO-008 - Transcoded Push field source-inventory follow-up.**
  PUSH-AUDIO-002/VCE-028 exact lease/load optional menu exposes original choices
  through STV/long-press with one encoded output. Actual Media3/legacy consumers,
  seek/source-reset, disabled-hook fallback and restoration pass on stock232.
  MCP-AUDIO-002 audio-only commissioning guard is qualified, test-only. Defaults
  remain opt-in; Pro175 plugins/hooks are not deployed or enabled here. Shared
  compact evidence and protected-byte audit are in AUDIO-009/FIELD_FOLLOWUP.*.

- [x] **AUDIO-009 - STV second-audio selection across transports.**
  Correct stock Push PID-to-ordinal routing, legacy Exo competing overrides and
  queue source selection for Core's single Seek.16 focused Non-Pro1222 rows/
  final1224 Copy and encoded-control rows, retained seek/new-source reset and
  six actual IJK440/1000Hz HDMI comparisons qualify supported scope. Copy's
  single HLS group uses the existing optional source-selection API without
  encoding; older Copy keeps decoder fallback.29 focused JVM/149 Python,
  clean66-task build/strict APK and exact settings/power/stock/idle audit pass.
  IJK encoded Direct/HLS remains disabled, not certified. Last IJK read-only
  retirement poll timeout remains explicit; independent fresh audit proves idle.
  Subsequently user-authorized Pro1217->124 install and launch are verified;
  exact APK and270 settings unchanged immediately after install. Whole-store
  signature changes on launch remain unqualified, not assumed runtime-only;
  no reset/reinstall or Pro playback matrix. No publication. See
  artifacts/results/AUDIO-009/RESULT.md and PRO_UPDATE.json.

- [x] **DIAG-018 - Transcoded Push recent network-rate accuracy.**
  Actual received-byte ACT/rolling10s AVG/visible PEAK replaces lifetime rate;
  JVM burst/owner/FLUSH/counter/stale regressions and Non-Pro1222 physical live/
  recorded graph evidence pass. Peaks reset across sources, no negative traffic
  or clamp hiding bursts. Fixed columns/units/bullets/colors and original power/
  settings restore. See artifacts/results/DIAG-018/RESULT.md; Web143 independent.
- [x] **TRANSPORT-029 - Buffer-report receipt margin.**
  Existing callbacks3500ms above provider3000ms receipt minimum, no new poller/
  bandwidth policy. Non-Pro1222 actual HLS2Mbps/100ms auto1000->1250/retained
  seek and Push800kbps auto down550/recover600/safe seek pass; temporary listeners/
  qdisc/protected20/preferences/power/site restore. Provider ADAPT-005 exact
  healthy trace and acute/repeated-pressure negatives pass; Web142 independently
  qualified. Immediate UI1 retained as non-idle; later guards wait for retirement.
  See artifacts/results/TRANSPORT-029/RESULT.md.

- [x] **AUDIO-008 - Transcoded Push source-audio inventory in STV.**
  Non-Pro1222/stock232092800 optional public TS hook exposes two source labels
  with one encoded output; actual HDMI440Hz/picture/CC, retained120s seek,
  new-source reset, disabled fallback and restoration pass. Provider lifecycle
  and exact optional-subtitle map defects fixed without Core/engine changes.
  Linked VCE-027/PUSH-AUDIO-001/MIM-PUSH-AUDIO-001/MCP-AUDIO-001 are scoped
  complete, not all-delegate AUDIO-009. See artifacts/results/AUDIO-008/RESULT.md.

- [x] **Checklist revision608** (2026-12-02): user starts full WEB-142 work,
  requests Chromium/WebKit startup/seek comparison and slow-link adaptive
  down/up retest. Add negotiated VCE-027/PUSH-AUDIO-001/native audio/MCP testing
  dependencies after proving stock transcode menu capability gap. Native Push
  PID-vs-ordinal reproduction/candidate pass and Pull control recorded; no
  all-path/physical-audio claim or Pro mutation. Both orders reviewed608.

- [x] **Checklist revision607** (2026-12-02): add DIAG-018, TRANSPORT-028,
  AUDIO-008/009 from four user reports; all testing explicitly Non-Pro only.
  Add Web applicability task WEB-142. Both orders607 put targeted audio/source
  fixes before reporting and the final affected matrix; no Pro/publication.

- [x] **TRANSPORT-027 - Compare other-path startup and seeks.** User requested
  other paths after preferring Transcoded Push. Completed606: current stock
  SIZE pairs remove750ms native Pull/SMB classification waits, retaining unknown
  fallback and explicit metadata. Baseline/frame phases and actual Push/Pull/
  basic Fixed/Copy/Direct/HLS/SMB compare; all four affected Exo/GSY delegates,
  forward/back/out-of-buffer/pause/captions and final audits pass scoped rows.
  Final1219/e67aa0e0 Non-Pro only,16natives/210prefs/power/stock20 unchanged,
  877executed JVM/1existing skip and133Python PASS. Pull repeated702–777ms vs
  clean1561ms; first1322ms retained. SMB seeks not claimed faster. One Direct409
  caption reservation rejection remains unlocalized; isolated retest passes,
  not a fixed-bug claim. See results/TRANSPORT-027/RESULT.md/QUALIFICATION.json,
  minimal active observation and recoverable retirement. No Pro/server/release.
  Later DIRECT-SEEK-002 follow-up (2026-12-18) changed only the stock-compatible
  FFmpeg plugin: completed-source metadata reuse and one fewer output-segment
  probe. The same Non-Pro Media3 HLS/Direct first-frame seek fixture passes;
  updated HLS samples are 3501/2701/2364 ms and Direct 3443 ms. These are
  variable samples, not a new client APK or universal speed claim. See the
  FFmpeg plugin's output/results/DIRECT-SEEK-002/RESULT.md.

- [x] **Checklist revision605** (2026-12-02): added authorized TRANSPORT-027
  other-path startup/seek comparison. Baseline and exact phases precede any
  client changes; focused gates and final Non-Pro restoration follow. Both
  execution orders reviewed605; existing completed matrices remain unchanged.

- [x] **TRANSPORT-024 - Trace and shorten the remaining startup critical path.**
  Completed scoped investigation2026-12-02/revision604. Non-Pro1217 same-clock
  owned startup/create/load/audio hooks, initial stock-FLUSH and stale-owner
  guards pass four Exo/GSY rows,871executed JVM/clean build/strict package,
  12phase tests. Picture1.24-1.53s differs from verifier3.2-4.3s; no additional
  safe serial wait proven. Current seeks646-825ms. Native START-003 correlates
  exact producer phases without cross-clock subtraction.210prefs/16natives/
  power/stock20/engines/INI/idle restored. See results/TRANSPORT-024/RESULT.md.
- [x] **TRANSPORT-025 - Implement and qualify keyframe-aware persistent seeks.**
  Native SEEK-003 external algorithm complete: bounded keyframe/header queue,
  audio overlap/fallback/source refusal, exact0/8/3 pixels, GOP15/60/120, selected
  AAC/CEA/clock/cancel/concurrency/parent-loss/EOF. Real warm bytes248-275ms vs
  baseline1051-1096ms, not display time. One original CPU/QSV exit unproven;
  diagnostic capture added, next8+24epochs pass, failure remains retained.
  No installed route. See results/TRANSPORT-025/RESULT.md and native003.
- [x] **TRANSPORT-026 - Implement and qualify full-GPU persistent processing.**
  Native SEEK-004 explicit QSV decode/VPP/encode, source-rate correction, exact
  A53 rational-PTS map/360payloads, field-motion oracle, selected AAC, repeated
  epochs/blocked-cancel/exact EOF/concurrent GPU owners/cleanup pass. Warm bytes
  161-175ms are component times only. Actual four Non-Pro Pull/Hardware output
  consumers/seek/Pause/HDMI pass, settings/fixtures/stock restored. Production
  custody/profile/session transitions remain unqualified, no route enabled.
  See results/TRANSPORT-026/RESULT.md and native004. No Pro/publication/Core.

- [x] **TRANSPORT-021 - Reduce remaining initial-start preparation delays.**
  Completed2026-12-02/revision602: provider STARTUP-CACHE-001 identity/single-
  flight cache installed normally on stock232013600/JAR835f5ab0. Public31.1s
  comparison385/403ms/four launches becomes49-95ms/zero. Matched Non-Pro start
  3291->2962ms is one variable sample, not universal cold-start proof. Native
  MIM-START-002 declines unsafe metadata caching without completed-writer truth.
  Compact evidence: artifacts/results/TRANSPORT-021/RESULT.md.
- [x] **TRANSPORT-022 - Reduce remaining caption reservation handoff delay.**
  Client1215 performs one same-worker ordinary404 renewal instead of another
  250ms tick. Stale/owned tail/cadence/backoff remain. Fail-before,17caption,
  871executed JVM/clean66task build/package, actual both Exo/GSY/full GPU/CEA/
  audio/seek/pause/EOF/public new Watch, HLS/host browsers and HDMI pass.
  Final preference210/ADB/power/stock20/engine/INI/sitefalse/idle audits pass.
  No Pro/publication. Exact results: artifacts/results/TRANSPORT-022/RESULT.md.
- [x] **TRANSPORT-023 - Qualify production-compatible persistent transcoding.**
  MIM-SEEK-002 pinned9/selectedAAC/TCP/CEA/clock/epoch/negative/backpressure/
  cancellation/concurrency/real QSV/CPU pixel oracle external tests pass.
  Readiness decision NO_GO: CPU-filtered warm first bytes1.04-1.31s versus
  current GPU-path consumer frames~0.7-0.9s; no full GPU/policy/plugin custody/
  actual persistent-consumer qualification. Conditional integration NOT done
  or claimed PASS. No installed/advertised new route. This closes a readiness
  study, not production feature implementation; exact boundary in
  artifacts/results/TRANSPORT-023/RESULT.md and native MIM-SEEK-002 results.

- [x] **TRANSPORT-017 - Measure and optimize existing transcoded start/seek.**
  Completed2026-12-02/revision599 on Non-Pro/stock232. Separate FLUSH/payload/
  prepare/decoder/frame witnesses: baseline already retained decoder; no guessed
  offset/replayed Seek/reduced reserve. Caption500ms client correction and
  optional obsolete-Push stop dependency qualify. Six paired seeks median
  2101.5->1035.5ms; initial Watch remains variable, not a cold-cache speed claim.
  Exact15rows/outliers/build/settings/stock proof in artifacts/results/TRANSPORT-017/.
- [x] **TRANSPORT-018 - Externally qualify persistent transcoder seeking.**
  MIM-SEEK-001 same opened decoder/encoder, independent keyframe/epoch/DTS/A-V/
  A53 and refusal oracles pass. QSV component357.818vs504.720ms; not consumer
  latency. Stock child stop/start boundary documented. Conditional production
  decision is NO_GO: pinned engine, continuous socket/mux/selected AAC/caption
  clock/backpressure/concurrency remain unqualified, so no unsafe integration.
- [x] **TRANSPORT-019 - Compare affected consumers and preserve fallback.**
  Current1214 Media3/legacy Exo/both GSY delegates: actual full QSV decode+encode,
  captions/audio, forward/back/pause/resume pass; real terminal EOF/public close/
  new Watch also pass without Seek replay. HLS control and host Chrome/WebKit
  pass independently. Optional capability/process boundaries pass native/provider
  negatives. Final210prefs/16natives/stock20/INI/engines/sitefalse/activity0
  verified; no Pro/physical Safari/VPN/Windows-runtime/publication claim.
- [x] **TRANSPORT-020 - Remove artificial ordinary-Push caption renewal wait.**
  Parent017:407ms reservation observation plus extra client500ms cooldown led
  to a fail-before regression.1214 removes only that legacy-ended cooldown;
  healthy250ms cadence, stale/owned Direct tail and failure/contention backoff
  stay unchanged. Clean66task build,870executed JVM/1existing skip, source/
  packaging/native preservation, current Non-Pro delegate/caption/EOF rows pass.
  Installed APK a2ffeb29; exact hash/receipt and raw retirement in017 result.

Completed2026-12-01/revision595: original acceptance/context retained below.
Scoped results and exact provenance: artifacts/results/TRANSPORT-009/RESULT.md.
Actual native consumers, protocol/ownership/strict negatives and shared startup/
pressure source lifecycle pass. Preserve platform/physical-VPN/closed-file limits;
rejected1212 reconnect is not adopted. No publication or stock-file replacement.

- [x] **TRANSPORT-007 - Optional native continuous HTTP/WebSocket TS transport.**
  When authorized, investigate a native DataSource feeding existing Android
  players, not a WebView or copied browser JS. Reuse WEB-135/137's qualified
  continuous MPEG-TS and exact-byte delivery concepts; distinguish continuous
  TS from HLS-over-WebSocket, which still waits for HLS segment publication.
  First evaluate existing shared FFmpeg/MIM and Web endpoints, source/producer
  ownership, authentication/capabilities and safe range witnesses; document any
  missing client/protocol capability before proposing a bounded optional plugin
  change. No stock Core/FFmpeg replacement or mandatory Web/MCP dependency.
  Prototype continuous HTTP first, then WS only as an explicit experimental
  option. Preserve hardware decoding, file-relative clock, captions, seek/source
  generations, pause intent and teardown. Bound buffers/credit/read waits;
  cancel stale work; exact-byte HTTP takeover must retain the same producer
  without duplicate bytes, an extra encoder or decoder reset. Strict refusal
  and selected-versus-actual diagnostics remain explicit. Cover Media3/legacy
  Exo and their GSY delegates; qualify other backends separately or display
  unsupported capability honestly. Do not silently change existing defaults.

- [x] **TRANSPORT-008 - Shared adaptation and recovery for the optional transport.**
  Dependency TRANSPORT-007's qualified ownership/byte contract. When authorized,
  reuse the existing MIM buffer-driven controller: send min/max at startup and
  report actual buffer state; do not add a competing client controller or rely
  on measured bandwidth. Qualify exact-generation in-place encoder changes and
  preserve clock/captions/decoder continuity. Where unsupported, remain visibly
  fixed-rate or use only a separately qualified bounded handover with at most
  a temporary second producer, never a permanently parallel rendition ladder.
  Test cold connection and later refill recovery, stale/duplicate callbacks,
  pause/seek/source replacement, disabled/old/missing provider and strict policy.
  WS is not called adaptive merely because bytes play. Keep HLS/native Push
  fallbacks and stock compatibility; plugin work only for a proven missing
  capability, never a Core patch. No production adoption without these gates.

- [x] **TRANSPORT-009 - Compare and qualify optional transport on Non-Pro.**
  Dependencies TRANSPORT-007/008; start authorized2026-12-01.
  First run bounded external/host contract tests, then affected Non-Pro/stock232
  physical gates. Match source, actual hardware encoder/decoder, bitrate,
  resolution and reserve against existing HLS and Transcoded Push; compare
  continuous HTTP and WS separately, including real HTTP takeover (not a WS
  PASS). Record repeated startup/seek distributions, control/producer/first-
  rendered-frame timing, failures/outliers, buffer/refill and adaptation.
  Verify captions on/off, audio/video, forward/backward/buffered seeks,
  pause/resume, live versus completed-file behavior, EOF, source/Stop cleanup,
  auth/capability/old-provider/strict negatives and bounded connection loss.
  Preserve user preferences, keys, stock hashes and other clients. Remote/VPN
  and additional devices require their own available/authorized rows; host or
  Web results never certify Android. Adopt only a demonstrated useful improvement;
  retain unsupported/failed rows honestly. Focused affected gates precede any
  broad release matrix. No Pro operation or publication implied.

- [x] **TRANSPORT-010 - Remote-first adaptive startup and safe seek-rate reuse.**
  **SCOPED COMPLETE2026-12-01.** Apply qualified WEB-138 / ADAPT-002 findings to existing HLS
  and applicable Transcoded Push; independent of TRANSPORT-007's new transport.
  Completed dependency MIM-QSV-002 repairs the measured SOURCE/1080p SDK floor;
  do not equate target acknowledgement with actual bandwidth or silently lower
  resolution. Explicit D1/2Mbps qualification is separate from that correction.
  Reuse optional shared MIM seed/healthy-rate memory and buffer-only controller,
  retaining saved min/max and recovery ceiling. Never raise a pressure-reduced
  rate just to seek, inherit another source's memory, duplicate browser policy,
  rely on measured bandwidth, or create a permanent parallel rendition ladder.
  Audit WEB-139's short-underrun/report-window finding for native applicability;
  do not assume Android drops the same events. Preserve already-qualified
  buffered HLS seeks, stock-owned clocks/captions, backend capabilities and
  old/missing-provider Fixed fallback; ordinary Push/Pull/SMB/Copy/DVD retain
  their existing paths. Compare matched startup/seek/refill and real encoder
  acknowledgements under bounded 2Mbps/100ms and800kbps/150ms-like delivery,
  keeping outliers, down/up recovery, pause/source/Stop/stale/strict negatives.
  Label host throttling separately from physical VPN and qualify actual Non-Pro
  output on Non-Pro. Web timings are not Android evidence. No Pro/publication.

- [x] **TRANSPORT-015 - Keep owned caption EOF out of legacy reservation custody.**
  Final009 reproduces HTTP seek409/direct_caption_slot_unavailable after a
  producer ends ahead of buffered playback; client caption state is `reserved`.
  `startClaimed` must never acquire a fresh legacy slot on404 or release. Keep
  queued tail presentation and explicit new-source/seek generations, fence stale
  responses, retain ordinary stock Push auto-renewal. Client-only correction,
  before/after JVM and focused Non-Pro tail/seek/EOF/caption/player gates, then
  rerun only affected final009 rows. No provider/Core/Pro change or publication.

- [x] **TRANSPORT-016 - Reopen ordinary Push capacity on post-EOF server FLUSH.**
  Final009/1210 reproduces a backward seek racing EOF: public stock clock lands,
  decoder stays buffering and the replacement encoder cannot deliver. Both Exo
  backends retain eos/EOS_STATE after FLUSH, so getBufferLeft advertises -1.
  Client-only reset for an existing ordinary Push player on authoritative FLUSH,
  preserving pause intent and excluding DVD/Pull/error terminals. Require
  before/after regression, both Exo families/delegates and the same physical
  short-fixture EOF-race seek with new FLUSH, real stock clock and recovered A/V.
 1211 restores actual bytes/frame after that FLUSH. The30s short-fixture hold
  also overruns actual terminal EOF: stock/SageMC completes its MediaFile and
  a subsequent Play is ignored.1212's attempted reconnect is rejected by real
  stock logs (ReloadPrepareMF/ReloadMF file=null), not adopted.1213 retains the
  bounded capacity repair and negative reconnect tests. Separate normal active
  seeks/pause/resume from terminal EOF/new Watch; never restart a closed file
  by guessing its position or replaying Seek. Record that unsupported control
  boundary honestly rather than manufacturing a terminal-seek PASS.
  No guessed decoder anchor, replayed Seek, provider/Core/Pro change or release.


Completed2026-12-01/revision594: compact results/TRANSPORT-011,012,013 retain
native cache/feedback and cross-client applicability evidence and exact bounds.
Final transport/EOF comparison remains in007/008/009/015/016.

- [x] **TRANSPORT-011 - Cached-first hardware capability lifecycle and recovery.**
  Completed MIM-CACHE-001 repairs the stale successful-preflight marker after an
  encoder device failure; client decoder selection cannot clear that cache.
  **SCOPED COMPLETE2026-12-01, revision594.** Apply WEB-139's connection cache. Audit client,
  shared MIM/provider and actual decoder/encoder ownership before porting.
  Keep successful capabilities through the connection rather than expiring
  during a recording/seek; disconnect, hardware-transcoding settings, executable/
  runtime/configuration changes and actual startup failure invalidate them.
  Automatic bitrate-only changes must not repeatedly probe. On a failed cached
  hardware initialization, permit only a bounded fresh probe/retry, preserving
  strict Hardware Only/fallback policy, exact producer/caption/clock ownership,
  cancellation and no duplicate encoder. DVD retry requires qualified complete
  replay/input custody; continuous Push must never overwrite already-exposed
  bytes. Do not copy a browser-only Java lease into Android or duplicate a
  provider-owned hardware probe. Test age, new connection, settings versus
  bitrate, reset/failure, old/missing plugin, each affected backend/transport
  and Non-Pro real output separately; no Pro/publication authority or Web PASS
  inherited as Android proof.


- [x] **TRANSPORT-012 - Preserve short underruns in native buffer feedback.**
  Source audit found continuous-Push callback/report forwards lacked player
  identity. Bind the existing ordered OPENURL owner and fence stale first-frame,
  underrun/report/release callbacks without adding a timer or competing policy.
  **SCOPED COMPLETE2026-12-01, revision594.** Audit whether HLS/Transcoded Push already
  retain a real underrun occurring and recovering between periodic reports.
  If needed report that observed event once per owned window, not invented
  bandwidth or repeated stale pressure. Reuse ADAPT-003's shared MIM pressure
  history; do not add a competing client algorithm. Preserve eligibility,
  pause/seek/source/Stop generations, unknown/stale reports, rate acknowledgements,
  cooldowns, floor/ceiling and handoff budgets. Qualify recurrent segment refills
  versus healthy/isolated stalls, then actual constrained-link down/up and seek
  recovery. Include audio/mux/request overhead when testing whether the user's
  minimum fits; never lower that minimum silently. Link TRANSPORT-010's remote
  gates without repeating unrelated matrices. Now authorized on Non-Pro.


- [x] **TRANSPORT-013 - Reconcile remaining Web improvements with Android.**
  Compare WEB-138/139/121 and WP15-002 against existing native transport,
  provider/DVD/audio/SPU/clock/fallback and diagnostics. Give every useful
  difference an implemented/already-present/inapplicable disposition, with
  missing implementation assigned a stable child. Native Android must not
  adopt browser MSE/HLS packaging or require the Web plugin for normal playback.
  Verify affected missing/old/current optional-provider boundaries on Non-Pro.



- [x] **TRANSPORT-014** (2026-12-01, revision591): negotiated source-aware
  Push startup/seek custody, provider PUSH-START-001 and native MIM-PUSH-START-001
  complete to Non-Pro/stock232/Linux QSV completed-source scope. Actual Media3
  and legacy Exo1000->250/seek250->300/newsource1000 and independent SDK rates
  pass; exact1208/manager210427/runtime0ccb, stock20/INI/engines/settings
  preserved. Initial db181bed secondary-caption-output scope bug corrected with
  a multi-output regression. See artifacts/results/TRANSPORT-014/RESULT.md.
  Current1209 explicit-refusal/error-screen correction and final009 remain
  independent gates, not inherited PASS. Both orders reviewed591.

Revision5882026-12-01: MIM-CACHE-001 dependency is scoped complete through
normal-manager232193704, exact runtime/20stock/INI and actual Non-Pro1207
WS->same-PID HTTP recovery/seek. Parent011 still owns broader retry/cache
qualification. Both orders588 keep cache->feedback->remote/native sequence.

- [x] **AUDIO-007 - Encode only the selected playback audio track.**
  Completed2026-12-01 with optional provider AUDIO-SELECT-001 and Web WEB-140.
  Explicit/default/language source identity is distinct from decoder/output
  indices, preserved across seek/rate replacement and reset with source epochs;
  original source choices remain exposed with one encoded track. Invalid,
  old/missing/retired-provider choices refuse before replacement; Copy/ordinary
  stock routes remain unchanged. Real first1000Hz/second440Hz/seek-retained440Hz
  output contains one AAC track and reduces matching D1 mux~930 to790-800kbps.
  Non-Pro1206/e924ac16 Media3, legacy Exo and both GSY delegates pass affected
  HLS/HTTP/WS, three seeks/paused seek and selected2; normal audio menu, HDMI
  selected440Hz/picture/CEA and HLS/WS in-place selection retention pass.
  Client-only progressive AAC-PCE repair corrects the reproduced5.1 startup
  failure without forced stereo/native/Core changes. Provider full suite,
  focused26JVM/19Python/build/package and final exact preferences/20stock/
  runtime/INI/sitefalse/activity0 checks pass. Web has independent host proof;
  no physical Safari/Windows/Pro/publication or overall transport certification.
  Evidence/scope/retirement: artifacts/results/AUDIO-007/RESULT.md.

- [x] **CAST-001 - Optional video-only Web-to-Vibe receiver feasibility.**
  Completed2026-12-01 to design/boundary scope, parent WEB-123. Existing Android
  diagnostics are GET-only and the manifest/dependency audit has no Cast receiver;
  do not turn MCP/debug controls into production casting. Official Apple/Google/
  Amazon contracts and an optional paired server-mediated SageTV-only design
  are recorded in docs/VIDEO_RECEIVER_FEASIBILITY.md. Separate receiver/client
  identities, consent, bounded credentials/commands, source authorization and
  stock/no-plugin playback remain required. No receiver implementation, physical
  cast, third-party app install, authentication weakening or universal support
  is claimed; there is no implemented route to mislabel device-qualified.

- [x] **TRANSPORT-006 - Apply qualified cross-client streaming findings.**
  Parent/dependencies WEB-136/137: each measured encoder/probe/startup/burst/
  buffer/seek/transport finding must have a separate Web/Android implemented,
  already present, inapplicable-with-reason or remaining-child disposition.
  Reuse FFmpeg/MIM ownership/capabilities, preserve fast Push/HLS/settings/stock
  and missing-plugin fallback; run only affected gates, never inherit browser
  PASS as Android/device proof. No Pro/publication authority from this task.
  **Closure2026-12-01:** F01-F08 reconciled in Web docs/STREAMING_LATENCY.md and
  artifacts/results/TRANSPORT-006/RESULT.md. Startup/IDR/burst/retained forward
  seek already independently qualified by TRANSPORT-002/003/005. New WS exact-
  byte BaseLoader and fragmented-MP4 initialization are browser-specific;
  no global probe/reserve cut or Android binary/device change justified.

| Revision | Date | Change |
|---|---|---|
| 621 | 2026-12-02 | Close scoped AUDIO-008/009 and optional source-menu dependencies after actual per-build84 HDMI tones, final129 Copy/normal EOF, stock/settings/power/idle audits. Preserve false original receipts, real-source silence and unsupported/field limits. Export cross-client native/transcoded actual-transport startup/seek Markdown. Both orders621 remove completed audio gates;028 requires new field evidence, no blind replay, Pro175 deployment or publication. |
| 620 | 2026-12-02 | Reproduce124 native Push mismatch: real local-menu EN tone while public STV language stays ES. Candidate125 routes native/owned Direct menu selection through acknowledged stock audio commands; source metadata enables native Push inventories independent of decoder backend. Add optional PUSH-AUDIO-002/VCE-028 source-menu bridge because one encoded output cannot enumerate omitted sources. Both orders620 prioritize targeted consumers and dependency qualification; all tests Non-Pro only, Pro124 untouched. |
| 619 | 2026-12-02 | Reopen AUDIO-009 for field EN/ES and long-press silence, AUDIO-008 for actual Transcoded Push inventory deployment. All further tests explicitly Non-Pro only. Current NBC second track independently measures digital silence; this does not dismiss the regression or establish all sources. Reuse existing 1000/440Hz encoded fixture with explicit EN/ES metadata and actual HDMI spectral checks; preserve prior scoped results. Both orders619 reviewed, targeted audio before unrelated matrices. |
| 618 | 2026-12-02 | User authorizes Pro update after Non-Pro qualification. Pro29/AFTKRT installs exact124/c5f758bf from1217,270 preferences match immediately after install and normal launch/identity pass. Full postlaunch signature parity remains unqualified, documented rather than silently waived. No server change, playback interruption, matrix or publication; both orders618 reviewed, graph unchanged. |
| 617 | 2026-12-02 | Close AUDIO-009 supported affected scope: final1224 Copy source selection/Media3 encoded control and IJK physical tones, native/encoded delegate rows, package/tests and exact restoration qualify. Retain disabled IJK and read-only poll timeout limits;028 original field failure remains unproven. Both orders617 reviewed; no next executable gate in this batch, Pro/publication unchanged. |
| 616 | 2026-12-02 | AUDIO-009 supported native/encoded rows pass; final client review finds owned Copy wrongly blocked from decoder audio. Add bounded1223 ownership correction/JVM regression and focused Copy consumers before closure, not a new server workaround or whole-matrix replay. Both orders616 reviewed; no Pro/publication. |
| 615 | 2026-12-02 | Close DIAG-018 physical live/recorded graph scope and029/ADAPT-005 actual native HLS/Push constrained recovery/retained-seek scope.028 current adaptive rounds pass, original field cause unproven and kept open for evidence. Continue only remaining AUDIO-009 affected rows; both orders615 reviewed, no Pro/publication. |
| 614 | 2026-12-02 | Close WEB-143's display-only shared parity after eight layouts/six installed Chrome-WebKit HLS-HTTP-WS/seek/hide-show rows/exact18served and stock/config/idle audit. Native DIAG-018 and source/audio/029 remain independent; both orders614 reviewed, no Pro/publication. |
| 613 | 2026-12-02 | Close AUDIO-008 and optional provider/native/Extension/MCP dependencies after actual Non-Pro STV, HDMI440Hz, seek/new-source/disabled fallback and restoration. Continue AUDIO-009, source/graph parity and029/ADAPT-005; both orders613 reviewed, no Pro/publication. |
| 612 | 2026-12-02 | Track WEB-143 for the user's prior full Web-update/ACT-AVG-PEAK request, paired with DIAG-018 rather than dropped when latency-only WEB-142 closes. Continue current source-audio qualification, then shared graph parity and native029/ADAPT-005 gates. Both orders612 reviewed; no inherited browser/device PASS or publication. |
| 611 | 2026-12-02 | Close WEB-142 requested host scope after actual serial LAN/slow-link/encoded-output/source transitions and protected-state audits. Move native audio dependencies, source/graph and029/ADAPT-005 acceptance back to first executable work. Browser1250 retained seek does not qualify Non-Pro; both orders611 reviewed, Pro/publication remain excluded. |
| 610 | 2026-12-02 | Link provider ADAPT-005 to TRANSPORT-029 after actual healthy1250kbps/6-8s Web buffer loses remembered rate on one refill dip and seeks at1000. Preserve client-first boundary: no falsified reserve or client override of private shared policy history; bounded MIM memory fix and installed consumer gates required. Both orders610 reviewed; no Pro/publication. |
| 609 | 2026-12-02 | Add TRANSPORT-029 from actual WEB-142 feedback receipts: client3000ms cadence can arrive just below MIM3000ms minimum and lose policy samples. Client-only margin/shared guard preserved, independent Non-Pro tests required. Latest Web work remains first; both orders609 reviewed, no Pro/publication. |
| 608 | 2026-12-02 | Start authorized Web startup/seek/slow-link parity and link bounded optional Push STV audio dependencies after proven stock inventory gap. Native client PID mapping and recent ACT/AVG/PEAK reporting in candidate1220; qualification continues on Non-Pro only. Both orders608 reviewed. |
| 607 | 2026-12-02 | Add DIAG-018, TRANSPORT-028, AUDIO-008/009 and linked WEB-142. Non-Pro-only testing; both execution orders reviewed and targeted audio/source fixes prioritized before final affected qualification. |
| 606 | 2026-12-02 | Close scoped TRANSPORT-027 other-path comparison and client-only native Pull/SMB SIZE metadata optimization. Final1219 four SMB delegates/Pull control, prior1218 affected Pull/transport rows,877executed JVM/133Python/strict APK and stock/settings audits retained. Unknown Direct409 reservation observation remains explicit, not fixed. Both orders606 remove completed priority; no Pro, Core/plugin mutation, publication or GPU-worker promotion. |
| 605 | 2026-12-02 | Add authorized TRANSPORT-027 other-path startup/seek investigation: baseline, isolate, bounded client correction, focused tests/build and affected Non-Pro qualification/restoration. No Pro, server mutation or external GPU promotion. Both orders605 reviewed. |
| 604 | 2026-12-02 | Close scoped024 startup tracing/critical-path review,025 external keyframe algorithm and026 external full-GPU qualification plus actual four Non-Pro output consumers. Exact callback/byte boundaries and unproven non-repeated CPU/QSV exit retained; no production persistent integration/default claim. Native START-003/SEEK-003/004 results, stock/settings cleanup and artifact retirement recorded. Both orders604 reviewed; no new executable batch row or Pro/publication/Core mutation. |
| 603 | 2026-12-02 | User starts all new suggestions:024 finer startup critical-path implementation/testing,025 keyframe-aware seek/preroll and026 full-GPU persistent worker. Native START-003/SEEK-003/SEEK-004 dependencies; implementation/focused tests before affected consumer matrix. Keep023 negative readiness result and existing stock/no-Pro/no-publication boundaries. Both orders603 reviewed. |
| 602 | 2026-12-02 | Close021 startup-cache and022 same-worker client qualification with actual Non-Pro Exo/GSY/CEA/audio/EOF/HDMI and host browser controls, preserved settings/stock and final idle audit. Close023 external pinned9/AAC/TCP readiness study with explicit production NO_GO, not integration PASS: CPU-filtered worker slower and GPU/policy/custody/consumer requirements missing. Both orders602 remove scoped completed work; compact records precede raw retirement. |
| 601 | 2026-12-02 | Link provider STARTUP-CACHE-001 after controlled31s expiry repro costs385/403ms and four native launches; identity/single-flight fix, provider suite and normal-manager232 install pass; repeat shows49-95ms and zero relaunches. Client1215 immediate legacy renewal passes first rows/871executed JVM. Pinned9 continuous selected-AAC worker qualification in progress, not advertised. Same dependency order reviewed601. |
| 600 | 2026-12-02 | User starts all three follow-ups021/022/023: initial startup isolation, client-first caption handoff, then pinned-library/AAC/continuous persistent qualification with explicit fallback. Add native MIM-START-002/MIM-SEEK-002 dependencies; focus affected consumer gates after implementation, no Pro/publication/Core changes. Both orders600 reviewed. |
| 599 | 2026-12-02 | Close017/020 measured client renewal/optional obsolete-output work and019 affected1214 consumer gates with exact restoration; close018 external experiment with explicit production NO_GO, not a shipped persistent route. Fifteen rows,870JVM, native/provider/browser controls and independent final audits retained compactly. Both orders599 remove completed work; unrelated prerequisites remain. |
| 598 | 2026-12-02 | Add client-first TRANSPORT-020 after phase logs reveal407ms caption listener wait and source review finds extra500ms legacy renewal cooldown. Remove only that delay, preserve owned EOF/stale/backoff/cadence; focused regressions and current-candidate affected device gates precede closure. Both orders598. |
| 597 | 2026-12-02 | Add bounded PUSH-STOP-001/MIM-PUSH-STOP-001 dependency inside017 after baseline localizes wait upstream. Both wrappers/native suite/provider tests and manager232 exact-byte installation pass; affected actual timings still running. External same-context QSV prototype passes component scope, not production integration. Both orders597 reviewed. |
| 596 | 2026-12-01 | Add authorized TRANSPORT-017/018/019: phase measurement/client-first optimization, external persistent-seek prototype and conditional shared-provider integration, then affected Non-Pro comparison. Both orders596 reviewed; stock Core/defaults remain protected. |
| 595 | 2026-12-01 | Close scoped007/008/009/010/015/016 after exact1213,869 Core/shared tests, affected Exo/GSY tail/seek/EOF/negative and two QSV comparison rounds. Final independent stock20/settings210/natives16/sitefalse/zero activity and sessions pass. Preserve failed intermediates and terminal closed-file boundary; rejected1212 reconnect withdrawn. Both orders595; guarded raw retirement and final manifest checks complete. |
| 594 | 2026-12-01 | Close scoped011/012/013 with native cache/owner regression, real shaped HLS/Push recovery/seek and Web dispositions. Final007/008/009/015/016 remain; rejected terminal reconnect is not adopted. Both orders594 reviewed. |
| 593 | 2026-12-01 | Add TRANSPORT-016 from actual1210 final009 Push backward seek racing EOF: new FLUSH/stock clock lands, but retained client eos advertises -1 capacity. Both Exo client-only correction and focused physical proof precede final matrix. HLS/HTTP owned-caption EOF/backward seek now passes; other affected rows still running. Both orders593 reviewed; do not convert the failed Push row into PASS. |
| 592 | 2026-12-01 | Add TRANSPORT-015 from actual final009 HTTP seek409: startClaimed caption404 improperly enters legacy auto-reserve; failed client state is reserved and blocks the next owned replacement. Client-first owner/tail/legacy-renewal correction plus before/after tests comes before affected final matrix. 1209 HDMI has advancing PTS52.986->58.992/CEA52->58 and non-silent audio; not a failed seek PASS. Both orders592 reviewed; current failure evidence retained. |
| 591 | 2026-12-01 | [x] TRANSPORT-014/PUSH-START-001/MIM-PUSH-START-001 scoped complete: actual Media3/legacy Push and independent SDK1000->250/seek250->300/newsource1000, final0ccb wrapper/manager210427. Initial planned1000 status on db181bed was NOT applied-rate proof; secondary-output placement defect corrected/regression tested. Full evidence/limits in results/TRANSPORT-014. Both orders591 remove014; current1209 native refusals/final009 stay open. No Core/Pro/publication. |
| 590 | 2026-12-01 | MIM-QSV-002/WEB-141 scoped complete: steady actual packet/decode/cadence/CEA, Non-Pro Source800kbps/150ms250-safe seek/recovery300 and both host-browser16 stages retain1080p/one AAC. Cold HTTP recovery is not WS startup PASS; actual later WS is observed. New0.4.22/db181bed and APK1208/6ce1f08b install through manager203953/05d665f4, preserve211prefs/16natives/20stock/INI.014 physical Push already acknowledges1000 startup; reduced-seek/source and final affected matrix still running, not closure. Both orders590 retain focused dependency before matrix; no publication. |
| 589 | 2026-12-01 | Source800kbps/150ms native HLS now reaches stable playback, preserves250kbps on seek and recovers300 at restored capacity, no silent resolution change. Current HTTP/WS decoder EOF and real same-producer takeover pass; both host browsers low-QSV output/seek/quality pass, requested WS cold HTTP recovery remains separately labelled. Add014/PUSH-START-001 for real missing Push maximum-on-every-launch behavior; client cannot choose a source-qualified encoder bitrate before stock Core starts it. Both orders589 put focused dependency first, retain affected-only final matrix. No provider checkpoint closure/publication. |
| 588 | 2026-12-01 | MIM-CACHE-001 dependency scoped complete: full native regression/both wrappers/manager232193704 exact bytes/20stock/INI and actual Non-Pro1207 WS-to-HTTP same-producer recovery/seek. Parent011 still owns broader client cache/retry acceptance. Both orders588 preserve dependency sequence; remaining executable gates continue, no publication. |
| 587 | 2026-12-01 |012 adds bounded Push feedback source identity; focused window/owner tests pass, physical qualification pending. Isolated QSV candidates now decode cleanly at250/550/1000/4000 with measured steady288.8/566.8/997.3/4055.3kbps; caption-safe system-memory550 also passes546.7kbps/A53. Low-rate1080p loses detail, not a hidden resolution change or hard bandwidth guarantee. Add Web WEB-141 counterpart. Both orders587 retain cache->feedback->remote/native sequence; no publication or provider-only completion. |
| 586 | 2026-12-01 | Continue the full remaining authorized Android list. Add owning MIM-CACHE-001 dependency to011: actual device failure leaves a stale successful preflight marker and Linux quarantine omits render identity. Both orders586 keep011 first, followed by feedback/remote/native qualification. Source ownership review confirms Android prepare is connection-scoped; no duplicate client hardware probe or Core change. |
| 585 | 2026-12-01 | Close AUDIO-007/provider AUDIO-SELECT-001 to affected Non-Pro/stock232 and host-Web scope: one selected encoded audio, distinct source IDs, retained seeks/in-place control, client AAC-PCE repair, actual HDMI/tone proof and exact settings/stock/runtime restoration. Both orders585 remove completed audio qualification; cache/feedback/remote and native lifecycle/comparison tasks remain open. No inherited physical Safari/Pro/publication or actual low-QSV-rate PASS. |
| 584 | 2026-12-01 | AUDIO-0071205 Non-Pro HLS/three seeks/paused seek/HDMI440Hz passes; Web counterpart host scope complete. Native HTTP uncovers valid AAC5.1 PCE reaching a progressive extractor without the existing HLS repair. Reuse that bounded client boundary in both Exo families, preserving real channel layout/sample bytes and ordinary paths. Both orders584 keep the affected native correction first; no Core/provider workaround or invalidated HLS proof. |
| 583 | 2026-12-01 | Web counterpart WEB-140 completes implementation/installed host Chromium/WebKit HLS/WS scope: exactly one AAC track and source identity through seek/quality in16 stages; no physical Safari or Android PASS inherited. AUDIO-007/provider remain open for corrected1205 Non-Pro qualification. Both orders583 explicitly put selected-audio device proof before cache/feedback/remote comparisons; no Pro or publication. |
| 582 | 2026-12-01 | Add user-requested AUDIO-007, shared provider AUDIO-SELECT-001 and Web WEB-140: encode only the selected audio track, retaining selection across seek/adaptation. Measured Direct maps all audio; client output selection alone cannot remove server encodes. Both orders582 place this bounded cross-client dependency before final remote/transport comparison. Implementation and affected physical/browser evidence pending, no publication. |
| 581 | 2026-12-01 | Close CAST-001 feasibility only with official platform/source boundaries and paired SageTV-only design; no receiver implementation or cast PASS. Add measured MIM-QSV-002 dependency to010: SDK clamps requested550 to2146 at1080p. D1/2Mbps physical row passes separately. Both orders581 remove completed feasibility and keep the encoder dependency before low-rate comparison/adoption; field/device/account/publication limits remain. |
| 580 | 2026-12-01 | User explicitly starts all Android tasks and full affected Non-Pro tests, superseding007..012 task-only holds. Add013 remaining Web/native parity audit and CAST-001 optional authenticated video-only receiver feasibility from WEB-123. Both orders580 prioritize shared lifecycle/feedback and existing transport corrections before new transport and final affected matrix. Preserve field/device/account prerequisites and publication hold. |
| 579 | 2026-12-01 | Add user-requested TRANSPORT-011 cached-first hardware lifecycle/settings invalidation/bounded reprobe and TRANSPORT-012 short-underrun feedback/shared-policy parity. Both planned/not started. Conditional orders579 put focused011/012 before010 remote gates, then independent007->008->009; no Android runtime/build/device mutation. |
| 578 | 2026-12-01 | Add TRANSPORT-010 remote/VPN startup/seek parity on existing HLS and applicable Transcoded Push, independently of007. User requested task only; PLANNED_USER_HOLD/NOT_STARTED. Both conditional orders578 place010 before the separate007->008->009 sequence; no Android code/build/device/server work starts. |
| 577 | 2026-12-01 | Add TRANSPORT-007/008/009 for optional native continuous HTTP/WS TS, shared adaptation/recovery and matched Non-Pro comparison. Explicit user instruction: tasks only, DO NOT START; all PLANNED_USER_HOLD/NOT_STARTED. Both conditional orders577 reflect007->008->009 without authorizing implementation, build, device/server work or publication. |
| 576 | 2026-12-01 | Close TRANSPORT-006 cross-client applicability review after WEB-136 comparisons and WEB-137 exact-byte HTTP recovery gates. All F01-F08 have separate dispositions; applicable shared wins already exist, new WS/MSE details are browser-specific. Remove this dependency from both next-action orders576; preserve existing device evidence, no new Android runtime/Pro/publication claim. |
| 575 | 2026-12-01 | Added WEB-137 dependency/finding F08 to TRANSPORT-006 after actual browser timeline reproduced an initial WebSocket connection stall. Qualify a client-only same-producer HTTP recovery before comparative closure, then reconcile native Android applicability. Both orders575 reflect this dependency, not new Android/device PASS. |
| 574 | 2026-12-01 | Added TRANSPORT-006, dependent on WEB-136, for the user's requirement that every useful streaming finding receive separate Web/Android implementation and qualification status. Reconciled both orders; focused affected gates precede any new broad matrix. No Android code/device change or inherited browser PASS. |
| 573 | 2026-12-01 | [x] **TRANSPORT-005 - Reuse qualified hardware/caption pipeline for Push.**1197/d4e0d5c4 completes optional caption-safe GPU processing, signed visible-only net Buffer Rate, compact Health and honest graph bitrate. Stock pre-FLUSH encoder replacement reproduced/corrected through negotiated public profile and bounded native caption wait, not Core changes. Three Non-Pro Push GPU/caption/three-seek rows plus HLS control, independent HDMI/audio,24JVM/33host/full native/provider/build/APK pass;211prefs/CC/power/sitefalse restored and stock20 unchanged. Requested Pro exact APK/16natives/read-only advancing175 playback pass;270entries remain but full preference-digest preservation is UNQUALIFIED after overlapping activity, with minimal evidence active, no guessed settings restore/old232 replay. Both orders573 remove completed affected gates; independent observations/backlog and publication hold remain. Compact artifacts/results/TRANSPORT-005/RESULT.md owns exact scope/measurements/retirement. |
| 572 | 2026-11-28 | Add TRANSPORT-005: reuse qualified optional caption-tap full-GPU processing for continuous Push and repair absent graph-only bitrate; Non-Pro first, guarded232 plugin update and approved Pro stop/resume. Stock/INI/ordinary fallback preserved. |
| 571 | 2026-11-28 | Close TRANSPORT-004 after exact1195 Pro installation/readback/foreground startup,270 unchanged saved settings,16 unchanged natives and original power preserved. Both orders remove deployment next-action; no playback/server/publication change. |
| 570 | 2026-11-28 | Add explicitly requested TRANSPORT-004 Pro installation only; preserve selected modes/settings, no server mutation/publication or broad playback matrix. |
| 569 | 2026-11-28 | Close TRANSPORT-003's requested Non-Pro/stock232 scope after six affected physical rows and final restoration. Remove it from both next-action orders; no unrelated matrix, Pro mutation or publication. |
| 566 | 2026-11-28 | Add TRANSPORT-003 on explicit completion request. Safe stock-format custody investigation precedes provider/runtime implementation and focused Non-Pro consumer gates. Preserve completed TRANSPORT-001/002 evidence, no Pro or publication. |
| 567 | 2026-11-28 | User requests general local/repository plugin installation through MCP. Add owning MCP-PLUGIN-INSTALL-001 commissioning prerequisite before the next provider deployment; preserve actual TRANSPORT-003 Media3 A/V/seek/down-up proof, with remaining delegate/fallback gates still open. No Pro or publication. |
| 568 | 2026-11-28 | MCP-PLUGIN-INSTALL-001 qualifies manager26 on stock232: general catalog/local/repository direct installation and affected refusal/job/readback/stock guards pass. Remove the commissioning prerequisite; keep TRANSPORT-003 remaining delegate/fallback/physical gates open and preserve the passing Media3 row. No Pro/publication. |

- [x] **TRANSPORT-004 - Install qualified1195 on Pro.** User explicitly
  supersedes Non-Pro-only restriction for this installation, not a device
  matrix. AFTKRT29/API30 exact package/canonical61c02d21 readback and foreground
  startup pass, from1184/22c26f2a to1195/code2101195. All270 existing settings,
 16 native libraries and original stayOn0/timeout300000 preserved; no new keys.
  ADB authorization reads0. Before/after disconnected, exact clientID32 retained.
  No transport/server selection, recording control, server restart/publication.
  Initial staging path typo and hash-literal typo refused before installation;
  actual verified candidate bytes never differed. Compact artifacts/results/
  TRANSPORT-004/RESULT.md and VALIDATION.json retain results; raw/oldAPK/helper
  retire recoverably with exact RETIREMENT mapping. Both orders reviewed571.

- [x] **TRANSPORT-003 - Qualify optional per-stream Push encoder control.**
  Original requested acceptance: preserve stock Core/original FFmpeg and ordinary
  modes; prove supported stock format custody, never source/newest/PID guessing;
  optional buffer-only provider control with bounded exact-generation ACK;
  honest fixed-rate fallback; affected isolation/stale/duplicate/teardown tests,
  Non-Pro startup/seeks/pause/captions/HDMI, no unrelated matrix/publication.
  Completed six rows on1195/code2101195/61c02d21: Media3, legacy Exo, both GSY
  delegates, disabled-provider Push and unaffected HLS. Final provider20dbbfc5/
  nativec388c208; the standalone legacy row used the preceding provider build,
  final GSY legacy requalifies the same delegate after final guards/cleanup.
  Nine measured fresh Push seeks606–1097ms; same generation510-2732344891
  muxed output4357/3310/4081kbps for targets4000/3000/3750 (includes TS/audio).
  AAC PCE startup defect corrected by restoring stock stereo default, not Core.
  Independent HDMI source/captions advance, nonsilent audio;51.268s reserve.
  Build/package,38 focused JVM,27 host and owning provider/native tests pass.
  All211prefs/16natives/power/sitefalse restore, final activity/producer/auth0,
  stock20 unchanged. Scope/limits and raw provenance in artifacts/results/
  TRANSPORT-003/{RESULT.md,VALIDATION.json}; raw retirement recorded separately.

- [x] **TRANSPORT-002 - Finish affected Non-Pro transcoded playback timing.**
  Source/parent: requested faster startup/skipping after TRANSPORT-001/HLS-008;
  Non-Pro only, no Pro mutation. Measure nonblocking Watch and single ordered
  seeks, distinguish provider/backend/frame timing, keep stream/caption/clock
  custody and rejection safety, qualify affected transports/delegates, restore
  settings and preserve stock Core. Final1190/d6f93cc7: both Exo families HLS
  initial frame3210/2972ms from provider begin; six retained seeks199–275ms,
  forward/backward replacement, pause/paused seek/resume, captions/HDMI and
  4000kbps retained. Transcoded Push observed A/V1732/2331ms; three Media3 public
  seeks prove new FLUSH/file clock/A-V, actual frame587/648/592ms after FLUSH.
  GSY delegate functional evidence remains applicable. Keep50s Push ceiling,
  ordinary routes and raw Teletext replacement; no adaptive continuous Push
  custody/instant arbitrary-seek/WAN claim. Diagnose/correct stale owned PC66
  test proxy and exact restoration bug; remove failed connection-close hypothesis
  without reducing HTTP timeouts.91JVM/78host/43SDK/build/strict APK pass,211prefs/
  16natives preserved, zero owned provider sessions. Compact scope, corrected
  test-oracle failures and retirement in artifacts/results/TRANSPORT-002/RESULT.md.

| 565 | 2026-11-28 | [x] TRANSPORT-002 affected Non-Pro/stock232 scope complete on1190/d6f93cc7. Actual HLS frame199–275ms/Push FLUSH587–648ms, both Exo families and prior GSY delegates, A-V/captions/HDMI/paused controls pass. Same-APK comparison proves8s wait was our stale test proxy; exact failure restoration and frame-event oracle corrected, not a claimed encoder fix.91JVM/78host/43SDK/build/strict APK/settings/native checks pass. Both orders565 remove completed targeted work; preserve original STALL-001 and deferred producer custody. No Pro/Core/plugin/publication/full-matrix replay. |

| 564 | 2026-11-28 | Add TRANSPORT-002 for requested Non-Pro-only startup/skip improvement and affected Push/HLS gates. Focused timing precedes changes, then compile/unit/device validation; no Pro/publication/full-matrix replay. |

- [x] **TRANSPORT-001 - Separate continuous Transcoded Push option.** User
  explicitly requested a new choice, not changing existing Push/Fixed/HLS.
  Existing stock Fixed/Always/basic Push, encoded MPEG-TS, separate preference,
  reported selected/actual route, no owned HLS/token/session, preserved saved
  values and shared main/long-press capability reasons are implemented. Final
  1184/22c26f2a actual Non-Pro/stock232 VAAPI encode, A/V/HDMI,45.169s reserve,
  pause/resume and single ordered stock-owned forward/backward seeks pass.
  No invented decoder anchor, Core change or silent Pull PASS. Adaptive/manual
  in-session bitrate and per-client encoder controls remain unavailable until
  exact continuous producer custody is qualified. No all-platform claim.
  artifacts/results/TRANSPORT-001/RESULT.md retains limits and corrected harness
  assertions; raw completed evidence retires recoverably. Both orders563.

- [x] **HLS-008 - Keep SageMC's HLS seek marker stable and exclude seek warmup
  from bitrate pressure.** Pro's actual Fixed/HLS logs and Non-Pro baseline
  reproduce150s stale backward-Comskip marker. Final1184 holds requested/accepted
  pending marker separately from raw decoder/frame evidence; current frame alone
  completes it. Generation/cancel/rejected/superseding guards and callback-only
  ten-second adaptive warmup pass focused tests. Real same-route Non-Pro Comskip
  lands with stable marker, advancing A/V and4000kbps across45s. Graph uses
  accepted `Bitrate: 4000/4000kbps`, fixed fields and no `(presented)` suffix.
  Pro deployment/relative1042665ms resume were approved and verified with270
  preferences preserved; user subsequently changed/stopped it and directs only
  Non-Pro work. No universal LAN-downshift/initial-startup-latency fix or unlimited
  recovery claim; two-handoff policy unchanged. Candidate physical resource-
  refusal probe is inconclusive after user freed Pro slot, not falsely PASS.
  Unit rejection/custody gates pass. Preserve unique startup/performance/old
  Push-failure evidence; no Core/provider/global INI change. Detailed result:
  artifacts/results/HLS-008/RESULT.md. Both orders563 remove completed priority.

| 563 | 2026-11-28 | [x] HLS-008 / TRANSPORT-001 affected Non-Pro/stock232 scope complete on1184/22c26f2a. Exact HLS marker/warmup/bitrate, continuous VAAPI/MPEG-TS Push,45.169s reserve, two single stock-owned seeks/pause/A-V/menu/HDMI and protected preferences pass.44JVM/161host/193MCP/clean66tasks/strict1156entries pass. Pro approved update/resume preserved270keys; user then changed/stopped it, latest work Non-Pro only. No runtime adaptive Push, universal latency/LAN/vendor/publication claim. Both orders563 remove completed priorities; retained observations/independent backlogs remain. |
| 562 | 2026-11-27 | Add TRANSPORT-001 on explicit request: independent Transcoded Push preference, stock-owned continuous MPEG-TS/basic Fixed epoch, no silent HLS relabelling or global preferences migration. HLS-008 focused regression remains first; new transport qualification follows before broad matrices. Both orders562 reviewed. No Core/server update or adaptive Push qualification claimed. |
| 561 | 2026-11-27 | Add HLS-008 from actual Pro Fixed/HLS/SageMC backward-Comskip marker bounce and LAN downshift, not ordinary Push. Capture exact Pro232 logs/current HLS3750kbps/handoff-budget without playback mutation; prioritize client clock/seek-warmup investigation and Non-Pro reproduction. Add user Active target/ceiling compact graph request. Both orders561 put focused regression before broad release matrices; no Core/server/config changes. |
| 560 | 2026-11-27 | STALL-001 separate live-switch diagnosis: Pro1182/stock175 remains connected but no active player/new load. Owned UI66628429/66.6 The Doctors waits for capture data; OpenDCT repeated EOF/probe errors/no video/zero packets. Actual RF programme list omits66.6 while cached lineup advertisesRetroTV, supporting unavailable/stale service inference, not a client decoder or display regression. Read-only captures/compact LIVE_SWITCH_REVIEW retained; original delivery-gap cause stays open. No Watch/Seek/tune/reset/restart/configuration/code changes. Both orders560 reviewed, dependencies unchanged. |
| 559 | 2026-11-27 | [x] **DIAG-017 anchored-column follow-up COMPLETE/user accepted.**1182/code2101182/3b148cb5 installed/hash-verified Pro29/AFTKRT/API30/stock175/own UI444556303032. All graph rows monospace, four-character right-aligned numbers, fixed adjacent unit slots rate4/bytes2/percent1/time1, exact space-bullet-space, labelled blue/orange CPU colours, s through99.9s then m, truthful100%/unknowns, decimal KB/MB/GB capacity. Graphs fit longest reserved-column row plus24dp margin (240dp minimum/65% viewport cap); information width unchanged.105source/8formatter JVM/clean66tasks/strict1156entries/16unchanged natives PASS.270preferences preserved/no new keys. Pro had explicitly exited: original-resume gate refused before mutation; install succeeded, generated web-status-only oracle corrected with exact-key test and successful read-only requalification. No invented Watch; NBC66613871 already playing at visual gate. Video2106→3784/audio1150→2026/50.959s reserve/same generation1/zero reconnects. Six captures retain CPU anchors263/305/458px and Free unit627px, including32.4KB→3.8KB. Both orders559 remove follow-up; no unrelated matrix replay/server/plugin/Core/playback-policy/publication changes or STALL-001 cause claim. Compact PADDING_RESULT.md/PADDING_CLEANUP.json preserve evidence; owned reviewed raw/helper retired recoverably under root deleteme. |
| 558 | 2026-11-27 | Reopen DIAG-017 per explicit user clarification: restore numeric leading padding (`: 99.9%` / `:  9.9%`) and anchored units/following labels across all measurements.1180's unpadded fields did not meet this clarified requirement. Four-character numeric columns with type-specific fixed unit widths, scalar/unknown/100% boundary tests, preserve labelled colours/three rows/stock playback. Both orders558 reviewed, dependency/matrix order unchanged; build/device qualification pending. |

| 557 | 2026-11-27 | [x] **DIAG-017 CPU-colour/compact-format follow-up COMPLETE.** Final1180/code2101180/0a6c2358 installed/hash-verified on Pro29/AFTKRT/API30, stock175/owned UI444556303032. Include Vibe: label/value in blue, Other: label/value in orange, preserving value typeface and neutral separators/Total. Latest user format supersedes1178's padded columns: exactly one space after colons/around bullets, no number/unit gap or numeric padding; time one decimal s through99.9s then minutes/m, percentages one decimal/adjacent %. Fixed720px panel/three rows/green buffer retained.104host/5formatter JVM/clean66tasks/strict1156-entry APK/16unchanged natives PASS.270prefs unchanged/no new keys, original66613868 resumed; install video1→350/audio30→238, separate visual video1337→1823/audio752→1004/50.803s reserve/same connection/zero reconnects. Two actual screenshots verify colours/single spacing/compact unpadded values; minute boundary unit-tested, no buffer-policy manipulation. An obsolete interleaved-build API mismatch rejected before installation; final serialized build passes. Both orders557 remove completed follow-up without unrelated matrix replay. Evidence artifacts/results/DIAG-017/COLOR_RESULT.md/COLOR_CLEANUP.json; reviewed owned raw/helper retired recoverably per root report. No server restart/Core/plugin/playback-policy/publication change or original STALL-001 fix. |

| 556 | 2026-11-27 | Reopen **DIAG-017** for the user's Pro CPU-label colour correction:1178 colours values but not Vibe:/Other: prefixes. Include each label in its existing blue/orange span without changing layout, numeric typeface, settings or playback. Focused source/build/package and Pro visual/resume checks before closure; both orders556 reviewed, no dependency/matrix change or server restart. |

| 555 | 2026-11-27 | [x] **DIAG-017 COMPLETE.** Final1178/2101178/7d74b00f installed/hash-verified on Pro29/AFTKRT/API30 with stock175, owned UI444556303032. Correct default Push buffer ceiling for both Exo/GSY delegates, preserve actual DVD/Pull/Fixed/Direct/HLS/SMB target branches, omit fake Pull/SMB byte counts and missing-target text; video bitrate target remains owned-transcoding-only. User-approved original three single-line rows, Network/Buffer/CPU dash headings, bullet separators, Active:/Peak:, Health: current / ceiling, Free, no Target: label or value/unit space. Fixed mode/viewport width, left-aligned labels, compact five-character leading-padded numeric/unit monospace spans and unit scaling.103source contracts/4formatter JVM/clean66-task build/strict1156entries/16unchanged natives PASS.270preferences unchanged/no new keys; only exact generated connect receipt advances. Original66613868 resumed; install video1→359/audio38→242, separate final visual video1675→2188/audio928→1196/50.954s reserve/same connection/zero reconnects; all rows visible and stable720px panel/bar.1174 rejected extra rows superseded; exact-key installer and UTF-8 test-oracle corrections documented, not hidden. Both orders555 remove completed priority, unrelated matrices preserved. Compact artifacts/results/DIAG-017/RESULT.md/CLEANUP.json retain evidence; reviewed raw/helpers retired recoverably per root report. No server/plugin restart/change, buffer/seek/recovery policy, publication or original STALL-001 cause fix. |

| 554 | 2026-11-27 | Add DIAG-017 from user's current Pro empty buffer graph. Read-only exact Pro29/AFTKRT/stock175 screenshot/state prove selected dynamic/actual Push, GSY/Media3 hardware MPEG-2,50.1s reserve and empty target-unavailable graph; no playback mutation. Both backend queries omit the installed default load-control target. Prioritize reporting-only correction/source/build/affected Pro gate, keep DVD/Pull/HLS behavior and user settings. Pro interruption/installation approval requested asynchronously; no175 restart authority or speculative stall fix. Both orders554 updated. |

| 553 | 2026-11-27 | STALL-001 diagnosis/cleanup progress: inspected two remaining automatic reports, CRC/internal SHA pass; five unique retained incidents, not eight new failures. Three schema3 ordinary-Push stalls10.942..13.765s show stopped same-socket receive/ack progress,18-byte unacknowledged send and increasing retransmissions/backoff; recovery without reset, no full client buffer/blocked local write. Exact network/device/server cause remains unproven; pre-Extension31 bundles lack paired historical server evidence. User explicitly requests deletion after inspection: two exact SHA-verified server ZIPs274793bytes removed with recoverable root deleteme backups, folder empty at readback; normal server logs/settings/recordings/capture unchanged. Compact results/STALL-001/AUTOMATIC_REPORT_REVIEW.md and AUTOMATIC_REPORT_CLEANUP.json retain findings/hashes. Reviewed raw/helper retirement recorded in root CLEANUP_REPORT. Both orders553 reviewed, dependency graph unchanged; parent remains open, no speculative fix/restart/build/install/commit/publication. |

| 552 | 2026-11-27 | [x] **DIAG-016 / VCE-025 / MCP-DIAG-PAIR-001 COMPLETE.** Pro1172/b4436623 installed/hash-verified,265preferences and user settings preserved; automatic uploads/Push capture/file logging ON, periodic server false. Normal manager Extension31/a4cb4711 and MCP24/e9d28efb loaded on stock175; user renewed restart approval, pre1recording/1UI, immediate UNKNOWN after MCP self-update,26 protected hashes identical, no further restart authority. Server capture false->true by authenticated MCP CAS/readback, stale/unconfirmed writes refuse with unchanged true. Six physical upload/off/unavailable/retention/reenable/A-V rows pass on new stack, video2984->5463/audio1608->2900. Actual paired ZIPs share exact ID/base timestamp and parent SHA; CRC/internal hashes/privacy/real119101/119176-byte server log tails/pusher threads/public CPU/heap/disk/activity/separate clocks and immutable duplicate receipt PASS. Local10Extension Java+3API Python/7MCP Java+15Python/21Android JVM/build/strict/source gates pass. Corrected two harness assumptions: short configured value inside literal public namespace, and existing stale-CAS500 exact error versus assumed409; no receiver/privacy weakening or production code change for those oracle corrections. Both orders552 remove completed priority. Compact result artifacts/results/DIAG-016/RESULT.md; reviewed completed/corrected raw retired recoverably per root CLEANUP_REPORT, rollback catalog retained. No Core/stock FFmpeg/native changes, playback-policy change, original-freeze fix or publication. |
| 551 | 2026-11-27 | [ ] Add **DIAG-016/VCE-025** per explicit user request: optional bounded server log/conditions paired by incident ID/base timestamp; upload-time versus client-bundle time labelled, async failures never discard client receipt. Client cannot collect another host's JVM/disk/logs, so capture belongs to existing plugin receiver; no MCP runtime dependency. Extension31/MCP24 stock-JAR/10Java+3Python and7Java+15Python/local real HTTP privacy/lifecycle/package gates pass, not yet deployed. Client1172/b4436623 installed on Pro:21JVM/build/strict1156-entry and repeated six actual upload/off/retry/A-V rows pass,265preferences preserved, video3870->6363/audio2069->3370. Explicitly correct the prior550 "genuine" timeout attribution: timeout-relaxed was a healthy startup policy notice, now excluded, not original freeze proof. Both orders551 prioritize remaining paired commissioning; additional175 restart authority requested, not assumed; fresh actual1recording/1UI. |
| 550 | 2026-11-27 | [x] **DIAG-015 / VCE-024 complete.** Final117/code2101171 APKfd22e27b installed and independently hash-verified on exact Pro29/AFTKRT/API30, stock175/own UI444556303032. Independent automatic opt-in, file logging and Push capture ON; periodic server export remains false and265 user preferences retained with zero unexpected changes. Six physical off/upload/unavailable/durable-retention/reenable/A-V rows pass; video5699->8235/audio3006->4328, plus final native-probe video16098->16480/audio8430->8628. Server ZIP bounds/CRC/internal SHA/privacy and identical retry receipt pass. Real post-redaction log expansion caused503; client UTF-8 final-entry cap corrects it without loosening receiver limits. Manager Extension30/JAR2be38b04 installed via public plugin manager; user expressly authorized actual1recording/1UI restart, consumed once,26 stock hashes unchanged. Build/strict1156-entry APK/20JVM/59host(4explicit skips)/191MCP/plugin9Java+3Python pass. One genuine stale-duration timeout was automatically stored, retained as open evidence; no attribution to original freeze. Server conditions still require separate optional correlation. Both orders550 remove completed priority; no playback policy/Core/publication change. Compact result artifacts/results/DIAG-015/RESULT.md; completed/corrected raw retired recoverably per workspace CLEANUP_REPORT. |
| 549 | 2026-11-27 | [ ] Add DIAG-015/VCE-024: separate default-off incident uploads, bounded same-server outbox and readable idempotent AUTO filenames. User authorizes Pro update with opt-in on and175 plugin-update restart even active. Client-first event reuse, plugin-only filename boundary; unit/affected gates in progress. Both orders549 prioritize this scoped task; no playback policy or publication change. |

| 548 | 2026-11-27 | [x] **STALL-003** (parent STALL-001) completes bounded schema3 incident/recovery socket/network/power/main/media/output evidence, API29+ safe socket duplication/explicit old-API fallback, generation/privacy gates and optional finite PC correlation. Development116/code2101160/bfae25f6 installed on exact Pro29/AFTKRT; strict1156-entry APK, build/source,17 focused JVM,8 native/helper,191 MCP and affected Push/credit/export/HLS-stat contracts pass. Three real live probes preserve playback/socket epochs; post-restart video1->588/audio34->354,6..41ms capture,263 preference keys retained/zero changed user settings (three export receipts legitimately advance). User separately explicitly authorizes175 restart now even when not idle: actual pre1recording/1UI, final bridge activity UNKNOWN after manager self-update, not idle proof. Public manager installs MCP0.1.23/RESTART; exact container restart, runtime action/thread/Pusher readback and26 protected stock hashes pass. No Core/FFmpeg, buffer/recovery policy or publication change. Compact results/STALL-003; raw successful/corrected helper evidence retired recoverably, original open freeze evidence retained. Both orders548 remove completed priority; STALL-001 cause remains unproven. |

| 547 | 2026-11-27 | [ ] Add STALL-003 under STALL-001: user authorizes bounded automatic freeze evidence and Pro update/playback stop when ready. Client-only read-only socket/network/thread capture, optional external existing-MCP correlation, no guessed cause or recovery change. Both orders547 prioritize implementation/affected gates/Pro installation before original-cause correlation; no unrelated matrix replay or server restart. |

| 546 | 2026-11-27 | [ ] STALL-001 recurrence diagnosis only: installed115/Pro29/stock175 actual Push buffers13.611s after incoming delivery stops, at least16.172s payload gap. Empty4MiB receive pipe,131072B advertised credit, no pending reply/blocked local write, media worker awaiting header; recovered naturally. Sparse source/server/OpenDCT/WLAN evidence cannot distinguish producer/server/network. PRO-FREEZE-001 compact report and unique raw retained. No playback, settings, install, restart, Core/plugin or publication mutation. Both orders546 reviewed; dependency graph unchanged, no broad matrix replay. |

| 545 | 2026-11-26 | [x] **PUBLISH-001 preparation (parent Web Client PUBLISH-001).** User authorizes coordinated publication and an issue4 reply without closure. Full source preflight passes1107 tests/five explicit skips; strict1154-entry APK inspection and wrapper/JDK17 build pass. Source/layout assertions now follow the typed settings catalog, configured device aliases and observed clock ownership. Caption cadence tests count actual eight-byte records instead of batched event callbacks. Candidate115/e5969a5d differs from physically qualified Non-Pro115/e8f7ec12 only in navigation.xml and signing metadata: all DEX/native/resource-table bytes identical. Missing information icon in that TV touch layout is corrected; no new physical touch or Pro playback claim. Preserve HLS-007's unproven drain and ISSUE-004 original ONN trigger limitation. Both suggested orders545 reviewed: publication proceeds after pilot/dependency CI; independent tasks and unrelated matrices stay unchanged. Public release completion belongs to the parent publication record. |

| 544 | 2026-11-26 | [x] **HLS-007 - Keep negotiated HLS reserve near full and align statistics icons.** Client-only80% refill retains existing maximum/startup/rebuffer and higher minima, trusts provider-confirmed no-writer evidence rather than ambiguous Fixed hint, and maps observed HLS window offsets for playback/buffer/caption clocks without a guessed epoch. Adjacent independent graph/info icons keep menu open; no Graphs only labels or fabricated steady traffic. Final115/e8f7ec12 passes22actual Non-Pro/stock232 rows:4QSV HLS delegates,28s reserve minima15.998/17.209/16.650/16.293s, advancing file clocks/decoded A/V/bytes,4seeks, Pause/Play and remote FF. Media3 physically spans moving180s window. Strict1154-entry APK/8JVM/22host, original natives/resources, all210preference keys/configuration/CC/power and final activity/provider0/stock20 verify. Compact RESULT/VALIDATION retain exact scope. Earlier191506Z actual drain remains unproven with minimum evidence, not a claimed fix. Reviewed redundant/corrected raw retires to root deleteme. Both orders544 remove completed priority; no Pro install,175/Windows/Core/provider/publication change or broad replay. |

| 543 | 2026-11-26 | [ ] HLS-007 d8d15961 repeat shows16.248-20.429s reserve/continued bytes but raw Exo position stays near146s as180s HLS window slides; earlier same build also showed a real drain, not claimed explained. Independent read-only producer observer proves sequence0->64/new segments/no ENDLIST/errors, source3600.991s. Map owned HLS positions/buffer/caption clocks using observed Timeline.Window offset, preserve Direct epoch and non-HLS paths. Candidatee8f7ec12 compiles/strict1154-entry APK/8JVM; affected four-delegate qualification in progress. Both orders543 retain same priority; no provider/Core/Pro/publication edit. |

| 542 | 2026-11-26 | [ ] HLS-007 first physical Non-Pro185204Z passes HLS Media3 actual output/adjacent independent statistics, fails near-full reserve. Cleanup restores210preferences/power and recording/UI/client/provider0. Client reapplies ambiguous stock timeshifted hint after provider completed-file proof; remove redundant hint veto, retain positive negotiated burst/exact owner and preserve actual failed samples. Both orders542 keep affected retest first; no Pro candidate install or provider/Core/publication change. |

| 541 | 2026-11-26 | [ ] Add HLS-007: active Pro232 HLS has configured5s/20s low/high-water marks; implement negotiated client-only80% refill in both Exo delegates, keep maximum/startup/other paths and honest burst-rate measurement. Move information beside graph icon in touch/TV and remove Graphs only label. Both orders541 prioritize focused tests/build/Non-Pro affected acceptance; active Pro playback not interrupted. |
| 540 | 2026-11-26 | [x] HLS-006 Pro deployment: user released hold; exact Pro29/AFTKRT/API30 idle client updated to qualified115/515609fb. Streamed install Success, all263 preferences identical, independently read installed55,050,565bytes/digest match, normal foreground MainActivity PID14403 and empty bounded crash observation. No settings reset, server mutation or publication. Separate closure at10:58 was explicit Screen Saver/exit_on_standby=true, not a process crash; original GFX cause remains unproven. PRO_INSTALL.md and PRO_INCIDENT.md retain limits. Both orders540 reviewed; dependency order unchanged. |
| 539 | 2026-11-26 | [x] HLS-006 implementation/Non-Pro affected acceptance: session-shared HTTP counters, truthful active buffer/target/loading labels, independent graph/info/both toggles without menu dismissal, confirmed-clock hold and bounded asynchronous/latest-intent seek with old-output suspension. Final115/515609fb clean66-task build/strict APK/31JVM/49host/129MCP pass. Direct control+4HLS delegates,10public seeks, pause/resume,1remoteFF+5rapid inputs/unchanged PID and independent8s HDMI recover with real QSV/AAC6; reserve up to19.806s. Negotiated23s response confirmation corrected client-side; slow Legacy observation corrected externally using fresh first-frame/observed clocks without target anchoring, tolerance widening, replay or stock-Fixed changes. All210prefs/CC/power restored; recording/UI/client/provider0, stock20/99provider entries unchanged. HLS-BUFFER-001 supplies only optional completed-file production reserve after proving client cannot fetch unpublished segments. Compact HLS-006 results retain parent537 criteria and failures; raw corrected gates retired. Only Pro installation is user-deferred/unchecked; original Pro GFX cause unproven, on-device spool retained. Both orders539 remove completed Non-Pro work; no175/Core/Windows/publication or unrelated matrix replay. |
| 538 | 2026-11-26 | [ ] HLS-006 Direct/UI/2seeks pass; valid23s HLS reserve was rejected by the client's legacy0|6 confirmation. Correct bounded negotiated start/restart acceptance, then rerun affected HLS rows only. User explicitly leaves Pro175 Push playback running: deployment deferred. Both orders538 prioritize Non-Pro; stock20/provider installed99entries verified, no Core/175/publication. |
| 537 | 2026-11-26 | [ ] Add HLS-006 for user-reported missing Fixed network graph/small reserve and transient zero on skip. Client counters/active graph scale/confirmed seek clock first; provider pacing changes only if independently necessary. Both orders537 prioritize affected gates then Pro update; no Core/publication or broad matrix replay. |

SETTINGS-005 deployment follow-up2026-11-26: user-requested Pro29/AFTKRT/API30
update to the same115/e0d85ea1 passes guarded install, all262 original default
preferences unchanged, independent full installed APK digest and foreground
startup. No Pro playback matrix/server change/publication claim. Compact
artifacts/results/SETTINGS-005/PRO_INSTALL.md records scope. Checklist536 and
both execution orders remain unchanged because no task/dependency changed.

| 536 | 2026-11-26 | [x] SETTINGS-005 complete: shared Hardware Encoder Web choices; optional provider/native pin, strict unsupported handling and unchanged Auto/Copy/Software behavior.115/e0d85ea1 builds/strict APK/45JVM/40host pass. Non-Pro four QSV/VAAPI Direct/HLS routes/eight seeks/two FF, active-pin/next-default separation,2AMF refusals and independent HDMI pass;210prefs/CC/power restored, final activity/provider0.12real provider output/seek/quality rows, native18pin/full regressions, normal manager232/stock20/INI/engines pass. Chrome/WebKit25DOM/profile rows each plus installed asset proof, not new physical phone/GPU certification.87reviewed raw files retired recoverably. Both orders536 remove completed priority; no Pro/175/Windows/vendor-wide/publication or unrelated matrix claim. |

- [x] **SETTINGS-005 - Select the server hardware encoder per playback.**
  Add shared main/long-press Hardware Encoder choice: Auto, QSV, VAAPI, NVENC,
  AMF and VideoToolbox (all named Web choices). Keep Auto/defaults/upgrades unchanged, distinguish H.264/HEVC
  from the accelerator and Android decoding. Capture immutable per-session
  intent, negotiate optional MIM support, preserve it across seek/quality,
  refuse unavailable explicit choices instead of silently changing backend.
  Software/Copy/stock retain their applicability. Provider/runtime own server
  selection because no client-only code can select a remote encoder. Preserve
  stock Core/INI and qualify affected unit/build/Non-Pro gates only.
  Completed2026-11-26: main/long-press controls/reset, four Media3 QSV/VAAPI
  Direct/HLS routes/eight seeks/two FF events and independent HDMI pass.
  Two AMF-unavailable refusals have no original fallback or producer leak.
  All210prefs/CC/power restored, final activity/provider0;45JVM/40host and
  strict build/APK pass. Optional provider12real output/seek/quality rows,
  native guards and stock20/INI/engine preservation pass. Browser25rows per
  engine are DOM/profile evidence, not new phone/GPU certification. Exact
  hashes/scope/retirement: artifacts/results/SETTINGS-005. No Pro/175/Windows/
  NVIDIA/AMD/macOS execution or publication claim; other matrices preserved.

| 535 | 2026-11-26 | [ ] Add SETTINGS-005 per user request for hardware encoder selection. Shared startup/runtime choice with Auto unchanged; optional provider/runtime backend pin requires independent capability and actual execution proof. Both orders535 prioritize affected qualification, not broad replay; stock Core/INI remain protected. |

| 534 | 2026-11-26 | [x] FIXED-002: preserve retained-session behavior; exact Face the Nation153.090/419.527s independently proves pre-publication VAAPI caption-header overflow, not Android decoding or disk exhaustion. Owning optional runtime metadata-only ccrepack correction349452c7 is installed through normal manager232 with unchanged Java/engines/INI/stock20. Unchanged115/92df378a passes11Non-Pro25 routes/33seeks at153090/419527/30000ms plus real FF; HLS HDMI shows changing captions/motion/non-silent audio, separate IJK HDMI shows motion/audio (no IJK caption claim). All210prefs/CC/power restored, final recording/UI/client/provider0. Recovery5.596–12.623s includes observation overhead, not instant seeking. Native/15host guards pass. Compact evidence artifacts/results/FIXED-002;60owned raw files retired recoverably with hashes. Both orders534 remove completed priority; canonical FIXED-001 remains narrower historical evidence. No Pro/Windows physical PASS,175/Core/APK/publication change; native Web QSV path unchanged, native Web VAAPI not certified. |

| 533 | 2026-11-26 | [ ] Add FIXED-002 for fresh Pro29/stock232 retained-session seek502. Exact Face the Nation153.090s reproduces VAAPI header8192<13016bits/ENOSPC, while ccrepack-only60-frame comparison exits0. Client cannot repair pre-publication encoding; owning runtime correction precedes real-source Pro/affected Non-Pro seeks and caption/settings/stock guards. Both execution orders533 prioritize this regression; prior canonical18rows remain scoped evidence, no Core/publication change. |

| 532 | 2026-11-26 | [x] FIXED-001 and SETTINGS-004 affected scope complete on115/92df378a, exact Non-Pro25/stock232.18routes/public-seek A/V, actual Source6 QSV/software controls,2explicit failures,7compatibility rows, inline blue headings and HLS4M/current2.8M/next-default3M pass.64JVM/42MCP/133host (1expected skip), clean66-task build/strict APK and unchanged original audio archives pass.210prefs/power/CC restored, final activity/provider sessions0, stock20 unchanged. Reviewed raw/staging retired recoverably; compact VALIDATION/CLEANUP retain evidence. Both orders532 remove completed prerequisites; no unrelated matrix, Pro/Windows/Core/publication claim. |

- [x] **FIXED-001 - Restore expected Fixed transcoding and validate every route.**
  User explicitly requests2026-11-25. Non-Pro25/stock232 selected Fixed/HLS,
  actual native Pull after start_failed_pull_fallback. Native VAAPI failure is
  independently reproduced without Android in both old/current API requests:
  0.5s analysis misses MPEG-2 sequence metadata, reports90kFPS and submits
  65535/1fps to VAAPI; adequate analysis discovers30000/1001 and encodes.
  Runtime MIM-PROBE-001 owns discovery, not Core/INI/driver replacement.
  Validate Stock/Copy/Legacy/HLS, encoder policies, supported delegates,
  source/seek/restart and explicit failure/fallback reporting. Preserve saved
  settings; original-file playback is not proof of Fixed transcoding.
  A second client defect is proven: valid multichannel AAC uses ADTS config0
  and an in-band PCE, but Exo supplies an incomplete two-byte ASC. Stereo-only
  control passes; platform-first and no-extradata attempts fail and are not
  accepted fixes. Complete actual PCE in both public client HLS extractor
  adapters before negative preroll can be dropped. Preserve original entire
  pinned AARs/native ABI and Source channels, then qualify encoded routes.
  Legacy Direct's default EVENT live edge also skips producer-local origin;
  keep requested file/live offsets in the provider and quality joins explicit.
  A failed-before recovery regression proves audio errors incorrectly exclude
  working video hardware. Both typed Exo error contexts must prevent that.
  Hardware Only/Source6/HDMI/seek passed943212ec.87f880dc passed nine routes,
  then legacy encoded startup intermittently missed PCE;9ae3c46f passed once
  but is not an accepted fix. New extraction regression proves the preroll
  boundary. Final build/affected routes/inline/failure/edge/policy gates active.
  Stock FFmpeg lacks hardware/modern MIM features; distinguish stock-protocol
  Fixed from MIM Legacy Transcode and actual server encoder from client decoder.
- [x] **SETTINGS-004 - Inline Transport/Diagnostics/Recovery hub sections.**
  Remove the extra navigation-only submenu beneath each light-blue collapsible
  heading. Reuse the same setting/action builders for hub and direct shortcuts;
  inline Fixed controls and session bitrate actions beneath Transport. Retain
  choice dialogs, Cancel-first confirmations, focus/expansion, applicability,
  saved keys/defaults and unrelated menus. Build and test on Non-Pro only;
  no publication or Pro changes. Coordinate with FIXED-001 validation.

**Completion532 supersedes the archived pending checkpoints above.** Runtime
MIM-PROBE-001 is manager-installed and independently qualified. Client public
extractors preserve actual PCE before preroll discard, without changing entire
pinned AARs/JNI; producer-local origin and audio/video recovery attribution are
covered. IJK uses native observations plus reviewed post-seek HDMI A/V, not
invented Exo counters. Strict Hardware Only is not a positive missing-provider
fallback scenario; Server Default compatibility and non-strict Copy fallback
both pass. Exact scope, retired raw references and unproven-observation limits
remain in the compact result. Original-stock per-client routing stays deferred.

| 531 | 2026-11-26 | [ ] FIXED-001 / SETTINGS-004 remain open for final routes/edges/UI. Provider13-row API/stock20 verification passes. Replace insufficient decoder-side PCE experiment with public client extractor correction before negative preroll is dropped; whole original AARs retained.64JVM/42MCP/123host (1skip), clean66-task build/strict APK pass. Final92df378a actual legacy Source6 Hardware(h264_qsv) and Software(libx264) startup/Pause/Play/seek pass with0PCE/player errors and210prefs restored. Both orders531 now name unfinished physical gates, not implemented prerequisites; no publication. |
| 530 | 2026-11-25 | [ ] Add FIXED-001 and SETTINGS-004 by user request. Existing Non-Pro HLS falls back to native Pull; old/current full API both fail but video-only comparison isolates short analysis. Removing only analyzeduration500000 restores real29.97fps VAAPI encode instead of90k/65535fps. Runtime owns MIM-PROBE-001; no guessed cadence or Core changes. User requests all Fixed routes and inline blue hub headings. Both orders530 place targeted fixes before affected Fixed matrix; no unrelated replay/publication. |

| 529 | 2026-11-25 | [x] SETTINGS-003 / DIAG-014 affected development acceptance complete on final115/05697001, Non-Pro25/stock232. Shared controls/reset/status/export and H.264 software/QSV gates pass; HEVC advances with no-UI and menu-without-screencap comparisons. Initial freeze and provider502 remain unproven observations, not fabricated fixes. Correct segment-start decoding and unchanged-wrapper regression disprove speculative GOP attribution.203preferences/power restored; preserve optional/old-client/stock boundaries. Both orders529 remove completed batch; per-client stock routing remains deferred MIM-STOCK-001, no publication or broad matrix replay. |

### SETTINGS-003 / DIAG-014 completion - 2026-11-25

Affected scope complete on final115/05697001, Non-Pro25/stock232.40JVM/104host,
strict build/package, shared UI/reset, H.264 software/QSV, HEVC comparisons,
owned text/JSON/export and native-Pull clearing pass. All203preferences/power
restored; final owned actor reports independent recording/UI/client0. Details/limitations and
non-repeatable observations are retained in artifacts/results/SETTINGS-003/RESULT.md.
Parent provider MIM-OUTPUT-001 qualified without changing Core/INI/engines.
No Pro/Windows/publication or universal-player coverage. Original acceptance:

- [x] **SETTINGS-003 - Shared transcoding output controls and encoder policy.**
  User authorizes implementation2026-11-25. Keep startup Fixed Playback Settings and its long-press counterpart
  synchronized through the existing shared catalog/binder: same keys, labels,
  choices, default values, capability reasons and next-playback timing.
  One Video Encoder setting has four choices: Use Server Default (new-key default),
  Prefer Hardware (software fallback allowed), Software Only, Hardware Only.
  Apply Encoder to Transcode and Transcode HLS, not Stock or Direct Copy.
  Hardware Only requires actual hardware video encoding, not GPU availability
  or hardware decoding; refuse clearly without silent software/stock fallback.
  Enforce policy per owned session and preserve it across seek, reconnect and
  quality replacement. Do not mutate the server's shared INI or other clients.
  Depends on FFmpeg Plugin MIM-OUTPUT-001; DIAG-014 separately shows actual
  encoder/server decode/client decode and any fallback, not just the request.

  Original requested processing semantics (per-client routing now deferred to
  MIM-STOCK-001 by explicit user decision2026-11-25): Stock uses MIM only to route the original
  stock FFmpeg, and still launches original stock FFmpeg if MIM is unavailable;
  neither software MIM encoding nor the separate modern engine qualifies as
  original stock FFmpeg. Direct Copy never re-encodes audio/video but supports
  container/remux controls. Transcode exposes output resolution, frame rate,
  audio codec, audio bitrate/channels and container/remux controls; uses Maximum
  video bitrate, with Minimum disabled. Transcode HLS exposes applicable output
  controls and Minimum when automatic adjustment is enabled. HLS container
  choices must be genuinely supported by its packaging and caption contract;
  never pass MKV/DVD through a TS-only path or silently ignore saved choices.
  Explicitly explain unsupported combinations and preserve saved values.

  Include Audio Bitrate Use Source in the specification: use a measurable
  source bitrate only when valid for the selected output codec; otherwise show
  Auto/encoder-default fallback, never an invented bitrate or implicit audio
  copy. Add Audio Codec Use Source too: retain the detected source codec when
  supported by the encoder/output container/player, allowing re-encoding when
  bitrate or channel changes require it. Do not equate Source with stream-copy
  or guess when the source codec is unknown. Report any negotiated compatible
  fallback explicitly, or refuse an unsupported explicit combination. Retain
  existing AAC/128kbps defaults unless the user changes them. Preserve
  all other saved settings; use defaults only for missing keys. Update editable
  menu/defaults and shared documentation together. Validate capability/old-
  provider/Copy/Stock, invalid combinations, policy refusal/fallback/isolation,
  typed persistence/reset and only affected Non-Pro/stock-server rows. Do not
  reopen unrelated matrices or publish. Also add provider-supported Video Codec
  Auto/H.264/HEVC; preserve aspect ratio and avoid automatic upscaling. Add
  confirmed Reset Transcoding Settings Only without touching credentials or
  other preferences. Mark output controls Next playback. Effective Output
  reports actual resolution/FPS/video bitrate/audio codec/bitrate/channels and
  container, distinct from requested targets and unavailable observations.

- [x] **DIAG-014 - Show actual server transcoding separately from client decoding.**
  Authorized with SETTINGS-003; affected development scope qualified2026-11-25. Reuse the existing owned
  FFmpeg/MIM session execution status (encoder/backend, hardwareEncode and
  hardwareDecode) in Playback Status and diagnostic exports. Show Hardware
  with the encoder/backend name, Software, Copy/Remux (no video transcoding),
  or Unknown/Unavailable when attribution is absent, pending or unsupported.
  Keep server encoding, server decoding and Android decoding distinct; reflect
  actual software fallback rather than requested settings or GPU availability.
  Fence observations to the current session and clear stale values on source
  changes/reconnect/stop. Missing/older plugins and stock-only playback must
  remain functional without MCP, server changes or new background polling.
  Validate hardware/software/copy/unknown/fallback/session-reset formatting
  and focused Non-Pro/stock-server status/export gates when implemented;
  preserve unrelated completed playback matrices and saved preferences.

| 528 | 2026-11-25 | Final115/05697001 build/strict APK/40JVM/104host and Non-Pro main/H.264 software/QSV-Hardware-Only/status/text/JSON/native-Pull gates pass;203preferences/power restored. Fix tested export-path omission and preflight Web-vs-Android Python mismatch. Native mapping/owned-stop/raw baseline passes; warm/cold installed API pass, initial502 unproven. HEVC counters are not motion proof: HDMI49.783/frame1492 repeats while captions change; preserve evidence and run controlled no-post-Watch readback comparison before production fix. Both orders528 retain this affected consumer investigation before closure; unrelated matrices preserved, no publication. |

| 527 | 2026-11-25 | Implement shared output/policy/Source/reset/status candidate and optional revision1 provider/native policy. Normal manager232 installs Java230424 plus wrapper; stock20/engines/liveINI preserved. CPU/full provider and actual232 software/QSV isolation/seek/source/negative/old-contract rows pass; first startup502 remains unproven. User chooses preserve legacy launcher; true per-client stock routing deferred MIM-STOCK-001. Final Android build/Non-Pro gates continue, not complete. Both orders527 keep provider-before-consumer and affected-only validation. |

| 526 | 2026-11-25 | User authorizes SETTINGS-003/DIAG-014 implementation plus Video Codec, actual output summary, compatible/aspect-preserving scaling and focused transcoding reset. Provider contract then synchronized client controls and affected qualification; both orders reviewed526. No completion/install/publication claim. |

| 525 | 2026-11-25 | Extend queued SETTINGS-003 with Audio Codec Use Source: preserve detected compatible codec, distinguish re-encoding from Direct Copy, and explain unknown/incompatible fallback or refusal. AAC/128kbps defaults and saved values stay unchanged. Both orders reviewed525; dependency/matrix order unchanged, no implementation or installation. |

| 524 | 2026-11-25 | Queue SETTINGS-003 next-change specification and linked MIM-OUTPUT-001 dependency: synchronized startup/runtime controls, four encoder policies including Hardware Only, clarified Stock/Copy/Transcode/HLS semantics, and Audio Bitrate Use Source with honest fallback. Existing128kbps/saved values retained. DIAG-014 accompanies that batch. Both orders reviewed524; provider contract before focused client gates, no implementation/install/publication or unrelated matrix replay. |

| 523 | 2026-11-25 | Add DIAG-014 at user request for the next client change, not immediate implementation. Reuse actual owned MIM execution metadata, separate server encode/decode from Android decode, and preserve unknown/optional fallback. Both orders reviewed523; focused status/export gates precede packaging, unrelated matrices remain valid. |

| 522 | 2026-11-25 | [x] Complete SETTINGS-002 shared catalog/gear/runtime/defaults scope. Final115/22763ef7 installed on exact Non-Pro25;114host/19JVM/124Linux MCP checks and affected main/runtime/Pull/HLS/reset/recovery rows pass with189preferences/power/CC/idle restored. Carry forward unaffected earlier candidate rows by impact; no publication, server change or broad matrix replay. Both orders reviewed522. |

- [x] **SETTINGS-002 - Shared main/playback settings and unified gear hub.**
  Added gear without removing Video/Audio/Captions/diagnostic shortcuts. Shared
  definitions own labels, choices/defaults/keys, capability and apply timing;
  retain six startup headings and saved values. Light-blue collapsible runtime
  Playback/Transport/Diagnostics/Recovery sections remember expansion/focus and
  shortcuts enter identical panels. Appropriate defaults appear in main settings,
  including matching typed PCM/passthrough choices on both Exo pages. Session
  changes do not persist without explicit saving; next-playback Fixed defaults
  do not mutate the current producer. Selected/actual transport stays separate;
  unsupported controls are gray with reasons, without a plugin/MCP playback
  dependency. Existing restart/track/caption/quality actions are reused; player
  algorithms are unchanged. Correct first-tap focus and clear-after-reapply
  override ownership; supported subtitle appearance scope/diagnostic return and
  pause/resume pass. Ordinary CEA offset remains honestly unavailable, not
  certified as DVD timing.114host/19JVM/124Linux MCP tests, normal66-task build,
  exact Non-Pro25/stock232 main/runtime/default/preservation/Pull/HLS gates pass.
  HLS next Maximum3000 leaves active4000; separate session2800 is frame-confirmed
  without changing saved Maximum. Confirmed reset checks18typed defaults and
  protected values. Final APK22763ef7 installed; all189original preferences,
  captions/power/owned sessions restored and independent idle established.
  Detailed candidate lineage/affected-only gates and corrected harness failures:
  artifacts/results/SETTINGS-002/RESULT.md. Raw completed/corrected captures move
  recoverably to root deleteme. No publication or unrelated broad matrix replay.

| 521 | 2026-11-25 | Add SETTINGS-002 approved unified playback gear/shared defaults/runtime panels. Focused implementation/build and Non-Pro acceptance precede independent work; preserve SETTINGS-001 and completed playback matrices. Both orders reviewed521. |

- [x] **SETTINGS-001 - Collapsible main settings and coherent Fixed controls.**
  Implemented approved six-section light-blue menu with independent expansion,
  Center/Enter/touch activation, focus restoration, selected-player routing,
  configured/actual summaries and explained applicability. Retained saved keys;
  legacy fixed_adjusted maps to Fixed plus existing flags. One adjustment
  selector replaces duplicate switches/test buttons; remux stays inside Fixed.
  Missing settings use current defaults on upgrade too; approved OpenGL UI and
  Unified HD Graphics default On, explicit Off/On preserved. Confirmed
  allowlisted Reset defaults Cancel and includes generated codec/container
  options while retaining identity/credentials/SMB profiles/files/keys.
  Editable defaults: docs/SETTINGS_MENU_DEFAULTS.txt. Normal build66tasks,
  106host checks and12JVM tests pass. Non-Pro25/AFTMM verifies preservation,
  remote headings, expansion, all4player routes/return, Push, stock/remux/Copy,
  three adjustment choices and Cancel/confirmed reset. Final development115
  e43951a992b060dd314533af3250bfcae756733a34675f3e98e7db0f80d2c2f6
  passes affected update/reset/codec gates;183prefs and power fully restored.
  Actual Center defect corrected; bounded harness corrections distinguished
  from app failures. No server/Core/plugin/player algorithm changes, unrelated
  matrices or publication. Compact artifacts/results/SETTINGS-001/RESULT.md
  retains evidence; owned raw runs retired recoverably to root deleteme.

| 520 | 2026-11-25 | [x] Close SETTINGS-001 after focused build/106host/12JVM and actual Non-Pro update/navigation/applicability/reset gates. Approved missing-key defaults use On; saved choices and183prefs/power preserved. Remove completed priority from both orders; independent native-Safari/backlog boundaries remain, no broad matrix replay or publication. Both orders reviewed520. |

- [x] **HLS-005 - Drive optional HLS/Direct adaptation from buffer fill, not bandwidth.**
  Completed2026-11-25 to available Non-Pro25/AFTMM/stock232 HLS scope, APK
  a913c66a unchanged. Fixed (Adjusted) sends startup min/max and bounded buffer
  reports to shared MIM ADAPT-001; plain Fixed uses Maximum. No client policy,
  transfer estimate, Web/MCP playback dependency or extra production poller.
  Four supported delegates pass Maximum4000, automatic3000→3750 actual-frame
  handoffs, source-preserving42s seek/Pause/Play and resumed A/V. All139prefs,
  power/CC restore;0owned sessions, exact listener retirement/unchanged network
  policy and stock20 verify per run. Java023018/8de98633 fixes proven shared
  refill-jitter and unreachable8s floor defects; no APK/burst/Core/native fix.
  Range/floor/ceiling/replay/stale/producer/EOF/epoch/pause/cooldown/budget,
  optional-provider and source/build contracts retain their focused proof.
  New14consumer/11external-proxy tests pass. MCP manual override/clear remains
  the separate qualified sub-gate below. Current Auto VAAPI is not Android
  QSV in-place; no physical phone/WAN/Windows/IJK-HLS certification. One GSY
  startup trial changed target before shaping; strict repeat passes with actual
  redacted buffer receipts, original cause unproven/no speculative client fix.
  Compact artifacts/results/HLS-005/AUTOMATIC_TEST.md retains scope/evidence.

| 519 | 2026-11-25 | Add SETTINGS-001 approved collapsible menu, single adjustment method, guarded default reset and editable default review. Focused build/migration/navigation gates then actual Non-Pro acceptance precede independent work; no server or unrelated playback matrix changes. Both orders reviewed519. |
| 518 | 2026-11-25 | Close available HLS-005 Non-Pro/stock232 scope after four automatic buffer-policy down/up and seek/pause/resume rows,139prefs/power/CC/zero-session restoration. Shared MIM owns two proven recovery corrections, not an APK/Core change. Preserve GSY startup outlier and optional QSV/WAN limits. Remove completed device replay from both orders; only remaining shared browser gates precede independent work. |

- [x] **HLS-005 / MCP-ADAPT-TEST-001 controlled-target sub-gate (2026-11-25).**
  APK a913c66acb6b0a7fdd4a54db8d669eb2f1350fe343b0599d310ad95a014cbf04,
  exact AFTMM25/stock232, Media3 hardware AVC/responsive HLS/min1000/max4000.
  MIM override2000/2500 traverses existing actual-frame handoffs and reports
  presented; clear passes.139preferences/power restored,0owned sessions and
  authoritative0recordings/UIs/clients verified. Corrected test oracle compares
  frames inside the new renderer generation, not old counters across rebind;
  earlier false timeout retained in compact evidence, not a playback fix.
  Typed debug opt-in/minimum and explicit candidate APK witness enable repeatable
  future gates. Direct Auto's observed VAAPI backend is not QSV-only in-place
  qualification. Parent automatic buffer-policy acceptance remains open.

| 517 | 2026-11-25 | Add bounded MCP-ADAPT-TEST-001 control dependency inside ADAPT-001 before affected consumer gates. Exact-session leased targets test both clients; typed checkpointable Android settings and explicit candidate APK verification. Keep optional in-place readiness distinct from handoff acceptance; no unrelated matrices reopened. |
| 516 | 2026-11-24 | User selects shared MIM policy, startup min/max and Fixed (Adjusted); plain Fixed uses Maximum. Add ADAPT-001 dependency and adjacent Web diagnostic/STV-only tasks; focused shared-provider then consumer gates replace the proposed mirrored client policy. No completed unrelated matrix reopened. |
| 515 | 2026-11-24 | Add HLS-005 with WEB-127: buffer-fill/trend drives adaptation without transfer timing; passive owned-playlist production proof gates decisions. Focused affected implementation/gates precede independent backlog/matrices. Reconcile both orders; no completed unrelated playback row reopened. |
| 514 | 2026-11-24 | Complete ISSUE-004's bounded parser repair, not the original field issue:33 JVM/136 selected source/83 Linux ADB tests, APK42c7e031, exact Non-Pro25/stock232 four Push delegates with playing/paused fatal recovery, no-FLUSH cached seeking and stock seek/pause pass. Two unchanged Pull controls carry forward from eacff2fa. All139 preferences/power restored. Original ONN audio trigger unproven; no server changes, publication or issue closure. Remove task from both orders; compact RESULT retains qualified scope and corrected first-trial clock/UI-race evidence. |

- [x] **ISSUE-004 - Repair MPEG Push parser recovery.** Retain only a
  successfully identified TS/PS container during bounded same-source retry.
  Preserve decoder-epoch elapsed time, translate cached targets to the active
  decoder epoch, clear pending CEA text and retain pause intent. Failed-before
  header and Non-Pro zero-clock evidence prompted actual corrections, not false
  acceptance. Final42c7e031 passes all four Exo-based Push configurations,
  including actual cached seek without server FLUSH; stock seek and pause/resume
  pass. Legacy/Media3 Pull controls pass unchanged.33 JVM/136 source/83 ADB
  tests and package/source/build checks pass; restore139 preferences and power.
  Original issue4/ONN Pro audio timestamp trigger remains unconfirmed without
  the recording/full initial trace; retain original ZIP. No Core/plugin changes,
  release or issue comment/closure. Compact artifacts/results/ISSUE-004/RESULT.*;
  completed/corrected owned raw evidence is recoverably retired to root deleteme.

| 513 | 2026-11-24 | Add ISSUE-004 client-only MPEG Push recovery and exact Non-Pro25 acceptance before unrelated backlog. Original ONN Pro audio-timestamp trigger remains unproven; preserve ZIP and distinguish synthetic recovery from field confirmation. No server changes/publication. |

| 512 | 2026-11-24 | Complete HLS-004: failed-before late-reply race,46 JVM tests, affected build/package/source gates and actual stock-Windows Non-Pro HLS delegates/repeated seek/captions/decoderEOF pass. Growing HLS/Copy/Direct/classic controls also pass their recorded scopes. Restore136 preferences/awake lease; parent MIM-WIN-001 continues Web/server checks. Remove HLS-004 from both orders; publication held. |

- [x] **HLS-004 - Retire late caption reservations during Direct/HLS handoff.**
  Release stale tokens outside the generation lock without stealing the
  current caption owner or replaying HTTP/Seek. Failed-before race and46
  focused JVM tests pass; signed APK0.5.115/9046f04e is installed on Non-Pro25.
  Stock185 four HLS delegates pass startup/seek/pause/cleanup, Media3 repeated
  seeks/advancing captions/actual decoderEOF. Growing HLS playback passes;
  two pre-boot dead caption markers are independently identified/retired after
  the Portmaster crash, not hidden as a client fix. Subsequent growing Copy,
  Direct Transcode and classic controls pass with zero new claims/processes.
  Original136 preferences and awake lease restored. Compact HLS-004/RESULT.md;
  parent runtime MIM-WIN-001 retains server/browser evidence and host caveat.
  No unrelated completed matrix replay or publication.

| 511 | 2026-11-24 | Add HLS-004 for the MIM-WIN-001 Non-Pro responsive-HLS seek caption-slot failure; prioritize deterministic client reservation/Stop race proof, focused APK gates and affected Windows rows. Other completed Linux matrices remain retained; publication held. Both orders reviewed511. |

| 510 | 2026-11-24 | HLS-003 complete to available Non-Pro25/stock232 scope: all-four supported in-place delegates, Media3 manual up and Media3/legacy controlled-delivery4000→2200→2750 pass with actual frames/seek/pause/captions/cleanup. HLS-001/002 responsive/EOF gates supersede earlier skip. Missing/old capability fallback passes on original Auto/sitefalse; forced classic-QSV trial hit known rc139, not certified. Final signed APK291eee40/passive advisor diagnostics, focused JVM/build/11host/source/package pass. Shared WEB124/REMOTE004/MIMRATE001/RATETEST001 qualified; completed boxes moved to ledgers. Both orders510 remove HLS003, retain unrelated field/platform tasks and publication hold. |

- [x] **HLS-003 - Optional in-place QSV adaptation and settings self-test.**
  Depends on MIM-RATE-001 and FFmpeg REMOTE-004/RATE-TEST-001. Default-off
  negotiated session control, absolute idempotent targets, fresh measured body
  throughput/reserve trend, fast/slow EWMA, bounded downshift and gradual recovery
  within initial ceiling. Shared HTTP owner, no new encoder/player backend or
  mandatory Web/Extension/MCP dependency. Missing/old/unsupported provider keeps
  ordinary playback/legacy handoff; ambiguous application must not blindly retry
  a relative mutation. Main Fixed settings run/read the same synthetic provider
  diagnostic. Focused compile/JVM/lifecycle/UI-source tests and APK build pass;
  User2026-11-24 now authorizes physical Non-Pro testing, superseding the prior
  skip for this affected scope. Non-Pro25/AFTMM/API25 ADB authorized with timeout0.
  Include outstanding HLS-001/002 responsive startup/seek/captions/EOF and
  supported-backend/fallback rows; preserve unrelated completed matrices.
  **Current509:** all four supported Non-Pro HLS delegates pass responsive
  owned startup, production-menu handoff,42s seek, pause/resume and teardown.
  Media3 actual decoder EOF/no replay and reviewed GSY live HDMI captions pass.
  MCP-only compaction preserves existing HLS fields;10 focused contracts pass.
  Installed APKf47e91c9/settings preserved. Remaining is distinct in-place QSV
  qualification, not a replay of those completed handoff rows.

  **Completion (supersedes earlier pending checkpoints):** Completed2026-11-24/revision510 for available Non-Pro25/stock232 scope. Four supported delegates pass responsive HLS and in-place4000→2800 without source replacement; Media3 manual recovery3500 and Media3/legacy measured shaped-delivery4000→2200→2750 pass, with42s seek/pause/resume/current output/captions/cleanup. HLS-001/002 physical handoff and Media3 decoderEOF pass. Final APK291eee40 installs/settings kept; passive runtime-advisor diagnostics fixed, focused JVM/build/11host/source/strict APK checks pass. Original backendauto/sitefalse restored; missing-provider native fallback passes. Compact HLS-001/002/003 results/QUALIFICATION.json retain exact settings/build/cleanup; physical WAN/Windows/NVENC/IJK HLS Transcode/classic-QSV not certified. Publication held.

| 509 | 2026-11-24 | All four physical Non-Pro/stock232 responsive HLS delegates pass actual A/V, quality handoff,42s seek, pause/resume and cleanup. Media3 decoderEOF/no replay and reviewed GSY live HDMI captions pass; APK115f47e91c9. MCP projection preserves APK-supplied HLS fields after a false-negative assertion;10 focused tests pass. Provider settings test passes measured rates/same process. HLS-003 stays open for in-place qualification; both order reviews509 retain dependency order without repeating completed rows. |

| 508 | 2026-11-24 | User authorizes full affected Non-Pro HLS and Web testing, including outstanding HLS-001/002 physical rows. Exact Non-Pro25/AFTMM/API25 reconnect succeeds after user toggles debugging; timeout0 verified without resetting persisted keys. Prior physical skip is superseded only for this scope. Both order reviews508 updated; provider settings self-test/install first, then affected client/browser physical gates. |

| 507 | 2026-11-24 | Added HLS-003 for optional same-process QSV rate control and the shared settings self-test. Both orders reviewed; focused affected compile/policy/lifecycle/settings gates precede packaging. No physical Android or publication claim. |

| 506 | 2026-11-21 | [x] HLS-002 applicable Web startup implementation complete with FFmpeg HLS-START-001/MIM-HLS-001. Negotiated1s segments, QSV IDR, completed-only6s burst/steady pacing, bounded readiness, native250ms startup reserve and exact-origin/quality-join handling; legacy fallback unchanged.60 JVM/105 host tests, full provider local regressions/runtime mapping+EOF+duplex, both wrappers/unchanged4engines, candidate packages and final APK5ec67725 inspection PASS. Local CPU2525→472ms is not GPU/device evidence; physical tests SKIPPED by user direction. Both orders506 remove completed implementation; no server mutation/install/publication or unrelated matrix. |

- [x] **HLS-002 - Transfer applicable Web HLS startup improvements.**
  Completed local development scope2026-11-21: versioned responsive provider
  profile transfers1s subtitle-preserving segments, actual-QSV forced IDR,
  bounded proven-completed6s read burst, faster readiness and native HLS start
  reserve. Explicit representation0/quality join prevents burst live-edge
  skipping. Legacy/Copy/growing/unknown writer safety, captions and quality/
  seek/stop lineage preserved. Safari/MSE/browser-only fixes stay in Web;
  bitrate-only adaptation keeps its existing safety bounds.60 JVM/105 host,
  provider/runtime/CPU media/build/package gates PASS. Physical GPU/Windows/
  device/WAN tests SKIPPED, not an all-player/all-format certification. No
  installation/publication. artifacts/results/HLS-002/RESULT.md is authoritative.

| 505 | 2026-11-21 | Added HLS-002 for applicable Web HLS startup parity. Producer controls cannot be implemented by Android before publication of a segment; extend negotiated FFmpeg/MIM owner, never Core. Both orders505 reviewed; focused runtime/provider/client gates, physical skipped by instruction. |

| 504 | 2026-11-21 | [x] HLS-001 implementation/build complete: explicit HLS selection, exact scoped capability/fallback, existing bounded adaptive bitrate and truthful owned transport/menu/debug state.57 JVM/69 host checks, source validation and signed debug APK inspection PASS; final APK8055560a. User directed continuation without device testing after exact Non-Pro ADB offline, so physical HLS selection/playback/adaptation/seek/stop SKIPPED, never inferred from historical Direct gates. Current232 HLS/handoff/recovery capability read verified; no server mutation/install/publication. Both orders504 remove completed implementation; independent EXPERIENCE-002 field scope unchanged. |

- [x] **HLS-001 - Explicit Android HLS transport and adaptive encoding.**
  Reuse the FFmpeg/MIM HLS producer and bounded adaptive bitrate handoff,
  without a Web Client/MCP playback dependency or stock Core changes. Explicit
  Fixed/MIM HLS selection, scoped capability checks, current-owned HLS status,
  quality menu and bounded unavailable/unsupported fallback feedback added.
  Existing preferences/defaults and Push/Pull preserved; adaptive bitrate is
  opt-in with fixed resolution, existing60s/two-change bounds and no rendition
  ladder.57 JVM/69 host checks, APK compile/package/identity/signature PASS.
  Exact Non-Pro/stock232 physical HLS playback/adaptation/seek/stop SKIPPED
  by user instruction2026-11-21, not PASS or all-backend certification. Compact
  artifacts/results/HLS-001/RESULT.md; no install or publication.

| 503 | 2026-11-21 | Added HLS-001 at user request: expose existing MIM-owned HLS and adaptive bitrate as an explicit Android option. Reuse existing production services rather than Web/MCP or another transcoder; preserve stock/default/fallback semantics. Both orders503 reviewed, focused tests/build then available exact-device gates; no publication or unrelated matrix. |

| 502 | 2026-11-18 | [x] GATE-001 debug-only unavailable-counter correction qualified: six compiled method cases/43 existing automation checks, build2m48s, guarded Non-Pro install Success and exact installed SHA9364be195f6cef4808db77fee95878a5c6a35d40a409a16a98216fa6dbb29b49. Stock232 classic Fixed/Direct-off FF/REW/pause recover in5022/5051/5052ms with78/68/126new video frames; independent sustained A/V and crash-negative gates pass.136prefs and exact7/2147483647power restored, final0UI/recordings/clients/20protected stock hashes. Both orders502 remove the completed dependency. No production player/clock/Core/INI change, Pro install, broad replay or publication. |

- [x] **GATE-001 - Rebase unavailable post-seek video health baseline.**
  Parent MIM-STDIN-001/Web WP08-006. Original immediate post-counter=-1 made
  FF/REW debug comparisons false for30s despite actual A/V. Reuse the last
  real pre-command counter only when post is unavailable, preserving reset
  detection, READY/audio/surface/error and second sustained-frame checks.
  Six compiled before/after/negative cases, build/install and exact Non-Pro
  classic Fixed FF/REW/pause pass;136prefs/power restored. Compact
  artifacts/results/GATE-001/RESULT.md. Production playback is unchanged.

| 501 | 2026-11-18 | Added GATE-001 after a proven unavailable post-seek debug video baseline (-1) caused false30s recovery failures in MIM-STDIN-001's Non-Pro/stock232 classic Fixed gate. Six compiled pure-method guards pass; build/install/affected physical qualification pending. Production playback untouched, both execution-order reviews updated; no broad matrix or publication. |

| 500 | 2026-11-15 | [x] Shared Web050..055 available browser batch complete on stock232 manager042532: actual measured adaptation/negatives plus Chrome/WebKit17-row DVD, settled SPU timing, restoration/fallback. Android003/005 stay complete with runtime115/8f unchanged. Both execution orders500 move to user-owned iPhone HDMI and distinct002 physical remote/historical work; no completed provider/backend/device matrix replay or publication. |
| 499 | 2026-11-15 | [x]003/005 available Linux acceptance and applicability audit complete; original criteria/evidence moved here, no new APK/device or broad matrix. Direct standalone0/42s segments/full VAAPI2219/2437ms provide measured applicability boundary. MCP20 bookmark safety and Web actual DVD seek pass both engines; remaining Web SPU flag correction/affected proof before user-owned phone HDMI. Both orders499 reviewed; Android002 physical WAN remains distinct. |

- [x] **EXPERIENCE-003/005 available Linux completion (2026-11-15).**
  Shared source-preview provider and five Non-Pro consumer rows plus both Web
  browser consumers pass; audit043..055 records transferred implementations
  and measured non-applicable boundaries. Direct first segments0/42s decode
  independently/full VAAPI GPU, ready2219/2437ms; no blind Web QSV/default port.
  Compact results/EXPERIENCE-003/PROGRESS.md and EXPERIENCE-005/RESULT.md.
  Physical iPhone/WAN/Windows and Android002's remote acceptance stay distinct;
  no new Android runtime/device change or broad matrix replay.

- [x] **EXPERIENCE-005 - Shared transcoding and remote-use improvements.** User
  clarification: audit ALL applicable Web startup/seek/reconnect/network/caption/
  diagnostics work (including043..055) for Android benefit, not UI-only parity.
  Implement transferable improvements in their owning shared FFmpeg/MIM or
  optional Client Extension service and consume through negotiated Android
  interfaces. Distinguish continuous TS/Push/Pull from browser HLS and graphics
  delivery; do not copy incompatible segment/buffering policy blindly. Cover
  QSV first-decodable output, completed-source metadata reuse, fast seek
  acceptance, remote latency/quality/reconnect and source-owned caption timing.
  Record each as existing shared behavior, implemented/tested improvement, or
  evidenced non-applicable boundary. Preserve native stock fallback, settings,
  keys, Core and impact-based device gates; no Web Client/MCP dependency.
  REMOTE-002 in FFmpeg owns eligible completed-source duration-probe reuse;
  mandatory provider bounds cannot be safely bypassed in Android. REMOTE-002
  Linux scope is COMPLETE on manager23: real reuse/clamp plus Non-Pro Media3/
  legacy content/captions/42s seek/pause pass.22 adaptive evidence remains
  versioned; metadata-only23 does not invalidate the completed network matrix.

- [x] **EXPERIENCE-003 - Shared scrub previews/markers.** Depends on004 and
  shared WEB-053 service. Reuse existing Android navigation/Comskip/chapter UI
  and add useful optional previews through its owning provider, not a duplicate
  transcoder. Bound cache/work; preserve source/time ownership and native
  controls if provider is absent. Qualify affected remote/touch/device rows.
  Owning FFmpeg REMOTE-003 investigates a bounded source-owned MIM thumbnail
  path: browser viewed-frame cache cannot supply unseen positions, while stock
  GenerateThumbnail blocks synchronously without cancellable process ownership.
  No private Core/MCP playback dependency or speculative STV pixel overlay.
  Revision493: owning manager24/stock232 preview API/cache/independent image/
  teardown/120s expiry sub-gates PASS, no new playback stream, stock20 unchanged.
  Android bounded preview-client source/five tests are added but unhooked;
  focused JVM qualification precedes transport/UI integration and affected
  coexistence. Installed APK remains115c90; Web source unchanged. Parent OPEN.
  Revision494: nine focused custody/HTTP JVM checks PASS; normal3m04 build
  and exact Non-Pro guarded install Success produce115/8f3e6c05. Explicit
  Video->Source previews is read-only, optional, one finite request/no timer;
  native Time Scroll still owns seeks. Actual004915Z Media3 preview10s/20s,
  continuing A/V/one playback producer,42s seek invalidation/reopen50s image
  and visible source50.050s burn/CEA/pendingfalse PASS.136prefs/CC/power
  restored; final1794790321188ms UTC0activity/Direct. Initial uppercase-button
  and heading-vs-position test lookup was corrected, not a playback fix.
  Revision495: legacy005704Z, Copy010035Z, GSY/Media3010352Z and native-off
  011100Z affected rows PASS on the same8f APK, including actual source images,
  continuing A/V/one playback producer, seek invalidation/current-clock reopen
  where supported, and missing-row/native playback fallback.53 focused JVM
  and65 source contracts PASS.136prefs/CC/power restore, final0activity/Direct.
  Shared Web consumer/physical remote acceptance remain separate; no claim of
  HDMI/audible sync or all-device certification. Previews are optional
  navigation aids, not prerequisites for faster playback or bitrate adaptation.


| 498 | 2026-11-15 | Measured Web automatic downshift/recovery plus six healthy/transient/default-off negatives pass both engines. Bounded read-only MCP-DVD-BOOKMARK-001 checkpoints absence before Web055 save/resume, then finish shared005 applicability. Both orders498 reviewed; no Android runtime change, broad replay, publication or physical iPhone claim. |

| 497 | 2026-11-15 | User requests continuation beyond prior browser checkpoint. Both orders prioritize remaining measured Web network adaptation, optional DVD acceptance and005 reconciliation before user-deferred physical iPhone testing. Six actual slow body transfers without automatic action on Web013345 are under investigation; no Android runtime change or unrelated matrix replay. |

| 496 | 2026-11-15 | [x] Cross-consumer Web Chrome153/WebKit affected qualification COMPLETE on stock232 manager013345; actual GPU/CEA/preview/quality/abort/both-STV timeline/DVD fallback/diagnostic and local mobile/PWA/subtitle gates pass. Both orders move to user-owned iPhone HDMI acceptance; no new Android runtime change/retest or physical phone/WAN claim. Android003 available Non-Pro/Linux rows remain complete, wider005/002 acceptance stays distinct. |

| 495 | 2026-11-15 | [x] EXPERIENCE-003 affected Non-Pro/Linux preview rows complete on115/8f3e6c05: Media3, legacy, Copy, GSY/Media3 and native-off;53 focused JVM/65 source contracts PASS,136prefs/CC/power restored and final0activity/Direct. Corrected legacy minute-bucket harness assumption without runtime change. Both orders495 prioritize remaining Web Chromium/WebKit qualification before user-owned physical iPhone HDMI acceptance; no broad network/device matrix replay or publication. |

| 494 | 2026-11-15 | [x] EXPERIENCE-003 Android transport/UI and first affected Media3 sub-gate: nine focused JVM checks, normal APK build/guarded install115/8f3e6c05, actual10s/20s images with advancing A/V/one producer,42s stale-custody refusal/reopen50s image/CEA PASS.136prefs/CC/power restore, final0activity/Direct; no stock Core or engine mutation. Optional read-only previews never control playback or become an adaptation dependency. Parent003 remains open for affected legacy/Copy/off/delegate and shared consumer qualification. Both orders494 review those next gates without replaying completed network matrices. |

| 493 | 2026-11-15 | [x] EXPERIENCE-003 owning REMOTE-003 provider sub-gate only: normal-manager24/stock232 exact JARc4fc5f0c, five real image/cache/independent source-frame/teardown/120s-expiry rows PASS, final0activity/playback/preview leases and stock20/INI/engines unchanged. Android preview-client custody source/five tests added, not yet hooked or device-qualified; APKc90 unchanged. Both orders493 proceed consumer integration/coexistence and remaining003/005/remote acceptance, never stop at the provider or replay unrelated matrices. |

| 492 | 2026-11-15 | EXPERIENCE-003 shared preview dependency becomes owning FFmpeg REMOTE-003: reuse authorized session/MIM thumbnail path, not unbounded stock GenerateThumbnail or a second playback transcoder. One short job, bounded memory/bytes, identity/cancellation and optional client fallback precede affected consumer checks. Both orders492 review this dependency before003/005 completion; completed network/cache rows remain valid and no Core/INI changes are authorized. |

| 491 | 2026-11-15 | [x] EXPERIENCE-001 diagnostic scope: schema1 bounded64-event source/operation trace with requested/local/producer preparation and explicitly unknown presented/stock-UI time.7core/6reader checks, compile/build and actual Media3/legacy/GSY Direct, Copy and native FLUSH traces pass; no clock/key/poll change or claim of source-tagged frame PTS. [x] EXPERIENCE-004 shared contract scope: existing FFmpeg/MIM owner start/ceiling/recovery/handoff/atomic-seek/cache capabilities documented for both consumers, optional Client Extension DVD remains existing owner; old/missing/off/incompatible unit/API/native/Copy boundaries preserve fallback, no Web/MCP playback dependency. [x] Linked REMOTE-002 Linux cache/metadata gates and remaining settled captions pass. Both execution orders491 remove completed prerequisites and retain previews/phone/WAN/unavailable-growing boundaries; no unrelated matrix replay or parent002/003/005 closure. |

| 490 | 2026-11-15 | [x] EXPERIENCE-002 affected failure/supersession/fallback sub-gates pass on c90/Non-Pro25/stock232: original retained on prepare/candidate failure, pending seek/STOP cancellation, old/missing quality capability, native Fixed-Off and active Copy. Basic Fixed test oracle now reuses the established server-file-relative verifier rather than changing production clocks. Shared parent and remaining captions/cache/phone gates stay open. Both execution orders reviewed: complete current22 captures, then manager23 and affected metadata/seek checks; no unrelated matrix replay. |

| 489 | 2026-11-15 | EXPERIENCE-005 eligible completed-source probe reuse becomes owning FFmpeg REMOTE-002: public proven-completed writer truth, stable file identity/size/mtime, bounded nonpersistent cache/no negative caching. Client cannot bypass mandatory server seek bounds. Both orders489 retain current22 negative gates first, then candidate manager deployment/focused metadata-affected seek/content/captions, not unrelated network matrix replay. No cache runtime installed or cache acceptance yet. |
| 488 | 2026-11-15 | [x] EXPERIENCE-002 legacy220349Z network functional4000->2000->2500; GSY/Media3221218Z and GSY/legacy221916Z manual4000->2800->3500/current seek/pause/recovery and real production trace sub-gates PASS. Settled GSY/legacy22s caption at23.957s readable; early other captures require settled follow-up. [x]222354Z prepare503 retains original4000/advancing A/V/1producer, final0activity/0Direct/settings/stock20 preserved. Both orders488 continue bounded render-failure/seek/STOP/fallback/settled-caption checks; parent OPEN. |
| 487 | 2026-11-15 | [x] EXPERIENCE-002 c90 Media3/Non-Pro25/stock232215855Z full measured4000->1800->2250/current-renderer commits/42s actual output/pause/resume/readable captions PASS.66TS/52,932,748bytes; settings/captions/power restored,20stock hashes unchanged, final0activity/0Direct. Both orders487 now continue independent legacy network, affected delegates and failure/fallback, not another Media3 replay or parent completion. |
| 486 | 2026-11-15 | [x] EXPERIENCE-002 external healthy-delivery comparison: c90 native13537ms/14763ms; old HTTP1.0 reverse3465ms/14713ms; corrected known-length HTTP1.1 reverse13583ms/14921ms (215628Z). Isolated origin publishes2s/2s. All prefs/CC/power/producer/listener/qdisc/stock20 restored/verified. Do not weaken production recovery thresholds to hide test-induced stalls. Both orders486; full network/parent acceptance still OPEN,52JVM/58backend/6quality/39MCP/6proxy/3scope PASS. |
| 485 | 2026-11-15 | [x] EXPERIENCE-002 measured constrained downshift sub-gate: exact installed7b3/Non-Pro25/stock232213019Z4000->1500 current-renderer commit and advancing A/V. Fast network restored at frame boundary;42s held acceptance cannot prove decoder landing. Fix gate to wait current output; client seekSource now preserves adaptive cooldown/total attempts across verified seek,52JVM/6quality PASS. Both orders485 reviewed; full down/up/failure/backend parent stays OPEN, no Core/new poll/production gate relaxation. |
| 484 | 2026-11-15 | c71 measured failure retains6samples/2425kbps/low0; transfer can close at READY and >10s full-read gaps erase consecutive evidence. Client transition stamp/30s limited-read history plus constrained current-position warmup has50JVM/58backend/6quality PASS. Normal build/physical qualification continues. Both orders484 reviewed, parent/network acceptance OPEN; no Core/poll/limit relaxation. |
| 483 | 2026-11-15 | Actual constrained8fc callback diagnostics identify continuously buffering state being discarded after10s (7samples/~2420kbps, low0). Client-only current-buffering witness/current-position stalled warmup has46JVM/58backend/6quality tests; actual recovery/network retest pending normal build. Both orders483 reviewed, no provider checkpoint stop/new poll/Core mutation/unrelated matrix. Parent remains open. |
| 482 | 2026-11-15 | [x] External real network stimulus/cleanup sub-gate: exact232 namespace reverse shaper limits actual TS bytes to2400kbps; listener retired/qdisc unchanged/stock20 verified/prefs restored. No automatic quality action on e6db0033, so parent stays open.8fc2829d installs known-length completion/closed observations after45JVM/39MCP tests; current affected physical run continues. Both orders482 reviewed; no host module/stock file/global network mutation, no unrelated matrix/publication. |
| 481 | 2026-11-15 | [x] Scoped Media3 seek guard correction PASS on installed8609b66c: current actual frames/44.132s seek now pending=false; downshift/seek/pause preserved. Subsequent recovery exposes transient publication GET timeout; bounded read-only retry/failure privacy and real-time Direct reserve policy have42JVM tests, build/device/network acceptance continues. Both orders481 reviewed: no repeat of completed provider sub-gate, no Core/other-device/publication change. |
| 480 | 2026-11-15 | [x] Provider22 scoped normal-manager/11API/independent exact-child full-hardware overlap sub-gates PASS, protected stock20/INI/engines unchanged. Androida6486a64 downshift/seek/pause passes but actual current frames retain seekPending=true; client replacement-frame gate correction precedes consumer recovery/network/failure checks. Both orders480 reviewed; no provider-checkpoint stop, Core/publication/other-device change or unrelated matrix reset. |
| 479 | 2026-11-15 | EXPERIENCE-002 continues beyond provider checkpoints: candidate shared start/ceiling/recovery contract, passive two-way advisor and existing-callback reserve cache, explicit manual recovery; provider22 exact-PID attribution. Parent remains open pending installation/physical two-way/failure/network/fallback evidence. Both orders479 reviewed: focused shared tests/build/install before affected consumer acceptance; no unrelated matrix replay or publication. |
| 478 | 2026-11-15 | [x] EXPERIENCE-002 completed-file bounded handoff sub-gate passes Non-Pro25/stock232 in Media3/legacy/both GSY delegates: actual renderer6000->4200 commit, independent content/captions, retained quality on42s seek and pause/resume. Client115 APK82ceb4ef and normal-manager21 JAR432cdb12 correct real-time readiness/stale active hint; eight provider API rows and local focused tests/build pass.32JVM/58backend/5quality/39MCP checks,136prefs/CC/power restoration; final0activity/encoders/stock20 hashes. GSY alias setup failure corrected without player change. Both orders478 remove these completed prerequisite rows and retain parent failure/supersession/fallback/two-way/WAN/shared-contract work; no Core/175/185/Pro/publication change or unrelated matrix replay. |

| 477 | 2026-11-15 | Client ahead-preroll APK82ceb4ef installed115 Non-Pro25;32 JVM/58 backend/4 quality source/39 MCP checks pass. Media3, legacy and GSY-Media3 actual renderer handoff6000->4200/reported seek/pause receipts pass, but independent image review disproves source-content continuity:42s reported seek displays near zero. Isolated provider active=false produces42.042s, active=true produces0, with canonical source confirmed. Bounded owning-plugin21 uses public writer truth, preserving unknown/real follow and refusing unqualified growing adaptation; no safe client-only writer classification. Both orders477 put actual provider/content qualification before remaining consumer rows; no completion/publication/Core claim.136prefs/captions/power restored, active failure raw preserved. |

| 476 | 2026-11-15 | Manager FFmpeg20/qualitySeek1 loaded on stock232; seven actual API rows and local service/HTTP/deterministic package gates pass, synthetic ACK only. Android115 built/installed Non-Pro25, diagnostics APK22cb4678. Real production-menu181348Z reduction fails published_reserve_IOException while original6000kbps playback continues;136prefs/power restored. Direct -re prevents a same-position candidate catching old advancing clock plus reserve. Client ahead-preroll correction underway, retaining exact frame/seek guards. Both orders476 remove completed provider-install prerequisite and prioritize reproduced client readiness then affected presentation/caption/control/fallback rows. Parents remain open; no Core/175/185/Pro/publication changes. |

| 475 | 2026-11-15 | Web manager170738 passes actual host-WebKit1000->700->900 recovery after real60s cooldown, CEA/full QSV/actual frame ACK/settings preservation and explicit abort.51 Java handoff/10 option/13 policy/47 playback/four viewport rows pass. Android115 adds optional Direct quality consumer/manual action and default-off measured reads, exact renderer/custody/clock/rollback logic; focused compile/JVM/source checks pass in progress, no APK/install/device pass. Static race review identifies a missing atomic provider seek-versus-commit lineage operation: choosing old/new token or blindly replaying a seek cannot satisfy both outcomes. Both orders475 put that bounded owning-plugin capability before Android physical qualification; no Core change, publication or unrelated matrix reset. |

| 474 | 2026-11-15 | Web manager163819 implements the bounded fallback required when GPU live bitrate adjustment is unsupported/unverified. Real host-WebKit captioned/full-QSV1000->700 switch commits on actual frame ACK; explicit abort restores original playlist/position/captions.46 Java lifecycle/47 playback/26 native seek/9 state/11 policy checks pass, stock20 hashes intact. Corrected harness closure access and blob/relative-clock oracles are documented, not relabeled product fixes. Both orders474 remove completed Web consumer sub-gates but retain Android integration/Non-Pro/two-way/remaining DVD/phone acceptance; no Android source/APK/runtime change yet or publication. |

| 473 | 2026-11-15 | Normal-manager FFmpeg19 now loaded on stock232; optional handoff1 five real API lifecycle rows pass, with explicitly synthetic presented ACK, not client frame/caption/GPU-filter proof. Complete service/HTTP/build gates include failed preparation, expiry, capacity, seek/STOP and in-flight cancellation.20 stock hashes/INI/engines unchanged, final zero activity/encoders. Both orders473 remove completed provider API install/gate prerequisite and retain actual presentation/consumer/device rows. Android source/runtime unchanged this checkpoint; no publication/unrelated matrix replay. |

| 472 | 2026-11-15 | User permits a temporary second stream for a producer-owned handoff, superseding strict break-before-make but not permitting a permanent rendition ladder. EXPERIENCE-002/004/005 require negotiated prepare/presented-commit/abort, capacity/timeout and seek/STOP/source guards. Existing Placeshifter uses videorateadapt on one encoder; MIM has a compatibility path, but actual GPU output-rate support remains to qualify. Both orders472 put new shared handoff qualification before consumers; no existing playback result relabeled, no broad matrix replay/publication. |

| 471 | 2026-11-15 | Shared provider prerequisite unblocked: normal-manager FFmpeg18 loaded on stock232 advertises revision1 and passes seven production Direct API rows, VAAPI hardware decode/encode, quality/seek/cooldown/Copy/teardown; protected stock/INI/engine hashes unchanged. Extension29 optional Web native-PS profile/menu/button/restored native fallback six scoped rows pass. Web144638 captioned single-encoder reduction/state gates pass. Android consumers, visible caption/device and two-way adaptation remain open; no new115 APK/install. Both orders471 remove completed provider-install wording, retain remaining contract/client/final affected gates; no unrelated matrix reset/publication. |

| 470 | 2026-11-15 | Single-encoder requirement recorded for EXPERIENCE-002: no rendition ladder/concurrent adaptive encodes, possible brief quality-change interruption, two-way ramping still unqualified. Source candidate115 adds bounded EXPERIENCE-001 lifecycle/seek diagnostics; focused trace/controller JVM tests and shared Java compile pass, not a new installed APK or device gate. FFmpeg18 revision1/Web candidate enforce stop-before-quality-replacement; shared provider/Android consumers and final affected physical gates remain open. Both orders470 reviewed: provider installation/contract qualification before Android quality, no unrelated matrix replay or publication. |

| 469 | 2026-11-15 | User broadens reuse to ALL applicable Web transcoding/remote-use work, not only UI. Add EXPERIENCE-005 cross-client audit/implementation covering043..055 startup, QSV output, metadata reuse, seek/reconnect, network quality, captions and diagnostics. Audit005 and contracts004 precede client consumers001..003; preserve native fallback/stock Core and distinguish HLS from continuous TS/Push/Pull. Both execution orders469 reviewed; no new runtime/physical pass or publication claimed. |

| 468 | 2026-11-15 | User explicitly adds useful Android counterparts to the approved Web050..055 batch. Add EXPERIENCE-004 shared optional contracts,001 bounded seek-phase diagnostics,002 supported Fixed quality and003 shared previews/markers. Backend work stays in FFmpeg/MIM/Client Extension; no Web Client/MCP dependency, Core changes, duplicated navigation/transcoding or default/keys changes. Both execution orders468 reviewed; shared contracts precede focused client implementation and final affected-only device rows. No new feature pass, APK installation or publication claimed. |

| 467 | 2026-11-15 | [x] STARTUP-001 narrow startup/buffer evaluation complete. Existing code2101141 on Non-Pro25/stock232:8 actual A/V startup rows (Media3 Push/Pull/owned Transcode repeats,250ms Pull trial, independent legacy Push) plus callback comparison. OPENURL-to-first_frame1339ms Push,2663ms Pull,2691ms trial: no demonstrated buffer-cut benefit, preserve500ms startup/1000ms rebuffer/reserve and all runtime code. Fix test activation's dynamic-vs-push mismatch;32 affected harness tests pass. Direct Python config/identity and nonblocking Watch versus broad helper latency documented. All136 preferences/power restored, lease inactive/original7/2147483647, app exited, own synthetic bookmark cleared; no175/185/Pro/Core/restart/publication. Compact artifacts/results/STARTUP-001/RESULT.md; corrected/completed raw retired recoverably. Both orders467 remove completed evaluation without replaying matrices. |

| 466 | 2026-11-15 | Add STARTUP-001 under the user's all-startup-improvements request. Next targeted Non-Pro25/stock232 timing before optional client-only changes; preserve settings/power/stock and existing matrices. Both execution orders466 reviewed; Web044..047 remain owned by Web Client. No new playback pass or publication inferred. |

| 465 | 2026-11-10 | [x] STOCKDVD-003 (parent VCE-022): optional current-owned DVD actions complete to Linux scope. Native/Copy/full_gpu, paused resume, natural end, refusal/Disable and UI/back pass on stock232/Non-Pro25, Extension28/MCP19/development23. Device debugging toggle restores ADB; exact136 preferences restored ONCE, owned bookmark cleared, hooks blank/nine options original, app stopped, awake lease inactive/original7/2147483647. Final0recordings/UIs/clients/full protected manifest/canonical TS/no child. Compact Extension VCE-022 result, raw retirement per CLEANUP_REPORT. Both orders465 remove completed restoration; Windows deferred, no Core change/publication or unrelated matrix replay. |

| 464 | 2026-11-10 | [x] STOCKSTATE-001: explicit current-load ordinary/DVD snapshots, unavailable/Off continuation and no renderer-clock mutation PASS. STOCKDVD-003/VCE-022 functional Linux Native/Copy/full_gpu and final development23 UI pass; closure now only exact preference/awake/bookmark restoration blocked by offline ADB25. Server nine options restored with0activity/protected hashes/no child. MCP-DVD-MENU-001 and corrected MCP-TIMESCROLL-001 complete; Windows deferred, no publication. Both execution orders464 name the remaining restoration rather than completed playback gates. |

| 463 | 2026-11-10 | Resume unfinished Android integration as STOCKSTATE-001/STOCKDVD-003 with Extension VCE-022. Focused implementation/qualification precedes release preflight; no clock substitution, Core edits or deferred Windows access. Both execution orders463 reviewed. |

| 462 | 2026-11-10 | [x] Extension VCE-018/019/020/021 dependencies complete to stock232/Non-Pro scope: optional public state provider (not automatically consumed by Android), explicit DVD Native/Copy/full_gpu intent/bookmarks and reviewed metadata repair; artwork audit keeps existing container/Java fixes. Manager25/MCP17, same client20;136prefs/hooks/options/metadata/power restored, final0activity/protected hashes/no child. Compact owning results retain scope. No Android production code/Windows/publication change; both execution orders462 remove finished follow-ups without replaying unrelated matrices. |

| 461 | 2026-11-10 | [ ] Extension VCE-018/019/020/021 authorized: optional read-only stock state, explicit owned-DVD intent, reviewed imported metadata and plugin-artwork boundary audit. Focused232/Non-Pro qualification precedes later Android work; existing passed matrices remain valid. No new Android playback code or Windows gate. Both execution orders461 reviewed. |

| 460 | 2026-11-10 | [x] VCE-016 Android integration and VCE-015/017 Linux dependencies complete to audited scope. Development20 fixes API25 ICU regex, stale setup crash, en/eng identity, DVB CC/Subtitles ownership and GSY forwarding. Actual Media3/legacy/GSY CEA/TT/DVB, IJK stock Teletext, Direct Copy DVB and disabled-plugin local fallback have physical evidence. Exact136prefs/options/hooks/power restored, final0activity/stock hashes/no child. Extension results/VCE-015/016/017 record limits. Windows and original175/Pro TS field confirmation stay deferred; independent MCP Time Scroll gate is not a production dependency. Both orders460 remove completed Linux work; no broad matrix/commit/publication. |

| 459 | 2026-11-10 | VCE-016 real caption tests fix ISO eng/en identity, STV Subtitle-off erasing DVB CC, stale setup Activity crash and missing GSY slot forwarding. Next VCE-017 adds explicit owned preview-skip via public VM API; final Linux audit/restoration follows focused gates. Both orders459 reviewed; Windows deferred. |
| 458 | 2026-11-10 | VCE-016 public-API audit removes experimental caption player hooks and FastLoad change. Read stock desired CC state for exact UI only; client ICU regex crash corrected and optional linkage errors contained. Focused physical qualification pending; both orders459 reviewed; Windows deferred. |
| 457 | 2026-11-10 | VCE-016 owns optional stock MiniPlayer caption-state bridge; protected renderer method prevents safe plugin property send and stock setCC returns false. Add current non-DVD client/session-only support, bounded LAN state API on existing listener and missing/off/old fallback gates. Both orders459 put focused implementation before later matrices; Windows deferred. |
| 456 | 2026-11-10 | User requests all remaining Linux capabilities. Extension VCE-015 audits actual historical Core boundaries and reopens VCE-013/MCP-COMPANION-TS-001 Linux qualification. Both orders456 prioritize targeted232/Non-Pro tests before later trials; preserve client-only RESTART-001 evidence, Windows deferral, stock files and unrelated matrices. No new implementation/physical pass inferred. |
| 455 | 2026-11-10 | [x] STOCKDVD-002 closes extended Linux PAL/sparse-SPU/real-angle/directional-scan acceptance on stock232/Non-Pro25. Client13/b03d14ba fixes both stock media/GFX viewport custody plus revision3 Copy-only SPU remap; final all-three DVD previews/ordinary actual Push PASS.9focused JVM/86DVD contracts/build/strict APK PASS. Extension17/FFmpeg17/MCP11 manager-loaded, engines0.4.12/Core untouched. Original136prefs/blank hook/six options/power restored, final0activity/protected hashes/no child. Compact Extension artifacts/results/VCE-014/RESULT.md retains observations and limitations; completed raw retired recoverably. Both orders455 remove completed Linux next-action, Windows185 DEFERRED; no all-engine/all-commercial/exact-rate claim or publication. |
| 454 | 2026-11-10 | User rejects omitted extended Linux DVD coverage. Add STOCKDVD-002 with parent VCE-014 before later EXT work, retain prior NTSC/ALADDIN passes, keep Windows deferred. Both orders454 reviewed; no stale completion or all-format claim. |

- [x] **STOCKDVD-001 - Optional stock companion DVD capability handshake
  (2026-11-10, revision453; parent VCE-003/STOCK-004).** Bounded background LAN
  acknowledgement per exact client/load, no redirects/media-thread blocking,
  saved transport/player changes, MCP or diagnostic dependency. Native fallback
  for old/missing/disabled service; explicit clock=nav_v1 uses actual unsigned
  NAV/STC and rendered decoder epoch, never requested-target or wall-clock time.
  Final local114/07 APK1b3d2e3b on Non-Pro25/official stock232 passes six boundary/
  ten clock-scan JVM,85DVD source/build/strict1151entry/signer checks. Native/
  Copy/Transcode controls/subtitle/preview, real child failure and lifecycle
  Native fallback, genuine reload and explicit/natural root-menu transition
  pass to Extension compact VCE-003 report. Empty/invalid PES guard corrects
  reproduced H262Reader source exception. Actual public114 old no-ack fallback
  physically passes. Existing factory forces actual DVD Media3 for every
  preference; not an independent legacy/GSY/IJK DVD claim. Original136prefs/
  blank hook/options/power restored, own app exited, final0recordings/UIs/
  clients/stock hashes/no orphan. Windows parent acceptance DEFERRED; broader
  PAL/angles/sparse-SPU/exact scan cadence unqualified, not full Core parity.
  Earlier rapid IO lacks this exact stack; minimum unique evidence retained.
  No185/175/Pro access, commit/publication or public APK replacement.


- 2026-11-09 revision449: STOCKDVD-001 targeted JVM/source/build/package and
  forward-seek correction gates advance; no parent closure or public APK
  replacement. Both orders reviewed, unchanged dependency/matrix timing;
  next work is unfinished menu/title epoch, controls/fallback/reload and
  Windows185 readiness, not the completed handshake implementation.

- 2026-11-09 revision448: add STOCKDVD-001 as a bounded VCE-003 dependency.
  Both orders reviewed: targeted stock-DVD implementation/affected gates first;
  no broad completed matrix replay or public release requested by this task.

- [x] **STOCKPLAY-001 basic Fixed observation follow-up (revision447).** Stock
  MiniPlayer adds a file timestamp offset to the decoder's zero-based transcode
  clock. The test now uses the SAME public server MediaFile clock, validates
  its identity/seek origin and requires a NEW FLUSH before accepting landing;
  advancing A/V remains mandatory. No production clock/seek relaxation or
  Core change.38 MCP tests pass, including changed/missing/invalid clocks.
  Non-Pro25/stock232 actual classic Fixed/DVB and endpoint-unavailable fallback
  seek/pause pass; re-enabled Direct/DVB also passes. MIM's separately proven
  subtitle-only mapping defect is fixed in its owning runtime/plugin, not
  hidden by this oracle. Both orders447 reviewed, future EXT order unchanged.

- [x] **STOCKPLAY-001 - Stock232 Push/replacement compatibility subgates.**
  Parent container STOCK-005, official unchanged9.2.17 on Ubuntu26/Java11.
  Legacy Exo reverse seek leaves progressive source buffering; mirror Media3's
  fresh ordinary-Push source on FLUSH while preserving the FIFO/DVD path.
  Candidate da8bd294 builds and installs settings-preserving on Non-Pro25;
  actual Media3/Exo/IJK/GSY-Media3 Push startup/seek/pause gates pass. GSY's
  final row includes observed transient recovery, not a latency guarantee.
  Direct Copy and VAAPI Transcode/DVB after controls pass; independent HDMI
  shows actual picture/bitmap captions. Full synthetic VAAPI/QSV belongs to
  container evidence, not a new all-device decoder matrix. Correct MCP's
  single/final seek observation to honor requested30s instead of silently10s;
  no added/replayed Seek or relaxed landing/A/V checks. Corrected real Direct
  seek recovers15.837s.72 affected host,36 MCP and26 focused JVM tests pass.
  Container plugin absence/configuration and separate VCE-003 remain outside
  this bounded Android subgate; public114 is unchanged/unpublished candidate.

- Revision446 review: STOCKPLAY-001 implementation/affected subgates complete;
  container STOCK-005 qualification remains the workspace priority. Both Android
  execution orders reviewed446; future EXT ordering/dependencies unchanged.

- [x] **RELEASE-005 administrative follow-up - Close main CI.** Test-only
  independent-pipe publication race corrected by bounded TAIL synchronization,
  without production delay or weakening RPC timeout/tail/reader-cleanup checks.
 7 host/7 Linux harness tests and50 repeated sentinel cases PASS; exact source
 1204ce5 CI42631739100 SUCCESS. Public114/sourcebeb49c5 and reply19493102
  stay immutable/verified, no APK rebuild or physical matrix replay. Both
  orders445 remove completed follow-up and retain open EXT work/trial off.

| 451 | 2026-11-09 | STOCKDVD-001 client05 cue/palette/bitmap-ordinal fixes and provider1.11 physical-SPU ordering qualify scoped Native/Copy/Transcode subtitles. Original prefs/hook/options/power restored; MCP commissioning child closes. Both orders451 remove completed subtitle/restoration prerequisites; remaining affected backend/provider/lifecycle/format gates precede future EXT. Windows intentionally pending; no parent closure/publication/broad replay. |
| 453 | 2026-11-10 | Close bounded STOCKDVD-001 and Linux VCE-003 qualification to compact scope. Actual client07 empty-PES/menu-end and viewport, reload/lifecycle/old-client fallback pass; all settings/power restored and stock hashes/idle/no child verify. Actual DVD Media3 attribution corrected. Both orders453 remove completed Linux prerequisites; Windows parent DEFERRED, no unrelated matrix replay/publication. |
| 452 | 2026-11-10 | Resume Linux-only VCE-003; Windows explicitly deferred. Exo transformed subtitles and real encoder-child failure -> Native A/V/HDMI pass. Client06 viewport/source tests/build/inspection pass; physical preview open. Actual reconnect exposes missing owned recovery, free()->stop and6.29s teardown; bounded handoff correction being qualified. Both orders452 target remaining Linux rows, not completed broad matrices. Borrowed settings/power active; no full closure/publication/Core replacement. |
| 450 | 2026-11-09 | STOCKDVD-001 development03 Media3/Exo fallback and ordinary Push physical checks pass; chapter/main-title start scoped pass. SPU visibility remains open; first-failing stream-state idempotence tests drive bounded client fix. Windows PENDING by user, independent Linux gates continue. Both orders450 reviewed; no broad replay/publication. |
| 449 | 2026-11-09 | STOCKDVD-001 targeted JVM/source/build/package and forward-seek HDMI correction advance. Menu/title epoch, controls/fallback/reload and Windows remain open; no parent closure/public APK replacement. Both orders449 reviewed, dependency/matrix timing unchanged. |
| 448 | 2026-11-09 | Add STOCKDVD-001 as bounded optional VCE-003 dependency; user resumes stock-DVD migration. Both orders448 reviewed, targeted gates before future EXT; no broad replay/publication. |
| 447 | 2026-11-09 | [x] STOCKPLAY-001 basic Fixed test uses the same public MediaFile-relative server clock plus new FLUSH and advancing A/V;38 MCP tests and actual Fixed/DVB/fallback gates pass. No production clock/Core change; parent STOCK-005 still completes commissioning. Both orders447 reviewed, future EXT dependencies unchanged. |
| 446 | 2026-11-09 | [x] STOCKPLAY-001 bounded Exo fresh-Push-source and MCP observation-budget corrections qualify on Non-Pro25/stock232. Affected four-player Push, Direct Copy/Transcode/DVB, build and focused tests pass. Container STOCK-005 remains active for remaining plugin qualification; future EXT order unchanged and both review stamps446. Public114 unchanged. |
| 445 | 2026-11-09 | [x] RELEASE-005 administrative CI follow-up closes after7 host/7 Linux/50 repeated harness tests and green exact-source1204ce5 CI42631739100. Test-only oracle synchronization, no runtime delay/weakening/rebuilt APK. Both orders remove completed follow-up; public114/source/reply unchanged. |

| 444 | 2026-11-09 | Reopen RELEASE-005 only for administrative main CI42630870952: test_large_partial_line_cannot_block_protocol_reply assumed independent stdout/stderr collectors publish together. Bound the test's sentinel wait and error output without weakening protocol timeout/tail/cleanup assertions or changing runtime. Both orders prioritize focused harness validation/exact main CI; public114/source/reply stay verified and immutable. |

- [x] **RELEASE-005 publication sub-gate - Publish qualified0.5.114 and reply to Community356.**
  User-authorized latest Android sideload/source update includes qualified113
  handoff and114 playback/caption/cache fixes. Exact tested02/8F31F6F7 APK,
  code2101141, public immutable sourcebeb49c5 and greenCI42629740169.
 1000 source checks(6 skips),178 MCP, project validation, strict1151-entry APK/
  signer, task/manifest, outgoing identity/ancestry/cumulative-diff audit pass.
  Corrected native source-offer/scheduling docs and two EOF blank lines without
  changing runtime statements or the qualified APK. Reused affected physical/
  build/JVM evidence; no unrelated matrix replay. Four independently downloaded
  public assets match local hashes and GitHub digests;1779-file archive/tag/
  latest verify. Release https://github.com/opensagetv-vibe/opensagetv-vibe-android-client/releases/tag/v0.5.114
  Reply https://github.com/OpenSageTV/Community/discussions/356#discussioncomment-19493102
  No discussion closure or unsupplied-recording fixed claim. EXT018..022 remain
  open, hardware trial default off.11 redundant owned release files/502361692B
  retired recoverably after compact results/RELEASE-005/RESULT.md retained proof. Both
  orders443 remove completed publication; no server/plugin/restart changes.

| 443 | 2026-11-09 | [x] RELEASE-005 complete: exact tested114 APK/sourcebeb49c5 published after greenCI42629740169, four independent public hashes/archive/tag/latest verify, discussion356 reply19493102 posted without closure/fixed claim. Both orders remove publication; unfinished EXT trials stay off/open. README/changelog/handoff/result and cleanup reconciled; follow-up source is administrative only. |

| 442 | 2026-11-09 | RELEASE-005 local preflight PASS:1000 source/6 skips,178 MCP, project validation, exact1151-entry APK/signer, order and source manifest. Correct stale native source-offer hashes and missing IJK scheduling inventory; no runtime/APK change. Empty generated step retired. Both orders advance to outgoing audit/exact-source CI/publication/public verification/discussion reply; no broad matrix replay. |

| 441 | 2026-11-09 | Add user-authorized RELEASE-005 for exact tested114 Android source/APK publication and discussion356 reply. Both orders put bounded publication ahead of new EXT trials; existing physical evidence retained, required affected source/MCP/package checks and exact-source CI first. EXT-018..022 stay open; hardware trial default off, no server/plugin/restart or unrelated matrix. |

| 440 | 2026-11-08 | [ ] EXT-018 corrected Fixed hardware replacement07 passes six exact steps/held pause/A-V resume and HDMI.05 oracle error distinguished from06's real ~2.4s epoch undercount; scoped current-output/basic/hardware clock proof fixes it,38ms native-versus-burn/441ms stock UI lag retained. Candidate02/8F31F6F7 installed Non-Pro only;136prefs/CC/power restored/trial off. Both orders440 advance to fallback/format/track/lifecycle and extractor renderer work; no Core/plugin/Pro/publication. |

| 439 | 2026-11-08 | [ ] EXT-018 isolated IJK hardware Fixed01 command28/Fixed02 normal Pause/ordinary Push04 pass with actual MTK AVC, exact frame223/224/225, held clock/no29/FLUSH/A-V resume; software03 regression passes.136prefs/CC/power restored, trial off. Native ABI/build/strict/release compile/focused tests pass. Broader lifecycle/renderers/full flags remain open; both orders439 advance to unfinished gates. No Core/plugin/Pro/publication. |

| 438 | 2026-11-08 | [ ] Add user-authorized disabled-capability follow-ups EXT-018..022 without rewriting qualified009..017 history. Hardware output trial first, native cache/reverse/System feasibility next, complete protocol qualification last. Both suggested orders reconciled; client-only/debug-first, no unsupported production flags enabled. |

| 437 | 2026-11-08 | [x] EXT-010 closes the nine-task scoped parity batch after corrected legacy41 and final basic42 pass; real Media3/legacy forward queues, conservative IJK/System boundaries, stock175/Non-Pro settings preserved. Compact report retains targeted evidence; no publication. |

- [x] **EXT-010 - Qualify backend-specific Push in-buffer seeking.** Trace the
  actual stock Core flag/command contract, inspect each backend and correct
  capability reporting/seek handling only where supported. Test ordinary Push
  versus transcoded Fixed separately, forward in-buffer and out-of-buffer
  targets, paused state and safe fallback. Do not confuse receive-ring byte
  capacity with a decoder's random-access timeline.
  Current418: IJK ignores command29 in Push; Media3 probe03 accepted53572->
  53605ms inside105344ms buffered, then its unseekable TS period adjusted to0.
 114 withdraws the claim for all current backends. Stock Core stores the flag
  but Fixed's in-buffer branch does not consult it: actual Fixed runtime
  qualification/correction remains open. No fake seek map or Core patch.
  Current425: corrected test oracle to compare Core mediaTime-seekStart, not
  transcode-local decoder time against file time. Classic MPEGTS/PS near/far
  seek passes via producer FLUSH (no command29), so not cache-seek evidence.
  Paused seek exposed stale previous-epoch position held over real decoder0;
  F00C6A19 accepts zero only after a fresh same-period rendered frame following
  reset, paused/non-DVD/Push/anchor0. Progress revokes that witness. Media3,
  legacy Exo and GSY/Media3 pass actual six-second paused target/clock hold and
  resume, including GSY/legacy07. C6278985 negotiates basic wire protocol ONLY
  for guaranteed classic Fixed/Always/remuxOff/DirectOff; Core retains producer
  seek ownership. Media3 MPEGTS08 and legacy MPEG2PS10 pass near/far/paused;
  ordinary Push legacy09 retains detailed anchors and passes all three phases.
  No cache-local claim from FLUSH. WhenNeeded/copy/Direct/unknown negotiations
  retain detailed stats; their possible transcoded command29 API gap remains.
  Native decoder-local seek support unadvertised, FRAME_STEP still false.
  Current431: final9A539528 explicit command29 safety20/22/23/24 passes playing
  and paused without reset/producer FLUSH, then normal public producer seeking
  passes. Actual Media3 and IJK raw-PTS16/17 near/far/paused pass; legacy PS22
  full phases pass too. IJK detailed Push23 burn600100 versus Core599920,
  callback929/wire935. Final native caption08 repeats full CC cycle/seek/FLUSH/
  pause/resume/readable text,1757 events. Compact results retain all corrected
  harness issues;21's native14617ms over14619ms was normal playback, not a jump.
  Remaining WhenNeeded cache branch still ignores the flag. Added isolated,
  unadvertised debug-only Media3 selected-queue trial using pinned public Apache
  1.11.0 source, no file/PES byte seeking, no synthetic SeekMap or Core change.
  Required A/V queues seek atomically or restore retained read indices; actual
  loader, caption, pause/epoch/track gates must pass before any production use.
  Eight of nine tasks complete; safe rejection is not native feature closure.
  Current432: trialF8D830FA25(TS)/26(PS) public seeks play correctly via
  producer FLUSH, not command29. Explicit client command29 in27 reproduces a
  real client crash:18:03:18.370 pool-4-thread-1 IllegalStateException Queue full
  in ConnectionEventRouter.enqueue <- postSubtitleInfo <- captionBridge.drainTo.
  Caption read-ahead burst, not proven decoder queue failure. Added <=16KiB
  whole-record batches/one callback per clock drain and typed bounded-queue
  backpressure; full queues retain packets/reset until an existing clock retries.
  No silent caption/control drop or input replay; preserve608/708 bytes/PTS and
  stock16-bit event lengths, verified against CCSubtitleHandler's8-byte loop.
  Burst/fragment/order/reset/retry and router bounds JVM gates/build pass;
  exact-target transaction diagnostic/selected-track correction candidate03
  building75452. Preserve minimal27 crash evidence, do not call the feature done.
  Current433: candidate03/45F32119 builds and strict APK inspection pass.
  Actual command29 trial28 playing/paused and29 with CC1 pass, no producer FLUSH;
  exact selected-queue targets confirmed. Paused burned-frame versus Core error
  14ms/27ms;29 independent HDMI has clean captions and real audio. Far public
  seek rebuild resets queue epoch as expected. Caption queue crash27 does not
  recur. Default IJK09 reaches every CC/seek/pause gate and readable108.642s
  frame with107/107.5/108 captions, but final oracle falsely flags historical27
  crash. Correct test to retain logs and compare launch PID/signature baseline;
  35 caption authority tests pass. Epoch30 active; trial remains debug-only,
  disabled by default/unadvertised. Remaining captions/track/negative/backend
  scope must qualify before production activation or closure.
  Current434: actual retained-file epoch30 PASS, one implicit handoff/no full
  reload, seed1807673->new47552ms; pause48895->48895, A/V resumes. Teletext31
  command29 target114058000us/no FLUSH plus CC cycle/seek/pause/visible text
  pass. DVB32/32E2039A target81920000us/no FLUSH, bitmap Off/On/continuity/
  producer seek/pause/visible three-points caption pass. Track33 exposes loader
  EOF incorrectly disabling a retained unread sample cache; first new-track
  transaction142123000us succeeded, next headroom probe correctly sent no seek.
  Fix readiness to retain the actual selected queue window after loader EOF,
  preserve Exo end-of-source signalling, restore sparse failed seek cursors and
  reject empty/no-required-AV transactions. Candidate06 building46289; local
  default source now limited to detailed ordinary Push Media3, never basic,
  Pull/Direct/DVD; broader protocol flag remains false. Not yet release-ready.
  Completed fallback raws/obsolete APKs retired81files/393216709bytes after
  compact result; current cache/native inputs retained. No Core/plugin/Pro change.
  Current435: final Media3 source06/EF6549CA default detailed Push tracks34
  PASS, no debug override: initial104066000us, switched audio132071000us and
  restored English156332000us, zero producer FLUSH; offset/output unchanged.
  Reviewed final readable Teletext,1405 callbacks. GSY/Media3 default35 positive
  playing/paused and four rejected backward/out-of-window requests PASS; no
  resets, paused delta0, exact selected transaction21112000us. Reviewed burned
  621154 versus Core621002ms (152ms, not frame-exact claim), independent HDMI
  burn647280 with readable645.5/646/646.5 and real audio. Default epoch36 PASS:
  old1807399/new47490, one implicit handoff/noOPENURL, pause48423->48423.
  IJK10/32E2039A full affected caption regression passes1396 callbacks/readable
  80147 versus78.5/79/79.5; corrected stale-crash oracle,136prefs/CC/power restore.
  Added separate pinned public Apache legacy2.18.1 source/period adaptation,
  same core atomic queue transaction, fresh ordinary-detailed FLUSH period;
  basic/Pull/Direct/DVD remain on old sources. Native/lib versions unchanged.
  Compile-only Checker nullability annotation updated to existing current type,
  no dependency addition. Candidate07/3B16EA34 strict/build41s passes; legacy
  GSY MPEGPS37 active. Eight tasks complete; no Core/plugin/Pro/publication.
  Current436: legacy GSY MPEGPS37 PASS near181017/paused621168, exact native
  transaction21168000us/noFLUSH; four negative probes pass (paused delta0),
  far600000 public producer replacement passes. Reviewed burned620653 versus
  Core621168 (-515ms), not a frame-exact transcode seek. Legacy DVB39/08 PASS
  exact68226000us/noFLUSH, Off/On/seek/pause/readable bitmap. Legacy epoch40/08
  PASS old1806910/new48808, one implicit handoff/noOPENURL, pause49956->49956;
  sources AC3, not affected by the subsequent MP2 capability correction.
  Legacy Teletext38 fails BEFORE any cache request: incoming PAT/PMT repeats
  but descriptors/services/PES0, only narration MP2 audio. Read-only immutable
  codec snapshot proves MP2 absent from advertised list despite active FFmpeg
  MP2 decoder. MIME alias audio/mpeg-l2 versus wrapper's audio/mpeg-L2 was
  canonicalized only in Media3. Share the exact existing pure alias mapping
  with legacy capability negotiation, no dependency/renderer/stock change.
 09/F947AF68 build45s/strict inspection passes,2 core alias/2 Media3 alias/6
  transaction tests pass. Corrected41 now has MP2/MPG1L2, both enAC3/narMP2
  tracks and real Teletext descriptors2072/services1/PES2585, not full pass yet.
  Final default track/clock/caption sequence active, basic fallback remains.
  Closure437 (2026-11-08 local / 2026-11-09 UTC): supported scope complete.
  Default detailed Push uses atomic forward selected A/V queues in Media3 and
  legacy Exo, including both GSY delegates. Real command29, paused hold/resume,
  far producer replacement, backward/out-of-window rejection, retained-file
  epoch, CEA/Teletext/DVB and audio-track changes pass on Non-Pro25/stock175.
  Corrected09/F947AF68 legacy41 passes all CC/track/cache states (targets
  105911000/130444000/151280000us, zeroFLUSH,1405 callbacks). MP2 aliases fix
 38's missing incoming Teletext before any seek. Final42 classic basic fallback
  passes near/far/paused with producer FLUSH; unsupported29 rejects safely,
  wire PES origin1400ms, actual paused burn620153/Core620993 (-840ms).
  Not frame-exact transcoder seeking. General PUSH_BUFFER_SEEKING/FRAME_STEP
  remain false; IJK/System do not gain cache seeks. Their WhenNeeded cache
  target limitation remains unsupported, not a target-success claim; classic
  Fixed/Always basic or Pull remains the supported alternative.
  All nine server-connected parity tasks009..017 are now closed to documented
  supported scope, not universal HD300 hardware equivalence. No standalone
  features, Core/plugins/restarts/recording/Pro/settings/publication changes.
  See artifacts/results/EXT-010/RESULT.md; obsolete raw evidence is retired
  recoverably after retaining results. Build/release-Java/focused gates pass.

| 436 | 2026-11-08 | [ ] EXT-010 legacy GSY PS37 cache/negative/paused, DVB39 and default epoch40 pass. Teletext38 fails before seek; frozen profile excludes MP2 while renderer decodes it. Correct client MIME canonicalization shared with unchanged Media3 mapping, no Core/plugin/native/dependency change;09/F947AF68 build/strict and focused tests pass.41 restored original two audio tracks and real Teletext delivery, full sequence pending. Both orders advance corrected41/basic/final gates, no repeat of completed matrices. Eight tasks still complete. |

| 435 | 2026-11-08 | [ ] EXT-010 default Media3 tracks34, GSY35 cache/paused/negative/HDMI and epoch36 pass onEF6549CA; IJK caption10 passes independent batch regression. General capability stays false; no frame-exact/HDMI-cadence claim. Add independent pinned legacy2.18.1 queue source and qualified-only FLUSH replacement, compile annotation adaptation without new dependency; build/strict07/3B16EA34 pass, physical37 underway. Both orders advance to legacy-specific remaining gates, preserving unrelated completed evidence. Eight tasks done, no Core/plugin/Pro/publication. |

| 434 | 2026-11-08 | [ ] EXT-010 epoch30, Teletext31 and DVB32 cache/state/visual gates pass. Audio33 exposes unread-EOF readiness bug; first switched-track seek succeeds, later probe refuses insufficient ready window without a request. Correct selected EOF-window bookkeeping, sparse rollback and empty transaction; focused tests/build pass, candidate06 pending. Both orders advance to corrected track/default Media3/GSY/rejection gates, not completed caption/epoch prototypes. IJK crash-oracle10 active. Eight tasks complete; no Core/plugin/Pro/publication.81 obsolete raw/APK files retired recoverably after compact result. |

| 433 | 2026-11-08 | [ ] EXT-010 candidate03/45F32119 real command29 cache28/CC1-29 playing and paused pass without FLUSH; exact queue transaction plus14/27ms frame-clock proof and independent HDMI. Bounded caption fix corrects crash27. Default IJK09 all playback/visual gates pass but stale historical crash oracle fails; baseline PID/signature test correction passes35 tests, physical rerun pending. Both orders advance to epoch/track/TT/DVB/rejection gates; debug trial remains unadvertised. Eight tasks complete; no Core/plugin/Pro/publication. |

| 432 | 2026-11-08 | [ ] EXT-010 trial25/26 correctly fail cache qualification because stock public seeks use producer FLUSH, not command29. Explicit27 reveals exact Queue-full caption producer crash; fix bounded batching/typed backpressure/retained reset-data ordering in client, no Core/plugin change. First focused burst/router/transaction JVM/build pass; candidate03 exact-target proof building. Both orders432 move the actual failed prerequisite before further cache/caption/epoch gates. Eight scoped tasks still complete; no false closure/publication/Pro mutation. |

| 431 | 2026-11-08 | [ ] EXT-010 final safety20/22/23/24 and affected native caption08 pass on stock175/non-Pro; strict9A539528 APK,49 scoped/58 backend/34 MCP tests, focused JVM build pass. No key/target/Core/plugin/Pro changes. Remaining cache target is not implemented: begin isolated debug-only selected-queue prototype with pinned Media3 source and atomic A/V rollback, never advertise it before actual positive/negative gates. Both orders431 now list that unfinished implementation, not already-passed fallback tests. |

| 430 | 2026-11-08 | [x] EXT-016 supported ARM Software IJK scope complete: final native output/clock04 preserves ABI; normal Pause-key Push06 and Fixed07 advance real frames with zero logical/presented clock error, pause holds and A/V resumes. Final retained-file clock08 passes. EXT-010 Media3 basic/raw-PTS16 passes near/far/paused; IJK17 underway. Both orders430 remove completed EXT-016; no Core/plugin/restart/Pro/publication change. |

- [x] **EXT-016 - Implement safe paused frame stepping for server streams.**
  Inspect command29 seek/command28 frame-step ownership and decoder buffers.
  Add supported forward stepping for applicable Push/Fixed paths with exact
  paused frame/time evidence; qualify backward stepping independently. Keep
  unsupported paths unadvertised and avoid seeking the producer by guesswork.
  Depends on EXT-009/010; retain existing Pull frame-step behavior.
  Current418: buffered-seek prototype failed on actual stock175 TS and was
  withdrawn.03's35ms forward step adjusted to0;02's provisional passed=true
  was an oracle bug, corrected in the helper and recorded as FAIL. Final114
 9cebf25e safely rejects forward/reverse Push step without paused clock change;
  positive renderer-level implementation remains open. Preserve minimal03
  failure evidence and do not count safe rejection as feature completion.
  Current427: real ARM Software IJK forward-step candidate, not seekTo. Uses
  existing FFplay one-frame queue operation, completion only after successful
  newer SDL output, monotonic request/native serial fences, paused actual video
  clock and old-PCM flush/trim before resume. Backward/hardware/DVD excluded;
  timed-out requests cancel rather than replay. Native02 exports712/714 and
  dependencies/non-player AAR entries unchanged, strict pins/2 gate tests/build
  and2 native contracts pass. APK09467ED8 actual Push gate01 active; no feature
  pass/advertisement claimed before physical results. Bundled paused decode-to
  command29 must still qualify before FRAME_STEP protocol negotiation changes.
  Current428:09467ED8 Push01 and Fixed02 each advance three real decoder
  frames, clock holds and A/V resumes. Reviewed Push burn19281->19282->19284,
  native deltas33/34ms, no producer seek/FLUSH. EE68B23A diagnostic03 repeats
  plus independent6s HDMI. Exposed IJK startup undercount: native12749 versus
  presented9401, effective anchor673440; burn686252 versus reported682841.
  First attempt61A70DCC seeded fresh proof at PREPARED and overcounted837ms;
  physical04 correctly FAILS before claiming ready. New candidate uses actual
  first rendered output, not PREPARED; rejects out-of-order native observations
  timestamped before read and stale generations after FLUSH. Focused tests/build
  underway; positive normal-key route/final clock gate pending. No server fix.
  Current429: final F921D921 normal repeated-Pause06 PASS, not only debug
  command28. Reviewed burn22883->22884->22886,33/33ms, logical763560 versus
  burned763563 (3ms); presented-clock error0ms each. Paused holds, A/V resumes,
  independent6s HDMI/captions/audio pass.14 clock/2 gate JVM tests and focused
  source/build/strict APK pass. Prepared04/first-render-only05 trials remain
  recorded; final known normalized origin does not double-count small backward
  native corrections. Read-start/generation fences remain.136prefs/CC/power
  restore/exact exit. Final Fixed normal-key and retained-file gates pending.
  EXT-010 IJK11 fixture headroom failed;12 preparation100000ms passes then
  read-only UI query timeout during healthy playback. Server.activity32ms,
  recording1, no restart.13 preparation passes but reused pre-prep bookmark for
  headroom when native cache-depth polling was correctly skipped; oracle fixed,
  not a playback defect.14 uses a fresh exact-source snapshot after preparation.
  Closure430 supersedes the pending wording above: final Fixed normal Pause-key07
  and retained-file clock08 pass on APK31215E65. Supported forward stepping is
  Software ARM IJK only; hardware, DVD and reverse remain explicitly unavailable.
  Push FRAME_STEP negotiation remains false because stock Core couples it with
  additional raw-PTS decode-to command29 semantics. Normal repeated Pause works
  locally without promising that unsupported bundled contract. Compact results:
  artifacts/results/EXT-016/RESULT.md. Parent4B/417; EXT-010 remains separate.

| 429 | 2026-11-08 | [ ] EXT-016 final F921D921 normal Pause-key Push06 passes three real frames,0ms presented-clock error/3ms versus burn, paused hold/A-V resume/independent HDMI.14 clock/2 gate JVM tests and focused source/build/package pass. First trials04/05 retained; normalized-origin correction/fences now physically pass.136prefs/CC/power restored. Both orders429 remove completed sub-gates; final Fixed normal-key/retained-file gates remain. EXT-010 IJK12 preparation passes then read-only UI timeout; activity32ms/recording1.13 stale pre-prep bookmark was a helper headroom bug, fixed for14; no fictitious native cache API or Core change. |

| 428 | 2026-11-08 | [ ] EXT-016 positive renderer progress, not full closure:09467ED8 actual Push01/Fixed02 each three real frames/paused hold/A-V resume; EE68B23A repeats with HDMI03. New clock discrepancy independently measured: native12749/presented9401/burn686252/reported682841. First PREPARED fresh-origin fix61A70DCC fails04 +837ms and is not release ready. Candidate now uses real first-frame proof and read-start timestamp/generation fences; unit tests cover reordered duplicate progress/stale FLUSH. Both orders428 list exact final clock/normal Pause-key qualification. EXT-010 remains open; seven tasks completed, no Core/plugin/restart/Pro/publication change. |

| 427 | 2026-11-08 | [ ] EXT-010/016 progress, seven tasks remain completed. All four Exo/Media3 delegates pass paused-zero correction; C6278985 classic Fixed/Always basic fallback Media3 MPEGTS08/legacy MPEG2PS10 plus detailed ordinary Push legacy09 pass near/far/paused with restoration. Other Fixed negotiation API boundary remains open, no fake cache support. EXT-016 native ARM Software renderer-step02 builds/ABI preserves712/714 exports/deps/all non-player entries; strict pins/2 pure gate/2 native contracts/build pass.09467ED8 actual Push step01 active; not a feature pass. Both orders427 identify affected next gates and protocol flag remains false. No Core/plugin/restart/Pro/publication. |

- [x] **EXT-013 - Add stock-compatible IJK raw CEA extraction where feasible.**
  Source/parent: authorized4B/417, depends on completed EXT-012 ownership. Real
  software AVFrame A53/serial/PTS/bounded queue, stock event225 and independent
  clock, seek/FLUSH/metadata epochs/Off implemented. No invented services or
  duplicate Android render. ARM32/64 player-only native libraries preserve all
  other AAR entries,712/714 exports and native dependencies; strict pins/build/
  focused tests pass. Pull02, Push05, unsupported Hardware03 and software clock/
  implicit handoff06 pass; final F00C6A19 Push07 metadata-reset passes1700 wire
  events and independently reviewed readable STV frame.136prefs/CC/power restore
  and exact-client exits. Hardware/native API limit explicit; no hardware CEA
  claim. Corrected admission deadlock04 and exporter false-negative01 recorded,
  not erased. Compact artifacts/results/EXT-013/RESULT.md retains provenance;
  owned raw retires recoverably after review. Both orders426 remove completed
  task; EXT-010/016 remain open, no Core/plugin/restart/Pro/publication change.

| 426 | 2026-11-08 | [x] EXT-013 supported software scope closes with final native metadata-reset Push07/F00C6A19, readable burn1:22.082 vs roll-up1:20.5/21.0/21.5;1700wire events. Pull02/Push05/Hardware-negative03/software-clock06 retain exact provenance. Seven parity tasks complete; EXT-010/016 unresolved. Both orders426 remove EXT-013. EXT-010 guaranteed-classic-Fixed basic-protocol fallback candidate C6278985 now undergoing affected gates; no cache support claim or Core patch. |

| 425 | 2026-11-08 | [ ] EXT-010/013 progress, no false closure. Real Fixed paused-zero clock defect corrected with post-reset same-period rendered-frame witness, revoked by progress; actual Media3/legacy/GSY-Media3 pause holds/resume pass on F00C6A19. Near/far classic Fixed uses producer FLUSH, not cache seek; corrected Core-relative oracle. IJK software Push/native flush05 and native clock/handoff06 pass on4848F8C7; hardware-negative03 explicit unsupported. F00 clears discovered-format inventory at seek/FLUSH; final metadata gate pending. Both orders425 identify remaining gates; EXT-016 still requires positive renderer implementation. Stock175/Core/plugins/Pro unchanged; no publication. |

| 424 | 2026-11-08 | [ ] EXT-013 native implementation and actual software Pull gate advance; parent remains open for Push/flush, hardware-negative and final evidence. ARM32/64 player-only A53 native builds,4 sample-gate/2 capability plus existing bridge tests and3 new contracts/build pass. Every other AAR entry is byte-identical; Gradle verification pins explicitly updated after review, never bypassed. Candidate01/3A8C17E5 visibly rendered real captions/1889wire events but debug exporter lacked IJK counters; corrected reporting.02/1CF1637F passes stock175 CC state cycle/seek/pause/readable STV with136prefs/CC/power restored. Final916E78CA additionally disables unsupported native leases, not just decoder option; negative03 active. Both orders424 specify remaining gates; EXT-010/016 unresolved and all closed DVD/other backend gates retain provenance. No Core/plugin/Pro/publication. |

| 423 | 2026-11-08 | [x] EXT-014 bounded native DVD parity closes on non-Pro175/local114 EB581C77: ALADDIN544080ms for540000±12000ms, cadence observation/pause/play and independent6s reviewed HDMI; second authored select/subtitle-toggle/pause/play plus FireTV root/Languages/root/title cycle passes2.749/3.947/2.584/2.672s, reviewed selected SPU/menu/title screenshots and title HDMI. Existing DVD001/002/003 unchanged SPU/clock/scan/key evidence retains provenance; no new exact-seek, all-device cadence or subtitle-content claim from a toggle.136prefs/power restore and exact-client exit each. Wrapper3/DVD81 contracts pass; helper precheck01 corrected --skip-menus and rerun02, not a playback defect. Both orders423 remove EXT-014; EXT-010/013/016 remain open. No server/Core/plugin/tuner/restart/Pro/publication change. |

- [x] **EXT-014 - Improve DVD transition and presentation parity.** Source/parent
  authorized4B/417. Reuse unchanged DVD001/002/003 evidence and stock native
  transport. ALADDIN and second authored fixture title/cell/menu, SPU selection,
  clock/cadence observation and command-return gates pass with accepted functional
  seek tolerance and existing DVD key mappings. Compact result:
  artifacts/results/EXT-014/RESULT.md. Full client-owned navigation/BD-J and
  standalone disc browsing were excluded; no unsupported parity claim.

| 422 | 2026-11-08 | [x] EXT-015 closes with explicit FireOS pause limitation, not seamless-switch/GPU-algorithm parity. Window-scoped preferred-mode restore fixes global physical-ID/Auto0 loss, repeated Off/new Activity/external preference protection;6 lease/5 cadence tests, affected GPU/rate/controller/source contracts/build and82 mocked ADB tests pass. Actual non-Pro175/PAL25/MTK/EB581C77 switches59.94/mode2/Auto0 ->50/mode11/preferred11 ->Auto0/physical59.94; repeated Off leaves0. Initial uninterrupted oracle fails because FireOS calls MediaSession PAUSE199ms after apply, then server PAUSE42ms later;0 keys/valid Surface/no codec error.04 requires trace-proven platform PAUSE and explicit TEST Play, never ignored production PAUSE: switch173ms/restore168ms pauses; both Play recover A/V, final1312video/892audio/state2/no error.6s independent paused HDMI shows intact canonical PAL field picture/STV, not corruption. Earlier unchanged INTERLACE004..007 original-field/backend/lifecycle/caption qualification retained with precise supported limits.136prefs/CC/power restore each. Both orders422 remove task; no native/GPU/Core/plugin/tuner/restart/Pro/publication change. |

- [x] **EXT-015 - Verify hardware deinterlacing and display cadence.**
  Image-review clarification to row422: the paused HDMI demonstrates intact
  PAL source picture only, not new original-field-ID or STV-timeline proof.
  Source/parent: authorized4B/revision417. Reuse unchanged INTERLACE004..007
  original-field/PTS/capture/decoder/backend/native-fallback evidence; no new
  Sigma shader, all-device hardware deinterlace or native IJK/System/HD-field
  support claim. Correct demonstrated refresh ownership gap: each Window saves
  exact preferred mode including Auto0, no stale global mode/repeated-Off or
  external-preference overwrite. Actual non-Pro25/stock175/114 EB581C77 PAL25
  switches59.94->50 and restores Auto0/59.94, then repeated Off preserves0.
  FireOS emits MediaSession PAUSE on both mode transitions; client honors it.
  Explicit test Play recovers A/V without seek/rebuild, not seamless switching.
 5 focused source/6 lease/5 cadence/82 ADB tests and affected build pass;
 136prefs/public CC/power restore. Compact artifacts/results/EXT-015/RESULT.md
  and compatibility documentation retain this platform limitation and hashes.

| 421 | 2026-11-08 | [x] EXT-017 closes as measured no-change, not new batching/diffuse support. B34F4A0E/non-Pro25/stock175/SageMC/Media3 Pull: both actual OpenGL and GDX Info/translucent OSD/menu selection/clear/preview controls pass with reviewed independent6s HDMI; valid advancing preview, artwork/text/highlights, no player error. Seven bounded control phases dispatch61887/58679 total existing GFX commands; maximum read/dispatch queue1 both, sampled0..1.1.371..1.664s control round trips include ADB, not input-to-photon. Source wire batching retains nested headers and adds16B per batch; only potential write/dispatch savings, no demonstrated need here. Keep all three optional capability strings empty and unsupported handlers unadvertised; no fault injection, guessed diffuse support, server/Core/plugin changes or broad optimization claim.136prefs/CC/power restored;3 guarded-helper contracts pass. Both orders421 remove the optional measurement, remaining deep native/cache/DVD/cadence gates continue. |

- [x] **EXT-017 - Measure optional GFX batching/diffuse benefit for STVs.**
  Source/parent: authorized4B/revision417, explicitly permits measured no-change
  disposition. Stock175/non-Pro25/SageMC/114 B34F4A0E; independent OpenGL and
  GDX menu/Info/preview/highlight/clear/alpha observations and6s HDMI each pass.
  Existing GFX queue maximum1 for both, no measured dispatch backlog. No
  quantified batching/diffuse improvement demonstrated, so preserve empty
  capability responses and current renderer paths. Protocol nesting requires
  a real bounded parser; log-only TEXTUREBATCH is never advertised. No copied
  vendor code, fault injection, standalone feature or all-STV performance claim.
  Settings136/CC/power restored. Compact artifacts/results/EXT-017/RESULT.md
  records command counts, precise scope and no-change rationale.

| 420 | 2026-11-08 | [x] EXT-011 closes:7 generation-controller tests,4 rate-policy tests including explicit-live/circular/unresolved negatives, and non-Pro175 Media3 imported plus independent legacy completed-TV physical gates pass native2x/signed4x/normal1x/A-V. AB624A1D Media3 ratios2.006/3.963/-4.629/1.017; B34F4A0E legacy1.995/4.081/-4.603/.999. Independent6s HDMI shows actual PBS scene/readable captions and non-silent audio(mean-30/max-6.1dB). Existing NFL writer66345476 grows5009371408->5013807720B, real Pull rejects2x/retains1x. Never use finite seek snapshot alone as growth proof; segment-aware public test preparation only, not production corrective seeking. Initial06 API-object mistake and07 snapshot oracle failures corrected;08 passes.136prefs/public CC/power restore each. Prior DVD key/rate evidence unchanged and81 DVD contracts pass. Both orders420 remove EXT-011; remaining deep cache/native gaps stay open, no server/Core/plugin/tuner/restart/Pro/publication. |

- [x] **EXT-011 - Make scan rate, timeline and return-to-play consistent.**
  Source/parent: server-connected4B/revision417. Generation fences stale native
  setters and dequeued scan callbacks across reset/pause/new driver/direction;
  identical endpoint seeks suppressed. Stock TS filename-active guess no longer
  vetoes its SAME loader's resolved finite/non-growing contract. Explicit live,
  circular/unknown sources and Push/DVD retain guards. Native versus seek-scan
  distinction and DVD mappings unchanged. Non-Pro175/local114 independent
  Media3 imported and legacy completed-TV rates/return-to-play pass; actual
  growing NFL negative passes without stopping its recording.7 controller/
 4 rate-policy tests,58 backend/81 DVD/5 bounded-driver contracts pass.
  Settings136/public CC/power restored. Compact artifacts/results/EXT-011/RESULT.md
  records hashes/timings/oracle corrections and supersedes retired raw captures.

| 419 | 2026-11-08 | [x] EXT-012 scoped caption selection/continuity closes on non-Pro25/stock175/local114 AB624A1D: CEA and Teletext Off/CC1/CC2/Off/CC1 event225 state cycles, seek/paused clock/resume, readable independently reviewed screenshots; explicit local DVB Off/On/new cues, seek and pause/resume pass. CC2 state/transport is not invented secondary-language payload; current fixtures have no proven second CEA service. Ten slot/34 authority tests retain English-first/distinct Auto slots and separate DVB command36; unchanged earlier backend/STV-DVB gates keep their original provenance.136prefs/public CC/power restore each run. Guarded caption wrapper and3 contracts prevent settings leaks; disabled archived stress fixtures not silently enabled. Both orders419 remove EXT-012 and unblock EXT-013. EXT-011 imported Media3 native2x/forward/reverse/1x passes after same-loader finite-growth guard correction; legacy/TV pending. EXT-015 Window-owned preferred-mode restoration candidate builds/tests, physical scope pending. No Core/plugin/tuner/restart/Pro/publication. |

- [x] **EXT-012 - Make server caption selection truthful and consistent.**
  Source/parent: authorized server-connected4B/revision417. Auto CC2 excludes
  the actual English-selected CC1, not just the second codec-sort row; explicit
  language requests stay authoritative.10 slot/34 authority tests pass.
 114 AB624A1D / AFTMM25 / unmodified175: generated CEA and Breakfast Teletext
  Off/CC1/CC2/Off/CC1 stock event225 cycles, post-seek delivery and paused-clock/
  resume pass. Readable STV text is visually reviewed, not inferred from bytes.
  Taskmaster explicit local DVB Off/On has4 fresh nonempty cues/4515ms, seek
  recovery1022ms and pause/resume; bitmap screenshot reviewed. No claim of DVB
  through CC1/CC2 or a second CEA language absent from the fixture. Existing
  command36 and unchanged backend gates remain applicable with original hashes.
  Each restores136prefs/public CC/power and exits. Compact
  artifacts/results/EXT-012/RESULT.md retains details after raw retirement.

| 418 | 2026-11-08 | Complete bounded EXT-009 clock hardening with native/PTS tests and non-Pro175 IJK plus final Media3 handoff/pause/resume evidence; valid unchanged113 legacy/GSY gates retained.85 affected JVM/184 source checks and build/package pass. Eight parity tasks remain open, with implementation/failure status explicit; both orders418 enumerate their next gates. No standalone feature, server/Core/plugin/restart/publication or Pro mutation. |

- [x] **EXT-009 - Harden server-playback presentation-clock semantics.**
 114 rejects invalid monotonic samples and saturates native progress/anchor
  arithmetic; real native progress owns time, never a synthetic timer/seek0.
  Forward/back resets, explicit epoch, unknown samples, long pause/counters
  and33-bit PES PTS rollover tests pass. Stock175/non-Pro actual Push pair
 66285901->66285915 has exactly one local handoff/no OPENURL. IJK01 paused
 61592->61592ms then resumes67511ms, independent8s HDMI picture/non-silent
  audio; final Media304 paused54538->54538ms, resumes60368ms and safely rejects
  unsupported step without moving time.136prefs/CC/power restored. IJK01
 3fda74c3 has unchanged IJK/clock code in final9cebf25e; final114/code2101141
  installed non-Pro. Unchanged113 legacy/GSY GROW-002 gates retain their scope,
  not rebranded as a fresh universal matrix.85 affected JVM/184 source tests,
  clean/incremental build/package pass. Frame prototypes02/03 failed and were
  withdrawn; EXT-010/016 remain open. Compact artifacts/results/EXT-009/RESULT.md.
  No Pro update, stock/server change, restart, publication or all-firmware claim.

| 417 | 2026-11-08 | User authorizes EXT-009..017 server-connected parity work and completion. Add nine scoped tasks, exclude standalone features, retain client-first/stock-safe boundaries and existing recovery task IDs. Both suggested orders417 prioritize this batch; implementation and physical completion remain unchecked. |

| 416 | 2026-11-08 | Complete GROW-002 and EXT-008 with scoped113 non-Pro qualification/final Pro update and source-linked current HD300 parity inventory. Both orders416 remove completed work; field-feedback parents remain open on113. No server/tuner/Core/plugin/restart/publication or unrelated matrix. |

- [x] **GROW-002 - Fix first Play starting a new recording at live edge.**
  Stock175 log proves initial programme start/byte0, not an initial live seek.
  Non-Pro112 reproduces old75-minute clock versus new mux8s during Core
  fastLoad without OPENURL/FLUSH.113 detects the boundary locally, clears
  decoder/anchor and maps supplied timestamps without a guessed seek0 or server
  dependency. Two-packet post-FLUSH baseline avoids stale-header double flush;
  IJK separately re-anchors its retained native clock. Media3/legacy/GSY actual
  Push pass the original growing pair; IJK passes completed adjacent PBS TV,
  one local handoff/no OPENURL/no seed double reset, native playback and HDMI
  picture/non-silent audio.136prefs/CC/power restore.33 affected JVM/76 source
  contracts(1skip), clean/incremental build and strict package pass. Final113/
  code2101131 APK a56b92b5 installed/read-back on Pro; source/position and249
  prefs restore,15s Push A/V passes. Session-600ms restoration corrected after
  install revealed device default-300ms; default stays untouched. Detailed
  original evidence, corrected fixture/oracle trials and limitations are in
  artifacts/results/GROW-002/RESULT.md; raw files retire recoverably. No full
  firmware/device parity or original Community356 fix claim, public release,
  commit, issue post, stock file change or tuner control.

- [x] **EXT-008 - Inventory remaining HD300 behavioural parity gaps.**
  Source-linked current113 inventory in docs/PLAYER_SERVER_COMPATIBILITY.md
  covers30 domains including clocks/fast switching, buffering/Push/Pull,
  live/growing/seek/scan, frame step, DVD/BD, captions, interlace/output/aspect,
  audio, GFX/input/lifecycle, auth/filesystems/local media/codecs. HD300 beta
  hardware-STC read/set call-sites proven through PLT/GOT; HD200 encoded-FNIB
  boundary preserved. Clearly distinguishes implemented, partial, absent,
  device-owned and unverified scope, and flags always-TRUE Push-buffer-seeking
  as claimed but not universal backend parity. Historical99 audit is labeled
  historical; current opt-in unified surfaces/conditional remote FS/advanced
  aspect are not falsely called absent. No proprietary code copied, speculative
  feature enabled or blanket "all hidden firmware behaviour reconstructed"
  claim. Candidate follow-ups are documented, not started as runtime changes.

| 415 | 2026-11-08 | Add EXT-008 at user request: current HD300-to-Android behavioural gap inventory after the GROW-002 candidate/update; both orders415 reviewed. EXT-004's historical audit is input, not current parity proof. No wholesale emulation or speculative capability enablement authorized. |

| 414 | 2026-11-08 | GROW-002 user authorizes client fix/non-Pro reproduction and affected tests before Pro update. Both orders414 prioritize the actual old-to-new ordinary Push Watch handoff, preserving stock175/settings and avoiding guessed seek0, tuner changes or server dependency. |

| 413 | 2026-11-08 | Add GROW-002 after user's actual112 Pro175 initial Play starts live. Snapshot01 confirms Face the Nation66345468 near live on actual Push, source/recording metadata and -450ms retained. Existing GROW-001 qualified rewinds after startup, not this initial Watch. Both orders413 prioritize read-only client/server target/transition diagnosis; no playback/settings/server mutation, guessed seek or new release. |

- [x] **RELEASE-004 - Publish qualified0.5.112 client and source.** User-
  authorized client repository update/publication completes on source701d9fd,
  exact-HEAD green CI42494058884 (934tests/5documented skips), correct outgoing
  identity/clean audit and shared verify-head/verify-release. Latest112 is public
  with four assets, concise grouped bullet notes and unchanged qualified APK
 534ad0e1/code2101121. Independent downloads match local/GitHub/manifest/checksum
  bytes;1,711-file sourceZIPdf1f26a8 and immutable tag match. Local47 affected
  JVM/934contracts(6Windows skips)/33mocked MCP/strict package gates pass; prior
  stock175 non-Pro/Pro physical evidence retained without repeating matrices.
  README/changelog/handoff/orders412 updated; follow-up main bookkeeping is
  documentation-only, tag/assets stay immutable. No other repository/plugin,
  server/Core/config/restart, device setting or Community356 post/closure.
  Compact results/RELEASE-004/RESULT.md and PUBLIC_VERIFICATION.json supersede
  retired owned staging/downloads/local raw logs. Existing field gates remain.

| 412 | 2026-11-08 | [x] RELEASE-004: Android112 public/verified on exact source701d9fd and greenCI42494058884; four independently downloaded assets and1,711-file source archive/tag match, exact534ad0e1 APK unchanged. Both orders412 remove publication, retain field-feedback gates. README/changelog/current handoff updated; follow-up main record is administrative only. No unrelated device matrix/server/plugin changes or issue closure. |

| 411 | 2026-11-08 | [x] RELEASE-004 local readiness sub-gate: exact534ad0e1 APK retained,47 affected JVM/934 host contracts(6 explicit skips)/33 mocked MCP tests and strict package pass. Existing clean66-task build and physical evidence retained; no new device/server mutation. Regenerated release-doc manifest fixes the only initial host failure; commissioned config fixes a test-import invocation, not runtime. Both orders411 advance to outgoing audit/push/exact-source CI/publication/download verification. |

| 410 | 2026-11-08 | Add user-authorized RELEASE-004 for Android112 repository push and public release of exact qualified534ad0e1 APK. Both orders410 prioritize identity/audit/exact-source CI/package/download verification, not repeated completed device matrices. Review all unpublished104..112 changes and keep reporter-specific limitations explicit. No other repository/plugin publication requested. |

- [x] **GROW-001 - Growing-recording rewind candidate for Community356.**
  User-requested local qualification and installation complete on112/code2101121,
  APK534ad0e1. Packages existing105 Push negotiation correction/111 fixes; no
  new speculative timestamp heuristic or normal server dependency. Stock175/
  non-Pro25 Media3 and independent legacy Exo, actual Push AND Pull, all16
  near-edge->0/60s/15s seeks show stable advancing A/V while the same66345462
  single-segment recording grows. Independent picture/HDMI reviewed.136prefs,
  captions/power/disconnected state restored each row. Only then install Pro29:
  independent installed hash/version match,15s Push smoke/real picture pass,
  all249prefs/-450ms/original recording/position restored with advancing A/V.
  Pro remains playing.25 affected JVM/99 host/clean build/package checks pass.
  Strengthen the update helper to guard source and verify actual restoration,
  not a Seek ACK. No stock files/plugins/restart/recording/tuner/publication
  changes. Both orders409 remove completed GROW-001 and retain field-feedback
  parents. Compact results/GROW-001/RESULT.md supersedes retired completed raw.
  No reproduction or confirmed resolution of the reporter's unsupplied file;
  their diagnostic/original TS remain needed. No unrelated matrix repeated.

| 409 | 2026-11-08 | [x] GROW-001 local candidate qualification/install complete:112 passes stock175/non-Pro16 growing rewinds across actual Media3/legacy Push/Pull, then verified Pro update/smoke/settings/-450ms/source/position restoration.25 JVM/99 host/build/package pass. No new runtime heuristic, server change, restart or publication. Both orders409 remove completed gate; reporter-specific confirmation remains absent. Compact result retains measurements and completed raw retires recoverably. |

| 408 | 2026-11-08 | Add GROW-001 for user-authorized Community356 plausible client candidate, non-Pro-first stock growing rewind qualification then Pro update. Existing unreleased explicit-Push correction is the candidate, not a new speculative timestamp/seek heuristic. Both orders prioritize this bounded gate; reporter-specific confirmation still requires diagnostic/sample. No server changes/restart or public release authorized. |

| 407 | 2026-11-08 | [x] RESTART-001 client-only engineering/install sub-gates:111 retained Media3/GSY reconnect and stock new-reader zero prove recovery; natural SageMC Media3/legacy controls show actual picture and positive seeks.41 distinct affected JVM/99 host/build pass. Pro exact installed FEA83AE4/code2101120 confirmed; original recording/settings/-450ms restored and fullscreen16s A/V/clock/picture smoke passes after cancelling a channel prompt and using TV, not window-only Full Screen On. No server/plugin mutation/restart/publication. Both orders407 now await original-user confirmation, not completed tests; VCE/MCP TS deferred. Compact result retained and completed/corrected raw recoverably retired. |

| 406 | 2026-11-08 | RESTART-001 adds client-only111 retained stopped/ended Push reconnect candidate. Reply before reconnect, negotiated stock reload owns position, one-shot250ms dispatch and ordinary-seek/Pull/Fixed/DVD exclusions. Five JVM/source/build pass; physical39 active.37/38 local STOP + public Play was an oracle mismatch, corrected without claiming another product failure. User says36 is not a new reproduction. Both orders406 target physical client qualification; plugins remain deferred and stock175 unchanged. |

| 405 | 2026-11-08 | [x] Client-first workflow clarified in workspace AGENTS and Android AGENTS/WORKFLOW with a regression: require proof of missing client/protocol capability before any server/extension workaround; Core comes after client/plugin alternatives. RESTART-001 resumes client-only reconnect/reload investigation. VCE-013 and MCP-COMPANION-TS-001 deferred, not deployed or normal runtime dependencies. Both orders405 replace plugin commissioning with client investigation.110 surface gates preserved; no new server/runtime mutation/publication. |

| 404 | 2026-11-08 | [x] RESTART-001 client surface sub-gate:109 retained STOP/FLUSH/PLAY reproduces audio-only/video0;110 Media3 and independent legacy show reviewed picture and advancing A/V,136prefs/power restored. Installed Pro110 SHA52FEF47D matches source; normal Push smoke/249prefs/-450ms pass. Stock parser zero-shortcut gap separately verified in actual JAR; prepare VCE-013 and bounded MCP-COMPANION-TS-001 controls with local tests only. Both orders404 target remaining physical plugin/zero restart gate, not completed surface tests.232 unreachable;175 restart question pending. No Core/server change/publication. |

| 403 | 2026-11-08 | Add RESTART-001 from fresh109 Pro175 Law & Order restart failure: stock Seek0 reuses stale parser tail target; client retained STOP/FLUSH/PLAY leaves hidden surface because preparation precedes PLAY. Public Seek1ms restores audio only; Close/Watch recovers actual video near start.110 shared PLAY restores only STOP-hidden GONE under session/state guards, no clock/seek/audio change. Build/targeted contracts pass; physical before/after and Pro installation active. Correct test precondition to allow READY as well as BUFFERING, no false failure claim. Both orders403 prioritize fresh regression; stock175 untouched/no restart and plugin decision pending. |

| 402 | 2026-11-08 | [x] SEEK-002 bounded109 qualification sub-gates: Pro actual Push24 remote/6 public seeks,150s A/V/timeline, real EOF and network-wake lifecycle pass; non-Pro Media3/legacy6 each pass. Preserve249/136 settings and-450ms Pro offset. Detect/fix test cleanup ACK-only restoration; existing stock APIs reopen only the test-owned ended source and verify saved position with advancing A/V.33 Core+3 Media3 JVM/80 host/build pass. Installed candidate ready for field recurrence feedback; parent remains open, original post-FLUSH cause distinct/unproven. Both orders402 remove completed local gates as next actions. No server change/restart/publication; retired superseded APK copies recoverably. |

| 401 | 2026-11-08 |108/128KiB passes24 remote and6 public seeks, but121.96s continuity finds4954ms stale server timeline during3.16s delivery gap; keep task open/EOS untested. Exact Media3 1.11 source proves detector relaxation implicitly disables default wake ownership.109 explicitly selects player-owned NETWORK wake mode for ordinary Push and adds normal permission; build/lock lifecycle/affected playback gates pending. Both orders401 updated; no server change or unproven TCP-cause claim. |

| 400 | 2026-11-08 |107/512KiB trial passes smoke/public seeks but fails remote with15.220s request-to-frame; synchronized TCP loss/backoff and server pusher lock remain. No false fix claim. External multi-container restart distinguished from client regression; .175 not restarted by agent.108/code2101117 reduces credit128KiB, focused33 JVM/build pass; physical qualification active. Both orders400 keep SEEK-002 first, preserve original post-FLUSH incident independently. |

| 399 | 2026-11-08 | User resumes investigation;18 same-file Pro seeks pass, exact SNL test captures a long pre-FLUSH pusher-lock/reply-drain wait with477702B TCP Send-Q. Candidate107 bounds shared ordinary Push wire credit to512KiB after real payload, retains physical buffers/bootstrap/custom payload floor and all DVD/Pull/EOS boundaries. Focused tests/build/install/qualification active, original397 post-FLUSH gap not conflated. Correct test clock oracle to separate time waiting from decoded playback. Both orders399 keep SEEK-002 first; no server changes or publication. |

| 398 | 2026-11-08 | SEEK-002 user authorizes client-only correction and confirms intermittent behavior/working HD200. Exact-recording stock175/non-Pro106 actual Push baseline passes six seeks (frame301..720ms, READY495..812ms); non-reproduction, not a fix/closure.136 preferences, power and disconnected state restored. Pro remains untouched/actively playing; request permission before matched interruption. Add bounded identity/transport/source/epoch/restoration-guarded helper and focused contracts. No packaged runtime/Core/plugin change or release; both orders398 prioritize SEEK-002 before STALL-001. |

| 397 | 2026-11-08 | SEEK-002 gains actual-Push106 Pro175 skip witness: server seeks/flushes then15s before next payload; client waits for headers with all replies complete and free4MiB, then renders in174ms/READY286ms. Server seek/read preparation implicated; exact I/O/parser/lock cause unproven, no speculative runtime fix. postSeek=false heuristic limitation documented. Docker SDK restarted only; playback/settings/server unchanged. Both orders397 reviewed unchanged; preserve scoped matrices and new failure evidence. |

| 396 | 2026-11-03 | [x] STALL-002 implements/installs bounded socket-stage/reply/incident diagnostics106/code2101115. Built and independently pulled Pro APK3B780F26 match;31 focused JVM,90 host/source validation pass. Final stock175/Pro Push23.428s A/V/clock, header/data/poll/reply/byte progression and visible screenshot pass, no socket failures;249 preferences/offset-375 restored, initially disconnected test client returned disconnected. No server/Core/plugin/power/publication change. Real schema2 stall awaits recurrence; STALL-001 cause remains open. Compact artifacts/results/STALL-002/RESULT.md, completed raw retires recoverably; both orders396 remove completed implementation. |

| 395 | 2026-11-03 | Add user-authorized STALL-002 candidate106 transport-stage/incident diagnostics and Pro installation gate before STALL-001 recurrence correlation. Numeric preference-gated receive callbacks, one bounded media-worker snapshot, no playback/stock server change. Server/TCP evidence remains explicit unavailable, not inferred. Both orders395 updated; affected tests/build active. |

| 394 | 2026-11-03 | Add STALL-001 from fresh Pro175 report: actual Push105,16.753s buffering/no seek,13.139s delivery gap with empty buffer/free capacity/no blocked write. Server/tuner/WLAN evidence does not identify upstream cause. Read-only collection, current offset-375/settings/playback preserved. Both orders prioritize this diagnosis before pending SEEK-002; completed timeout/matrix scopes unchanged. |

| 393 | 2026-10-30 | SEEK-002 user-authorized correction honors explicit UI Push (persisted dynamic), with MIM Direct precedence and independent Pull/SMB/Fixed behavior retained. Pure policy/source contracts and real-backend physical gate updated; candidate105 qualification pending. Both orders retain focused SEEK-002 first; no unrelated matrix or server change. |

| 392 | 2026-10-30 | Add SEEK-002 from user's104 skip-delay feedback. Read-only Pro175 actual Pull trace proves prompt13..28ms backend dispatch,8.021s/5.088s out-of-buffer recovery and17/11 range opens, versus220ms buffered recovery. No matching player timeout. Pull capability unchanged since100; update causation remains unproven. Both orders prioritize focused probe/read diagnosis; PUSH-001 sustained-Push qualification remains valid for its recorded scope. No runtime/settings/server change or publication. |

| 391 | 2026-10-29 | PUSH-001 complete: final0.5.104/code2101113 A0BCBC20 independently read back from Pro29. Actual GSY-to-Media3 hardware MPEG-2 Push/stock175 passes finite29405ms tail -> fresh unknown timeline,150.1s advancing A/V,69..82ms client/server clock gap, no player error/rebuild and real ENDED at EOF. All242 preferences restored, passthrough/-300ms retained, original recording/Pull connection advancing.20 focused JVM and affected host/source/build/validation gates pass. Earlier nominal-Push/Pull and raw-clock oracle failures explicitly distinguished; calibrated clock now shared with wire/stats/web/debug. Both orders remove completed task; no server/Core/plugin, commit or publication. Compact results/PUSH-001/RESULT.md; completed raw retires recoverably per cleanup policy. |

- [x] **PUSH-001 - Correct stale ordinary-Push duration and timeout recovery.**
  Pro29/AFTKRT/API30/stock175/SageMC baseline0.5.100 retained2512ms across
  FLUSH, producing minute-period timeout/reprepare skips. Final0.5.104 replaces
  ordinary-Push progressive sources while retaining byte/caption/offset policy,
  relaxes only the invalid end-duration detector and unifies local stats/debug
  with the calibrated wire clock. Real-MCP same-recording tail/back seek,
  150.1s continuity, server timeline and actual EOS/GSY Media3 delegation pass;
  242 preferences and prior connection/position restored. No other backend's
  native support, broad matrix or unperformed lip-sync measurement is claimed.
  Evidence: artifacts/results/PUSH-001/RESULT.md; baseline compact report retained.

| 390 | 2026-10-29 | Add PUSH-001 for user-observed Pro175 minute-period playback skips and incorrect timeline. ADB/package/private trace identify0.5.100 ordinary Media3 Push with cached2512ms duration and repeated playing-not-ending timeout/reprepare. Prioritize bounded client correction and focused affected gates before GREEN-001; do not replay unrelated matrices or modify stock server. |

| 389 | 2026-10-19 | GREEN-001 remains open after user reboot restores same7.1 preview, HDMI06/same geometry/MTK buffer. Failed video257dropped/13rendered while audio/buffer advance; full-screen normal, postboot same backend healthy. Server current BG black; no evidence for shader/server-colour fix. Trigger/precise faulty path unproven; next focused trigger/recovery diagnosis. Both orders reviewed unchanged, no code/settings/server mutations. |

| 388 | 2026-10-19 | GREEN-001 added after read-only non-Pro25/175 HDMI A/B: Vibe0.5.103 small preview is green; full-screen normal with same GSY/Media3 hardware MPEG-2/Pull. Original1.14.0 also affected, so initial package identity alone did not explain Vibe. Surface/clock/frame witnesses retained; exact cause unproven, no fix/settings/server mutation. Both orders put this focused diagnosis first; published release stays immutable. |

- [x] **RELEASE-003 - Publish Android0.5.103.** Commit/push the qualified
  RESUME-001 correction after local source/metadata/manifest checks and shared
  GitHub audit. Require exact-HEAD green CI; package the unchanged tested APK
  with source, checksums and provenance. Publish bullet-point release notes;
  independently verify public downloads and tag/source identities. Retain
  development signing and settings, retire disposable verification staging.
  Completed2026-10-19T21:08:09Z: immutable0f4c269 source/CI39324804279 PASS;
  local902source checks/5skips and source/debug package gates pass; four public
  downloads match all recorded digests. Source1692-file ZIP content verifies.
  Exact APK17dc88c5 unchanged from stock175/non-Pro RESUME-001 qualification.
  No plugin/device/server mutation, no unrelated matrix or issue closure.
  Compact artifacts/results/RELEASE-003/RESULT.md; reviewed raw/staging moves
  recoverably to root deleteme, canonical release assets remain in place.

| 387 | 2026-10-19 | [x] RELEASE-003 complete: Android0.5.103 public/verified at immutable0f4c269, greenCI39324804279, four independent downloads and exact1692-file source hashes pass. Same tested APK17dc88c5, development signer/settings retained; affected evidence only, no server/plugin changes. Both orders remove publication; conditional ONN-003 remains next. Documentation closure does not rebuild/retag assets. |

| 386 | 2026-10-19 | User authorizes RELEASE-003 Android0.5.103 push/publication. Exact tested17dc88c5 APK unchanged; run local CI-equivalent source preflight then exact-HEAD remoteCI, packaging/public download checks. Both orders put publication before conditional backlog; no unrelated matrix/plugin/server change. |

- [x] **RESUME-001 - Preserve the server's initial scheduled-start and resume target.**
  USER_TEST3/v0.5.102 Media3/Pull capture starts at -0:02:58 instead of the
  scheduled programme start. Initial growing-source preparation lacks the
  temporary seekable snapshot used for subsequent seeks. Inspect/fix Media3,
  independent legacy Exo, IJK and Android System plus all GSY delegates; keep
  server-selected zero/nonzero bookmarks, reject stale callbacks/requests and
  never hard-code padding or alter the server's watched metadata. Cover early
  seeks before UI setup, growing and completed files, STOP/reopen, file replacement,
  append/EOF, and unaffected Push/Fixed ownership. Run only affected compile,
  unit/source/package and physical gates on232/non-Pro25. Preserve preferences,
  power and watched-state checkpoints. Record actual backend/transport and
  visible output; unsupported native System must not be called a native PASS.

  Completed2026-10-19/revision385; source/parent: section3 final playback gate.
  Initial queued target/zero/new-file isolation and growing snapshot ownership
  fixes pass affected build/JVM/source/package gates. Stock175/non-Pro real
  three-minute-padded first Watch179988ms is preserved; actual222041ms at44754ms
  age and same-session289906->356621ms continuation with HDMI. Stock Media3,
  Exo and IJK resume/growth pass; earlier232 independent/GSY rows carried
  forward with native System TS fallback explicitly not native support.
  Raw35's typed-response/cleanup oracle misses remain honest; corrected36
  verifies the same first Watch without corrective Watch/Seek/history reset.
 25oracle checks pass,136prefs and manual power restored. Existing recording
  protected; owned test schedule ended with partial preserved. No Core/plugin/
  installation/restart/publication changes. Compact evidence RESULT.md and
  resume-gates.json under artifacts/results/RESUME-001; all remaining114raw
  files95193278bytes retired recoverably, source fixtures/current APK retained.

| Revision | Date | Change |
|---|---|---|
| 385 | 2026-10-19 | [x] RESUME-001 closes: unchanged17dc88c5 installed0.5.103/code2101112 preserves real stock175/SageMC first-Watch padding179988ms, actual222041ms/44754ms age and same-session continuation289906->356621ms/independent HDMI. Stock Media3/Exo/IJK resume/growth and earlier232 GSY evidence remain explicit. Typed Sagex wrapper/counter/metadata/cleanup oracle corrections,25checks; no manufactured Watch/Seek/reset or native System support claim.136prefs/power restored; existing recording protected, owned test ended with partial kept.114remainingraw95193278bytes retired recoverably. Both orders remove completed parent; no Core/plugin/restart/publication change. |
| 384 | 2026-10-19 | Stock175/non-Pro30 Media3 resume56006->72218/18333ms and34 Exo104255->120037/17681ms pass with HDMI.33 IJK real growing Stop/Watch153358->156871/5373ms continues222349ms; actual MPEG-2 Software is not called a hardware PASS, existing favourite recording remains active,136prefs restore.31 optional channel-metadata and32 reset-counter oracle mistakes corrected using public exact writer identity/monotonic traps;22 checks pass.35 owned15:30 Girlfriends has three-minute padding, independently idle-1 assignment verified before capture, actual file starts15:27:00.012, existing-0 recording preserved. Both orders now name only real padded first Watch; no new runtime/Core/plugin/installation/restart/release changes. |
| 383 | 2026-10-19 | User switches remaining tests to stock175/non-Pro25. Cancel232 test schedule and restore136prefs; stock28 preflight refuses transient old232 UI and stock29 creates no recording/no padding claim. Stock30 Media3 ordinary resume passes56006->72218ms/18333ms age, independent HDMI1:17.567,136prefs restored.175 favourite InsideEdition7.1 is recording: add exact existing-recording Watch mode with public writer metadata and no tune/pin/cancel; IJK31 active.19 oracle checks pass; both orders now target stock175, no installation/Core/FFmpeg/restart change. |
| 382 | 2026-10-19 | RESUME-001: real15:00 programme scheduled through stock STV to capture14:57, first Watch pending; run25 excluded for late setup. IJK26 raw8181ms plus131480ms target matches existing mapped139638ms/relative-clock trap; fix measurement oracle only and rerun its incomplete growing reopen.17 oracle/10 initial/4 IJK/18 transition checks pass.111 corrected/completed raw files92,294,463bytes retired recoverably with path/hash checks. Both orders name padded Watch and IJK reopen; candidate17dc88c5 unchanged, no Core/plugin/restart/publication. |
| 381 | 2026-10-19 | User frees tuner. Both175/232 verified recording/UI/client idle. Same17dc88c5 candidate: Media3/Exo live reprepare/recreation retains target, reads beyond frozen extent and advances to113809/109160ms beyond81314/75008ms preparation durations, independent HDMI reviewed. Stock STV manual test pin allows real growing Stop/Watch:101048ms target ->106807ms/10063ms age; continues172542ms beyond137770ms snapshot. Own MR flag visually cancelled,136prefs restored. Actual padded initial Watch is next; both execution orders reconciled without unrelated matrices or Core/plugin changes. |
| 380 | 2026-10-19 | RESUME-001 remains open: final17dc88c5 Media3 normal resume passes with independent HDMI1:56.867->1:59.867, target96137/actual111627/age17254ms. Run21 confirms5.1/nonzero recreation, but OpenDCT stops232 output then starts another file on the same encoder; both175/232 report recordingCount1. Require shared-owner public activity guards before playback mutation and do not stop an existing client on guard refusal;13 oracle tests pass. Reserve a separate tuner/idle window before remaining live/padded-Watch gates.136prefs and manual keep-awake power restored. Both orders updated; no Core/plugin/file change, restart or publication. |
| 379 | 2026-10-19 | RESUME-001: installed fixed-extent17dc88c5 candidate passes clean66-task build, strict APK and30 focused JVM cases. Media3/Exo nonzero recreation advances; full continuation remains unqualified because independent232 logs/stat prove encoder halts at40,878,532/52,358,000 bytes. Attempted5.1 stayed2.1; require observed channel after TV readiness. Playback-health33 checks pass. Run19 capture invocation invalid despite retained bookmark; run20 is the corrected final-APK HDMI check. Both orders retain only unfinished producer/padded-Watch gates; no Core/plugin/restart/publication. |
| 378 | 2026-10-19 | RESUME-001: shared initial-target correction, clean build/package and focused tests complete. Six completed-TS normal-resume rows pass on232/non-Pro25 with136 preferences restored; native System rejects TS and its safe Media3 fallback retains the target. Real live Pull seek15s passes, but a passthrough-output rebuild buffers; isolate the production restart operation before attribution. Growing/padded Watch remains open. Both orders now describe only unfinished gates; unrelated matrices preserved. |
| 377 | 2026-10-19 | Add RESUME-001 for the reported initial pre-padding/resume defect. User requests a client correction for all players and focused physical qualification on232/non-Pro25. Initial map and native prepare-queue gaps are under investigation; no fix or physical PASS yet. Both orders put this bounded correction first, preserve unrelated matrices and stock175. |
| 376 | 2026-10-16 | Companion VCE-006 published/verified0.1.0 beta and SageTV PR130 submitted; native002/005/007 acceptance complete, future003 not shipped. Both suggested orders remove completed publication; ONN-003 remains first pending affected-user evidence. Tracking only, no APK/runtime/version change or unrelated matrix rerun. |

- [x] **RELEASE-002 - Approved source refresh and0.5.102 sideload release.**
  Published immutable Android0.5.102 at be30933042f630bda87334daed93ca2e739f9040
  after greenCI38913450648/866source tests/5skips,326core/154shared JVM,
 173MCP, clean66-task build, strict signer/package and final stock175/non-Pro
  GPU/controls/IJKhardware/web smoke. Four independent public downloads match
  GitHub/canonical hashes; APK1720478b/sourceZIPe5f40207.136prefs/CC/power
  restored; no stock restart/Core change/unrelated matrix. Build-env/Core/MCP
  and new companion source pushed with required green CI. MCP0.1.6 public
  assets verify and catalogPR129 is MERGED; current generated catalogs have
  noMCP leaf yet, so no live-install availability claim. Companion binary/
  catalog remains gated by VCE DVD acceptance; archive remains private.
  This tracking-only follow-up changes no APK runtime/version/assets; release
  tag remains immutable. Both orders375 remove completed publication and name
  the next unfinished gates. Compact `artifacts/results/RELEASE-002/RESULT.md`
  and publication.json retain exact scope; completed raw/staging retires to
  rootdeleteme without removing canonical packages or open failure evidence.

- 2026-10-16 pre-push RELEASE-002 correction: the outgoing-diff gate correctly
  stopped publication on the IJK rebuild patch's three valid single-space
  context lines. Preserve unified-diff syntax and exempt blank-at-EOL only for
  that patch directory, not runtime Java/C. No GitHub workflow was triggered by
  the rejected local-only attempt; regenerate/check manifest before pushing.

- 2026-10-16 RELEASE-002 pre-commit: clean66-task build/strictAPK pass for
  v0.5.102/code2101111/APK1720478b, JVM326core/154shared and173MCP tests pass.
  Fixed four stale source assertions/version check and missing seven-owner
  lifecycle inventory; affected159 cases pass. Final stock175/non-Pro GPU
  Motion/Field controls59.952outputs/s and IJK hardware AVC/web200 smoke pass,
  independent moving HDMI reviewed;136prefs/CC/power restored. No runtime
  change, unrelated matrix, stock server mutation or ONN-003 closure. Source
  commit/CI/publication verification remains the active parent acceptance.

| 374 | 2026-10-16 | User authorizes RELEASE-002: all changed publishable Vibe source, Android0.5.102 and qualified plugin releases/catalog submissions. Keep archive private and unfinished companion DVD release gates honest. Source aggregate spans diagnostics, native decoder/rendering and protocol/tooling boundaries, so run local changed-boundary contracts/compile/package plus focused final-APK smoke; do not repeat unrelated hardware matrices. Both order stamps374 add the publication task ahead of the missing ONN-003 report. |

| 373 | 2026-10-16 | **ONN-003 remains open after published0.5.100 HDMI comparison.** PublicAPK04276b8d independently verified/package-signer checked; Media3/Pull and IJK/Push85s physical captures show normal dismissal after Right during actual AutoAspectDebug, FF/REW and pause/play. Exclude Amazon-reserved Info and final-marker/EOF trial; corrected IJK early-anchor gate advances same1415. Exact changed aspect rule was not established; Source remains visible. OriginalAPK8faa1880 reinstalled and independently pulled/hash-verified,136prefs and prior power restored;232 idle/protected hashes unchanged. No Android runtime fix or closure. Both orders373 advance to affected-user STV/plugin/rule/stuck-state evidence; compact result retains conclusions and minimal comparison evidence, redundant raw/staging retires recoverably. |

| 372 | 2026-10-16 | **ONN-003 published-build HDMI reproduction underway at the user's request.** USB capture works and commissioned AFTMM25 is selected. Publicv0.5.100 APK04276b8d independently matches GitHub digest and passes debug package/signer verification against saved device APK8faa1880;136prefs checkpointed before update-preserving downgrade. Use actual AutoAspectDebug startup overlap, sidecar-backed Right, FF/REW, pause/resume/Info and independent HDMI; then restore the exact original APK/settings. No new result or client fix is claimed before capture review. Both orders put this active gate ahead of waiting for external user evidence. |

| 371 | 2026-10-16 | **ONN-003 retry remains a non-reproduction, not a client fix.** Correct MCP STVI commissioning to use exact-context apiUI for compatibility/enable/readback; false global readback was an API-scope defect, not an unreliable stock STVI state. Final bridge8a866bb7 passes stock-JAR Java8/six Java/ten Python tests and selected-UI enabled=true after actual232 reload. Passive Library dependencies have no activation lifecycle. Server logs confirm both imports and AutoAspect calls; fixture already carries real marker sidecars and server mask=TV, so neither missing markers nor missing TV metadata explains the failure. Media3/OpenGL/GDX Pull and IJK actual Push clear after physical Right/FF/REW; Media3 stop/restart also clears. Dynamic Media3 actually negotiated Pull. Exact reporter STV/per-UI rules and a stuck-state report remain missing. All136 client settings and scoped power restored; Core/FFmpeg hashes unchanged. Both execution orders retain ONN-003 pending that evidence; no Android runtime edit, release or closure. |

| 370 | 2026-10-16 | **ONN-003 reopened; revision369's closure was too broad.** The reporter's old MiniClient/HD200/HD300 comparison keeps the same server, recording, STV and plugins while changing the MiniClient implementation, so a Vibe parity defect remains plausible. Amazon identifies test model `AFTMM` as the same 2018 Fire TV Stick 4K class. Correction: `.232` already had AutoAspect and Comskip Playback enabled and the 5.5-hour fixture already carried real `.edl` and `.txt` marker sidecars. The prior physical run therefore remains a useful conditional non-reproduction, but it did not reproduce the reporter's exact STV/per-UI property state and cannot close the defect. The focused gate must distinguish STV popup state from stale rendered pixels and compare advanced-aspect acknowledgement/GFX behavior before selecting any fix. ONN-003 returns ahead of DEVICE-001 in both execution orders. |

| 369 | 2026-10-15 | [x] **ONN-003 closed as an Automatic Aspect Ratio STVI compatibility conflict, without a client forced-hide timer.** The affected ONN user's disable/enable isolation is supported by the official 1.3.4 STVI: it patches `MediaPlayer OSD`, hooks file-load completion, calls `SetAspectRatioMode`/`Refresh`, and polls `OSDBottomIsOn`/`AARMSPopupOpen`. The official STVI and 1.3.1 dependency were installed through bounded stock plugin APIs on `.232`; logs prove the exact import and two active aspect-setting calls. On Fire TV non-Pro `.25`, Media3/Pull/hardware MPEG-2 played the completed 5.5-hour fixture and one real DPAD Right event showed the normal timeline, which fully dismissed within ten seconds with the plugin active. This negative control rules out a universal long-file/Media3/GFX defect and does not justify suppressing legitimate SageTV dialogs from Android. Disable the incompatible third-party STVI on an affected device. `.232` ended at zero recordings/contexts/clients with protected Core and FFmpeg hashes unchanged; compact evidence is in `artifacts/results/ONN-003/RESULT.md`. Suggested order reviewed: ONN-003 is removed and DEVICE-001 advances. |

| 368 | 2026-10-15 | [x] **EXT-007 closed as evaluated/rejected by EXT-004 at the user's direction.** The completed firmware/source audit found no missing Android capability that justified copying legacy HDMI/HBR, raw RC5, Sigma advanced-deinterlace, output-mode, or unified-YUV behavior. Existing decoded/passthrough audio, client/player/MIM deinterlacing, STV aspect controls, normalized Android input, and independently gated playback paths remain authoritative. Vibe must not advertise HD200/HD300 identity or unlock `isStandaloneMediaPlayer()` through the unrelated unified-YUV contract. A future reproduced user-visible defect may create a new narrowly scoped task; EXT-007 is no longer active or deferred. Both execution orders now advance directly to store work. |

| 367 | 2026-10-15 | **EXT-006 removed at the user's request without implementation.** The speculative malformed-caption fixture expansion is no longer an active or deferred task. Existing caption fixtures, completed caption evidence, and ordinary defect-driven regression policy remain unchanged. Both suggested execution orders now list only EXT-007 in this conditional group. |

| 366 | 2026-10-15 | [x] **EXT-001** completes API-36 Back migration: both render activities use a lifecycle-bound API-33 `OnBackInvokedCallback`, API23–32 retains the same legacy SageTV key route, manifest opt-in is enabled, and the temporary restricted-resizability bridge is removed. Physical API33 Tab S6 Lite Back plus HOME/return/replay/teardown pass; six focused contracts and the clean 66-task APK build pass. [x] **EXT-002** commissions a legal self-generated H.264/AC-3 BDMV. Stock Core's directory-Pull limitation is proven and left untouched on `.175`; a narrowly tested `.232` Core change keeps Blu-ray on its existing streamer Push path. Media3 now safely deframes 192-byte M2TS Push into 188-byte TS with split/displaced-boundary tests; Shield hardware playback, seek/pause and ordinary-TS regression pass. [x] **EXT-003** adds an isolated debug-only authorized Widevine gate. Shield reports L1, Axinom license acquisition succeeds, and Media3 selects `OMX.Nvidia.h264.decode.secure`; protected presentation is then correctly rejected because the HDMI capture sink lacks required output protection, proving selection without bypassing DRM. Current Axinom vector/source contracts and assembly pass. Compact evidence is under `artifacts/results/EXT-001`, `EXT-002`, and `EXT-003`. Both suggested orders remove these completed tasks; no broad matrix replay is required. |

| 365 | 2026-10-15 | [x] **EXT-005** completes measured legacy Push-buffer negotiation without changing stock Core or the client's 4 MiB ring. Advanced Video now offers Auto (empty property/stock 32 KiB), 32, 64 and 128 KiB only; invalid/oversized values fall back to Auto and HD300's 512 KiB advertisement remains unavailable because stock Core clamps at 128 KiB. The debug/MCP path reports configured/effective values, client heap and Push write/block/free-space counters; the reproducible matrix defaults to legacy Exo for actual MPEG-TS Push because Media3 truthfully negotiates Pull for that fixture. Shield Tube `.68` against unmodified stock `.175` measured exact 32768/65536/131072-byte payloads, progressively lower command cadence, bounded 1..6 ms observed writes, no sampled A/V drops, stable heap, successful FLUSH recovery, pause/resume, recording-to-Live-TV transition and no final player error/crash for every choice. Startup was 7.882..8.372 s and did not improve at larger limits, so Auto remains the default and larger choices are troubleshooting controls, not performance claims. The harness was corrected to avoid an immediate second live tune and resume-point EOF; those rejected trials are not product failures. Focused 5 Python/source-contract tests and the earlier clean 66-task APK build pass; installed candidate SHA256 `fdc848e22460cabb72e1ad11c2e655ca0061f11eb5d47a098dc5fe0354f85f2a`. All 45 preferences and power settings restored; no server restart, plugin, Core or fixture change. Compact evidence is `artifacts/results/EXT-005/RESULT.md`; both orders365 remove EXT-005 from conditional work. |

| 364 | 2026-10-15 | [x] **CODEC-001** closes the original IJK AVC hardware-startup failure on API25/mantis. Fresh stock175/non-Pro IJK Pull/hardware reproduced a valid surface/advancing clock but `csd-0: naked`, five MTK H264-driver open failures, fatal `OMX.MTK.VIDEO.DECODER.AVC` 0x80001005, no first frame and zero output. Same-source Media3/MTK and generated IJK Annex-B controls isolated a source/start boundary. Read-only fixture inspection found 106 bytes valid Annex-B SPS/PPS demuxer extradata while the first video packet began mid-GOP without parameter sets; stock IJK k0.8.8 discarded those bytes. The bounded player-only correction supplies existing H264/HEVC Annex-B extradata as MediaCodec `csd-0` without rewriting packets, blacklisting hardware, or changing AVC/HEVC configuration-record handling. Rebuilt arm64 `37cec45a...e86a` and armv7 `bc1498a4...3ab2` AARs retain identical FFmpeg/SDL payloads. Exact Taskmaster rerun selected the same MTK hardware decoder, logged 106-byte CSD, kept a valid surface, emitted `first_video_frame`, advanced beyond 3.6 seconds with nonzero decode/output and displayed the expected HDMI picture. The paused short Annex-B control continued to hardware first frame and normal completion near 7.9s, then restored settings; its nonzero short-fixture harness result is supporting evidence, not a strict PASS. Focused 13 tests and clean 66-task APK build pass; installed APK is `8faa1880...42b`. All 136 settings and stay-awake values restored; stock175/Core/plugins/FFmpeg were unchanged and not restarted. Compact result is `artifacts/results/CODEC-001`; later ADB-offline state is not counted. Both orders364 remove completed CODEC-001 and do not replay unrelated matrices. |

| 363 | 2026-10-13 | [x] **INTERLACE-004** closes the hardware-decoded Client GPU implementation on the exact supported API25/mantis MPEG-2 boundary: positive woven-field mapping, four retained GPU slots, GLES2 input/shared display, standard EGL KHR fence ownership, bounded deadlines/fallback and no CPU readback/Core/audio/source-time change. [x] **INTERLACE-005** closes original-field timing: stock175/non-Pro Media3 Pull NTSC59.8459fields/s (626input/1246output/623second), PAL BFF49.9052 (553/1104/552) and independent legacy actual Push59.9099 (672/1339/669,60026520 pushed bytes), with source-ID retention, seek and pause/resume. Flush cannot erase a fresh notification; false-to-true play gets one bounded exact-path acquisition, correcting PAL resume without polling or relaxed timing. [x] **INTERLACE-006** closes independent supported backends: Media3, legacy and both actual GSY delegates qualify; IJK hardware on AFTMM and Android System remain honestly unavailable while existing IJK software Auto/Fast/YADIF is preserved. [x] **INTERLACE-007** affected acceptance closes: Pull/actual Push, progressive/native bypass, SD Field, HD Frame, controls, Home/surface recreation and generated CEA pass; prior Teletext/DVB AVC bypass evidence remains valid. Authored native DVD A/V works but reports gpu_source_field_phase_unavailable rather than inventing field pairs; HD full-field safely falls back. Final debug APK f521ef1a0af3d28fd7a9148c3a382c3074c23ddfb1f344d474919819076cf97a installed in place. Lifecycle/DVD harnesses now checkpoint/restore private settings. The known non-Pro profile is restored to GSY/System, Dynamic, hardware, Auto deinterlace, native DVD; server CC remains restored. Compact results/INTERLACE-004..007 supersede raw trials. Windows not required; stock175/Core/plugins/FFmpeg unchanged/no restart, no publication or unrelated matrix replay. Both orders363 remove completed4A and advance to remaining active work. |

| 362 | 2026-10-13 | INTERLACE-005:30BA empty-read barrier suppression also FAILS0output/618614us image update;64EF single GLES3 context ALSO FAILS0output/606937us. Second shared context is not necessary for the severe regression. GLES3 input withdrawn; current B4C51BDA restores GLES2 and introduces independently written standard EGL KHR sync JNI bridge, no codec/vendor code, waits/readbacks/audio/source-time changes. Three exact extension declarations/current matching display/function availability required. NDK21 Gradle build packages armeabi-v7a124884bytes and arm64-v8a34032bytes; ELF32/ELF64/four JNI exports/16KiB LOAD alignment verified.58focused source/probe/capture/fixture tests/build/install pass static/packaging only; live original-field qualification pending. Initial Windows-host ZipFile assembly check failed and was corrected with explicit assembly load, not counted as native failure. Both orders362 target actual retention/repeats/lifetime/backend/caption and own JNI packaging, not completed geometry/Windows matrices.131prefs/CC restored after failed gates; no capture marker/picture PASS. No Core/plugin/IJK/FFmpeg AAR/server/release changes. |

| 361 | 2026-10-13 | INTERLACE-005 shared-context87D1 and5D431 surfaceless trials FAIL bounded startup,input5/output0/10expired fields; mean OES update619889/614501us. Actual EGL+GLES surfaceless declarations observed, but no performance/PASS inference.57focused tests/build/guarded installs qualify static boundaries only. Next single-variable no-prior-read startup-barrier suppression: a real prior GPU read, including failed swap, still requires its shared ordering fence; epochs/four slots/original deadlines/audio/master/source clocks remain intact. Both completed failed gates restore131prefs/CC and never reach a capture marker.11completed PAL raw files24405293bytes retire recoverably after compact report, original paths/SHA/reparse/ownership/collision checked; canonical fixtures/open Field evidence preserved. Both orders361 retain actual retention/repeats/backend/lifetime/captions next, not completed geometry or Windows/diagnostic matrices. Windows4A complete,185 may power off; no Core/plugin/AAR/server/release changes. |

| 360 | 2026-10-13 | [x] INTERLACE-004 HD inspection/geometry correction qualifies independently on stock175/non-Pro25/F30E6A7B:64woven/no probe error,33.333GPU copied pictures/57.415decoder/clock.97926 and moving independent720p60 HDMI,131prefs/CC1 restored. Inspection cannot join pair preflight/duplicate return/early texture release after a finite probe. DC09 widened-admission experiment FAILS2outputs/83ms late and is withdrawn, prior one-field admission restored.87D1A933 adds experimental separate shared-GLES3 presenter for positively observed original pairs on commissioned API25/mantis explicit unprobed Field mode; finite four-slot GPU fences/epochs/lifecycle bounds, immutable display deadlines, no CPU readback/source/audio-clock/native changes.56focused tests/build/install pass, physical pending. Both orders360 move past completed PAL/HD geometry to actual retention/repeats/backend/lifetime/captions, not Windows/upload or historical matrices. No Core/plugin/AAR/restart/commit/release change. |

| 359 | 2026-10-13 | [x] INTERLACE-004 PAL BFF spatial/coded-budget sub-gates qualify on stock175/non-Pro25/A917:64woven inputs and64correct/unambiguous filtered field selections,49.8785GPU submissions/49.9460decoder, independent357picture HDMI shows148delta2/208duplicate/~24.9439distinct pictures/s in Frame mode (not full50Hz).131prefs/CC1 restored. HD canonical90s1920x1080 TFF source1cb57d5d verifies per-field IDs before weave, public exact MediaFile65944762; generic registry/example and fast-stamp generator tests added.64HD woven inputs/no probe error, but first inspect gate Pending after probe remains failed. DC093315 bounds inspect/input invalidation fix and optional one-picture preparation lead; HD repeat pending. A917 unprofiled Field also fails6outputs/81ms late; do not publish it as a fix.54focused source/probe/capture/fixture tests and JVM policy/build/install pass. Both orders359 move past completed PAL geometry to remaining HD/actual retention/backend/lifetime/captions; Windows4A complete,185 may power off. No Core/plugin/AAR/restart/commit/release change. Owned partial176947200byte HD geq generation retired before commissioning with verified SHA/path containment; canonical completed fixtures/open failure evidence preserved. |

| 358 | 2026-10-13 | INTERLACE-005: DF preflight,7A deferred acquisition,202D completed-input return,BA29 next-tick-only andA917 ready-output-first each fail bounded startup/late qualification;131prefs/CC restore, no live capture marker or picture PASS.202D reaches65outputs before failing; BA29 fails3outputs/132ms late,A9177outputs/81ms late. Unprofiled A917 repeat pending; retain strict original deadlines and queue limits.52focused source/probe/capture/fixture tests and guarded build/install pass, not full presentation. Both orders358 remove obsolete preflight-as-next-action wording; Windows-dependent4A complete,185 may power off. No stock Core/plugin/AAR/Windows/restart/commit/release change. |

| 357 | 2026-10-12 | INTERLACE-005 queued candidates throughC8B9 fail bounded cold startup; original131prefs/CC restored, no capture marker reached/picture PASS. Finite240-frame explicit DEBUG arm separates texture/preparation/present costs; direct prepared one-pass withdrawn. Half-height same-parity rows retain full horizontal detail/LINEAR interpolation, source/display timestamps remain separate. DF465016 bounded positive-input offscreen preflight build/install accepted; physical pending. Unknown/progressive/native paths bypass it; no blocking glFinish, CPU readback, Core/plugin/AAR/Windows/restart/release change.49focused source/fixture/capture and31MCP health tests pass, full structure/manifest verified before latest doc stamp. Five completed preparation raw files19214bytes retired recoverably/root cleanup report; minimum failure witnesses/canonical fixtures preserved. Both orders357 target remaining actual scanout/repeat/PAL/HD/IJK/lifetime/captions, no repeated completed matrices. |

| 356 | 2026-10-12 | User prioritizes Windows first: completed DIAG-002/VCE-011/awake/Core restoration remain closed,185 may power off. INTERLACE-005 sync-only3A7D physical IDs327skips/~32.43 advancing fields/s disprove counters as retention; bounded FIFO D83/interval1 fails startup backpressure with safe native fallback/131prefs restoration. Candidate A216DA89 retains GPU fields and submits once per display tick with explicit nonblocking EGL support; build/JVM/35focused tests pass, physical pending. Canonical PAL BFF2fe98a64 verifies original source IDs [1,0],[3,2], stock exact MediaFile65944751/config+example registered. Both orders356 target remaining scanout/repeat/PAL/HD/independent engine/lifetime/caption gates; no Core/plugin/restart/commit/release or completed matrix rerun. |

| 355 | 2026-10-12 | [x] ADB-003 operational startup qualification: five fresh required25 real-MCP child gates4.731..4.869s/expiry0/owned-shell reuse, three earlier readiness gates and actual scoped runtime controls qualify;79ADB SDK-container/7framing/4connection tests pass. Native-host fake-shebang test environment rejected, not runtime regression. Historical device-side15s cause remains unproven; no ordered replay/direct-SDK substitution. GPU82716 source-sized buffers and repeat59.890fps/controls/zero measured decoder drops qualify submission only. Native progressive ID control proves USB720p60 captures595valid/593successive IDs/oneexpected duplicate/zero skips. GPU async output59.951fps COUNTERS hides256skipped source fields/38.43advancing fields per second; full-retention remains OPEN. Hidden-overlay mode oracle corrected; counters not substituted for physical IDs. Synchronous proven-pair queue3A7D5B07 build/install accepted, physical gate pending. Both orders355 move past completed diagnostics/ADB to remaining4A, no Core/FFmpeg/AAR/release or historic matrix. |

- [x] **ADB-003 - Resolve/qualify MCP-only authorization-query timeouts.**
  From section4A, operational startup qualification complete on required25.
  Existing bounded idempotent get/put0/get and at most one finite bootstrap
  retry fail visibly; no ordered runtime replay, host-ADB/key reset or direct
  SDK substitution. CONTROL-003's before/after framed-reply correction and
  owned stderr/cleanup boundaries retain scope. Five fresh affected25 gates,
  earlier3readiness and real-MCP scoped runtime controls plus79SDK ADB/
  7framing/4connection contracts qualify. This is not retrospective proof of
  the historical device-side15s timeout cause or universal offline immunity.
  Compact results/ADB-003/operational-qualification.md records bounds/retired
  success raw; preserve minimum unclassified old-timeout evidence separately.

| 354 | 2026-10-12 | [x] DIAG-002/VCE-011 diagnostic acceptance complete on stock Linux175/Windows185/non-Pro25. Actual off/on/manual/disable/privacy/exact independently read ZIP SHA/unreachable/disabled/disconnected/reconnect/clean-exit scopes pass; original131prefs/receiverfalse/Core protected. Windows awake released, unchanged power plan, final0recording/UI/client;185 may power off. Additional175 matched HDMI upload continuity59.934fps/non-silent audio qualifies, expired capture correctly rejected. Existing main-toggle persistence and shared stock-JAR/unsupported-protocol/size/session contracts retain scope. Only failed oracles/remaining sub-gates rerun. Both orders354 remove completed diagnostics; next GPU repeat/retention/IJK/lifecycle/captions. Initial900s fixture startup failure is separately PULL-003, not hidden by successful field-ID playback. No Core/FFmpeg change,175 restart, commit/publication or unrelated matrix. |

- [x] **DIAG-002 - Enable sending diagnostic logs to the SageTV server.**
  From section4A; paired VCE-011, persistent default-off main startup toggle,
  reused redacted bounded bundles, async current-session LAN-only negotiated
  upload, truthful Off/unavailable/local-log preservation, disable/reconnect/
  exit/privacy/persistence and stock Linux175/Windows185 acceptance complete.
  8MiB/time bounds and unsupported/older/session-cancel/retention contracts
  qualify; exit is documented best-effort, not a guaranteed forced-stop report.
  Server storage remains inside server/vibe-client-logs, upload-only extension;
  Android DIAG-003 owns browser pages. Normal use does not require MCP or Core
  changes. Main-settings/232 earlier focused results retain their own scope;
  latest488349a4/receiver5a623266/MCP71befa1d stock runs finish original criteria.
  Detailed hashes/settings/limitations/retired raw in results/DIAG-002/
  windows-upload-only.md and linux-upload-only.md. No broader DVD/plugin release.

| 353 | 2026-10-12 | User prioritizes all Windows-dependent4A gates before remaining25 work. [x] Windows upload-only receiver deployment sub-gate:3e235c68 replaced with qualified5a623266 after fresh0recording/UI/client guards; stock Core d76ded98 and all five plugin options unchanged, no MCP/FFmpeg change. Real MCP Android488349a4/Windows185 receipt/manual/privacy12text entries/Off/disable/unreachable/continued A/V and idle reconnect pass. .txt-only and idle-backend test oracles corrected; only remaining reconnect rerun. Enabled exit/final power restoration pending; DIAG-002 parent stays open for stock175. GPU woven-pair first58.47fps/control pass does not survive SAME-Activity repeat51.76fps budget fallback;004..007 remain open. Both orders353 prioritize Windows final gate, then repeat scheduling/remaining geometry/IJK/lifecycle/captions; no release or unrelated matrix. |

| 352 | 2026-10-12 | All4A continuation25/stock175/SageMC/USB HDMI, real MCP. Generated field IDs validate original fields before interleave, registry/example updated, public scan/exact lookup only.86144B9F probe proves64woven/0progressive/0unknown despite half-frame metadata. A7F1E9C7 bounded source-PTS mapping selects64/64 correct output IDs (33first/31second); NOT sustained field-retention/scanout proof. Unprobed9AF9/1DCB budget failures remain; direct-shader/immediate-release432D trials withdrawn. Retained one-shot failure witness survives disposal. Pending woven-picture dedup/pair experiment needs qualification. Focused core/25GPU/two-probe/six-fixture tests/builds pass;131prefs/CC restore each gate, automated awake scoped. Both orders352 advance completed SD geometry only; all4A parents open, no Core/plugin/AAR/restart/commit/publication. |

| 351 | 2026-10-12 | User requests non-Pro ADB recovery and confirms Windows powered/USB HDMI on25. Targeted connection refresh preserves saved keys/other devices; wrapper verifies AFTMM/API25 and three real-MCP fresh connection/session/info gates pass4.658/4.602/4.754s with previous/current expiry0 and owned-shell reuse. Initial device offline is distinct from original intermittent MCP-only timeout; recovery cause unproven, ADB-003 parent stays open. Windows185 SSH/configured MCP8270/plugin0.1.5/SageTV64 Running and protected stock Core baseline match qualify readiness, not upload or recording-idle proof. Both orders351 remove stale unreachable prerequisites; Windows is only for DIAG-002 acceptance, not GPU/IJK work. Compact ADB-003/readiness-recovery.md supersedes retired owned raw; no app/player/source/server/power/release mutation. |

| 350 | 2026-10-12 | INTERLACE-004/007 unsupported-input sub-gate corrected:00CEAFDD healthy50fps counters hide frozen AVC HDMI, native-Off advances;78E368B1 AVC-refresh-only trial also fails and is withdrawn. Final9521F142 defers EGL display ownership until first-frame format evidence, restoring native before unsupported/progressive input changes its BufferQueue. Fresh/repeated SAME-Activity Media3 AVC49.993/50.027fps and independent legacy49.968 have advancing HDMI/zero measured drops/public controls; explicit Unavailable is not GPU AVC support. Final MPEG-2 SD Motion Field50.007/49.980 repeat with zero measured drops/controls/picture.13policy/25GPU/7framing/4connection/6fixture/79ADB/10config tests/build pass.45prefs/CC1/original0+300000 power restored, owned Dev stopped/disconnected, awake inactive. Compact005 timing/007 unsupported/control003 records supersede corrected raw; minimum open comparisons retained. Both orders350 move to remaining geometry/IJK/lifecycle/captions and required25/185 readiness; all4A parents stay open, no Core/Pro/server restart/commit/publication. |
| 350 | 2026-10-12 | Focused validation dependency: generated build links caused host WinError1920 before source exclusion, while the container's native-SurfaceView check still required the old player variable spelling. Prune generated directories before stat/traversal and recognize the guarded binding helper ONLY with its callsite/native SurfaceView fallback; three positive/negative/pruning tests and full host validation pass. No excluded source guard or generated symlink mutation. Connection-gate120s deadline covers bounded bootstrap maximum without replay; task/order status unchanged. |
| 349 | 2026-10-12 | User requests all4A completion; required25 is ADB-offline in both wrapper/MCP and185 SSH/web unreachable, so no substituted device PASS. [x] **CONTROL-003 - Consume buffered MCP replies** (ADB-003 dependency) complete: reproduce notification+reply in one write failing before correction; sole bounded stdout reader/queue fixes it, seven real-child tests and four connection-gate tests pass; five real-MCP Shield repetitions before/five after plus scoped runtime controls qualify. Old device-side shell timeout cause remains separate. INTERLACE-005 one-field admission corrects Tube SD output deficit: EFD3B50A Media3 fresh/repeat50.027/50.020fps, legacy49.990, zero measured decoder drops; native reference49.970. Final00CEAFDD HD59.937fps/zero drops, advancing HDMI247->427/6s, seek/pause0ms/resume qualify.13policy/24GPU/6fixture/79ADB tests/build pass. Parent004..007 remain open for field-retention/IJK/lifecycle/captions/other-device gates. Add truthful unsupported-MIME native restoration candidate; physical qualification distinct. Both orders349 advance past corrected timing/reply dependencies; no Core/Pro/server restart/commit/publication. |
| 348 | 2026-10-12 | INTERLACE-007 Shield focused session finished: scoped Frame interval0 corrects Tube/API30/Tegra coded-frame deficit; scoped native-layer refresh corrects HDMI freeze in independent Media3/legacy/both GSY without NVIDIA codec reinitialization. Final126ac475 installed,896pixels/selected Frame/bypass/control gates pass; strict GSYMedia3 fresh/repeat59.887/59.899fps. Preserve full-field failures: SD Fast/Motion Field repeat budget fallback, moving native picture; Frame29.62fps is coded-only, exact drop/texture cause open. Tighten500ms paused-clock observation and exact configured source-rate oracle;11policy/24GPU/5fixture/10config/14DVD-capture checks/build pass.45prefs/CC1/power0+300000/disconnected state restored. Compact007/shield-tube.md replaces completed/corrected raw; retain minimum unique open comparisons. User pause/resume honored. Both orders348 move past completed Tube prerequisites; parent004..007 stays open, no other-device/Core/server restart/commit/publication. |
| 347 | 2026-10-12 | User authorizes focused INTERLACE-007 Shield Tube GPU tests on connected HDMI: ADB confirms .68/sif/NVIDIA/API30/client34, saved GSY(legacy_exo)/Fixed/hardware, initially disconnected. Scoped awake begins; install same2f6efbb5 candidate with data/settings preserved, native/pixels/Field+Frame/SD Motion/progressive/independent delegate/control gates. Both orders347 prioritize this affected device gate; ONN results unchanged, no Pro/Core/server restart/publication or old matrix replay. |
| 346 | 2026-10-12 | INTERLACE-007 ONN focused session recorded in007/onn-non-pro.md:896pixels, native60.03fps, GPU Frame in independent Media3/legacy/both actualGSY, SD Motion/progressive/seek/pause/resume selected gates pass. Field fails repeatedly; two unqualified EGL pacing experiments withdrawn, final2f6efbb5 installed with prior production policy. Correct only harness STV-readiness/async paused-clock observation/mode-change verdict/GSY witness.59prefs/CC1/original0+900000power restored, original Main Menu verified. Parent004..007 stays open; both orders346 next full-field/decoded-texture proof, no repeat of passed rows/Pro/Core/restart/publication. Completed/redundant raw retires recoverably; minimum unique failure/control comparisons retained. |
| 345 | 2026-10-12 | User authorizes ONN non-Pro affected GPU-path qualification with HDMI: verified onn-v1/.141/sti6140d360/API34, A333a07a guarded update succeeds without clearing data.007 owns native/pixel/GPU Field/bypass/control gates; do not count old ONN matrices as GPU proof. Both orders345 prioritize this focused device gate, preserve exact client35 scope/prefs/CC/power/stock175; no Pro/server restart/publication. |

| 344 | 2026-10-12 | INTERLACE-004 positive progressive native bypass and SAME-Activity repeat sub-gates pass onA333a07a/non-Pro25/stock175: Media3 three handoffs (progressive/interlaced/progressive), unchanged PID22943/ActivityRecord8f5acec, moving HDMI/~60fps native, controls/pause0ms and131prefs/CC1 restored; independent legacy progressive passes.17policy/19GPU/3capture/8DVD contracts/build pass; existing IJK skip retained. Completed native/progressive raw retires recoverably after compact reports. Full GPU field/performance and physical Home/film/DVD/Push/caption gates remain open004..007; ADB-003 remains MCP-only. Both orders344 move to those unfinished gates, no Pro/Core/server restart/commit/publication. |

| 343 | 2026-10-12 | INTERLACE-004 native frozen-picture sub-gate corrected on08c3d555/non-Pro25/stock175: Media3/legacy/GSY(Media3)/GSY(legacy_exo) actual HDMI advances727->906,752->932,608->788,640->820 over6s;~60fps native counters, seek/pause0ms/resume,131prefs/CC1 restored, no reboot. Compact native-fallback report distinguishes recovery from GPU full-field proof. A333a07a installed with positive progressive/film native bypass and alternating per-view refresh for repeat handoff; focused build/17policy/19GPU source checks pass, physical progressive/SAME-Activity repeat gates next. Both orders343 current;004..007/ADB-003 remain open, no Pro/Core/server restart/publication. |

| 342 | 2026-10-11 | Corrected revision341 native fallback claim: Media3/legacy HDMI3s+7s stays FRAME181/6.039s while timeline/captions/counters advance; GSY/Media3 FRAME188/6.273s. Native Off picture advances. INTERLACE-008 UI remains complete;004..007 remain open. Candidate detaches display EGL producer before native output request while input/context stay alive until renderer ack. Both orders342 put independent advancing-picture proof before backend/bypass/lifetime acceptance; no Pro/Core/server restart/publication. |

| 341 | 2026-10-11 | [x] **INTERLACE-008 - Explicit Client GPU choice** complete:76cef22b physical startup Pull four choices/no MIM, savedclient_gpu/parent, Fixed addsMIM, live compact GPU choice/Back-parent pass; both131prefs restores,15source/16policy/11IJK/build pass. Compact results/INTERLACE-008 replaces retired raw. Parent004..007 stay open. Media3 GPU-budget fallback root proven native_setSurface IllegalArgument on API25 MTK; exact actual GPU retarget recreates decoder and holds/drains until renderer ack. Native recovery59.984fps/1.0018clock, no ongoing drop increase/error, controls and HDMI CPU44.4 pass.89462806 changes only unset GPU-rate default toField and corrects Hardware identity, installed25; legacy gate running. Added ADB-003 for remaining MCP-only setup timeouts, bounded idempotent retry/79tests and explicit direct SDK route, never protocol-PASS substitution. Both orders341 advance backend/bypass/lifetime/caption; no Pro/Core/server restart/commit/release. |

| 340 | 2026-10-11 | Added INTERLACE-008 explicit Client GPU startup/live choice (client_gpu, MIM Fixed-only; Client/Auto preserved).346d6a17 per-frame return WITHDRAWN after unfiltered38.38fps/filtered27.25fps, not a correction. Three-window output-budget guard triggers b2f15870 fallback but retarget loses healthy playback; keep/drain GPU until real renderer disable/retarget ack, not application-thread release return. Eight GPU/eight location-policy JUnit and15source tests pass; final compile/UI/physical gates continue. [x] **CONTROL-002 - Drain bounded MCP stderr** (004 harness dependency) complete: four tests include300k partial-line backpressure and live-server timeout without EOF; actual preparation passes, no command replay/key reset. Both orders340 keep fallback/lifetime/UI next;004..008 open, no Pro/server/Core/publication changes. |

| 339 | 2026-10-11 | INTERLACE-004/005 remain open:121a4461 HD/SD/legacy controls recover without reboot (~33fps, normal clock), but14651bca Field/swap0 only reaches38.06fps versus59.87decoder and fails53.95fps full-motion floor; user-visible slow/jerky motion is not closed. Next clean-start timeout interrupted its own cleanup; restored131prefs and separated CC/preference restoration with bounded cleanup-aware RPC deadline. Later native allocation wedge recurs, PID26318/0GPUframes trace retained; three successful transitions are not lifetime closure.346d6a17 per-frame producer-buffer-return candidate compiles/13GPU contracts pass and is installed only25/AFTMM. Third scoped reboot verifiedd4851418->676c8156, power preserved. Unfiltered-route/filtered cadence and repeated lifecycle are next, both orders339 reviewed; no Pro/server/Core/publication changes. |

| 338 | 2026-10-11 | Stable-window85302f3d corrects prior slow-output gate:32.40fps versus20–25.6, normal0.994clock, GPU remains active after seek/pause0/resume, HDMI CPU51.6% versus99%; native59.93 remains field-cadence reference. This is minimum coded-frame acceptance, NOT full60Hz parity. Subsequent SD restart fails before codec allocation/first frame; bounded witness confirms MediaCodec.native_setup wait. Latched-texture return before decoder lifecycle, provider/backend identity fencing and exact API25/MTK/MPEG2/GPU release-before-flush candidate implemented;11source/eight native-lifecycle/six policy tests and compile pass. Verified second non-Pro reboot clears already wedged service; no Pro/server changes. Both orders338 put repeated lifetime/SD recovery next;004..007 remain open, no release claim. |

| 337 | 2026-10-11 | [x] **ADB-002 - Isolate one-shot ADB input from MCP JSON-RPC** (004 dependency) complete: one-shot commands use DEVNULL, owned persistent shell retains PIPE, no ordered-command replay or key/server reset.77 ADB tests and real non-Pro25 bootstrap prior/current0/nonExpiring/persistent-shell/clean-start pass after two pre-checkpoint timeouts. Exact original timeout cause is not universally asserted. Compact results/ADB-002 supersedes retired raw. Fast field-texture pixel gate896 passes but25.54fps/59.91 decoder output still fails real-time; hidden-overlay25.60fps rules out stats drawing as sufficient correction. Finite probe places31ms in handoff/bind versus~5ms drawing.85302f3d keeps EGL display current, classifies stable native-field cadence, compiles/five policy tests pass, installed non-Pro; actual timing/HDMI/controls running. Both orders337 retain004 as next, no server/Core/Pro changes or publication. |

| 336 | 2026-10-11 | INTERLACE-004/005 remain open after user-visible slow/jerky GPU output. Scope remains non-Pro25/client31/stock175, never Pro.768 actual shader/OES pixels pass; old direct-GPU report's state/control PASS is not cadence PASS (~20fps, 99% CPU). Native Off baseline59.93fps/0drops/normal clock distinguishes the output route. Bounded thread witness shows a separate MediaCodec allocation wedge, GPU idle/0frames; Off also fails, verified boot-ID change and native recovery establish reset outcome without original cause attribution. Tightened cadence/live-stage capture oracles; preserve131prefs/CC/power and stock files. Optimized field-texture pixel/performance gates remain next; both orders336 reviewed, no publication or server restart. |

| 335 | 2026-10-11 | [x] **CONTROL-001 - Fail closed on another MiniClient's server context** (004 dependency/rev334) complete.17Core/16Sagex-Web/30health tests pass; actual fresh serial25/client31/context31 witness precedes Watch and all subsequent server controls use31 with131prefs/CC1 restored. Unsafe sole-other-context selection removed; missing/empty/ambiguous identities fail, only exact read-only registration retries. Wrong32 Watch is acknowledged, INVALID_CONTROL_SCOPE, not a GPU verdict; no previous Pro media checkpoint means restoration unknown/not guessed. Compact results/CONTROL-001/qualification.md supersedes retired raw. Scoped GPU repeat reveals a separate late GPU fallback; tighten oracle and keep004/005 open. Both orders335 reviewed; no server change/restart/publication. |

| 334 | 2026-10-11 | Added CONTROL-001 as004 prerequisite after user correctly observed Pro switched video. ADB was non-Pro25/AFTMM, but old Core MCP sole-remote fallback selected32 while31 registered. Removed fallback in Core/Sagex, guarded empty IDs across Web too, bounded exact-read polling and pre-Watch scope witness added.17Core/16Sagex/28health tests pass; actual isolated repeat pending. Both orders334 retain focused GPU work; no Pro playback restoration guessed or server restart/Core change. |

| 333 | 2026-10-11 | User authorizes INTERLACE-004 hardware-decoded GPU processing,005 field-rate timing,006 independent player integrations and007 focused physical acceptance. Both orders333 put this implementation before release acceptance; Auto/Off/stock Core and user settings remain protected. Hardware decoder selection alone is not deinterlacing proof; all capability/status and unsupported boundaries are explicit. No publication or repeated unrelated matrix. |

| 332 | 2026-10-11 | [x] **INTERLACE-003 - Select client deinterlacing filters** (4A/rev329, UI follow-ups330) COMPLETE_WITH_EXPLICIT_LIMITS on52d47d6b/non-Pro25/stock175. Compact Video filters child Auto/Fast/YADIF, parent Back and real Save Default Fast→next playback active Fast qualify; video override reset/default and125preferences restored. HD Auto30.77FPS/1.0000x, YADIF/Fast SD25FPS/0.9999x, Off/progressive bypass and seek/pause0ms/resume pass with independent HDMI. Corrected only nominal Push oracle: fresh IJK/dynamic proves actualPush/32712byte payload, ~30–32FPS/0.9982x, seek36.562s/pause0ms/resume and restored original connection/CC/power. Actual stats Pull/Push/Fixed/Direct and Software/Hardware casing qualify; Media3 hardware algorithm selection stays read-only. Algorithm choice applies next TV playback, not a fake live reload. Strict two-ABI hashes/build/package/source/11native-source/7policy/3labels/28MCP/76ADB tests pass; manifest/order and recoverable retirement follow same closure. Auto retains behavior; temporal HD cost, vertical-detail tradeoff, progressive20FPS/System/AVC limits remain explicit. Both orders332 remove completed task; no server changes/restarts/publication/unrelated matrix. Compact results/INTERLACE-003/qualification.md supersedes raw; preserve CODEC-001 evidence. |

| 331 | 2026-10-11 | INTERLACE-003 filter SD/HD/bypass/controls and compact parent menus qualify on52d47d6b. Actual stats expose a harness mistake: nominal Push002/003 rows retained Pull negotiation, no payload. Correct compact evidence (not a decoder regression) and repeat only that invalidated Push row, plus final real UI choice/read-only gates. Both orders331 name unfinished gates; unrelated matrices remain valid. |

| 330 | 2026-10-11 | INTERLACE-003 user UI follow-ups: Video filters compact child and parent return, actual runtime Pull/Push/Fixed/Direct labels and Software/Hardware display casing. Typed machine values remain unchanged. Both orders330 preserve the same focused-before-release dependency; no repeated unrelated matrices. |

| 329 | 2026-10-11 | Added user-requested INTERLACE-003 filter selector, first in both reviewed orders329. Auto keeps qualified behavior; only native-supported Fast/YADIF software algorithms are selectable, with truthful hardware/MIM limits and explicit temporal-HD cost. No unrelated decoder filters or2x-output mode silently enabled; focused affected gates precede existing release acceptance. |

| 328 | 2026-10-11 | [x] **INTERLACE-002 - Correct combing and unify cross-player deinterlacing** (4A/rev324, extended325) COMPLETE_WITH_EXPLICIT_LIMITS on final e8bff547/non-Pro25/stock175, optional MIM232. Corrected IJK HD Pull30.77FPS/0.9972x, Push29.63FPS/1.0005x, SD25FPS/0.9992x, independent clean picture, seek/pause/resume and repeated starts; final HDMI180source frames/6seconds proves normal speed. Single Auto/Off/Client/Fixed-only MIM menu, actual decoder/Software-Hardware-Unknown/native FPS, unavailable-MIM feedback and accepted-producer scope all qualify. MIM232 real owned Transcode/on and seek25.559s/pause0ms/resume pass. Diagnostic startup-seek suffix no longer blocks healthy MIM selection. Native System fell back to Media3, not a System pass; progressive59.94p IJK20FPS is capacity limit, HD spatial loses vertical detail, Device is vendor-controlled, MIM filter implementation unproven. Original-native AVC failure proves a separate preexisting limit: CODEC-001 added, speculative zero-seek reverted. Both orders328 remove completed task;125prefs/CC/power restored, no server changes/restarts or publication/full matrix. Compact results/INTERLACE-002/qualification.md supersedes recoverably retired raw; minimum AVC evidence retained. Strict compile/package/source/manifest and affected10native-source/16runtime/28MCP/6core/14MIM tests pass. |

| 327 | 2026-10-11 | INTERLACE-002 adaptive HD correction physically qualifies: Pull30.77FPS/0.9972x, Push29.63FPS/1.0005x, SD25FPS/0.9992x with independent HDMI and seek/pause/resume. Both orders327 now name only unfinished current menu/MIM gates and separate original-native H264 comparison. No full matrix/publication/Core change; preserve software cadence and System fallback limits. |

| 326 | 2026-10-11 | INTERLACE-002 slow HD output proven, not excused by total CPU: enabled18.18 decode/9.09 outputFPS versus Off27.59 outputFPS; new bounded HD spatial candidate passes native pixel/parity/padding/PTS sanitizer tests, physical qualification remains. Final stats show actual decoder and processing type/FPS. Native System MPEG-2 fell back to Media3; other Exo/GSY requested paths and controls qualify. Both orders326 identify affected HD correction, no unrelated matrix. |

| 325 | 2026-10-11 | INTERLACE-002 scope extended at user request to all player backends and one Auto/Off/Client/Fixed-only MIM control with actual-path parentheses. Native IJK interlaced/progressive/seek/pause evidence qualifies on interim c862 candidate; final callback/UI/codec-policy build and focused cross-engine image checks remain. Both orders325 reflect the next unfinished gates; no full matrix, Core change, restart or publication. |

| 324 | 2026-10-11 | Added INTERLACE-002 at explicit user fix request, first in both orders324. Bundled FFmpeg has yadif/avfilter symbols but player has no vf0 option, so prove the native boundary before choosing correction; no speculative Java-only no-op or Core patch. Affected build/controls/interlaced/progressive gates only. |

| 323 | 2026-10-11 | [x] **INTERLACE-001 - Non-Pro MPEG-2 combing reproduction** (4A/revision322) complete on99f5ee19/AFTMM25/stock175 native Pull. Genuine1080i motion source61TFF shows pronounced IJK software mpeg2video comb teeth; Media3 MTK hardware output substantially smoother without pronounced teeth, zero dropped video/errors. New configured labeled60s720p59.94 progressive IJK control shows no pronounced combing. Independent live HDMI/correct actual decoder/native playing/source PTS and capture limits documented; no production fix/ONN Pro issue closure.125preferences/power/serverCC1 preserved, original PBS restored1531936ms; later user allows test state, final IJK1080i demo paused20638ms. Exact-path pending-index and alias/epoch/startup harness errors corrected, not runtime fixes. Compact results/INTERLACE-001/qualification.md retains criteria/build/settings/results and supersedes retired raw; three stills retained solely for unfixed IJK comparison. Both orders323 remove completed diagnostic; remaining release gates unchanged, no full matrix/restart/publication. |

| 322 | 2026-10-11 | Added INTERLACE-001 at user request: scoped non-Pro combing reproduction on stock175 with actual temporal-interlace source, IJK/Media3 and synchronized HDMI evidence; preserve existing PBS playback/settings. Both orders322 prioritize this diagnostic, without reopening unrelated matrices or implementing an unrequested fix. |

| 321 | 2026-10-10 | [x] **DIAG-013 - Export dialog footer focus visibility** (user follow-up to DIAG-012/revision320) closes on99f5ee19, installed non-Pro25/AFTMM/API25/stock175. Shared DiagnosticDialogFocus supplies explicit untinted focused/pressed/disabled/neutral state backgrounds, blue fill/light border/white text for custom and existing SMB footers. Immediate defaults pass before navigation: chooser Refresh, confirmation Back, Web Copy URL, receipt Back, SMB Cancel. Real D-pad moves through all9 distinct button states;11 screenshot checks show focused center blue1407..2267pixels and every other button0. Cancel/Back retain parent, confirmed Send once returns receipt, video790→11111/audio473→5855/no error.125prefs/power/original receivertrue restored.17focused source tests/build/strict package inspection pass, no dependency/permission/signer/playback/Core changes, restart, publication or unrelated matrix. Initial whole/edge accessibility bounds included adjacent focused pixels; corrected center-face oracle, not a production failure. Compact results/DIAG-013/qualification.json supersedes retired raw. Both orders321 remove completed task; original release-target acceptance unchanged. |

| 320 | 2026-10-10 | Added DIAG-013 from user feedback: all shared export dialog footer buttons lack visible TV focus. Explicit state drawable/untinted highlight is first in both orders320; affected UI/build gates only, existing DIAG-012 evidence preserved. |

| 319 | 2026-10-10 | [x] **DIAG-012 - Unified bug-icon diagnostic export chooser** (original diagnostic scope/revision318) closes on c4e33859 APK, non-Pro25/AFTMM/API25 and stock175. Share/SMB/server/web remain separate; gray disabled Web/SMB and disconnected/unconfirmed/missing/disabled/unreachable receiver. Bounded read-only off-main discovery and confirmed session-owned Send once never enable services/automatic uploads; original SMB modes retained. Actual screenshot QR decodes exact displayed LAN URL; readable IP/URL, compact layout and child/cancel/result Back preserve parent. Final strict oracle waits beyond Checking for unavailable receiver; receipt19978bytes/ba6ee35f independently read back,12entries/all hashes match/active-player included/configured secrets and addresses absent. Video696→8900/audio385→4661/no player error;124prefs/power/original receivertrue restored.24JVM tests,33focused Python passes/5explicit skips, strict-verification build and same-signer/no-new-permissions inspection pass. ZXing3.5.3 is sole runtime graph addition, independently verified/locked/Apache-2.0-noticed; player dependencies unchanged. Initial TV tap merely focused row and readback oracle omitted legitimate.log/.jsonl; corrected tooling, not runtime failures. Compact artifacts/results/DIAG-012/qualification.json replaces retired raw references. Stock Core/rootFFmpeg/transcoder unchanged, no restart/commit/release/full matrix. Both orders319 remove completed chooser; remaining original release-target acceptance unchanged. |

| 318 | 2026-10-10 | Added DIAG-012 at user request: bug-icon chooser must offer share/SMB/server/web, gray Web when off and server without enabled receiver; enabled Web shows IP/URL and QR for phone. Neither opens/enables services silently. Both orders318 put this focused UI/transport change before remaining release acceptance; no broad matrix. |

| 317 | 2026-10-10 | User-requested175 plugin update/restart completed once after Pro playback stop/disconnect and authoritative0recordings/contexts/clients. Extension5a623266/MCP71befa1d load; stockCore/FFmpeg unchanged; receiver false/true/capabilities404root/false verifies/restores. Correct host-network postflight, no repeat restart. Both orders317 remove completed deployment, preserve separate client stock release qualification. |

| 316 | 2026-10-10 | Completed DIAG-002/VCE-011 focused232 upload-only gates: off/no-write, enabled/manual stored ZIP exact SHA/privacy, disable/no-write, unavailable service/continued A/V, same-server reconnect receipt.124prefs/power/serverfalse restored. Normal public installer OK/no second restart, Core unchanged. Corrected Boolean-string and sanitized-punctuation test oracles, reran only missing/reconnect. Both orders316 remove completed232 gates; original fresh stock Linux/Windows acceptance remains outside current232-only scope. |

- [x] **DIAG-002 / VCE-011232 focused sub-gates.** Finalefbd6adf with receiver
 5a623266/MCP71befa1d: actual0->1->2report counts, disable stays2, missing
  receiver stays2 and A/V continues; reconnect stores3rd exact SHA-verified
  ZIP.12text entries/privacy/receipt readback verified through authorized SSH,
  not server browser routes (four404s). Originalfalse receiver/all124prefs/
  power restored. Unit stock-JAR config/store/upload/recovery and8package
  contracts pass;4transport JVM tests and main-toggle/persistence retain their
  scope. Compact results/DIAG-002/upload-qualification.json distinguishes
  actual232 evidence from earlier Windows partial/new stock qualification.

| 315 | 2026-10-10 | Closed DIAG-003 through010 and DIAG-011's affected qualification. UK recovers after user reboot; no proven codec crash or retained decoder fix. Final efbd6adf passes legacy UK/browser/Home/return and Media3 generated CEA/browser/seek,18JVM and4Chromium tests, package/signature. Both orders315 now name remaining DIAG-002/VCE-011 upload tests;232 plugin bootstrap consumed once with unknown pre-activity, verified post-activity/Core hashes. |

- [x] **DIAG-003 through DIAG-010, DIAG-011 qualification closure (2026-10-10).**
  Final efbd6adf builds, package/signature inspection and18 focused JVM tests
  pass. Source/JSON/history/redaction contracts and4 actual Chromium browser
  tests pass. Non-Pro25/232 Media3 generated MPEG2/AC3/CEA dashboard, seek,
  filtering/history/download/manual issue helper/mobile/continued A/V pass:
  video858->1264/audio496->727; readable generated PTS24.0/24.5 and burned25.259.
  Final legacy UK AVC/AC3 browser/seek/Home-close/foreground-reopen passes;
  all124prefs/power restored. Earlier synchronized HDMI confirms changing
  UK picture/readable Teletext. CEA declarations are not packet evidence and
  synthetic PIDs are null. Loading is separate from actual BUFFERING.
  User reboot restores UK startup on stock175 and232; published0.5.101 also
  failed before reboot. No codec crash/root cause is proven and failed non-IDR
  experiment is reverted. No production decoder change or Core fix claimed.
  Early listener close precedes existing playback teardown; no playback policy
  change. Compact results/DIAG-003/qualification.json and startup-investigation.md
  retain exact build/server/settings/limitations. Raw completed/corrected capture
  retirement is recorded in workspace CLEANUP_REPORT. Public0.5.101 immutable;
  changes remain unreleased. DIAG-002/VCE-011 upload work stays separate.

### Original DIAG-003 through DIAG-011 acceptance (completed scope)

- [x] **DIAG-003 - Android-owned diagnostic web server.** User clarification
  2026-10-10 moves VCE-012's browser viewer into Android Vibe. Persistent,
  default-off main-settings toggle, configurable port and read-only web address.
  View redacted client statistics/logs and download the existing diagnostic ZIP
  from a LAN browser without a server plugin, SMB or mail app. Stop listening
  on Home/exit/disable; preserve other settings and do not prevent sleep.
  Bound workers, headers, request deadlines and responses; no arbitrary files,
  playback controls, uploads, CORS or raw credentials. Show truthful unavailable
  status on bind failure. Validate socket/HTML/privacy/lifecycle contracts, build
  and actual non-Pro HTTP/UI/toggle/restart/restore gates; only affected tests.
  Independent server uploads remain DIAG-002/VCE-011 and are not removed.
  Device HTTP/lifecycle and actual main-toggle/persistence sub-gates pass;
  remaining acceptance is actual browser rendering and affected active-playback
  smoke. Host headless browser was blocked by execution policy, not counted as
  passed. No SageTV server was changed; compact results/DIAG-003 retain builds.

- [x] **DIAG-004 - Live playback web dashboard.** Reuse existing player stats
  on the required Android thread with a bounded shared cache. Expose decoder,
  transport, resolution/FPS, buffering, frame counters, audio route and configured
  offset; unsupported metrics are unavailable, not fabricated. HTML5/JavaScript
  refresh is bounded, single-flight and stops when hidden/paused. Gate actual
  backend values and continued playback on non-Pro232 plus local browser tests.
- [x] **DIAG-005 - Seek/Comskip diagnostic timeline.** Reuse MediaCmd's existing
  request sequence/target/timestamps; distinguish requested target from observed
  post-seek position and buffering/recovery. Bounded history, no new seek/key
  behavior or server modifications. Record sampling limits and validate new
  playback/connection reset, unknown targets, rapid requests and real seeks.
- [x] **DIAG-006 - Searchable browser logs.** Redacted bounded logs with severity,
  component/text/time filters, pause/resume refresh and copy selected lines.
  Filter in browser JavaScript without repeated large server scans; safe text
  rendering, download fallback and honest unclassified/missing timestamp handling.
- [x] **DIAG-007 - Incident history and individual downloads.** List bounded
  existing stalls/traces/current-video reports with readable summaries; link only
  validated opaque IDs to redacted text downloads, not filesystem paths. Include
  reconnect/decoder/crash evidence when actually captured; no fake crash records.
- [x] **DIAG-008 - Caption diagnostics.** Show detected services/language/type,
  support, selected track and CC1/CC2 mappings/callback counters. Keep CEA
  extractor declarations separate from observed CEA; separate broadcast CC from
  SRT/DVD subtitles. Read-only, no caption state changes; test UK and absent data.
- [x] **DIAG-009 - Safe diagnostic settings/storage/upload summary.** Explicit
  allowlist only; logging/diagnostic switches, report usage/free space and upload
  status. Never enumerate preferences or expose addresses/passwords/tokens.
- [x] **DIAG-010 - GitHub issue-report helper.** Browser builds a copyable report
  from redacted version/device/settings/current observations plus user-entered
  reproduction/expected/actual. Download ZIP and manually attach on GitHub;
  never claim automatic attachment or submit/post issues. Warn privacy review,
  provide clipboard fallback, and avoid external SDKs/CDNs/credentials.

- [x] **DIAG-011 - UK broadcast AVC startup found during diagnostic gate.**
  Non-Pro25/232 native Pull Breakfast stalls at resume135808ms and at zero,
  with zero video frames despite buffered media and no player error. Direct
  legacy Exo and Media3 software also fail; do not call this a web regression
  or invalidate earlier stock175 evidence without a matching comparison.
  FFmpeg trace at10..30seconds counts986 non-IDR slices/986AUDs,23SPS/23PPS,
  and no IDR. A documented non-IDR flag experiment on both TS factories did
  not restore hardware startup (c6caad9a, zero frames), so it is reverted and
  must not be described as a fix. Compare normal Push/web-off and the exact
  prior qualification before changing decoder policy. Current Push/web-off232
  and Pull/web-off175 fail; published0.5.101/6777841d also fails on175 with
  zero video frames (124prefs/power restored). All12native libraries match.
  Debug-only raw renderer reading/pending PTS witnesses are added; no isReady/
  render method calls or new production clock hooks. Validate
  actual visible UK A/V/caption inventory and affected ordinary CEA startup/
  seek/browser gates. Preserve server Core, user settings and existing timings;
  no unproven extractor flag change, slice-based AU detector or unrelated matrix. Retain distinct
  APK provenance and document possible short open-GOP recovery artifacts.



| 314 | 2026-10-10 | Added DIAG-011 for the user's actual blank UK video during DIAG-008. Native Pull fails in Media3 hardware/software and legacy; zero rendered frames at resume/zero. FFmpeg inspection shows AUDs but no IDR in inspected interval. Both TS factories now stage non-IDR synchronization support; physical qualification remains open. Orders314 put affected correction before diagnostic closure/upload; earlier stock175 passes remain separate. |

| 313 | 2026-10-10 | User requests all seven web additions; added DIAG-004 through010 under Android-owned DIAG-003. Cached metrics/captions/settings precede timeline/history/browser filters/report helper, then one affected stable-build gate. Both orders313 reconciled; no server web viewer or unrelated matrix. |

| 312 | 2026-10-10 | DIAG-003 device HTTP/lifecycle and main Settings actual toggle/persistence sub-gates pass on non-Pro; checkbox refresh defect corrected. All119prefs/power restored. Both orders312 now name remaining browser rendering/playback smoke before DIAG-002 server gates; no full parent closure or broad matrix. |

- [x] **DIAG-003 device HTTP/lifecycle and main-settings sub-gates.** Non-Pro
  AFTMM/API25: actual statistics/log/ZIP HTTP200 and entry checksums, off/no
  listener, Home stop, foreground return, app-restart persistence, port move
  and disable pass on f74b09ce. Final9ac729db actual checkbox Select, checked
  rendering, persisted checked rendering, second Select/uncheck/no-listener
  pass. Earlier stale checkbox after debug-config change is corrected.
  All119preferences and power restored; no SageTV mutation. Compact
  artifacts/results/DIAG-003/http-lifecycle.json and main-settings.json retain
  provenance; completed raw retires to workspace deleteme. Actual browser
  rendering/playback smoke remain open, not implied by HTTP/source tests.

| 311 | 2026-10-10 | User explicitly places the web server inside Android Vibe, not Client Extension. Added DIAG-003 ahead of server-dependent DIAG-002; extension keeps only its upload receiver/storage. Both orders reviewed311, no unrelated matrix rerun. |

| 310 | 2026-10-09 | DIAG-002 main-settings UI/persistence sub-gate passes on non-Pro; actual focused Select enables the checkbox and persists across app restart,118prefs restored. Both orders310 replace completed UI with remaining232 upload/privacy/fallback/browser gates. Parent stays open, no server/release pass inferred. |

- [x] **DIAG-002 main-settings UI/persistence sub-gate (2026-10-10 UTC).**
  On AFTMM/API25, candidate d0c433e3 displays the default-off checkbox in main
  Settings. Reviewed focused row, sent one Select, observed/read back true,
  and proved it persists across app restart. No active server was contacted;
  waiting-for-connection status is truthful. Disabled before restoring all118
  original preferences; Home/Dev-only stop and shell closure complete.
  Compact artifacts/results/DIAG-002/main-settings.json; completed raw probes
  retire recoverably to rootdeleteme. Parent receiver/web gates remain open.

| 309 | 2026-10-09 | User forbids restarting175 and moves all further testing to232/non-Pro. DIAG-002/VCE-011/012 remain first priority; local build/HTTP/store/JVM tests pass, Windows partial receipt/A-V verified and settings/power restored. Both order stamps309 reviewed; no full closure, stock175 physical pass or unrelated matrix rerun. |

| 308 | 2026-10-09 | User requests completion of the newly added tasks and companion VCE-012 browser statistics/log viewer. DIAG-002 remains current implementation priority with VCE-011/012 before publication; both order stamps308 reviewed, no unrelated matrix restart. |

| 307 | 2026-10-09 | Added unchecked DIAG-002 and linked Client Extension VCE-011 for server-stored diagnostic logs, with a persistent default-off main-settings toggle. Both execution orders reviewed307; focused upload/settings/privacy/fallback gates precede extension release. No runtime change or physical pass claimed. |

| 306 | 2026-10-08 | [x] RELEASE-001 published v0.5.101 at a541d0f4; all 12 existing Vibe repositories pushed with exact-HEAD green CI. Independently downloaded four public assets and verified hashes/source manifest. Both orders306 remove completed publication; remaining plugin/device limits stay open. |

- [x] **RELEASE-001 - Approved GitHub refresh and v0.5.101 sideload release.**
  User approved related repository source updates and a new Android release.
  Original acceptance: reuse completed per-device matrices with honest limits;
  run affected player/MCP/build/package checks and required repository CI;
  preserve Dev signer/package/settings, increment versionCode, package exact
  clean committed source/APK, pilot-gate each push, publish bullet-point notes
  and independently verify public hashes. No plugin runtime/catalog release,
  historical archive publication or unapproved companion prototype publication.
  Closed2026-10-08: 12 existing repositories green; v0.5.101 published at
  a541d0f4d259d1ff9ec58e65288bc8240081c0c8, versionCode2101110, unchanged
  Dev signer. APK SHA2566777841db4782cc9728090f5bc52945a89de03d6cb30de55952efb89764012f7.
  Four public assets match GitHub digests/checksums; source manifest1603 files
  matches the clean release commit. CI749 tests/one skip; JVM156/MCP161 pass.
  Non-Pro25/stock175 generated Pull startup/seek and corrected pause-only gate
  pass; GetPlaybackRate was a faulty pause oracle, not a player defect.
  Both groups restore113 preferences/original power. Final Android Home,
  forceStopped=true and zero server contexts/clients; pending pid is not proof
  of playback. No server restart/HDMI/speaker measurement or full matrix rerun.
  Compact evidence: artifacts/results/RELEASE-001/qualification.json.
  Completed raw/staging retires recoverably to workspace deleteme; canonical
  release assets remain. This closure is documentation-only after the release
  snapshot; do not move the published tag or rebuild an identical APK.

| 305 | 2026-10-08 | User approved RELEASE-001: related source updates and v0.5.101 Dev sideload publication take priority over recording-blocked companion work. Preserve completed matrices and open limits; affected tests and required CI only. Both order stamps305. |

- Revision305 (2026-10-08): user-approved RELEASE-001 moves source/APK
  publication ahead of recording-blocked companion work. Existing completed
  device matrices stay closed; only affected release and required CI checks.

- [x] **Revision 304 / DEVICE-002, TABLET-MIM-001, GSY-CAP-001 closure,
  2026-10-08.** COMPLETE_WITH_EXPLICIT_LIMITS under the user's best-effort
  disposition rule. The historical in-progress notes below are superseded by
  this final record, not removed. Installed c62911ae76be7b3e861e0050af4cc6ea8a3e72ba9d0a2b0e94032f3f8839bf4c
  is independently stream-hashed; native rows retain their original per-row
  build provenance. Both GSY delegates pass stock175 real Direct-only recovery
  61.328/64.402s,232 owned 2s captions/seek/pause86.354/77.837s, and optional
  HTTP unavailable ordinary Fixed69.333/68.573s. Media3/legacy startup,
  nonzero bookmark/latest-intent/canceled-ticket, playing/paused public API,
  real H.264 output and final recovery Seek gates pass.
  Fresh232 VAAPI job proves hardware decode+encode; no GPU-load measurement.
  CPU175 500ms CEA sustained readability is NOT_WORKING, exact cause unproven;
  readable 2s controls pass175/232. Original UK IJK picture remains NOT_WORKING,
  native MPEG-2 DVD safely unsupported, optional transformed title controls
  pass, physical speaker A/V sync UNMEASURED. No false full-player parity.
  Final15 prefs/group, power7/600000 and borrowed175 caption-listenerfalse
  restored; both servers activeJobs/contexts empty, protected Core/root FFmpeg
  hashes unchanged. Temporary232 import/shared generated file retired, case
  disabled.366 owned completed/redundant outputs and staging324,482,575bytes
  moved recoverably to rootdeleteme; minimum uncorrected stress/IJK evidence
  and persistent warm cache retained. No app clear/key reset, publication or
  unrelated matrix rerun. Compact artifacts/results/DEVICE-002/matrix.json
  and owned-watch-recovery.json retain exact observations/provenance.
 12 recovery/13 session/2 resolver JVM,65 selected source/backend/lifecycle/
  order,15 MCP adapter tests plus stock Java8/JDK8/11/17 plugin/runtime gates
  pass; final source validator/manifests are the closure check.

- [x] **DEVICE-002 - Samsung Tab S6 Lite client commissioning.** Added at the
  user's request2026-10-07, address192.168.10.51, ignored alias tab-s6-lite.
  Full device matrix now explicitly authorized; DVD-003 is complete.
  Verify actual model/OS/API/ABI via authorized persistent container
  ADB and timeout0; preserve existing app data and settings. If fresh, require
  normal manual SageTV setup and retain its actual generated client ID, not
  borrowed DEV001. Install guarded current Dev APK via update only; stock175
  first, hardware MPEG-2/H.264/HEVC and decoded AC-3 audio, CEA/Teletext/DVB
  where supported, touchscreen/navigation/layout, seek/pause/HOME/teardown and
  native DVD smoke. Optional232 owned Copy/Transcode only after baseline, with
  actual GPU proof (175 has no usable hardware transcoding). Fix proven client
  failures and rerun affected rows only, no full historical-device matrix.
  This newer tablet cannot close DEVICE-001's unrelated Android8 report.
  Readiness2026-10-07 PASS: default5555 refused; user supplied TLS connection
  port42491 and pairing port45773. Paired through persistent container ADB,
  connected actual SM-P610/gta4xlwifi, Android13/API33, ARM64+ARM32, verified
  adb_allowed_connection_time=0. Initial device probe found no Dev package;
  subsequent guarded installation and normal user setup are complete.
  Pairing code is not retained.
  Explicit serial forwarding is corrected in both wrappers/eight tests;
  never count `.25` as `.51` proof. Refresh the dynamic TLS port if it changes.
  No HDMI capture on this tablet. Verify real app compositing using streamed
  ADB screenshots and bounded screen recordings/mirroring where needed,
  alongside actual Surface, decoder/render/audio counters, server API state
  and crash/lifecycle probes. Speaker audibility/physical A/V sync cannot be
  certified from these alone; label those unmeasured, not PASS. Preserve other
  device matrix closure; record tablet rows under DEVICE-002 and add its
  compatibility-matrix row only as each gate is actually measured.
  Current381 guarded install and streamed installed-APK hash pass; normal
  launcher screenshot2000x1200 works. Read-only inventory29 video/35 audio
  entries advertises hardware AVC/HEVC but no Android MPEG-2 decoder; require
  truthful unsupported/safe handling versus separately measured alternate
  decode/transcode paths, not a fake hardware PASS. User completed175/232
  setup; current normal232 Main Menu/client identity verified.14 preferences
  checkpointed, generated identity saved privately, never DEV001. Manual awake checkpoint active;
  original7/2147483647 power values recorded exactly, nested gates borrow it.
  Current67e07f95 installed base.apk stream-hash independently matches the
  built candidate (55019483bytes). Stock175 all40 available positive hardware
  codec rows pass: Media3 A/B257.722/172.166s, Legacy321.802/174.576s,
  GSY/Media3319.174/174.533s and GSY/legacy450.721/174.871s. Actual Exynos
  decoders/requested delegates required. Legacy/GSY burned labels reviewed;
  short EOF rows can show the normal STV card/preview, not unobstructed full
  screen certification. Supplementary Media3 visual controls pass215.099s on9d85.
  IJK controls77.527s/lifecycle83.771s passed only their old clock/control
  oracles; settled physical software capture now proves blank video with
  Exynos MediaCodec errors. These are not complete IJK playback passes.
  TABLET-IJK-001 is closed COMPLETE_WITH_EXPLICIT_LIMITS; other four backend
  output rows remain valid. Its latest644596ae clean same-coded MP4 lifecycle
 126.416s has independently real HOME/user-resume/replay pictures; original
  UK hardware startup remains NOT_WORKING, not a blanket IJK backend failure.
  Four extractor-backed stock175 lifecycle paths pass HOME/return, recreated Surface,
  explicit user-pause preservation, exact-source replay and teardown:
  Media3 75.664s, Legacy77.793s, GSY/Media379.293s,
  GSY/legacy80.346s. Each restores all15 current preferences and borrows the
  manual keep-awake owner. Caption correction/Copy continuity and native DVD
  safe unsupported handling are complete, as are optional232 transformed
  chapter/pause/cadence and tablet posture/touch-layout gates. Native MPEG-2
  DVD menus/SPU are unsupported on this device, not a hardware playback PASS.
  Full owned Transcode remains; this is partial DEVICE-002, not closure.
  - [x] Stock175 native hardware codec matrix across available Media3, legacy
    Exo, IJK and commissioned GSY delegates; distinguish unsupported codecs
    from safe fallback, prove real selected hardware and decoded AC-3 output.
  - [x] Stock175 seek/pause/STOP-rewatch/HOME/user-pause/teardown controls,
    CEA/Teletext/DVB and subtitle authority with visibly readable output.
  - [x] Optional232 owned Copy/Transcode and captions/controls/fallback,
    with independent real GPU decode/encode and zero-orphan evidence.
  - [x] Synchronize final compact matrix provenance, restore settings/power
    and retire completed raw evidence after remaining investigations.





- [x] **GSY-CAP-001 - Negotiate selected GSY delegate capabilities.**
  Child/dependency of DEVICE-002/TABLET-MIM-001. Real175 GSY/Media3 failure
  recovery139.247s lacked plugin custody: AndroidMiniClientOptions treats
  GSY as an unknown IJK-like player and advertises all codecs, so MPEG-2-less
  hardware incorrectly appears capable of the native Pull fallback. Resolve
  active backend/GSY engine to Media3 or legacy Exo for codec/audio/container
  negotiation; keep IJK behavior and explicit user overrides unchanged. Auto/
  System use conservative platform/Media3-fallback capability, not invented
  software support. Add resolver/ownership/expiry tests and verify both GSY
  delegates real175 Direct-failure recovery, missing-plugin/off fallback and
  affected232 owned caption/seek controls. Do not repeat other native matrices.

- [x] **TABLET-MIM-001 - Owned Transcode input capability on MPEG-2-less
  clients.** Child of DEVICE-002. On232/current9d85, Direct mode is ready but
  native VIDEO_CODECS omits MPEG-2, so Core sends Push rather than an original
  Pull path; no fresh MIM job starts and tablet gets audio-only MPEG-2.
  Verify against stock MiniPlayer's video/audio support checks. Advertise
  MPEG-2 source acceptance only for negotiated ready Transcode with native
  H.264 output support; do not change actual decoder inventory or Copy/off/
  missing-plugin/native-MPEG2 clients. Physically prove real owned H.264,
  fresh232 GPU decode/encode, readable CEA and seek/pause/STOP cleanup;
  gate creation failure/unsupported local Pull fallback without a new black
  screen. Use stock175 plugin path too, noting its CPU/no-GPU limit. No Core
  jar/plugin protocol changes; only affected negotiation/fallback rows rerun.
  Progress: source-acceptance correction starts actual owned H.264/Exynos with
  readable CEA, FF/REW and pause/resume on232. Settled gate still FAIL because
  a later replacement returns HTTP502; no all-controls/GPU-load closure yet.
  Real Direct-only creation fault exposes cached native socket-reconnect
  capabilities and audio-only Pull; full-session capability refresh is being
  tested. Native decoder inventory and user settings remain unchanged.
  Current decision: withdraw invented MPEG-2 source capability and the failed
  fresh-session experiment. Socket reconnect caches capabilities; fresh-session
  replacement loses the watch session. Guard opted-in Transcode before Core
  negotiation when native H.264/MPEG-2 SD/HD Pull fallback is unavailable;
  report unsupported_video_stock_fixed and use ordinary Fixed without changing
  saved preference or Copy. Physically verify this safe boundary on175/232.
  Full owned Transcode on MPEG-2-less clients remains open: a negotiated plugin
  recovery contract using stock public API/watch state is needed before claiming
  support. Do not reintroduce the rejected capability advertisement or require
  MCP as a normal runtime dependency. Restart502 is separately unproven.
  Linked FFmpeg-plugin MIM-DIRECT-005 now owns that recovery-contract work.
  Source review confirms stock Pull codec gate and public GetUIContextNames/
  GetCurrentMediaFile/Watch/Seek/Pause boundary. GetMediaTime is non-DVD airing/
  wall-clock based while GetRawMediaTime is current-file-segment-relative;
  retain coordinates explicitly in any recovery snapshot, not interchangeable
  offsets. Core MCP already exposes both for testing. No contract is enabled
  or advertised until cancellation/expiry/exact-context/latest-intent and
  forced-failure physical gates pass. Ordinary Fixed guard remains unchanged.
  Plugin read-only DirectWatchSnapshot now compiles against stockJARd76ded98
  and passes exact-context/distinct-coordinate/race/unavailable tests on JDK8/
 11/17. It is not wired to capability negotiation or HTTP, performs no Watch/
  Seek/Pause and cannot certify atomic recovery. Ticket/latest-intent/expiry/
  cancellation and physical restore remain; no tablet runtime change yet.
  Revision299: candidate staged coordinator and optional HTTP routes pass
  isolated stock-API compilation/Java8 bytecode and JDK8/11/17 tests. Claims
  stay cancelable after custody transfer; Pause is deferred until replacement
  readiness because stock Watch returns an asynchronous task.
  Public-API boundary proof on175/tablet/current644596ae passes playing91.843s
  and paused98.834s: exact same source/context, real Exynos H.264 A/V,42s Seek,
  visually reviewed burned PTS43.710s/42.042s paused/46.947s resumed;15 prefs
  and power restored. Core MCP only controls this test, not normal runtime.
  Candidate recovery routes are absent from existing production construction
  and not advertised/deployed. Android negotiation/integration and real forced-
  failure/owned-producer/caption gates remain. No full owned-support PASS.
  Compact proof: artifacts/results/DEVICE-002/stock-watch-recovery-boundary.json.
  Revision301 supersedes the local-only299 notes: production recovery is wired
  and plugin-only175 deployed, stock Core/FFmpeg hashes unchanged. Real forced
  Direct+Pull failure68.390s passes fresh ordinary Fixed H.264 video plus final
  Seek, independently visible generated PTS1.335;15prefs/power restored.
  Normal owned74.794s failed with diagnostic-broadcast ANR; both Exo backends
  now perform bounded Direct HTTP seek outside the UI progress-position lock.
  Latest inspected APK6ecfee4a is installed, normal seeks/pause qualification
  underway.63 affected source/order/lifecycle and14 MCP adapter tests pass;
  affected JVM and APK build pass. Explicit MIM feature gating/old-wrapper
  refusal passes local tests. Direct-only trigger,232 GPU/caption and cancel/
  latest nonzero intent qualification remain; no full owned/device PASS.
  Safe boundary proof: candidate167d3911 stock175 ordinary Fixed/Exynos H.264
  passes105.145s, including seeks/large jumps/pause/STOP-rewatch and explicit
  unsupported_video_stock_fixed assertion. Fifteen preferences restored.
 232 ordinary Fixed/CEA delivery passes88.305s, but visual CEA is malformed;
  that visual gate belongs to TABLET-CC-001, not a caption PASS. Runtime shows
  real VAAPI encoding with CPU decoding; intel_gpu_top is unavailable. Do not
  call it full GPU decode/encode or owned Direct.

| 304 | 2026-10-08 | [x] DEVICE-002/TABLET-MIM-001/GSY-CAP-001 close COMPLETE_WITH_EXPLICIT_LIMITS on installed c62911ae; both GSY recovery/owned-caption/unavailable gates pass. Preserve per-row native provenance, CPU175500ms/IJK/nativeDVD/speaker limits. Settings/power/captionfalse restored, zero jobs/contexts, protected files unchanged;366 outputs324,482,575bytes retire recoverably. Remove device from both orders304; no unrelated matrix/publication. |
| 303 | 2026-10-08 | [x]1752s caption control113.704s independently readable PTS0/2/4 at video5.372;2322s77.913s PTS22/24/26 at26.927; A/V/owned source/seek/pause/settings restoration pass. [x] Nonzero stock recovery109.349s preserves44.691s bookmark, raw50.838/picture50.384, canceled actual HTTP Watch409 without source/time reset. [x] Legacy Exo real Direct-only59.881s with visible PTS3.303. GSY/Media3139.247s FAIL exposes assume-all native inventory, add GSY-CAP-001 and resolve actual delegate capabilities. Expired UI custody retires locally without main-thread HTTP. Both orders303 prioritize affected GSY then cleanup; no parent closure or broad rerun. |

| 302 | 2026-10-08 | [x] TABLET-MIM-001 normal owned175 A/V/FF/REW/pause78.483s after position-lock correction. [x] Real Direct-only failure59.769s on170ad8e4 after format-based unsupported discovery: fresh Fixed/actual video/final Seek, independently reviewed PTS4.538;15prefs/power restored. [x]232 owned caption transport83.770s with advancing A/V/seek/pause, independently readable settled PTS23.5/24 at video24.725, fresh VAAPI h264_vaapi hardwareDecode/Encode=true and zero active jobs after exit. CPU175 fast500ms still shows malformed roll-up text, not visual PASS; generate configured2s control and qualify next. Both orders302; full parent stays open. |

| 301 | 2026-10-08 | [x] MIM-DIRECT-005 forced Direct+Pull failure on stock175/tabletd9e9e500:68.390s, fresh session, real H.264 A/V, final captured Seek, independently reviewed generated picture and15prefs/power restoration. Normal owned run FAIL74.794s: broadcast ANR with HTTP replacement under a lock also used by UI progress setter. Both Exo paths move Direct HTTP before the position lock, retaining owner/session fences and ordinary seek path;6ecfee4a build/inspection/install and affected63 source/order/lifecycle+14 MCP tests pass. Both orders301 advance normal correction/direct-only/232 GPU rather than repeating completed matrices. Parent stays open. |

| 300 | 2026-10-08 | Android/plugin recovery is now wired; stock175 plugin-only deployment preserves Sage.jar/root FFmpeg. First normal tablet gate FAIL141.747s: old MIM forwarded private Direct flags into FFmpeg, while native MPEG-2-less Pull reached audio-only READY without an error. Update plugin-owned binaries with execution/ABI preflight, add explicit ownedDirectStreams capability gate and both Exo unsupported-track triggers; qualify next APK before physical rerun. MCP-PLUGIN-CONFIG-001 provides typed public-API caption-listener commissioning (false/true/false verified; true borrowed for the active gate and must restore false). Both orders300 advance affected normal/failure gates; no owned-support/device PASS or repeated broad matrix. |

| 299 | 2026-10-08 | [x] MIM-DIRECT-005 local staged coordinator/optional HTTP candidate and stock175 public Watch/Seek/pause boundary. Claim cancellation survives transfer; source/owner/intent/expiry/replay/stop guards and deferred ready Pause pass JDK8/11/17; all plugin Java compiles against stock API. Tablet644596ae playing91.843s/paused98.834s have independent burned-PTS picture checks and15prefs/power restoration. Earlier apparent Seek/pause failures were oracle errors (backend FLUSH clock resets; initial pre-FLUSH sample), not runtime fixes. Both orders299 advance actual Android integration/deployment/forced-failure gates. Production constructor still has no recovery routes/capability; full owned Transcode and DEVICE-002 stay open. |

| 298 | 2026-10-08 | Plugin initial-failure capture now uses exact UI/library typed source identity and global metadata plus explicit client intent, not decoder-owned clock/state reads. Single-segment/non-DVD, zero target, source race/mismatch, negative/overflow and provenance guards pass JDK8/11/17. Both orders298 keep coordinator/latest-intent-after-claim/physical restore next. No HTTP capability/replay or client/runtime deployment; safe Fixed retained. |

| 297 | 2026-10-08 | MIM-DIRECT-005 ticket custody passes JDK8/11/17 capacity4/120s expiry/owner-source-intent/one-use/cancel/supersession tests; all plugin Java compiles against stock API/Java8 in isolated staging. Coordinator must guard cancel after claim and avoid decoder/socket reads during OPENURL/SEEK/replacement; Core review confirms that blocking boundary. Both orders297 advance coordinator then physical recovery; no enabled endpoint/recovery/capability or full owned support PASS. |

| 296 | 2026-10-08 | MIM-DIRECT-005 read-only snapshot sub-stage implemented/tested against actual stock Sage.jar with Java8 target/JDK8/11/17: exact context, typed source, distinct clocks, race/missing/API-error rejection. No endpoint, replay, enabled capability, runtime MCP dependency or deployment. Both orders296 advance bounded ticket/restore then TABLET-MIM-001 enablement; safe ordinary Fixed unchanged. Read-only175 Core MCP available; restart window expired, no restart used. |

| 295 | 2026-10-08 | Link FFmpeg-plugin MIM-DIRECT-005 before TABLET-MIM-001 enablement. Verified stock Pull codec gate and public watch/seek/time APIs; non-DVD GetMediaTime is airing/wall-clock based, GetRawMediaTime is segment-relative. Existing MCP supports both test clocks; no Core change/runtime MCP dependency. Both orders295 prioritize optional recovery proof before client negotiation; safe ordinary Fixed unchanged. Stock175 restart window expired19:00 UTC with no restart used. |

| 294 | 2026-10-08 | [x] TABLET-IJK-001 best-effort disposition closes with original UK hardware row NOT_WORKING and only proven readiness/Surface fixes retained. Tablet clean lifecycle126.416s and MiniMX original259.585s have real reviewed pictures. Corrected MiniMX Breakfast Teletext183.970s PASS:67 cues/20184ms in20s, longest gap1.697s, Off/On, paused-clock hold/resumed cues/readable output;32prefs/serverCC/exact power restored. Both orders294 advance TABLET-MIM-001/final provenance, preserve40 other tablet hardware rows and do not claim full owned support. |

+Closure2026-10-08 (revision294): COMPLETE_WITH_EXPLICIT_LIMITS under the user's
best-effort matrix instruction. Original UK IJK hardware row remains NOT_WORKING;
no decoder rewrite, probe retention, native option/order/read-reset workaround
or native-library upgrade retained. Independently proven pending-seek and
Surface corrections pass tablet clean MP4 lifecycle126.416s and MiniMX original
lifecycle259.585s. Corrected MiniMX Breakfast Teletext183.970s PASS with67 new
cue updates/20184ms in20s, longest gap1.697s, Off clear/re-enable, pause-clock
hold/resumed cues and independently readable output.32prefs/serverCC/exact
power restored. Holby EOF and Exo-only native-playing test failures are not
renderer regression proof.16 caption/first-frame/27 MCP health tests pass;
other40 tablet hardware rows stay valid. Parent DEVICE-002 remains open for
TABLET-MIM-001; full owned Transcode is not implemented or passed.

Historical controlled-trial provenance (superseded candidates, not current runtime):


- [x] **TABLET-IJK-001 - IJK blank hardware AVC on SM-P610.** Child of
  DEVICE-002. Actual stock175 Taskmaster Pull selects OMX.Exynos.avc.dec,
  then errors0x8000100b; settled screenshot/eight-second capture stays blank
  while source clock advances1316974..1327110ms. Preserve this failure;
  do not label old IJK clock/control/lifecycle verdicts as complete video
  PASS. Expose its existing real first-frame callback in bounded debug
  snapshots and reject a clock-only startup/recovery. Compare generated
  progressive AVC MP4/TS controls before attributing to interlace, CSD or
  device hardware. Implement only a proven bounded client correction if
  feasible; no silent software/backend switch, Core patch or native-library
  modernization. Verify corrected negative/positive oracles and affected
  IJK rows only; other40 hardware rows remain valid on their recorded build.
  Current6b71 restart-from-beginning UK control also fails67.327s with the real
  first-frame oracle; saved resume position alone does not explain the failure.
  The exact bundled library and upstream0.8.8 source expose mediacodec-sync;
  the completed SM-P610/API33 hardware-only queueing trial below was withdrawn
  because it produced no visible improvement. Do not repeat it or treat it as
  a proven fix/native dependency upgrade; next work needs a different evidenced
  decoder/container hypothesis while preserving the working other backends.
  Trial A553 first-frame/control oracles pass41.816s/78.703s, but193814 settled
  screenshot is blank and8s screenrecord has no usable video frames. D8A6
  bounded debug MediaInfo confirms real OMX.Exynos.avc.dec while fresh195042
  view is still blank, so callback/clock are insufficient visual proof.
  Synchronous option exception withdrawn; owned untracked839-byte test moved
  recoverably to deleteme. Keep actual on-demand decoder identity diagnostics,
  original IJK options and open failure. No runtime/native-library fix claimed.
  Read-only review: working Annex-B TS ALSO logs nakedCSD; failing Taskmaster
  is1920x1080 versus positive MP4/TS640x360/1280x720. Container/CSD alone is
  not isolated. Next discriminator: same Taskmaster start-GOP/AVC bytes in TS
  and stream-copy MP4, verify normalized SPS/PPS/VCL hashes,1080/interlace/
  access-unit size and actual Exynos decoder/real picture. Remux is not video
  transcoding but changes packetization/timestamps, so success still does not
  prove CSD alone. Native input-capacity/chunk handling is another unproven
  hypothesis. Java data-source/display exposes no MediaFormat CSD hook.
  Legacy k0.8.8 source/build scripts exist but pinned source/NDKr13b absent;
  containerNDK21/current flatAAR consumer is not a working native build path.
  Any proven native compatibility patch needs isolated pinned staging,
  bothARM ABI/provenance/packaging and affected IJK gates, no bulk upgrade.
  Bounded read-only metadata now finds11 non-IDR units before first complete
  SPS/PPS/IDR on Taskmaster;1080High4.0 MBAFF, first60 packet max211776bytes
  versus38673 on working progressive720TS (starts keypacket0). This strengthens
  bootstrap/large-AU hypotheses, not a proven cause. Source accessible through
  stored Unraid credentials/container bind; no file download or scan required.
  Compact sanitized commands/counts/prefix-only hashes are in
  artifacts/results/DEVICE-002/ijk-bootstrap-metadata.json. Next controlled
  comparison starts stream-copy TS at complete IDR and derives MP4 from it;
  verify ordered VCL/SPS/PPS and relative PTS/DTS before actual-picture tests.
  Timestamp normalization is a confound, no fix/native change implemented.
  Current2026-10-08: same-IDR TS and derived MP4 prepared without transcoding;
  both2272 packets/4544 VCLs/hash007ca26924cdf9e9, SPS/PPS and exact relative
  PTS/DTS match. Physical comparison88.177s on unchanged tablet IJK options
  shows changing real picture in both clips with OMX.Exynos.avc.dec, no codec
  errors in captured selection logs;15 prefs/power restored. This rules out
  blanket1080/MBAFF/large-AU/container inability, NOT a full-recording fix.
  Follow-up retains the original absolute timestamps in a complete-IDR TS,
  and11 incomplete leading packets in a normalized TS, then retests the full
  original multiplex with identical options. All post-IDR coded frames verified;
  discard only initial non-IDR units for the comparison hash, never playback.
  Controls75382 active; independent picture review required. Temporary stages
  imported only via supported175 API, configs documented; no stock files/Core
  modification, transcoding or native-library upgrade.
  Controlled follow-up208.791s: clean-IDR/original absolute timestamps has
  changing actual picture; normalized TS retaining11 leading non-key packets
  and original multiplex are blank with15/6 Exynos0x8000100b entries. Same
  post-IDR VCL/SPS/PPS hashes and relative packet timings match;15 prefs restored.
  Candidatec8323282 uses existing0.8.8 seek-at-start1ms only on exactSM-P610/
  API33 hardware IJK completed native TS Pull (not Push/HTTP/growing/software).
  Intended to initialize the demuxer at a complete random-access point; not
  a source rewrite/transcoding/clock offset. Two JVM tests/54 contracts,57s
  build/strict APK inspection PASS, guarded24.432s install preserves15 prefs
  and independently verifies SHA. Actual pre-trial installed APK was56603387,
  rollback copied/hash-verified to rootartifacts/temp, not assumed67e07f95.
  Physical trial72285 active; NOT a proven correction. Withdraw if ineffective
  or if resume/seek/ordinary clips regress; do not extend device tuple by brand.
  Trial72285 completed214.242s/15 prefs restored, no original/prefix correction;
  original seek option withdrawn. Eligibility used the conservative stock
  potentially-growing hint before its loader proof, so no applied-marker proof
  exists; do not claim native1ms semantics were disproven. Replacement60ab1bc8
  uses loader-confirmed not-growing state, exact SM-P610/API33 hardware TS Pull
  and bounded2MiB PSI/PES analysis. Only an incomplete initial video GOP before
  a proven SPS/PPS/IDR PES is nulled, byte coordinates/SIZE/audio/captions/times
  retained. Other codecs/valid starts/unknown or damaged PSI/scramble/open-GOP
  parameter starts are no-ops. Four parser/two tuple JVM tests and54 contracts
  pass; build28s plus optional probe-error containment21s pass. Physical
  correctness still pending, no native replacement/transcoding/Core change.
  Prefix trial53280/60ab1bc8 completes171.845s: broken-prefix clip now has
  real picture/no Exynos errors, full original still blank15 errors.15 prefs
  restored. Pure offline check of bounded private source proves first parser
  returns0 for original versus990/control: original PAT arrives50196bytes,
  PMT52640bytes, after video began. Two-pass PSI resolution plus handling an
  initial incomplete PES now recognizes991 original video packets before
  complete IDR byte200032 (PID512), versus990/control at188188 (PID256).
  Original byte positions/other PIDs/times retained. Eight JVM tests/54 contracts
  and2 passive-debug getter contracts/build/inspection pass; debug fields
  explicitly expose eligibility/reason/packet count/boundary without I/O/locks.
  Candidate5c27e21b installs with15-pref restore, rollback566 retained.
  Actual original picture/control proof still required before closure.
  5c27 trial176.462s/15 prefs restored: positive/prefix pictures pass, original
  still blank. MCP had dropped new health fields; whitelist corrected,27 health
  tests pass. Single original90.647s confirms actual eligibility1/state4/991
  filtered/IDR200032 but firstFramefalse/Exynos failure. A second boundary is
  now proven by executable buffer test: repeated position0 yields byte1 under
  legacy sequential buffering, but JNI readAt requires byte0. Keep global
  BufferedPullDataSource behavior untouched; scoped IJK native adapter flushes
  only on nonsequential absolute reads after resolved-not-growing. Two policy/
  executable-buffer tests +8 parser/tuple JVM tests/build27s pass. Candidate
  d04b6d64 inspection/install and original picture proof pending; no fix closure.
  d04 install34.106s/15prefs and hash verified. Original90.95s still has no
  firstFrame; active991-packet filter and41 absolute-read resets proven. Direct
  local1000ms seek93.315s also stays blank despite real9677ms clock. Do not
  treat these as corrected original playback. AVC+AC3 video-only-subtitle-excluded
  controls89.544s both show real picture/Exynos/AC3,15prefs restored; all post-IDR
  coded hashes/timings match2272 packets/4544VCLs. Original subtitle/probe path
  remains a discriminator. Native nobuffer discards stream-info probe packets;
  candidate175bd3ec retains those only after loader confirms static source,
  dedicated thread/session/player/source guards and obsolete-source cleanup.
  Existing live/growing/other tuple options unchanged, no UI I/O. Build25+20s,
 3 source guards/54 backend tests/inspection pass. Original physical check next;
  no full-recording correction PASS yet, keep rollback566.
  Follow-up281 retention trial fails93.233s before demux: bundled FFmpeg rejects
  empty fflags, not a disproven retention hypothesis. Numeric0L candidate
  a1a19c59 builds20s/3 source guards/strict inspection, installs19.039s preserving
  15prefs. Original-only51.344s now shows independently reviewed changing real
  video, firstFrametrue/clock5343->12603, retention1,991 filtered and7 read resets;
  no captured Exynos errors. Narrowing to retention-only (no prefix byte overlay
  or read-reset behavior) before accepting the runtime correction. Then affected
  original seek/pause/STOP/HOME/Teletext/positive controls. Not closed yet.
  Retention-only0aa69f33 still fails90.838s/15prefs restored. Prefix+retention
  without read-reset candidate19b27669 installs18.22s/15prefs restored; original
  first/settled captures160250/160258 visibly change, FF pair160304/160308
  visibly changes and REW160314 has video/timeline25s. During next capture ADB
  disconnected; original port42491 no longer accepts TCP, device still pings.
  No full control/lifecycle PASS or settings-restoration claim for that run;
  current port requested. Exact tablet stock175 context is already absent, no
  other client touched. Preference/power checkpoints retained for restoration.
  Unneeded read-reset experiment source/test moved recoverably to deleteme;
  shared sequential buffer unchanged. Guard async prepare exceptions in current
  source; this latest build needs guarded install after reconnection. Remaining
  original controls/lifecycle/TT, clean/prefix controls and growing exclusion
  stay before TABLET-MIM-001. Temporary driver now persists each phase and
  records cleanup errors without losing its partial report. No publication.
  User supplies new port45219. Actual SM-P610/API33 reconnect succeeds using
  per-command SAGETV_ADB_SERIAL override, non-expiring authorization verified;
  restore all15 preferences and exact power7/600000 through verified same
  tablet. Old42491 power checkpoint retired recoverably after restoration,
  active ignored aliases unchanged. Guarded3c806417 install and complete original
  controls next; no false interrupted-run PASS or repeated broad matrix.
  Fresh3c806417 original91.036s FAIL despite retention1/filter991; actual
  Exynos0x8000100b/firstFramefalse,15prefs restored. Earlier narrowed pictures
  are partial, not a reliable fix. Restore scoped JNI absolute-read correction:
  the executable legacy-buffer test proves repeated readAt positions otherwise
  consume different bytes. Candidate86ee20a4 includes all three protections,
  ten JVM/38s build/3 diagnostic guards/strict inspection PASS. Also clear
  delayed server-restored playback with the established lifecycle helper before
  the exact-source request; this corrects a potential oracle race, not Core.
  Guarded install and same original physical controls next. Not closed.
  Combined86ee20a4 initial/FF/REW/pause pictures advance, but full193.024s gate
  FAIL: largeFF2 sampled clock stalls182761 and STOP-rewatch yields codec error.
  All15prefs restored. Concrete replay trace: native start/seek0 both return
  -3 before prepared; later callback starts/seeks stale119349 bookmark. seek()
  relied on PLAY state but did not check playerReady. Queue newest seek while
  unprepared even if PLAY is reported; scoped completed tuple applies pending
  seek before starting native rendering. Candidate9c6726b8 build26s/4 source
  guards/strict inspection PASS. Focused replay and ordinary IJK startup gates
  next; native-library/remote-key/server behavior unchanged. Large-seek oracle
  now uses existing30s health budget before independent pictures, not fixed6s.
  9c6726b8 controls172.531s PASS for tested origin: initial, FF/REW/large skips,
  pause clock61620 stable then PLAY68222->72737, actual changing captures and
  STOP/replay picture. Replay native seek0 now returns0, not-3; actual Exynos
  selected/no captured replay errors.15prefs restored. Normal-resume lifecycle
  still FAIL100.728s at initial playback, so no general/native closure yet.
  Candidate120bb6b9 uses existing native seek-at-start before decoder startup,
  captures newest pending resume offset, avoids duplicate callback seek when
  already applied; newer Core seek still wins. Completed exact tuple only,
  no native upgrade.24s build/5 guards/11 background/6 scheduling/inspection
  PASS. Optional bounded lifecycle phase images now support independent review.
  Normal saved-position lifecycle next. User extends175 restarts until19:00 UTC
  (2 p.m. Central); stock files remain protected, no restart performed here.
  Native prepare-seek lifecycle also FAIL100.306s at initial normal-resume
  playback;15prefs/power restored. IJK hardware1080i UK row is NOT_WORKING after
  documented best effort, not a reliable generic decoder fix. All unqualified
  prefix rewriting, probe-retention, native seek/order, buffer-reset runtime
  code removed; seven owned untracked trial sources/tests retired recoverably.
  IJKPullMediaSource is unchanged from pre-task baseline. Keep only evidenced
  !playerReady pending-seek guard (latest request/zero survives invalid-state
  race), actual first-frame/decoder diagnostics, and prior Teletext retry.
  Three readiness/no-workaround/opt-in-lifecycle source tests PASS. Final APK
  build plus positive tablet/MiniMX IJK startup/STOP/lifecycle/caption checks
  precede disposition closure; other40 hardware rows remain valid. Do not
  repeat unsuccessful original options or bulk-upgrade native dependencies.
  Guard-onlybc6ab965 builds27s/5 MIM policy JVM/inspection/3 readiness/54 backend/
  26 MCP health contracts PASS, installs21.152s/15prefs restored; no removed
  trial class remains in core JAR. Clean MP4 lifecycle113.123s clock oracle PASS
  but independent pairs show initial real picture then brown blank HOME return
  and user-resume. Verdict is VISUAL_FAIL, not lifecycle video PASS. IJK only
  setDisplay at load/STOP-resume and lacked SurfaceHolder callbacks; unlike
  supported renderers it never binds a recreated HOME Surface. Add guarded
  display-only observer with valid holder/player/session checks, detach on
  destruction and invalidate/remove before release; no seek/play/prepare from
  surface callbacks.644596ae builds24s/4 readiness-surface/3 TT/11 background/
  inspection PASS, actual clean lifecycle recheck next. SD Holby TT gate114.794s
  fails initial hardware playback, all15prefs/server CC/power restored; not
  caption functionality PASS or source rewrite justification.
  644596ae guarded install23.398s/15prefs restored; cleanMP4 lifecycle126.416s
  PASS with independent changing HOME pair174806/174809 and user-resume
  174819/174822, connection preserved/user pause not auto-resumed, three exact
  replays and no crash signature/teardown. Original UK recheck on same source-
  unchanged/default-options build next, then affected MiniMX IJK qualification.
  No blanket IJK failure or native-original correction claimed from clean MP4.
  Same644596ae original101.939s still FAIL/firstFramefalse, actual debug decoder
  OMX.Exynos.avc.dec/hardware1920x1080;15prefs restored. MiniMX backup-only stage
  95.867s times out90s after23,658,496bytes; no install/pref mutation, old121062d7
  unchanged. Honor configured slow-device transfer budget and independently
  hash fresh rollback against device before install; retry then affected IJK
  startup/STOP/HOME/TT only. No repeated original workaround or codec matrix.
  MiniMX guarded install493.945s completes on644596ae with independently
  verified rollback121062d7/current644596ae hashes and32 preferences restored.
  Same-source IJK lifecycle259.585s PASS: actual Amlogic hardware, real changing
  HOME-return and user-resume pictures, manual pause preserved,3 exact replays,
  no crash and final teardown;32prefs/power1/3600000 restored. Eight-second
  HDMI capture overlapped HOME and is not sustained-video evidence. Teletext
  initially renders27 updates, then Off/On197.673s fails its45s cue budget
  during a commercial break;32prefs/server CC/power restored. Longer bounded
  observation is underway to distinguish natural caption silence from a
  renderer failure, without relaxing continuity or changing playback code.
  Tablet original remains NOT_WORKING, not a blanket IJK failure.
  Read-only inventory proves Holby82.688s/23,569,848bytes; both cue-budget
  failures reach its commercial break/EOF, so no renderer regression proved.
  Breakfast391.405s/445,884,675bytes is suitable. On same644596ae, Off/On
  resumes68 new updates/20097ms in20s and HDMI shows matching dolphin video
  with readable Teletext. Pause clock holds and native PLAY resumes43s with
  new captions, but test243.129s incorrectly reads Exo-only isPlaying=false
  on unsupported IJK probe. Preserve exported health_basicIsPlaying in MCP
  compact snapshots and use it only when probeSupported=false; missing/false
  still fails, Exo gate unchanged.16 caption/first-frame tests and27 MCP health
  tests PASS. Corrected physical retry follows a pre-checkpoint21.347s ADB
  bootstrap timeout; scoped222 disconnect/reconnect restores same model/keys.
  No APK/runtime/server change for this test-tool correction;32prefs/serverCC/
  power restored after the completed243.129s attempt. Both orders293 unchanged.

| 293 | 2026-10-08 | Proven inadequate82.688s Holby fixture replaced by391.405s Breakfast for affected IJK caption gate. Off/On20s68 new cues/20097ms and independently readable HDMI pass, but pause oracle243.129s falsely used Exo-only isPlaying default. Correct MCP native-playing exposure and guarded oracle;16 caption/first-frame and27 health tests pass. Pre-checkpoint21.347s ADB timeout recovered by exact222 disconnect/reconnect without new key or runtime-command replay. Corrected physical retry next; both orders293 retain dependencies, no APK/Core change or unrelated matrix rerun. |

| 292 | 2026-10-08 | MiniMX guarded install/hash493.945s and independently reviewed IJK original HOME/replay lifecycle259.585s pass;32prefs/power restored. Teletext initial cues work but Off/On197.673s cue timeout falls in commercial silence; longer bounded observation next, no runtime workaround or relaxed continuity. Tablet original remains NOT_WORKING. Both orders292 reviewed, dependencies unchanged; no broader matrix or server mutation. |
| 291 | 2026-10-08 | Latest Surface-build original still FAIL101.939s on actual hardware Exynos/no first frame;15prefs restored. MiniMX backup-only95.867s exceeded fixed90s before mutation; fix temporary transfer budget/rollback hash, retry then affected IJK only. Both orders291 retain final qualification/limitation; no broad matrix or Core change. |

| 290 | 2026-10-08 | IJK Surface fix physically PASS126.416s on tablet clean same-coded MP4: independently changing HOME and user-resume pictures, preserved connection/manual pause,3 replays/no crash/teardown;15prefs/exact power restored. Same-build original UK recheck then affected MiniMX IJK only before closing disposition. Both orders290 advance unfinished gates, no unrelated matrix repetition. |

| 289 | 2026-10-08 | Guard-only clean lifecycle113.123s clock-PASS invalidated by independent blank HOME/user-resume images; initial actual picture positive. Proven missing IJK SurfaceHolder rebind corrected with session/player/holder guards and release-owned observer;644596ae build24s/4 guard/3 TT/11 background/inspection pass, physical recheck next. UK SD caption114.794s fails initial hardware playback/restoration verified. Both orders289 retain focused guard/lifecycle qualification, no original workaround revival or broad matrix. |

| 288 | 2026-10-08 | Native prepare-seek100.306s fails saved-position startup;15prefs/power restored. Record tablet UK IJK hardware NOT_WORKING after bounded best effort; withdraw all unqualified byte/native/buffer workarounds and retire seven owned sources/tests recoverably. Keep proven pending-seek readiness guard and real picture diagnostics;3 focused contracts pass. Both orders288 advance final guard qualification/limitation, not another original option sweep or broad matrix. |

| 287 | 2026-10-08 | Origin controls172.531s/replay picture pass after readiness guard, but normal-resume lifecycle100.728s still fails startup. Test scoped existing native prepare-time seek120bb6b9 before claiming closure; build24s/5 guards/11 background/6 scheduling/inspection pass. Bounded lifecycle captures opt-in.15prefs/power restored, both orders287 targeted. User extends175 restart cutoff19:00 UTC, stock files protected. |

| 286 | 2026-10-08 | Combined original193.024s still fails replay: start/seek0 rejected -3 before prepare, stale119349 bookmark applied afterward. Add evidenced playerReady pending-seek guard and exact completed-tuple pre-start seek ordering;4 contracts/build26s/inspection pass for9c6726b8. Full replay/control proof remains.15prefs restored; both orders286 targeted, no native upgrade/Core/key change. |

| 285 | 2026-10-08 | Tablet fresh prefix+retention fails91.036s with actual Exynos errors despite applied markers;15prefs restored, no reliable correction claimed. Restore/re-test scoped JNI absolute read contract plus established delayed-restore cleanup in harness.10 JVM/3 guards/build38s/inspection pass for86ee20a4. Both orders285 remain focused original controls before lifecycle/captions/MIM; no broader reruns or stock/Core change. |

| 284 | 2026-10-08 | Tablet unblocked at user-provided45219; verify actual SM-P610/API33, restore interrupted15 preferences and exact power7/600000, retire old-endpoint checkpoint recoverably. Guarded narrowed candidate install/control qualification resumes. Both orders284 advance from reconnection/restoration to actual unfinished physical gates; broader matrix unchanged. |

| 283 | 2026-10-08 | Retention-only original still blank; prefix+retention19b27669 shows real original/FF/REW picture without read-reset workaround. Tablet wireless ADB disappears mid-controls; restoration and remaining physical gates pending current port, not falsely passed. Exact stock175 test context already absent. Retire only owned unused read-reset source/test; keep shared buffer and all failure/current comparison evidence. Both orders283 remain targeted tablet first; compile/JVM/backend/diagnostic checks selected, no broad matrix or publication. |

| 282 | 2026-10-08 | Original tablet IJK real-picture positive51.344s after numeric probe-retention correction; empty-flag trial failed before demux. Isolate retention without packet overlay/read resets, then affected controls/lifecycle/captions before closure.15 prefs restored on install/gates. Both orders282 reviewed unchanged; no new matrix, server file change or publication. |

| 281 | 2026-10-08 | IJK original remains blank after proven991-packet protection/41 absolute-read resets and local seek. Matched AVC+AC3 controls render, ruling out AC3 alone; additional caption mux/probe path remains. Source-reviewed native nobuffer discards probed packets; guarded loader-confirmed-static retention candidate175bd3ec tests original next. Both orders281 reviewed unchanged; no original fix, matrix closure or publication claimed. |

| 280 | 2026-10-08 | Actual original991-packet protection proven but original still fails; safe fields now survive MCP whitelist,27 health tests pass. Executable test proves JNI absolute-read mismatch with existing sequential buffer; scoped adapter reset candidate d04b6d64 preserves shared-buffer/growing/other-device behavior.10 JVM/build/inspection, original physical check next. Both orders280 reviewed unchanged; no repeated matrix or full-recording PASS. |

| 279 | 2026-10-08 | TABLET-IJK-001 first prefix candidate fixes the synthetic incomplete-start clip but not original. Bounded read-only original framing proves late PAT/PMT, so two-pass parser validates known AVC PID before revisiting early video, preserves coordinates/nonvideo data and protects original991 packets before byte200032.8 JVM/54 backend/2 passive-diagnostics contracts/build/inspection pass. Candidate5c27e21b physical original/control gate next, not closed. Both orders279 reviewed unchanged. |

| 278 | 2026-10-08 | TABLET-IJK-001 seek-option trial does not fix214.242s and is withdrawn; stock growing-candidate hint prevented conclusive activation. Replacement60ab1bc8 gates at loader's resolved not-growing boundary and detects exact incomplete AVC start before first full SPS/PPS/IDR.6 JVM/54 contracts/build/inspection candidate; physical proof pending, no source-byte offsets/audio/caption/time rewrite or native-library change. Both orders278 reviewed unchanged. |

| 277 | 2026-10-08 | TABLET-IJK-001 comparison isolates incomplete startup packet boundary: clean TS/MP4/absolute-PTS pictures PASS, normalized leading-prefix TS/original FAIL with Exynos errors. Existing native-option candidatec8323282 scoped to completed SM-P610/API33 hardware TS Pull;2 JVM/54 contracts/build/inspection and preserved15-pref install pass. Actual physical correction pending; no matrix closure. Both orders277 reviewed unchanged, IJK fix before remaining owned-stream work. |

| 276 | 2026-10-08 | [x] DEVICE-003 closed with explicit older-hardware limits after optional owned DVD Transcode/Copy/hybrid and stock175 native fallback pass; settings/power/temp fixture restoration complete. Both orders276 remove MiniMX and advance DEVICE-002 IJK/owned investigations without repeated codec matrices. |

- [x] **DEVICE-003 - MiniMX Android6 compatibility and full device matrix.**
  User added2026-10-07. Check ADB192.168.10.222 now in parallel using the
  persistent container identity, explicit serial override and timeout0;
  do not change the active device/server to commission another box. Verify
  actual model/API/ABI/codec inventory and installed package before updates.
  Current user directive: finish DEVICE-003 before returning to DEVICE-002;
  do not test in parallel on a different unverified profile. Preserve all
  data/settings. Review the reported
  differing startup screen and gear-only settings access: distinguish old APK,
  non-TV feature/layout detection, remote focus and actual client defects.
  Implement bounded compatibility/UI corrections where feasible. Gate actual
  supported codec/backends, controls/lifecycle, CC/subtitles/DVD, available
  stock/optional transports and readable UI using appropriate captured evidence.
  Unsupported older-hardware capabilities are explicit limits, not successful
  hardware playback or silent software/transcoding fallback. Do not reopen
  unrelated completed device rows; record results/builds in compact matrix.
  Current revision275: original native/stock rows remain on verified99a47797;
  focused optional-HTTP correction/diagnostics are separate candidates. Codecs/captions/IJK/
  System boundary/containment and stock DVD controls complete. Native smooth
  reverse-8 preview is NOT_WORKING/root cause unproven after withdrawn attempts;
  working normal/timed/chapter/menu/SPU paths retain their passes. Optional232
  setup completed by user2026-10-08; actual Main Menu/SageTV7 verified against
  matching public context. Owned Transcode/CEA control transport181.783s passes,
  fresh running VAAPI/h264_vaapi hardwareDecode=true/hardwareEncode=true verified;
  CC1 screenshot has visible timestamps but one malformed row, so clean display
  is not yet certified. Copy/DVB Off-On20s continuity passes, FF then stalls its
  playlist/404 is now corrected by plugin cleanup; MINIMX-MIM-001 closed.
  Clean2s CEA Transcode200.781s now passes readable CC1 initial/post-seek/Off;
  fresh full-GPU flags and zero orphans pass. Owned legacy TT236.949s readable
  visual closes MINIMX-MIM-002. Optional DVD Transcode195.607s active/full_gpu
  and Copy134.345s active/copy pass32-pref/power restoration; their ff/rew
  command acceptance is not exact seek evidence. Hybrid selector/menu/ff_2/rew_2
  check59232 running. Finish fallback and final settings/power/fixture/artifact
  closure.164 corrected/completed raw files124435274bytes retired recoverably.
  32 current prefs restored
  after each completed group. Compact matrix and ledger preserve results;
  dated readiness history below is not a
  current blocker or instruction to repeat completed gates.
  Readiness PASS: authorized222:5555 MINIMX/AM2 Ugoos, Android6.0.1/API23,
  Amlogic S905/gxbaby, ARM32 only. Existing Dev0.5.100/2101109 remains intact;
  actual persisted identity commissioned privately, timeout0 verified. No TV
  or Leanback features: phone.ServersActivity chosen by existing launcher;
  use_tv_ui_on_tablet is an existing explicit selector, not a missing APK.
  User confirms HDMI USB capture on this box. Bounded startup PTY handshake
  fixes contaminated Android6 diagnostic output;65 ADB and130 MCP tests pass,
  read-only222/51 connections remain clean. At readiness211 matrix had not started.
  Historical pre214 HDMI readiness FAIL: DirectShow/Windows PnP did not enumerate
  the USB capture device (only integrated camera/Logi Capture); user asked
  asynchronously to check its USB connection. Do not claim physical HDMI proof.
  Existing TV-browser choice labels/onResume redirect corrected with12 focused
  tests and40s build, physical verification pending. Read-only codec query
  exposes another Android6 tooling gap: am broadcast rejects newer
  --receiver-foreground CLI switch; replace with equivalent stable intent flag,
  never retry/replay a failed ordered runtime command or treat CLI NPE as an
  app crash. ADB readiness itself remains PASS.
  Stable `-f 0x10000000` preserves the foreground receiver intent without the
  unsupported CLI switch; actual222/API23 and51/API33 codec queries now pass,
 131 MCP tests and49 affected contracts pass. Inventory22 video entries uses
  pre-API29 name classification (9Amlogic hardware-labelled/13Google software),
  not a runtime decoder/playback PASS. Hardware-labelled MPEG-2/AVC/HEVC entries
  are available for actual testing; native IJK software capability is separate.
  CLI connection cleanup also passes: owned shell closes in finally on every
  return/error path; four new tests/all135 MCP tests and real5.636s read-only
  connection pass without an orphan. Shared ADB server/keys/apps untouched.
  Current214: user reconnected capture and said continue; USB Video/Digital
  Audio now enumerate and real five-second FFmpeg capture is readable1080p.
  Start MiniMX now while unresolved tablet IJK/MIM stay separate/open. Guarded
  settings-preserving update/UI verification precedes stock175 playback rows.
  Update/UI PASS: installedB7fd7dd9 independently sha256-checked,27 saved
  preferences preserved/restored. Old dex optimization exceeded the120s MCP
  caller budget; installer completed, no overlapping retry/data reset. Normal
  launch now correct via installed metadata on Android6 (cmd absent); vendor
  pidof's system-wide false positives/header-only ps -A corrected.142 MCP
  tests pass. Existing TV-browser choice returns directly to MainActivity;
  its original false setting restored. Native Media3 stock175 matrix active,
  first six MPEG-2/MPEG-4/AVC rows pass with actual Amlogic decoders. Physical
  AVC fixture visible with nonsilent HDMI audio(-37.2/-6.9dB), but early18s
  MPEG-2 capture caught only launcher/rebuild and is not playback proof.
  Allow older startup budgets; unsupported capabilities are explicit limits,
  not blanket client failure or silent software/transcoding PASS.
  Media3 remaining four transition rows pass209.935s (batchA807.239s), three
  VP8/VP9 rows explicitly hardware-unsupported. Non-blocking inventory helper
  has six behavior/two capture tests;45s first-access threshold for expected
  slow device startup changes only warm-up discard, not A/V/error gates.
  Long MPEG2 controls pass basic/large seeks and pause but STOP->PLAY exposes
  MINIMX-IO-001. Its private27-pref restore initially fails behind the blocked
  UI; isolated Dev force-stop/normal launch then restores all27, snapshots work.
  Preserve unique failure trace until corrected; no server/Core restart.

  MINIMX-IO-001 closes217: candidateB69b4cf0 installed/complete hash independently
  confirmed despite180s SDK install timeout, no overlapping retry. Stock175
  Media3 MPEG2 STOP->PLAY/output recovery128.306s PASS, responsive diagnostics
  and all27 preferences restored. Current non-blocking observer fix leaves
  source/cache/decoder/seek behavior intact, no general SIZE-timeout claim.
  Continue legacy/GSY/IJK/lifecycle/captions/DVD and optional232; other12 codec
  rows stay valid onB7fd rather than rerunning a broad matrix after a getter fix.
  Native legacy445.706s and GSY/Media3466.971s scopes also PASS onB69:
 12 hardware rows/3 explicit software-only VP8/VP9 limits each; all27 prefs
  restored. GSY/legacy also PASS448.341s:12 hardware rows/3 unsupported,
  actual legacy delegate and27 preferences restored. Four native cohorts are
  complete; continue IJK/system, lifecycle/captions/DVD/optional232 without
  repeating completed native codec rows.
  Actual client's identity matches commissioned config; public captions.get
  reports /opt/sagetv/server/STVs/SageTV7/SageTV7.xml on175. Earlier visual
  theme inference "SageMC" is corrected, not a server/STV change. Persist
  stock expectedSTV SageTV7 privately, verify232 independently later.
  Bounded per-device install_timeout_seconds30..900/default180 now propagates
  CLI/MCP to one verified install; MiniMX600, tablet/FireTV180,149 MCP tests
  pass. Outer install caller must allow630 for this600 profile, no auto retry.
  Closure2026-10-08/revision276: available MiniMX rows tested; limitations
  dispositioned honestly. Retained native/stock codecs, controls/lifecycle,
  captions/DVD. Corrected Direct Copy both Exo families/TT/clean CEA Transcode/
  no-orphan gates pass on APK121062d7/plugin232e62bee77. Optional DVD Transcode
  195.607s(full_gpu)/Copy134.345s(copy)/hybrid180.557s passes real active relay,
  ff_2/rew_2 A/V recovery, audio/SPU controls and native menu/owned return.
  Stock175 nativeMPEG2 unavailable_stock_fixed fallback142.159s passes title
  selection/pause/play/large seeks;187.356s pause-on-root caller error corrected,
  not app failure.32 prefs/server CC/power1/3600000 restored, APIs zero sessions.
  Readable2s CEA complements500ms stress; no universal fast-stress visual PASS
  from a partial still. Native reverse-8 remains NOT_WORKING/root cause unproven,
  ineffective changes withdrawn. VP8/VP9 HW and IJK CEA/DVB explicit unsupported.
  Temporary fixture imports removed on175/232; exact SHA-verified generated
  file/empty task directory removed remotely;149977940byte local copy remains
  recoverable under rootdeleteme. Fixture disabled. Compact matrix retains
  provenance; completed/corrected raw retired, minimum reverse evidence retained.
  No Core/stock175 file modification, publication or broad matrix rerun.


| 275 | 2026-10-08 | [x] MINIMX-MIM-002 closed after stock175 readable TT148.187s, owned legacy controls162.469s and readable STV TT236.949s. MIM-DIRECT-004 closes in the owning plugin after unchanged-budget Copy224.062/247.007s, clean2s CEA Transcode200.781s with fresh VAAPI hardware decode+encode, and zero session/process orphans. CC2 is an expected negative for this one-channel608/service1-708 fixture, not a two-channel display PASS.32 prefs/server CC/power restored. Both orders275 advance optional DVD/fallback/closure, preserving native rows. Four-hour175 restart exception recorded with UTC expiry17:07:16; stock files remain protected. |

- [x] **MINIMX-MIM-002 - Legacy Direct HTTP source/Teletext observer.** Child of
  DEVICE-003. Actual legacy Copy121.891s has active_copy/real211 video frames,
  but its snapshot reports empty playbackSource/dataSourceClass: strict ownership
  fails honestly, not a playable-fallback result. Legacy HLS used an unobserved
  default HTTP factory unlike Media3. Add equivalent segment-only Teletext and
  real factory-created datasource observation, clear it at load/release; do not
  change stock Pull/Push, HTTP byte/retry policy, or fake diagnostic ownership.
  Build68s/four observer JVM tests/53 backend source tests pass;1bb354cd installed
  221.635s/hash verified/32 prefs restored. Owned legacy source now identified;
  DVB Off-On20s13 cues/18520ms passes, but208.361s group reproduces shared
  MINIMX-MIM-001 after FF. Finish Teletext/stock smoke after that shared failure.
  Stock175 legacy Pull Teletext smoke148.187s on121062d7 passes wire104events/
  28944bytes, seek/pause and32 prefs/server CC/power restoration. Screenshot
  review passes readable STV rows. Owned TT162.469s also passes real legacy
  HTTP/event225/idle-independent clock/FF7272/REW5263/pause/prefs restoration;
  one post-seek frame has no rendered caption, so bounded visual cycle still
  pending rather than claiming readable owned text. Source/ownership and
  original Copy-seek blocker are corrected; no broad native rerun required.
  Closure2026-10-08: after producer correction, legacy Copy/DVB247.007s
  passes20s Off-On14 cues/FF5937/REW11648/pause/strict actual HTTP ownership.
  Owned Teletext162.469s passes FF7272/REW5263/pause and idle-independent
  wire clock;236.949s bounded visual cycle shows readable STV text 'sightings
  of individuals. It is not necessarily'. No Android-local duplicate overlay.
  Stock175 legacy TT148.187s/readable 'Wide distribution...' also passes.
  All32 prefs/server CC/power1/3600000 restored. Old blank snapshot alone was
  a capture without positive visual proof, not a proven renderer defect;
  invalid21.803s --stv-state argument was configuration-only and restored.
  Source clears observer on load/release and observes only real TS bytes,
  unchanged HTTP retries/clock/defaults; four JVM/54 backend source tests.


| 274 | 2026-10-08 | [x] MINIMX-MIM-001 CLOSED (DEVICE-003): provider unfinished-segment deletion corrected by minimal232 plugine62bee77; exact longer Copy224.062s Media3 and247.007s legacy PASS without softened budgets. Each20s Off-On14 new cues; FF/REW5439/10571 and5937/11648ms, real pause/resume, strict owned HTTP and32 app prefs/server CC/power restore. Post-fix provider lists18/no missing/segment9 present. No client recovery experiment/Core/MIM-native/INI change. Both orders274 remove completed Copy diagnosis; remaining Transcode/legacy TT visual/fallback/no-orphan gates first. |

- [x] **MINIMX-MIM-001 - Owned Copy seek playlist failure.** Child of DEVICE-003.
  Actual232/Media3/99a47797: explicit DVB Copy229.491s fails after FF target57032;
  Off-On20s continuity passes14 new cues/media21030ms, but the representation
  stops updating (PlaylistStuckException), followed by HTTP404. Source is intact
  3,597,455,756 bytes/duration4380.994722s/startPTS69793.775978. Establish whether
  reader seek, producer/session handoff or client replacement is responsible;
  do not attribute it to hardware, change production playback to hide the oracle,
  or count retained old media/fallback as strict ownership PASS. First144.367s
  attempt omitted explicit DVB while STV CC was Off: caller configuration, not
  evidence of this failure. Guard restores32 preferences/server CC. Preserve
  minimal unique corrected-run failure evidence until resolved/dispositioned.
  New2d587433 bounded diagnostics installed226.201s/32 prefs restored;206.068s
  and206.719s repeats fail. Provider observation sees new58469ms session's
  playlist pause about25s at17795ms, then resume26315/34715ms, while provider
  remains ready. This is a real publication gap, not proven Core/decoder fault.
  Latest child can be unopened (unavailable); bound-MediaItem attributionbd77
  proves current binding during202.560s failure. Fresh-source069 experiment
  fails230.514s and is withdrawn. Diagnostic/rollback121062d7 installed219.46s,
  32 prefs restored; installed/built SHA independently match121062d7 and
  original longer Copy recheck33339 fails231.986s/32 prefs restored: actual
  failed segment9 is current-session http_404_media_not_ready, pos18924ms.
  Independent repeat60494 FAIL235.280s/32 prefs+server CC restored;
  witness76039 proves segment9 changes from open/not-deleted to open/(deleted)
  before publication; later playlist lists9 but file is absent. Provider's15s
  unlisted-file cleanup unlinks an unfinished writer segment. No client retry
  can restore its lost bytes. User authorizes necessary plugin fixes/updates
  as a standing rule (stock175 plugins only). Owning MIM-DIRECT-004 candidate
  protects future/referenced segments and empty playlists, keeps old-window
  grace cleanup; stock build/session/HTTP/plugin/caption/launcher tests pass.
  Deploy minimal class overlay232 and rerun affected Copy gates; no Core/MIM
  native/runtime/configuration change or broad matrix.
  Actual failed-exception URI/404 body attribution exposes only closed tags,
  asset/index/code, never raw URL/token/body.14 session JVM/54 contracts/26
  MCP health tests pass; no runtime retry-policy change remains.
  Added34 affected caption authority tests, including real legacy HTTP
  acceptance without accepting Pull. Regenerated/configured120s/2s CEA fixture
  SHA81ddc86d9f390f6a714ee83b0f3b39925c9aeae3700dac8e307517540d2888f7,
  149977940bytes/3595 A53 packets: clean visual complement, not deletion of stress
  evidence. Public import/readable validation remains pending.
  Closure2026-10-08: actual provider unlinks unfinished segment9. Installed
  minimal plugin overlaye62bee77 preserves it, no Core/INI/MIM-native change.
  Original longer Media3 Copy224.062s and legacy247.007s PASS:20s Off-On14
  cues each, FF/REW5439/10571 and5937/11648ms, real pause/resume and strict
  owned HTTP retained.32 app prefs/server CC/power1/3600000 restored each.
  Read-only post-fix provider:18 listed segments, none missing,9 present.
  No runtime source-recreation/retry-limit experiment ships. MIM-DIRECT-004
  retains separate Transcode/no-orphan acceptance; DEVICE-003 remains open.


| 273 | 2026-10-08 | [x] WF-RESTART-001 standing rule:232 restarts authorized,175 always asks; all14 workflow/agent policies and regression updated. User confirms232 idle. MIM-DIRECT-004 minimal overlaye62bee77 activated by named-container restart; only2 class entries differ fromd2fd13c0, original non-jar backup recoverable. ExpectedIP/healthy CoreMCP/caption ready/Directavailable/zero initial sessions verified; Core/stockffmpeg/liveINI hashes unchanged,175 untouched. Original Copy Media3 rerun active. Legacy owned TT162.469s transport/ownership/FF7272/REW5263/pause/prefs32/server CC/power passes; one blank still needs bounded visual follow-up, not a readable PASS.21.803s invalid --stv-state invocation fails before playback, restores32/power, not runtime evidence. Both orders273 reviewed. |

| 272 | 2026-10-08 | [x] WF-POLICY-001 workspace-wide task-fix workflow propagation: identical policy in all14 Vibe projects' AGENTS/WORKFLOW (28 files), root rule and12 regression tests PASS. Necessary plugins fixed/tested/updated without repeat boundary approval;232 Core last resort only after proven client/plugin production gap, optional stock/older-client fallback and affected gates;175 installation PLUGINS ONLY. Stock legacy Teletext visual review passes readable STV text after148.187s transport gate. Plugin correction unit gates pass; controlled232 activation next, recording-idle question pending because existing API unavailable (zero clients verified). Owned legacy TT remains active independent work; do not restart server during it. Both orders272 reviewed; no Core/server payload mutation/publication. |

| 271 | 2026-10-08 | [x] WF-PLUGIN-001 standing user rule persisted in workspace AGENTS, Android AGENTS/WORKFLOW and FFmpeg AGENTS/WORKFLOW;10 workflow tests pass. Necessary proven plugin fixes/tests/test updates are authorized, not repeated cross-repo permission requests;175 Core/server files remain protected, installation limited to plugins. MIM-DIRECT-004 candidate cleanup correction and portable retention tests pass stock build/plugin/session/HTTP/caption/launcher suite. Deploy232/focused Copy next. Stock175 legacy Teletext148.187s transport/seek/pause smoke passes on121062d7,32 prefs/server CC/power1/3600000 restored; visual review pending, owned TT remains open. Both orders271 remove permission dependency and completed stock smoke. |

| 270 | 2026-10-08 | MINIMX-MIM-001 cause PROVEN: installed121062d7 exact hash, original231.986s/independently observed235.280s failures with32 prefs/server CC restored. Read-only210s open-file witness catches current Copy segment9 transition to `(deleted)` before publication; later M3U8 references9 but path is absent, matching actual current-session404 media_not_ready. Provider15s unlisted-file cleanup deletes active unfinished segment. No speculative client retry/fresh-source fix; asked user for other-repo FFmpeg-plugin correction/update232 permission. Both orders270 update this next-action dependency, completed native/stock rows preserved; parent remains open. No test running; manual awake restored captured1/3600000 at permission handoff. Completed helper and irrelevant older copied Pro traces retired recoverably, unique event/provider evidence retained. |

| 269 | 2026-10-08 | [x] PRO-EXIT-20261008 diagnostic request: preserved Pro `.29` logs before relaunch; Wi-Fi disconnect06:08:07CDT aborts Media/GFX sockets, ENETUNREACH immediately defeats reconnect and app-request finishes playback Activity. Process3769 survives, no new Vibe fatal/ANR/native exit;4332ms network interruption, AP cause unknown. No Pro APK/settings/control/source changes, diagnosis only (not recovery-fix closure). MiniMX rollback/exception-attribution121062d7 installer73698 succeeds219.46s/32 prefs restored; ineffective069 fresh-source recovery withdrawn after230.514s FAIL. New diagnostics have14 session JVM/54 backend/34 caption/26 MCP-health tests/build/inspection PASS; original Copy recheck and independent installed hash next. Both orders269 reviewed, dependency/matrix timing unchanged; no broad rerun or publication. |

| 268 | 2026-10-08 | Legacy HTTP observer1bb installed221.635s/32 prefs restored/hash proven. Owned source and DVB Off-On13 cues pass, but208.361s seek repeats MINIMX-MIM-001; separate2d diagnostic206.068/206.719s repeats fail. Provider new58469ms playlist pauses25s at17795ms then resumes26315/34715, still ready. Cause remains unproven; unopened HLS child gives unavailable, so added independent actual-MediaItem attribution (bounded/no raw URL/token). bd77 build12s/strict inspection/13+four JVM/54 contracts/26 MCP health/33 caption tests pass, install active. New generated120s/2s fixture recorded in ignored TOML for clean-display check. Both orders268 move shared failure before remaining legacy Teletext/stock smoke. Completed/configuration-only20 files24,203,456bytes retired recoverably; minimal unresolved evidence retained. No Core/plugin source mutation, publication or broad matrix rerun. |

| 267 | 2026-10-08 | Added MINIMX-MIM-002 after legacy Copy121.891s ownership snapshot failure despite real211 frames/active_copy. Equivalent legacy Direct HTTP/Teletext observer added; four JVM tests/53 backend contracts/build68s PASS, installation/physical correction pending. Media3 narrower Copy143.716s passes FF6638/REW6980/pause/readable DVB; original longer Off-On failure remains unproven, not silently closed. Both orders267 target real observer correction then remaining Copy diagnosis; no broad native rerun. Direct Gradle initially inherited Core JDK11, corrected explicit unified JDK17 and documented the boundary. |

| 266 | 2026-10-08 | Added MINIMX-MIM-001 after corrected Copy229.491s FF playlist stall/404; Off-On20s14 cues/21030ms passed, source intact. First144.367s caller omitted explicit DVB while STVOff, not runtime failure proof. [x] Owned Transcode/CEA control transport181.783s PASS on99a47797/actual232/SageTV7: ownership retained through FF/REW/pause/STVOff-CC1-CC2 cycle; fresh VAAPI/h264_vaapi job1791450842082 hardwareDecode+Encode true/deinterlaceOff. CC1 text visible with malformed row, clean visual display remains open.32 current preferences/server CC restored. Both orders266 advance Copy diagnosis/remaining display/fallback/no-orphans, no repeated native matrix or APK/Core modification. |

| 265 | 2026-10-08 | User completed232 MiniMX wizard and requested uninterrupted continuation. Actual Main Menu/automationReadytrue/public matching-context SageTV7/CCOff verified. Manual awake restarted from captured current settings; strict owned Copy/DVB caption/control gate active with private preference/server-CC restoration. Both orders265 remove completed setup prerequisite, keep ownership/backend/fallback/no-orphans then tablet; no repeated stock/native matrix or new APK. |

| 264 | 2026-10-07 | DEVICE-003 optional232 readiness connects99a with27 prefs restored, actual Configuration Wizard - Choose Language/automationReadyfalse/no playback. Added manual STV setup prerequisite/user asked asynchronously; do not treat API-ready/zero sessions as owned playback/GPU proof or wizard as transport failure. Both orders264 reconcile next unfinished wizard/ownership gates and current user DEVICE-003-before-DEVICE-002 directive. Stock baseline/NOT_WORKING reverse disposition preserved, parent remains open. |

| 263 | 2026-10-07 | [x] MINIMX-DVD-001 investigation disposition (parent DEVICE-003): NOT_WORKING native smooth reverse preview at-8 on AM2/API23, root cause UNPROVEN, not a hardware-unsupported declaration or playback PASS. Original123.328s and4s96.116s stall, async105.254s seek output failure; ineffective changes withdrawn. Rollback61s/three JVM tests reproduce exact99a47797, strict inspection/SDK restore251.622s/installed hash/27 prefs verified. Restored normal ALADDIN119.207s PASS, wall7280/media7262/video166/audio227/ratio0.997527/no drops; real HDMI cropped picture/nonsilent audio-35.37dB.116 affected DVD Python tests/52 backend/81 protocol tests PASS. Working normal/timed-skip/chapter/menu/SPU rows retained; no new runtime workaround. Both orders263 advance232 commissioning/owned/backend gates then tablet. Keep minimal unique unresolved-failure evidence, retire completed rollback/motion raw. |

| 262 | 2026-10-07 | MINIMX-DVD-0014s candidate1be fails reverse96.116s-8 despite input loading/696ms buffered/render733/queued840/no error;27 prefs restored. Existing async experiment105.254s also fails native seek output (render1/audio16), not a usable correction. Both runtime experiments withdrawn;61s rollback/three original JVM tests reproduce exact prior99a47797 APK. Restoring installed APK and normal DVD gate next before NOT_WORKING disposition/root cause unproven. Both orders262 reviewed, no ineffective workaround retained or full codec rerun. |

| 261 | 2026-10-07 | Add MINIMX-DVD-001 for actual123.328s reverse-8 preview stall on API23 AM2/Amlogic MPEG2, despite positive +2..64 output and earlier normal-play recovery. Candidate expands only exact reverse BUFFERING loading cap2->4s via existing callbacks, raw1MiB cap/skip/default/other tuples unchanged.52 backend/81 protocol tests PASS; JVM/build active, physical proof required. Both orders261 prioritize correction before remaining232/tablet; no runtime fix claimed yet. |

| 260 | 2026-10-07 | [x] MINIMX-DVD-TEST-006 (parent DEVICE-003) CLOSED. Ten oracle tests/actual stock175 MiniMX FF/RW/pause67.077s PASS on99a47797/27 prefs restored. FF FLUSH28/settled9607ms/source9588/ratio0.998022/max clock difference1514; RW FLUSH30/11088/source11086/ratio0.999820/max983. Each trims only one initial seek-guess sample; persistent/late drift still fails2000ms bound. Pause0ms source delta/Play A-V recovery. Stock SageTV7 dedicated keys retain timed-skip behavior, no profile edits or production clock/input changes. Both orders260 advance separate public-API decoder scans then232/tablet. |

| 259 | 2026-10-07 | Add MINIMX-DVD-TEST-006 after31.574s timed FF gate rejects initial2827ms seek-clock guess although subsequent samples agree within219ms and actual output advances. Ten oracle tests cover initial convergence, persistent offset, late divergence, frozen clocks and decoded epochs; corrected physical FF/RW/pause gate active. Existing2000ms settled bound retained/no runtime change. Both orders259 reviewed, DVD scan/232/tablet still follow. |

| 258 | 2026-10-07 | [x] MINIMX-DVD-TEST-005 (parent DEVICE-003) CLOSED. Three oracle tests/actual53.773s stock175 MiniMX chapter-index gate PASS on99a47797/27 prefs restored. Short200ms UP/DOWN chapter7->7/cells8->8; held3400ms UP7->10/cells8->11 and DOWN10->7/cells11->14, recovered1x A/V. Explicit public Sagex ordinal reads supplement Core MCP controls with no hidden fallback/server deployment. Initial39.763s counter failure is preserved as historical non-repeat proof; no runtime key change. Both orders258 advance dedicated FF/RW timed-key/decoder scan gates then232. |

| 257 | 2026-10-07 | Add MINIMX-DVD-TEST-005 after held-chapter39.763s decoder-count failure despite large forward jump/recovered output. Stock public chapter read works, three directional/unknown-index oracle tests pass; opt-in authored-ordinal physical witness active. Existing Core MCP remains control authority, explicit Sagex supplementary read only, no hidden fallback/deployment/Core changes. Both orders257 prioritize actual chapter proof then scans/232; tablet next unchanged. |

| 256 | 2026-10-07 | [x] MINIMX-DVD-TEST-004 (parent DEVICE-003) CLOSED. Five oracle tests and actual57.853s cursor gate PASS on99a47797/stock175/27 preferences restored. RIGHT target1319906/decoded anchor error9495ms/FLUSH8->10, LEFT1185601/error2819ms/FLUSH10->12, fresh A/V; Back/Play cancel without seek. Default4000ms unchanged, explicit15000ms matches user's approximate DVD acceptance. Synchronous --capture-cursor run103.950s allowed stock cursor expiration/no fresh flush; screenshot measurements are not playback failure or precise landing PASS. Use independent HDMI without delaying Center on this slow box. Immediate old server echo is diagnostic only, bounded FLUSH/source/A-V remain required. No production changes. Both orders256 advance held chapters/scan then optional232. |

| 255 | 2026-10-07 | [x] DEVICE-003 ALADDIN functional native playback126.237s PASS on99a47797/stock175 with explicit15000ms DVD landing allowance (user accepts approximate positions), target540000/observed544072. Eight-second device-clock window9329ms/media9314/video215/audio292, ratio0.998392/no output drops. HDMI12s shows actual changing picture,360 frames/248 changes above1 mean pixel; not HD200 smoothness/every telecine frame certification. Original2s positioning gate159.831s failed despite active output, not hidden. Add MINIMX-DVD-TEST-004 after premature cursor echo27.356s failure; five tests pass, corrected focused run active.27 preferences restored after completed groups. Both orders255 advance to cursor/remaining remote controls then232; tablet closure policy unchanged. |

| 254 | 2026-10-07 | [x] MINIMX-DVD-TEST-003 (parent DEVICE-003) CLOSED. Corrected packed-selector159.261s and bounded main-title HDMI witness191.317s PASS on99a47797/stock175;27 preferences restored. Requested/applied AC3 wire0xBD81 and enabled SPU0x40 verified. HDMI shows readable ENG DVD SPU/main_feature/CUE016/PTS30.000/chapter2; six one-second audio spectra all dominant440Hz (selected Spanish track), RMS-35.67..-35.02dB. Five selector/hold tests pass. Initial logical1/0 failure was test units, no runtime fix needed; later root capture excluded. Both orders254 advance to ALADDIN motion/remaining remote controls then optional232, not repeated codec rows. |

| 253 | 2026-10-07 | User directs DEVICE-003 completion then prioritized DEVICE-002 fixes. After documented best effort, genuinely uncorrectable tablet rows become NOT_WORKING with reasons, not PASS, and parent closes once all rows are dispositioned. Corrected DVD wire-selector gate159.261s PASS/27 preferences restored; bounded title hold and five selector/hold tests ready, physical SPU/tone next. Both orders253 reviewed, no completed matrix repeated. |

| 252 | 2026-10-07 | Add MINIMX-DVD-TEST-003:239.410s authored controls had A/V recovery for all8 actions, but caller expected logical1/0 instead of actual raw0xBD81/0x40. Source MiniDVDPlayer/Media3/DvdAudioStreamCode verifies units; CLI now accepts hex or prior decimal with explicit wire-ID help,4 tests PASS. Narrow corrected selector gate14819 active; readable SPU/switched audio still require physical proof. Later12s capture was root after finite title, excluded from title proof. Both orders252 prioritize that focused oracle/visual gate then remaining DVD/232, no inferred runtime fix or whole matrix repeat. |

| 251 | 2026-10-07 | [x] DEVICE-003 IJK unsupported CEA boundary93.441s PASS on99a47797: playable generated MPEG2/AC3 with no false legacy-caption negotiation/callback/event225 bytes, visible full-screen generated image,27 prefs/server CC restored. Not CEA rendering or hardware MPEG2 proof; DVB bitmap remains unavailable in original IJK native text API, supported paths already verified through other players. Both orders251 advance to native authored DVD chapters/audio/SPU/pause, ALADDIN/remote controls and optional232; guarded authored controls active. |

| 250 | 2026-10-07 | [x] MINIMX-CAPTION-TEST-003 (parent DEVICE-003) CLOSED:5 oracle tests plus corrected IJK TT187.629s, representative Media3 STV TT119.818s and all actual local DVB pause rows (Media3109.886s, legacy111.073s, GSY-M3107.213s, GSY-legacy109.683s) PASS on99a47797. Each holds state3/clock, PLAY resumes new real bitmap cues, readable cropped output,27 prefs/server CC restored. Replaces only previously ignored local pause claims; original positive codecs/toggle/seek/STV wire evidence retained. Both orders250 advance to IJK unsupported-caption boundary (71367 active), DVD/232. Retire corrected/completed caption raw after compact record. No broad matrix restart or new APK since99a47797. |

| 249 | 2026-10-07 | [x] DEVICE-003 actual local DVB pause: Media3109.886s and legacy111.073s PASS on99a47797, paused state3/clock hold, PLAY/new real bitmap cues, readable cropped images,27 app prefs/server CC restored. These replace only the earlier unexecuted pause claims; original Off/On/seek evidence remains valid. GSY-Media3 then GSY-legacy pause continue39671; MINIMX-CAPTION-TEST-003 stays open. Both orders249 target remaining two GSY pauses, not repeated codec or complete caption rows. |

| 248 | 2026-10-07 | [x] MINIMX-IJK-CC-001 (parent DEVICE-003) CLOSED: guarded discovery/prepare retry on99a47797,3 discovery/52 backend/3 source/31 STV tests/build74s/inspection/install233.829s/prefs preserved; corrected IJK TT187.629s readable local text/Off-On77 cues/FF-REW/actual pause and server CC restore. Representative unchanged Media3 STV TT119.818s readable event225 text/idle-independent clock/no local duplication/27 prefs/server CC restore passes. Prior16.911s ADB setup timeout occurred before checkpoint/runtime controls; wrapper reconnect verified222/AM2 and fresh guard passed, no ordered command replay. MINIMX-CAPTION-TEST-003 still needs four DVB pause rows in39671; both orders248 remove completed IJK fix and smoke. Retire corrected failure/raw after compact record. |

| 247 | 2026-10-07 | [x] DEVICE-003 corrected IJK local TT187.629s PASS on99a47797: page888 normal-menu selection/readable cropped two-line caption, Off/On20s77 updates/media20143ms/natural gap1.769s, FF/REW5s/new TT cues and actual pause-clock hold/PLAY cue resume,27 prefs/server CC restored. RecoveryMs=-1 is unsupported native timing, not measured latency. MINIMX-IJK-CC-001 still waits representative unchanged-extractor smoke before closure. Session76802 runs that Media3 STV TT smoke then four targeted DVB pause gates; both orders247 remove completed IJK functional retry, keep only remaining gates. No complete codec matrix repeated. |

| 246 | 2026-10-07 | Candidate99a47797 build74s/install233.829s/hash match/27 prefs restored/full static245 PASS. IJK128.329s now selects/renders TT58 updates, then fails a generic-overlay Off oracle although native TT is correctly disabled. Add MINIMX-CAPTION-TEST-003: codec-specific Off/seek and execute previously ignored local pause flag;5 new tests PASS. Correct earlier four local DVB pause claims: flag requested but not executed, valid image/Off-On/seek evidence retained. IJK corrected oracle physical active; both orders246 prioritize only affected caption gates, not completed codec rows. |

| 245 | 2026-10-07 | Add MINIMX-IJK-CC-001 (parent DEVICE-003): actual IJK Teletext125.395s discovers page888/raw21504 but remains DISABLE_TRACK8192 (not a CEA slot), no local cues/overlay,27 prefs and server CC restored. IJK lacks extractor onTracksChanged retry. Candidate inventory-only default-no-op Base hook plus IJK UI/session/player/ready guarded retry at discovery and prepare; no getter polling/transport/clock/Core change.3 source tests PASS; build/install/physical pending. Other extractor hooks stay no-op, so affected IJK and focused representative caption/lifecycle gates selected, not completed whole codec matrix. Both orders245 prioritize correction. |

| 244 | 2026-10-07 | [x] DEVICE-003 IJK UK hardware AVC controls191.423s scripted FF/REW/large jumps/pause/STOP-exact rewatch PASS,27 preferences restored. Independent final HDMI shows changing real picture at2/6s and nonsilent audio-35.7/-7.9dB; renderer counters are unavailable, so final capture is not a separate visual witness for every preceding command. IJK Teletext normal-menu local gate runs78985; CEA/DVB unsupported backend boundaries still distinct. Both orders244 target captions/DVD/optional232, not repeated IJK startup/controls. |

| 243 | 2026-10-07 | [x] DEVICE-003 optional System-player76.567s bounded fallback PASS: exactly one android_system_player_error fallback resolves to actual Media3/Amlogic MPEG2, independent full-screen generated HDMI picture/audio-33.6/-7.2dB,27 preferences restored. This is fail-safe fallback proof, not System decoding PASS. IJK UK AVC seek/jump/pause/STOP-restart group now runs session27610. Both orders243 remove completed system scope; remaining IJK/DVD/optional232 continue. |

| 242 | 2026-10-07 | [x] DEVICE-003 GSY/legacy77.923s safety-only PASS: actual truncated AVC safe failure/recovery/no new crash/death, zero positive rows requested,27 app prefs restored. All four extractor-backend malformed rows complete; static missing-PTS plan, H263/AV1/DRM exclusions remain explicitly not physical PASS. Full static source validation PASS at loaded local240; current host task-order check covers workspace mirror242. Both orders242 move to system/IJK/DVD/optional232 only. |

| 241 | 2026-10-07 | [x] DEVICE-003 legacy85.671s and GSY/Media3166.220s safety-only PASS: actual truncated AVC fails/recovers without process death/new crash, zero positive rows repeated,27 preferences restored each. Earlier9.344s CLI rejected invalid gsy-engine=auto before playback, corrected invocation uses supported value; not a runtime failure. Static fault-plan/unsupported/DRM limitations remain. Final GSY/legacy active in session78009; both orders241 remove completed containment paths from next actions. |

| 240 | 2026-10-07 | [x] DEVICE-003 IJK startup/picture scope: generated1080i MPEG2/AC3 starts70.089s with real full-screen advancing burned PTS70.771->74.741 across4s/HDMI audio-32.1 mean/-6.7peak dB, but actual decoder mpeg2video/software, not hardware PASS. UK AVC starts76.189s with actual OMX.amlogic.avc.decoder.awesome/hardware, readable independent HDMI picture and nonsilent audio-33.5/-5.0dB.27 app prefs restored each group; broadcast capture private. All156 MCP unit tests PASS. IJK controls/captions/system/DVD/optional232 and remaining backend containment stay open; both orders240 reviewed, no runtime/Core change. |

| 239 | 2026-10-07 | [x] DEVICE-003 Media3 safety-only74.918s PASS: zero positive rows requested, actual truncated AVC safely fails/recovers without process death/new crash,27 preferences restored. MPEG4 missing-PTS result validates a static injection plan, not physical playback; H263 wire renegotiation, AV1 hardware absence and unavailable authorized DRM asset remain explicit exclusions. Both orders239 move to IJK/system and remaining backend/DVD/optional232 scope; no completed codec repetition. |

| 238 | 2026-10-07 | [x] DEVICE-003 remaining GSY caption rows: Media3 DVB169.713s, legacy Teletext145.908s and legacy DVB167.712s PASS; independently readable cropped captions, FF/REW5s, pause/PLAY, server CC verified restore and27 app preferences restored. All four extractor paths now complete for CEA/Teletext/DVB. Explicit local DVB is not STV CC1/CC2 bitmap proof. Safety-only harness selection adds2 tests (plus6 inventory/2 capture PASS), preserves normal positive selection and runs existing negative scope without repeating completed positive rows; static plans/unsupported assets are not physical PASS. Both orders238 target only remaining containment/IJK/system/DVD/optional232. No new runtime/APK/Core/server change. |

| 237 | 2026-10-07 | [x] DEVICE-003 GSY/Media3 stock175 Teletext145.198s PASS/readable cropped page888 STV text/idle-independent delivery/seeks5s/pause/PLAY/server CC verified restore/27 app prefs. Sequential54575 now GSY/Media3 DVB then legacy TT/DVB. Both orders237 target unfinished rows only, no repeated codec/caption cohorts. Full static source validation PASS; host task-order check covers current workspace revision237. |

| 236 | 2026-10-07 | [x] DEVICE-003 legacy stock175 DVB168.369s PASS: explicit normal-menu local bitmap, Off-On20s11 new nonempty/media19029ms/natural gap5.307s, FF/REW5s/pause/readable cropped bitmap, server CC verified restore/27 app prefs restored. Media3 and legacy caption types complete; four GSY TT/DVB gates run sequentially in process54575/stop on first failure. Both orders236 target unfinished scopes only; not STV CC1/CC2 bitmap proof, no completed codec/caption repetition. |

| 235 | 2026-10-07 | [x] DEVICE-003 legacy stock175 Teletext146.408s PASS: actual page888/STV callback/idle-independent delivery/FF-REW5s/pause/PLAY, independently readable cropped rows/no local duplication, server CC verified restore and27 app prefs restored. Legacy DVB active in process68847. Both orders235 name only unfinished GSY TT/DVB/legacy DVB/backend/transport scopes; no completed row repetition. |

| 234 | 2026-10-07 | [x] DEVICE-003 GSY/legacy stock175 CEA169.713s PASS: standard CC/wire states, FF/REW5s/pause/PLAY, independently readable PTS rows/no local duplication, server CC verified restore and27 app prefs restored. All four typed CEA paths complete. Remaining legacy Teletext then DVB run sequentially; both orders234 target unfinished TT/DVB/backend/transport gates, no repeated completed codecs/CEA. |

| 233 | 2026-10-07 | [x] DEVICE-003 GSY/Media3 stock175 CEA172.258s PASS: Off/CC1/CC2 wire, FF/REW5s/pause/PLAY, independently readable post-seek PTS rows/no local duplication, public server CC verified restore and27 app prefs restored. GSY/legacy CEA active; both orders233 target only unfinished captions/backends/transports, no repeated codec or completed caption rows. Read-only232 API readiness also confirms contract1/state ready/zero active sessions/reservation available; not GPU/transcode/device commissioning proof. |

| 232 | 2026-10-07 | [x] MINIMX-STATE-001 (parent DEVICE-003): Core VideoFrame.setCCState persists LAST_CC_STATE separately from app prefs. Caption gate now captures public server CC before controls, restores/verifies exact state before disconnect on success/failure; restore failure nonzero, no assumed Off/Core/plugin/runtime changes.5 restore/31 authority/38 automation tests plus actual legacy CEA167.113s pass checkpoint/restore/27 app prefs restored. [x] DEVICE-003 legacy CEA: Off/CC1/CC2/Off/CC1/wire, FF/REW5s/pause/PLAY and independently readable post-seek PTS rows/no duplication. Historical server state before earlier first cycle was not captured; cannot claim it recovered. Both orders232 remove completed state child, target GSY CEA and remaining caption/player/transport scope; no completed rows repeated. |

| 231 | 2026-10-07 | [x] DEVICE-003 Media3 native DVB168.448s PASS on stock175 Taskmaster: normal-menu explicit DVB/local bitmap, Off-On20s yields13 nonempty cues/media20032ms/natural gap3.305s, FF/REW5s recovery/pause/readable bitmap,27 app prefs restored. Not an STV CC1/CC2 bitmap assertion. Add MINIMX-STATE-001 after source proof server LAST_CC_STATE persists independently of app prefs; public caption API checkpoint/restore/verifies before disconnect,5 restore/31 authority/38 automation tests pass, legacy CEA physical preservation pending. Historical pre-first-cycle server value unknown; no guessed Off restoration. Both orders231 target that safe test workflow before remaining caption backends; no APK/Core/server patch or completed rows repeated. |

| 230 | 2026-10-07 | [x] DEVICE-003 Media3 stock175 Breakfast Teletext128.859s PASS: real page888/services1/PES475/cues65, idle OSD-independent drain63/media6502ms/wire28, FF/REW5s recovery/pause/PLAY/27 prefs restored. Independently readable cropped Teletext rows in STV and no local duplication; raw extractor candidate CEA tracks are not actual UK services (existing user UI filters unobserved CEA). Both orders230 target Media3 DVB then other caption backends/IJK/system/remaining DVD/optional232/containment. Original broadcast captures stay private, not public release screenshots. |

| 229 | 2026-10-07 | [x] DEVICE-003 Media3 stock175 native CEA callback gate163.958s: Off/CC1/CC2/Off/CC1 state/wire continuity, FF/REW5s recovery, paused clock/PLAY resumed callbacks,27 prefs restored. Independent CC1/post-seek screenshots have readable PTS rows/no duplicate local overlay; CC2 blank on channel1 fixture is not additional-service proof. Initial8.551s invocation rejected incompatible local track-codec/event225 CLI before playback; corrected wire-only command passes, not a runtime fix. Both orders229 target remaining TT/DVB/other backends/IJK/system/DVD controls/optional232. Completed/corrected child raw112files348297499bytes retired recoverably after compact recording; current caption raw remains pending cohort review. |

| 228 | 2026-10-07 | [x] MINIMX-DVD-TEST-002 (parent DEVICE-003): root-menu142.172s pause assertion was not title evidence. Explicit authored-title subject verifies exact public MediaFile65513423/volume, known Play/new non-menu cell before checks;3 subject/38 automation tests pass, normal file behavior unchanged. Actual native title lifecycle134.826s PASS: same connection1, OMX init1/2/3 release0/1/2, HOME A/V, manual pause/explicit PLAY, no PID teardown,27 prefs restored. [x] MINIMX-SURFACE-001: exact AM2/API23/OMX MPEG2 renderer reinitialization now verified on Media3 (202.541s output/pause/replay plus corrected exit), legacy137.393s, GSY/Media3135.395s, GSY/legacy135.355s and native DVD134.826s, plus readable authored menu/title56.930s/cadence0.96716/independent HDMI timestamps/audio. F901 build52s/2 policy JVM/52 backend/3 startup/6 inventory/APK inspection/full validation pass; single install234.467s/hash matches. No source/audio/clock/seek/Core change, other device/codec policy unchanged. Original214.298s video freeze (queued468/rendered386/no error) corrected. Both orders228 remove these completed children, target CC/IJK/system/remaining DVD/optional232/containment. Completed/corrected raw retires after compact recording; no broad codec rerun. |

| 227 | 2026-10-07 | Add MINIMX-DVD-TEST-002 after142.172s native DVD root-menu lifecycle: HOME video/audio return passes, generic manual-pause assertion fails on menu, not title evidence. Explicit verified authored title selection added to existing lifecycle runner through public context/media/remote control, no production/core change;3 subject/38 automation tests pass, physical title retry pending. Both orders227 target that remaining affected Surface acceptance; no codec matrix repetition. |

| 226 | 2026-10-07 | [x] MINIMX-DVD-TEST-001 (parent DEVICE-003): reject looping-menu/startup cadence and preserve exact opaque/scientific-looking/leading-zero uiContextHint. Discover public control context then verify authored volume before keys.1 new/76 ADB tests,4 cadence/3 menu tests pass in configured Python. Actual corrected stock175 root/Languages/root/main cycle56.930s PASS, phases2.794/3.980/2.903/2.539s, visible highlights/main label,27 prefs restored. Actual title cadence5s/device6273ms:6067ms media/6083ms player/182 video/197 audio, ratio0.96716. Independent12s HDMI burn72.673->78.679 over6s and audio-38.2/-7.1dB verifies title, not slow menu. No new APK/Core/server change; Native DVD HOME/return still needed before Surface closure. Both orders226 remove completed harness prerequisite. |

| 225 | 2026-10-07 | Add MINIMX-DVD-TEST-001: authored startup93.007s measures looping menu as title despite CLI skip; reject false slow verdict. Menu-cycle fails on scientific-notation conversion of opaque hex context. Preserve uiContextHint string and discover/verify actual public control context;1 new/76 ADB tests,4 cadence/3 menu tests pass in configured Python, physical retry pending. Both orders225 put corrected DVD subject/context gate before Surface closure; no APK/Core/server change or repeated codec matrix. |

| 224 | 2026-10-07 | [x] DEVICE-003 GSY/legacy affected MPEG2 lifecycle135.355s on F901: actual legacy_exo delegate/Amlogic OMX, same connection1, init1/2/3 release0/1/2, HOME/manual pause/PLAY/teardown,27 prefs restored. Four affected renderer paths now have recovery evidence; both orders224 target authored native DVD Surface/title/menu gate before closing MINIMX-SURFACE-001. No broad codec repetition. |

| 223 | 2026-10-07 | [x] DEVICE-003 GSY/Media3 affected MPEG2 lifecycle135.395s on F901: actual media3 delegate/Amlogic OMX, same connection1, codec init1/2/3 and release0/1/2, HOME/manual pause/PLAY/teardown,27 prefs restored. Both orders223 target remaining GSY/legacy and authored DVD Surface gates; parent MINIMX-SURFACE-001 remains open. No native codec rerun. |

| 222 | 2026-10-07 | [x] MINIMX-EXIT-001 (parent DEVICE-003): Android6 force-stop exposes previous phone task and restarts background process after active playback. Browser-settle-only standalone PASS did not generalize (post-playback177.680s FAIL); withdrawn. Existing MCP shutdown now sends HOME once, observes bounded stable background then one stop, no exit/stop replay or APK/server/runtime change.6 revised tests and actual stock175 legacy MPEG2 lifecycle137.393s PASS: same connection1, video init1/2/3 and release0/1/2, Home/manual pause/explicit Play, stable_background/noPID/stoppedtrue/no pending termination,27 prefs restored. Surface child still needs GSY and DVD; both orders222 remove completed exit from next-action wording. Corrected exit raw can retire after compact recording; unique Surface failure remains live. |

| 221 | 2026-10-07 | Add MINIMX-EXIT-001 after F901 Media3 group202.541s passes HOME A/V/manual pause/replay but Android6 queues phone launcher after one force-stop. Existing MCP exit now observes bounded stable browser before stop, no replay;6 regression/all155 MCP tests and standalone actual teardown pass, post-playback repeat pending. MINIMX-SURFACE-001 candidate installed234.467s, hash matches/27 prefs restored, renderer reinit1->2 then3 with same connection; other backend/whole lifecycle gates remain open. Both orders221 put exit verification before remaining scope; no unrelated codec rerun. |

| 220 | 2026-10-07 | Add MINIMX-SURFACE-001 after Media3 stock175 lifecycle214.298s: audio resumes but MPEG2 video stops after Surface replacement, no crash;27 prefs restored. Fullscreen labelled MPEG2 HDMI picture independently verified before HOME, capture audio-37.0/-7.2dB. Exact AM2/API23/MPEG2 renderer replacement candidate added with narrow boundary tests; physical correction pending. Read-only ro.product.device verifies AM2;gxbaby is board, not Build.DEVICE. Both orders220 put this targeted fix before remaining MiniMX gates, no broad codec rerun. |

| 219 | 2026-10-07 | [x] DEVICE-003 GSY/legacy native scope448.341s:12 hardware rows and3 explicitly unsupported VP8/VP9 rows, actual legacy delegate, B69 and27 preferences restored. Four native cohorts now complete; both orders219 move to IJK/system/lifecycle/captions/DVD/optional232, not another codec rerun. Short clean EOF remains distinct from sustained fullscreen/HDR display proof. Media3 lifecycle gate started on long generated MPEG2/AC3/CEA fixture. |

| 218 | 2026-10-07 | [x] DEVICE-003 native legacy445.706s and GSY/Media3466.971s:12 hardware rows and3 explicit unsupported VP8/VP9 rows each, B69,27 prefs restored. GSY/legacy active; both orders218 name remaining cohorts, no repeated completed ones. [x] Installer budget workflow: finite per-device30..900/default180, MiniMX600 selected through Config/CLI/server/verified SDK helper;149 MCP tests pass, no retry/reset or changed active aliases. Actual client identity matches commissioning; public captions.get reports stock175 SageTV7.xml, correcting earlier visual SageMC inference. ExpectedSTV persisted privately;232 must be verified independently. |

| 217 | 2026-10-07 | [x] MINIMX-IO-001 (parent DEVICE-003): volatile ARM32 counters/read-only monitor-free getters correct the proven main-thread diagnostic lock behind loader SIZE I/O.2 new blocked-monitor/publication plus13 existing Pull JVM tests,53s build/APK inspection pass. InstalledB69b4cf0 hash/complete status verified after180s SDK caller timeout, no overlapping retry/reset. Actual stock175 Media3 MPEG2 STOP->PLAY/output recovery128.306s PASS; diagnostics responsive and all27 prefs restored. No source bytes/cache/decoder/seek change or general SIZE-timeout claim. Both orders217 remove completed fix from next-action wording; remaining legacy/GSY/IJK/lifecycle/caption/DVD/optional232 scopes continue.12 earlier codec rows remain valid, no blanket rerun. |

| 216 | 2026-10-07 | [x] DEVICE-003 native Media3 codec scope:12 hardware rows pass,3 VP8/VP9 rows explicitly unsupported,27 prefs restored in both guarded batches807.239/209.935s. Hardware inventory skip has6 behavior/2 capture tests; unknown/malformed inventories still run real gate. New MINIMX-IO-001 after long MPEG2 STOP->PLAY: ANR trace proves main debug snapshot blocked on synchronized retained-source counter while loader waits for SIZE. Volatile non-blocking counter candidate passes2 regression/13 existing Pull JVM tests,53s build/inspection; physical correction pending. Old private27 prefs restored after isolated Dev stop/launch. Both orders216 target this fix before remaining matrix, no broad codec rerun. Tablet read-only IJK review adds matched1080 bitstream/remux test and native-build gap; workingTS nakedCSD prevents unsupported causal claim. |

| 215 | 2026-10-07 | [x] DEVICE-003 guarded update/startup UI: installedB7fd7dd9 hash matches,27 prefs preserved/restored; TV-browser choice applies immediately on Settings return. Android6 missing cmd/implicit resolution and defective pidof/header-only ps diagnosed and corrected in MCP tooling;142 tests plus actual launch/status pass. Install exceeded caller120s while dex optimization completed; inspect hash/no duplicate install, document210s caller budget. First six native Media3 MPEG2/MPEG4/AVC rows pass; actual AVC HDMI picture/audio reviewed, early MPEG2 launcher-only capture excluded. Both orders215 reviewed, older limits explicit. Tablet IJK/MIM still open; add primary-source Annex-B CSD hypothesis, not an unproven runtime fix. |

| 214 | 2026-10-07 | [x] DEVICE-003 HDMI readiness: user reconnects USB capture and requests continue; Windows enumerates USB Video/Digital Audio, FFmpeg five-second recording9,277,646bytes succeeds and independently reviewed1920x1080 MiniMX server browser. Both orders214 move currently connected MiniMX first; tablet IJK/owned Transcode remain open, its completed rows are not repeated. Guarded MiniMX update/UI/full stock-first matrix begins; no matrix PASS claimed. |

| 213 | 2026-10-07 | [x] DEVICE-003 CLI diagnostic cleanup gate: finally closes only each invocation's AdbClient across success, early return and exceptions. Four new focused tests/all135 MCP tests pass; real MiniMX read-only connection5.636s leaves no orphan shell. Three earlier exact-target abandoned shells closed individually without shared ADB/key/app changes. Both orders213 reviewed; tablet IJK/owned Transcode and MiniMX full matrix/physical USB readiness remain open, ordering unchanged. |

| 212 | 2026-10-07 | [x] DEVICE-003 Android6 diagnostic-control gate: replace new Am --receiver-foreground option with equivalent stable -f0x10000000, no SDK probe/replay; actual MiniMX/API23 and Samsung/API33 capability queries pass.131 MCP tests/49 affected contracts pass.22 MiniMX video entries are name-classified inventory, not playback. TV-browser settings-return correction builds40s/12 focused tests; physical UI pending. Host DirectShow/PnP has no USB HDMI capture; user asynchronously asked to connect it, camera/Logi Capture not substitutes. Reviewed both orders212 with explicit physical-capture prerequisite, no completed matrix rerun. Tablet validated56603387 installed/stream-hashed and its actual saved power7/600000 restored; IJK queue experiment fully withdrawn/open. |

| 211 | 2026-10-07 | [x] DEVICE-003 readiness gate: actual authorized MINIMX/AM2 Android6.0.1/API23 ARM32, existing Dev app/identity preserved, HDMI capture confirmed, no TV/Leanback features explains phone browser. New-shell PTY handshake corrects echoed/redrawn diagnostics without runtime replay;65 ADB/130 MCP tests plus read-only222/51 physical connections pass. Full MiniMX matrix remains queued after current tablet work. TABLET-IJK-001 sync candidate's first-frame/control positives are invalid as visual PASS: two settled captures remain blank, actual Exynos decoder confirmed by bounded MediaInfo; withdraw queueing exception/test rather than ship an unproven fix. Both orders211 remove the completed readiness prerequisite, preserve remaining open fixes. |

| 210 | 2026-10-07 | User adds DEVICE-003 MiniMX Android6.x/.222. Read-only ADB/model/features/package readiness delegated in parallel now; full matrix/startup/gear-access investigation queued after current tablet work. Both suggested orders210 preserve the dependency and stable existing IDs. No app install/settings/server change on MiniMX is authorized by this readiness phase. |

| 209 | 2026-10-07 | [x] TABLET-DVD-001 - Safe missing native DVD decoder, child DEVICE-002. Explicit Native uses each backend's policy-filtered MPEG-2 selector before player creation; known-empty produces bounded feedback/stock EOS with no audio renderer. Auto/Hybrid wait for actual unsupported MPEG-2 track discovery, preserving Core MiniDVDPlayer's empty native OPENURL before first transformed title payload (verified source lines1230/1804/1837). Initial da25 guard wrongly rejected that transition; corrected6b71b3fc passes6 policy JVM/3 source/81 DVD contracts,64s compile/inspection. Stock175 Native safe refusal37.277s has no playing audio/crash; prior explicit-native Media3/legacy-request37-39s both resolve through commissioned Media3 DVD engine, not separate legacy physical proof. Ordinary AVC pause/STOP-rewatch76.115s on da25 and current6b71 actual A/V throughout layout gate pass. Optional232 transformed DVD93.543s renders Exynos AVC/readable authored title, near-real-time ratio0.999422 with device-clock cadence, chapter+/chapter-/pause/play recovery. No stock native MPEG-2/menu/SPU or strict Direct ownership claim. [x] DEVICE-002 posture/touch layout91.196s: all four requested rotation values retain declared landscape2000x1200, real A/V, normal900ms touch opens menu, all four right-icon column pairs align and Back retains output; original two rotation settings and15 app prefs restored.4 layout-oracle tests pass; initial /dev/tty hierarchy probe was a tooling failure, corrected unique device-temp dump is removed in finally. Completed codec63 raw files/29,112,623 bytes retired recoverably after compact recording. Both orders209 advance to IJK and full owned-support isolation, no broad matrix restart. |

| 208 | 2026-10-07 | Add TABLET-DVD-001 after valid stock175 native DVD starts audio without any MPEG-2 video decoder. Optional232 transformed main feature70.498s passes actual Exynos AVC and independent fixture-label review; native absence must fail safely, not claim successful playback. Both orders208 prioritize the narrow unsupported-DVD correction and its affected positive/negative gates; no broad codec matrix repeat. |

| 207 | 2026-10-07 | [x] TABLET-CC-001 - Caption source authority and owned Copy continuity, child of DEVICE-002. C56c631a native CEA preference suppresses duplicate source-tap delivery while retaining stripped-output fallback; exact malformed708 unchecked offset signature becomes a checked subtitle-only error through each stock TextRenderer. Encoded-only isolation76.150s proved the source choice; rejected side-only725 trial75.024s and pre-guard ABE48.188s are not successful builds. Four signature/six adapter JVM, three authority/52 backend contracts, compile/inspection pass. Stock175 native DVB88.579s and232 CEA Media394.269s, legacy110.676s, GSY/Media3100.535s, GSY/legacy104.999s pass CC states/seeks/pause with independently readable output. Strict owned Copy20s Off/On104.151s passes with10 new nonempty cues,19.136s media progress, natural gap5.189s, readable DVB and FF/REW recovery; earlier5s failure was an inadequate observation interval, not a persistent freeze. Fifteen preferences restored. Compact evidence artifacts/results/DEVICE-002/matrix.json; no server-producer repair, full-GPU or physical speaker claim. Both orders207 remove this completed child and proceed to native/optional DVD capability gates, not another broad matrix. |

| 206 | 2026-10-07 | [x] TABLET-CC-001 CEA correction sub-gate: native-source preference plus narrow checked-error containment, C56c631a, stock175 native DVB88.579s and all four232 CEA paths pass with independently readable snapshots, CC states/seeks/pause;4 signature/6 adapter JVM,3 authority/52 backend contracts/inspection pass. Copy20s repeat remains, so parent not closed. Verified tablet232 STV SageTV7.xml. Completed audio8 raw reports/17,077 bytes retired recoverably after compact result recording. Both orders206 replace completed CEA prerequisite with next Copy continuity gate, no unrelated matrix rerun. |

| 205 | 2026-10-07 | [x] DEVICE-002 decoded audio track1/0 switching passes on725 with hardware AVC/decoded PCM/offset0: Media357.795s, legacy52.952s, GSY/Media358.402s, GSY/legacy53.473s;15 preferences restored, no speaker-audibility claim. Native-source CEA preference compiled but new physical startup exposes exact unchecked Cea708 packet-offset failure, not a fatal app crash. Add caption-only checked-error adapters using existing stock TextRenderer recovery, pinned Media3/legacy APIs;4 signature JVM/60s compile pass, adapter/physical checks pending. Both orders205 reviewed; caption correction remains first, completed audio leaves next-action wording. |

| 204 | 2026-10-07 | [x] TABLET-CC-001 source isolation: side-channel OFF encoded CEA passes76.150s and independently readable PTS rows. Withdraw failed side-preference; new candidate prefers actual native CEA evidence through existing MiniPlayerPlugin, leaving source-tap fallback for stripped output and bounding pending queues.2 authority/38 automation source tests pass; build and affected physical proof pending. Native decoded-audio four-backend batch running. Both orders204 reviewed; only affected caption branches rerun, no repeated codec/device matrix. |

| 203 | 2026-10-07 | [x] TABLET-MIM-001 safe ordinary Fixed boundary on stock175:105.145s actual H.264/Exynos, explicit unsupported reason, seeks/jumps/pause/STOP-rewatch,15 settings restored; full owned support remains open. [x] DEVICE-002 native GSY/Media3 Teletext94.872s and GSY/legacy DVB87.817s independently readable. Add TABLET-CC-001 after232 CEA wire-only88.305s exposes visible overlapping text with two callback sources. Side-channel-only trial725 still has malformed pre-seek text/FF audio-recovery failure; encoded-callback isolation next. Owned Copy short continuity row remains open,20s repeat next. Both orders203 prioritize caption correction; no native-codec/device matrix restart. |

| 202 | 2026-10-07 | TABLET-MIM-001: fresh-session replacement also fails to restore playback, so withdraw both source-capability and reconnect experiments. Add conservative pre-negotiation native fallback guard for opted-in Transcode; retain native capability inventory and Copy/off, expose reason and user notice. Stock175 currently has no MIM HTTP API, but ordinary Fixed produces actual Exynos H.264; do not claim a Direct-only fault PASS there. Add fault precondition and explicit ordinary-Fixed oracle;53 source/MCP contracts plus5 policy/12 session JVM are selected affected validation,91s build before notice. Current proof and remaining tablet gates come next; full owned MPEG-2-less Transcode needs optional stock-plugin recovery, remains open. Both orders202 reviewed, no broad matrix restart. |

| 201 | 2026-10-07 | TABLET-MIM-001 progress: optional MPEG-2 source acceptance now starts owned H.264 and readable CEA on232, but a later restart502 keeps the full gate open. A real Direct-only fault proves socket reconnect retains unsupported source capabilities; add pre-first-frame unsupported-video detection in both Exo paths/GSY delegates and use existing fresh-session handoff for this case.5 policy/13 session JVM,60 MCP ADB and6 lifecycle contracts pass;76s build and APK inspection pass before full-session adjustment. Update both order stamps201; dependency order unchanged, no unrelated matrix rerun or server Core mutation. |

| Revision | Date | Change |
|---|---|---|
| 200 | 2026-10-07 | [x] TABLET-IJK-001 diagnostic sub-gate: new first-frame oracle correctly rejects blank UK AVC and accepts independent visible progressive AVC MP4/TS on actual Exynos hardware. Probe-packet-retention runtime experiment does not fix it, fully reverted; native bug remains open. [x] DEVICE-002 four typed backend controls, additional Media3 visual HEVC/VPx and visible Legacy/GSY captions pass.232 owned Copy121.551s passes strict ownership/DVB/seeks/pause/STOP; zero jobs/sessions after teardown. Add TABLET-MIM-001: Transcode ready but missing native MPEG-2 declaration makes Core choose Push, no MIM job/video. Target optional source-capability/fallback correction before remaining tablet gates; both orders200 reflect dependency, no unrelated native/device rerun. |
| 199 | 2026-10-07 | Add TABLET-IJK-001 under DEVICE-002 after settled IJK screenshot/8s recording proves blank video and actual Exynos codec errors while audio/source clock advances. Prior IJK clock-only lifecycle/control verdicts are not complete video PASS; preserve failure raw. Add debug-only first-frame snapshot/negative startup-recovery oracle, compare progressive AVC controls before any runtime fix. Four typed-output backend hardware/lifecycle rows remain valid; both orders199 targeted IJK investigation before remaining tablet matrix, no repeated other devices or Core/SW switch. |
| 198 | 2026-10-07 | DEVICE-002 progress: current67e07f95 installed stream-hash matches55019483bytes; all40 available hardware rows pass across four extractor/delegate paths. [x] Stock175 HOME/return, Surface recreation, user-pause preservation, exact replay and teardown pass independently on Media3, Legacy, IJK and both GSY delegates;15 current preferences restored each. IJK controls pass but unsupported health probe/one ambiguous capture do not prove its hardware/picture. Legacy/GSY codec burned labels reviewed; EOF cards/previews not full-screen certification. Both orders198 keep remaining visual/caption/DVD/owned gates first without repeating completed other devices. Parent DEVICE-002 remains open. |
| 197 | 2026-10-07 | [x] **TOUCH-001 - Tablet touch long-press/navigation rows** closes: absent single-finger default NAV_OSD only; explicit/custom/NONE, multi-finger, remote, IDs/actions and notouch columns preserved. Final67e07f95 builds/inspection pass;4 resolver+8 focus JVM,2 touch+18 remote+4 all-layout contracts pass. Actual finger hold opens175/232 main-menu panel; final175 Media3 Pull hardware AVC/decoded AC3 renders aligned four-column rows, Audio/Video/CC taps and dismissal work. Seek/pause gate46.813s passes,14 settings restored. [x] DEVICE-002 commissioning sub-gate: guarded candidate install, installed381 hash baseline, user175/232 wizards, actual generated identity privately persisted,14 prefs/power7+2147483647 checkpoints, actual2000x1200 touch/layout inventory. Compact TOUCH result records software-visual limits; completed raw retired recoverably. DEVICE-002 codec/media/lifecycle/caption/DVD/owned matrix remains active on67; no broad other-device rerun, Core/STV/key migration or release. Both orders197 remove completed touch prerequisite; tablet hardware rows begin. |
| 196 | 2026-10-07 | User adds two right-bottom icon-row alignment to active **TOUCH-001**. Four-column touch/shared grids remove the empty leading bottom cell; IDs/actions and already-aligned notouch columns remain. Regression covers all three resources. First default-only3278 candidate actual touch opens NAV on175/232 and stock175 hardware AVC/decoded AC3;14 settings retained. Rebuild final combined candidate before closing touch task/starting broad tablet matrix. Both orders196 same dependency order, no other-device matrix invalidation. |
| 195 | 2026-10-07 | User completed both175/232 normal wizards. Actual SM-P610 generated identity persisted privately,14 preferences checkpointed. Add **TOUCH-001** under DEVICE-002: long finger hold fails to open client panel because unset touch mapping defaults to STV OPTIONS, while explicit NAV_OSD renders correctly. Implement only absent-default correction; explicit/custom/NONE, multi-finger and remote mappings preserved, no migration/Core/STV change. Both orders195 targeted touch correction before full new tablet matrix. No new physical fix or playback PASS until candidate tested. |
| 194 | 2026-10-07 | User starts **DEVICE-002** and explicitly requests full Tab S6 Lite device matrix without HDMI. Stock175 first, current guarded APK then manual first-run; ADB screenshots/recordings with actual render/decoder/server state provide visual software evidence, not physical speaker/HDMI A-V certification. Optional232 owned/GPU rows follow native baseline. Added stable acceptance sub-gates without reopening completed MATRIX-003/004 or other devices. Both orders194 keep tablet first; no settings wipe, Core patch, release or playback PASS yet. |
| 193 | 2026-10-07 | [x] **DVD-003 - SageMC FF/RW timed-skip timeline** (split from DVD-002/revision143, resumed191) closes on current381ae608 stock175/non-Pro25. Preserved113 preferences and SageMC timed-skip profile. Actual remote FF/RW, independent public skip API, decoded source/server clocks and visible elapsed label pass; pause holds0ms and resumes A/V. STOP/exact-path ALADDIN rewatch161.181s passes, target3195000/actual3180393 (approximate accepted), cadence0.999477x/video459/audio298. Rewatch repeat58.322s passes FF1.000487x/max474ms and RW1.000383x/max642ms, HDMI settled54:30..34/54:32..41 then normal hide. Historical bb2793 freeze root cause remains unproven; do not claim a new runtime fix or restore reverted64-to1024 experiment. Eight oracle/22 MCP/eight wrapper tests pass; malformed invocation failures corrected, not player failures. Compact report artifacts/results/DVD-003/timed-skip.json; completed current raw retired recoverably, unique historical mixed evidence retained. DEVICE-002 readiness passes actual SM-P610/Android13/API33/.51:42491 after persistent-key pairing; no tablet APK/media/install. Both orders193 remove DVD-003, tablet next; no full matrix/Core/STV/key changes or publication. |
| 192 | 2026-10-07 | Added **DEVICE-002** for user Tab S6 Lite .51 after active DVD-003; ADB readiness only in parallel, no tablet media/install/profile changes yet. Persist ignored alias with model/API explicitly unverified and no invented client ID. First lower-level serial override through native wrapper incorrectly selected .25, so do not count that as .51 connection evidence; retry proper alias and inspect forwarding before claiming success. User switched HDMI to non-Pro. Current381 settled clocks and visible standalone label advance; strict timed-key proof underway, no new runtime clock fix claimed. Both orders192 put tablet after DVD-003; completed matrices retained. |
| 191 | 2026-10-07 | User resumes **DVD-003** and requests completion. Preserve non-Pro SageMC Default DVD FF/REW timed skips; correlate settled source clock, server time and visible label on stock175 before a bounded client correction. Current HDMI is Pro; existing public Skip API can isolate the same production seek boundary without changing its key profile. Earlier failed64-to1024 history experiment remains reverted. Both orders191 put this targeted task first; completed MATRIX-003/004 evidence is not globally reopened, rerun only rows a proven change affects. No code/Core/plugin/settings change yet. |
| 190 | 2026-10-07 | [x] **MATRIX-004 - Final cross-device evidence synchronization** complete: compatibility/diagnostics/changelog/handoff and compact per-device reports reconcile exact measured/carry-forward builds, guarded settings restoration, actual232 GPU execution and175 CPU/no usable hardware-transcoding constraint. Source manifest regenerated/checked1563 files; task-order/workspace mirror and four focused order/artifact workflow tests pass, whitespace clean. Pro/non-Pro installed candidate/canonical381 hashes agree (non-Pro device streamed hash verified); normal and native scan/menu gates, corrected oracle limits and unproven original rejection/automation causes remain explicit.195 raw/helper files/164572567bytes retire recoverably plus prior0d canonical; final inspection and unique open failure evidence remain, no deletion. Both orders190 remove completed matrix IDs; conditional ONN/tablet work or approved publication next. No commit/release/server/keys/settings reset. |
| 189 | 2026-10-07 | [x] **MATRIX-003 - Cross-device affected matrix** complete under the user's pre-publication exceptions (Shield/v1/Pro), not a new full historical matrix on one APK. Pro381ae608 completes stock175 CEA/Teletext/local DVB, scoped MPEG-2 HOME/manual-pause recovery, authored menus/ALADDIN cadence/audio/chapters and corrected FF/RW256x/release/PLAY/TS. Exact9min scan54.901s and normal70.112s/menu27.578s pass. Strict232 Copy73.020s/Transcode115.834s/visible CEA/real VAAPI decode+encode and controlled409 retained-seek guard29.307s pass on preceding shared-path candidate; scan-only PES change does not touch HLS success. API25 shared extractor isolation66.048s passes public ±2..64 rates and release A/V; keep intentionally selected SageMC timed skips, not a256x physical-key PASS. Corrected oracle waits for new output after cell-counter reset;18 remote/222 selected Python+MCP tests/build/JVM/inspection/structure pass. Retain completed Non-Pro revision152, Shield155 and ONN v1169 evidence, per-row APK provenance and functional DVD-002 acceptance (not exact landing/HD200 parity). Restore Pro15/non-Pro113 preferences and Pro power3/600000; borrow non-Pro's manual keep-awake owner. Apps stopped,232 owners0. Canonical381 promoted with old0d recoverable;194 owned raw files/164568930bytes retire recoverably, final inspection/compact reports retained. Original server-rejection and automation-timeout causes remain unproven, unique evidence kept; no Core/plugin/resource changes.175 CPU/no hardware transcoding documented and actual windows measured. Both orders189 reviewed: MATRIX-004 sync next, then approved publication/conditional work; no commit/release. |
| 188 | 2026-10-07 | [x] Candidate381ae608 installed preserving15 preferences;10 trick-mode JVM/81 DVD source/build/inspection pass. Scan-only muted-audio PES exclusion passes full46.492s and identical9min repeat54.901s with FF/RW256x, release A/V, PLAY cancel and TS separation. Repeated EMPTY probes show0ms ahead versus prior6.020s stall; concurrent88.890s CPU11.982%mean/69.051%peak of one core, throttle0/no transcode jobs. User-confirmed175 CPU/no usable hardware transcoding remains documented and is not automatic native-Push fault attribution. Normal ALADDIN/menu/audio and shared affected DVD scan follow-up remain. Both orders188 reviewed; parent open, no commit/release/server/resource changes. |
| 187 | 2026-10-07 | Drain-field retry PASS49.317s both256x, but returning via public Seek to543200/approx9min reproduces RW64 stall FAIL60.028s. Full probes show EMPTY flag256, epoch bytes18898944==read bytes, free scan capacity1048576 and video277/input261 fixed while declared buffered tail jumps1079→6020ms then ages down. Concurrent90s server context11.710% mean/34.684%peak of one core, throttling0/no transcode processes; CPU-only video encoding is not this observed wait. Media3 pinned1.11.0 source confirms EOF duration includes disabled-track timestamps. Hypothesis: muted scan AC-3/PES queues extend that tail; experiment skips only scan audio before PTS/queue while preserving SPU and ordinary audio. New source regression red-before,81 DVD source tests green; focused JVM/build active. Do not claim correction/release until identical9min scan and normal/menu/audio gates pass. Both orders187; unchanged other-device evidence remains. |
| 186 | 2026-10-07 | Stock175 controlled ALADDIN retry PASS80.249s, approximate543093 for540000; default adaptive storage gates retained,15 preferences/power restored. Instrumented scan FAIL42.234s: FF reaches256, RW128 output303/input311 freezes until release then normal A/V. Overlapping180s container context36.052% mean of one core,263.984%2s peak, throttling0 and no ffmpeg/MIM/transcoder processes; no server-video-transcoding cause. Does not exclude host contention or assign root cause. Found MCP compact filter dropped already-computed dvdEpochPushedBytes/dvdDecoderBufferedAheadMs; restored only those existing fields, new regression red-before/21 bridge tests green. Expanded bounded scan samples with byte/clock/reply fields, no added runtime instrumentation/APK change. Drain-probe retry+90s CPU context active;31 caption authority tests pass with correct MCP config/PYTHONPATH. Both orders186; parent remains open for scan. |
| 185 | 2026-10-07 | [x] Normal public90000 seek after controlled409 rejection passes at91535ms with active_copy/HTTP and advancing video94/audio74, no error; exit releases owner. Final5f419983 Transcode PASS115.834s: FF2969/REW3092ms/pause, strict active HTTP startup+settled, packets810/wire1638 and HDMI readable40.5/41/41.5 over42.142s, audio mean-21.8/peak-7.1.15 preferences/power restored. Build12 JVM/52 backend Python/APK inspection and reviewed source structure pass. Stock175 ALADDIN controlled retry now active with concurrent bounded180s CPU/process/throttle context; scan remains next. Both orders185; no whole matrix rerun, no release/Core/resource change. |
| 184 | 2026-10-07 | [x] Controlled real HTTP409 Copy-slot rejection PASS29.307s on5f419983: after normal public60000 seek,3 disposable Copy slots force direct_session_limit. Rejected150000 backend request keeps old epoch67014→69796ms over2999ms (progress2782), video423→603/audio245→339, actual HTTP409 diagnostic and no decoder error. All3 gate-owned tokens teardown200; Android owner not touched.15 preferences/power restored. Normal90000 retry/recovery active, then final Transcode and stock175 scan. This proves the rejected-owned-seek correction, not the original intermittent server rejection cause. Both orders184. |
| 183 | 2026-10-07 | [x] Diagnostic343de9 candidate strict232 Transcode rerun PASS133.964s, FF1219/REW4692ms/pause, active HTTP at startup+settled, packets628/wire1576 and HDMI readable29/29.5/30 over30.464 video with non-silent audio; real VAAPI decode+encode verified separately. Copy PASS73.020s through per-control/final ownership and sustained output. These passing retries do not identify earlier intermittent rejection. Reviewed actual client bug: failed Direct replacement fell through into ordinary absolute local seek of old HLS epoch. New5f419983 candidate consumes owned failed seek, retains actual clock/stream and reports failure; stock paths unchanged.52 backend Python/new red-before source contract,12 MIM JVM/build/APK inspection pass. Installed15-pref update; initial restore RPC timed out, subsequent guarded roundtrip confirmed15 preserved/restored. Controlled real HTTP409 Copy-slot gate active at nonzero source epoch, then final positive rows. Stock175 cold-start automation timed out123.391s after its warm-up cleanup; no client crash/CPU attribution. Subsequent59.734s idle resource probe5.159% of one core/no throttling/no transcode processes is not measurement of earlier failure window. Both orders reviewed183; DVD scan remains open. |
| 182 | 2026-10-07 | [x] Added safe client MIM restart rejection diagnostics: numeric HTTP status plus closed known error codes, no arbitrary response/token/URL leakage; retention/seek logic unchanged.12 focused JVM tests/build/APK inspection/51 backend Python checks pass; new test fails before implementation. Candidate343de9f966569fddbb1b6a938ebdaa0649ef8540cc5ff182e6218b51ef98a8b0 installed preserving15 preferences. Repeated strict232 Transcode active. Independent server start/39000/31000 restart probe all200 in2.297/2.797/2.828s, all3 owned tokens torn down; this does not resolve intermittent client failure. Keep unique failure evidence and investigate safe numeric reason. Both orders reviewed182; no server/Core change or full matrix rerun. |
| 181 | 2026-10-07 | Separate Pro232 wizard complete, SageMC Dynamic Menu by nielm visibly verified; no remaining setup block. Current preferences now15 (user changes retained), all restored with power3/600000 after each gate. Transcode136.230s: real HTTP/VAAPI hardware decode+encode, visible CEA, FF3216/REW1855ms/pause and wire1514, but settled state restart_failed_session_retained_IOException; strict row correctly FAIL, prior stream A/V is not seek success. Isolated server start/restart probe active to identify response before client fix. User confirms175 CPU-constrained/no hardware transcoding; document in diagnostics/environment and require actual transport/jobs/resource evidence before attributing native DVD stalls. Read-only Docker inspection finds no explicit CPU quota/cpuset on either server;175 /dev/dri mapping is not proof of usable driver acceleration. Native Push/Pull are not server video transcoding. Both orders reviewed181; Copy/scan still pending. |
| 180 | 2026-10-06 | First Pro232 Transcode attempt32.409s stopped before Watch: new generated identity opens Configuration Wizard - Choose Language on this server. User must finish this separate STV wizard; normal232 connection is now displayed, no test input during manual setup. Corrected earlier advice that175 setup alone sufficed. Pro scan harness now records full last bounded probe, decoder/byte/drain/UI fields and collects failure diagnostics before cleanup PLAY; actual playerClass field corrected. New source contract fails before/passes after,17 remote tests pass. No APK/Core/plugin behavior change, no claim scan64 fixed. Parent MATRIX-003 remains open for strict232 Copy/Transcode and scan investigation; both orders reviewed180. |
| 179 | 2026-10-06 | [x] Pro509c ALADDIN stock175 PASS97.727s: approximate543189ms for540000 request,0.999508x over10157ms, video579/audio318,18 dropped/5 skipped frames/6 release gaps/13 nonpositive releases recorded; pause/PLAY and actual HDMI picture/audio pass, not HD200 parity. Held chapters PASS56.260s. Scan taps/reverse/ramp/PLAY/TS separation settled rerun PASS59.715s at both256x, but earlier31.650s hold stalled at64 and immediate24.009s retry missed2x acknowledgement. Keep those failures open; do not claim a runtime fix from retry alone. Strict232 Transcode active, Copy and scan investigation remain.9 preferences/power restored; both orders reviewed179. |
| 178 | 2026-10-06 | [x] Pro509c authored native DVD startup PASS69.277s and normal remote root/Languages/root/main menu cycle PASS27.169s on stock175; phase budgets2.794/1.333/1.152/3.242s, fresh cell A/V verified, HDMI shows actual Languages menu/yellow highlight.9 preferences/power restored. ALADDIN approximate9-minute/cadence/pause gate active, then controls and strict232 HTTP. Both orders reviewed178. |
| 177 | 2026-10-06 | [x] Pro509c UK stock175 rows pass: Media3 Teletext131.195s, full STV cycle/FF1019ms/REW2060ms/pause, wire491 and readable HDMI; GSY Media3 local DVB93.065s, Off/On with3 new nonempty cues/4501ms/2.014s natural gap, FF1021/REW1545ms and visible bitmap. Discovered DVB row2 selected normally; UK declared CEA formats are not payload proof.9 preferences/power restored. Authored DVD startup active, ALADDIN/menu/owned HTTP next; both orders reviewed177. |
| 176 | 2026-10-06 | [x] Pro509c stock175 GSY legacy/GDX fast CEA PASS114.125s: Off/CC1/CC2/Off/CC1, FF1017/REW1333ms, pause/PLAY and final wire1860. HDMI shows actual picture50.150s with readable48.5/49/49.5 roll-up captions; transport alone is not visual proof or exact-sync certification.9 preferences/power restored. UK Teletext active, followed by DVB/native DVD/strict owned HTTP; both orders reviewed176. |
| 175 | 2026-10-06 | [x] Pro509c Media3 MPEG-2 lifecycle PASS77.430s: same connection/A-V return, user PAUSE across HOME preserved, explicit PLAY and teardown,9 prefs/power restored. Both Exo renderer hooks now physically verified on affected Pro codec; passing AVC remains unmodified. GSY legacy/GDX fast CEA final row active with HDMI, then UK/native DVD/owned HTTP. Earlier v1/older-API policy truth unchanged, retain their completed evidence rather than repeat whole matrices. Both orders reviewed175. |
| 174 | 2026-10-06 | [x] Corrected Pro MPEG-2 HOME freeze on509c01ad: exact legacy stock175 rerun PASS79.957s, same connection1, background video317/init1/release1 then foreground488/init2/release1 and audio312; user pause retained through second HOME, explicit PLAY and clean teardown. Candidate build/policy JVM/139 Python/APK inspection pass;9 prefs/power restored. Media3 MPEG-2 lifecycle active to verify second renderer, then remaining captions/DVD/HTTP. Canonical still0d until final affected evidence; existing v1 tuple/other-API behavior unchanged, no matrix restart. Both orders reviewed174. |
| 173 | 2026-10-06 | ONN Pro legacy MPEG-2 HOME fails108.374s: hardware c2.amlogic.mpeg2.decoder video222/queued173 fixed, audio1631/head2494080 advancing, valid shown1920x1080 Surface, no error/reconnect, decoderinit1/release0. Preserve032929 failure and report. Add only independently observed SNA/API34/MPEG-2 tuple to supported Surface replacement policy in both Exo renderers/native DVD inheritance; Pro AVC stays normal (passing172), v1 policy unchanged. Regression explicitly covers SNA MPEG-2 positive/AVC negative and other APIs negative; candidate509c01ad build/policy JUnit/139 affected Python/APK inspection pass; guarded install restores9 preferences and exact MPEG-2 rerun is active, no physical fix claimed.9 prefs/power restored; both orders reviewed173, no server/keys/Core changes. |
| 172 | 2026-10-06 | [x] ONN Pro stock175 GSY legacy AVC lifecycle PASS85.437s: same connection, advancing video/audio, manual PAUSE across HOME with no automatic PLAY, explicit PLAY, exact rewatch and teardown. Actual Exo2 delegate/c2.amlogic.avc.decoder, decoder init1/release0 and foreground outputs322; SNA successfully switches its Surface without v1 workaround.9 prefs/power restored. Direct legacy MPEG-2 HOME control active, then affected captions/DVD/owned HTTP. Both orders reviewed172; no source change justified. |
| 171 | 2026-10-06 | [x] ONN Pro0d55918 stock175 Media3 fast CEA PASS114.439s: CC cycle, FF1278/REW1316ms, pause/PLAY and wire1793, no local duplicate. HDMI confirms actual picture46.046s and readable44.5/45/45.5 captions (normal stress/roll-up, no exact A/V claim). Paired initial Main Menu route proved175 setup;9 private prefs and original globalstayOn3/systemtimeout600000 restored per run. GSY legacy UK AVC HOME/manual-pause/replay/teardown active; no Pro client fix inferred from v1 brand/API similarity. Both orders reviewed171; parent remains open. |
| 170 | 2026-10-06 | User supersedes ONN Pro deferral and requests MATRIX-003 completion now plus client fixes for failed rows. .50/SNA/API34 authorized, timeout0 verified, guarded exact0d55918 Dev fresh install/normal launch; user completes175 wizard and switches HDMI. Paired SDK/USB Main Menu capture confirms route/idle175 connection, actual generated client4b:52:46:51:4c:48 saved in ignored alias (no invented DEV identity). First Media3 stock175 CEA row active; preserve newly commissioned prefs/power and follow affected DVD/UK/GSY/lifecycle/owned HTTP scope. Completed v1 raw184 files/138745103 bytes plus old9404 canonical retire recoverably; compact results/inspection/Pro prep and current0d remain, no deletion/other device changes. Both orders reviewed/reordered170 to put remaining Pro rows first before release, not repeat complete devices. |
| 169 | 2026-10-06 | [x] Completed current ONN non-Pro/v1 MATRIX-003 affected sub-matrix, not parent: final0d55918, both AVC/MPEG-2 HOME corrections, visible CEA/DVB, Teletext/keys retained, native DVD/menu/cadence,232 Transcode CC with real VAAPI decode/encode, and strict Copy73.260s. Copy first FF/REW probes were transiently unhealthy; bounded sustained recovery plus active_copy/MIM_DIRECT/HTTP after each control/final state pass, no runtime speculation or false zero-latency claim.139 focused Python, policy JUnit, build/APK inspection/structure pass;58 typed settings roundtrip/power restored, app stopped/Home,232 session counts0. Raw completed/corrected evidence retires recoverably, compact report retained. Separately user requested ONN Pro .50 ADB: saved alias onn-pro, authorized after retry/approval, actual onn/SNA/API34, timeout0 twice verified, no installed Vibe package or playback mutation. Keep Pro physical rows after publication. Both orders reviewed/reordered169: remove completed v1 prerequisites and put residual MATRIX-003 after approved source/APK refresh, before MATRIX-004. |
| 168 | 2026-10-06 | [x] ONN232 Media3 Direct Transcode PASS117.549s: active owned HTTP at startup/after controls, side-channel packets774/wire1412, CC cycling, FF3497/REW2890ms and pause; HDMI real video36.403 with readable35/35.5 captions, nonsilent audio(-26.3/-7.4dB). MIM0.4.9 active job independently reports vaapi/h264_vaapi hardwareDecode/Encode true, deinterlaceOff. Copy68.114s passed A/V with transient first FF probe failure, owned HTTP recovered; server lastJob copy/copy with both hardware flagsfalse,0 jobs after exit. Do not rely on old startup-only strict session check: reuse existing ownership predicate after each control and final settled state; regression fails before/passes after,139 affected tests pass. Copy-only strict rerun active, no APK/runtime change or whole matrix rerun. Both orders reviewed168. |
| 167 | 2026-10-06 | [x] Final0d55918 ONN native DVD refresh passes stock175: authored startup75.162s; normal remote root/Languages/root/main cycle26.107s (phase2.807/1.339/1.285/2.768s), HDMI visibly confirms authored menu/highlight. ALADDIN107.604s accepts approximate543291ms for540000 request, cadence1.000789x over device10133ms, video591/audio317 advancing,0 drops/14 video skips/1 release gap/12 nonpositive releases recorded, pause/PLAY/STOP teardown pass. Do not claim exact DVD landing or frame-perfect HD200 parity.58 prefs/power restored. Only232 Transcode/Copy and final docs/cleanup remain; both orders reviewed167. |
| 166 | 2026-10-06 | [x] Final0d55918 ONN GSY/Media3 DVB retry PASS93.849s: normal explicit local DVB inventory/service, Off/On continuity (+2 nonempty cues,5023ms progress,4.308s natural cue gap), FF1015/REW1281ms and visible video/yellow bitmaps on HDMI with AC-3 decoded PCM audio(-27.1dB mean/-7.7 peak). Original Android HOME-interrupted pre-Watch attempt remains failed, input origin unproven. Media3 MPEG-2 lifecycle PASS80.595s, same connection, A/V recovery and user-pause persistence/teardown.58 prefs/power restored; native DVD and optional232 Copy/Transcode remain, both orders reviewed166. |
| 165 | 2026-10-06 | [x] ONN0d55918 stock175 GSY legacy/GDX fast CEA passes107.470s: Off/CC1/CC2/Off/CC1, FF1018ms/REW1307ms, pause/PLAY, final wire/cue continuity and58-pref restore. Six-second HDMI proves actual test video and readable PTS40.5/41.0 over video41.909s (not a claim of frame-exact sync). First GSY/Media3 DVB failed before Watch because an actual Android HOME key arrived21:38:14 and lifecycle closed normally; no player existed, input origin unproven, keep evidence and repeat exact row rather than patch runtime. Retry/HDMI active. Both orders reviewed165; DVD/owned HTTP remain. |
| 164 | 2026-10-06 | [x] Corrected ONN MPEG-2 HOME stall with0d55918: exact legacy Exo stock175 gate passes83.821s, same connection1, release1/init2 and video224→409 after foreground, audio182→293, manual pause persists, explicit PLAY and crash-free teardown. Restore58 prefs and0/900000 power values. AVC8e13 correction is unchanged; no HEVC/device generalization. Focused GSY legacy fast CEA/HDMI is active, then normal DVB/DVD/owned HTTP. Both suggested orders reviewed164; parent still pending ONN Pro after publication. |
| 163 | 2026-10-06 | ONN legacy MPEG-2 HOME gate on8e13 fails independently:212 video outputs/121 queued, no player error, valid surface, both video AND audio stalled (not AVC's audio-only continuation); audio171 and clock162061ms remain fixed while20s buffered. Extend supported replacement exception only to observed c2.amlogic.mpeg2.decoder on same sti6140d360/API34.0d55918 build/policy JUnit/100 focused contracts pass;58-pref guarded install and MPEG-2 physical recheck active. AVC8e13 passing path unchanged; HEVC/other devices remain upstream policy. Both orders reviewed163, no false MPEG-2 PASS. |
| 162 | 2026-10-06 | [x] Corrected ONN AVC HOME/return video stall:8e13 passes exact previously failing GSY legacy and direct Media3 lifecycle rows on stock175 (88.442/87.704s), same connection, advancing hardware video/audio, manual pause retained with no automatic PLAY, explicit PLAY, exact-path replay and crash-free teardown; all58 settings/power restored. GSY video releases once in background and initializes second decoder on foreground (200 to362 output buffers); audio retained. Attachment candidate failure remains historical, not relabelled. MPEG-2 unaffected control, visible GSY captions/DVB, DVD smoke and owned232 HTTP remain before ONN sub-matrix closure. Both orders reviewed162; no lower-API full retest or server patch. |
| 161 | 2026-10-06 | ONN HOME/return failure reproduced with both GSY legacy Exo and Media3; attachment-lifetime7e did not prevent invalid background Surface or video stall and is removed. Candidate8e13b226 uses each player's supported codecNeedsSetOutputSurfaceWorkaround hook, scoped only to verified sti6140d360/API34/c2.amlogic.avc.decoder, retaining upstream workarounds, selectors/adapter/fallback, extensions, streams and audio/seek clocks; native DVD inherits without changing its existing recovery. Build, pure-policy JUnit and100 affected background/backend/caption/DVD source tests pass; guarded update restores58 preferences. Original failure recheck active, no physical fix claimed. Both orders reviewed161; other devices/codecs unchanged. |
| 160 | 2026-10-06 | ONN UK Teletext and explicit local DVB cue/control rows pass; original GSY legacy-Exo HOME/return fails with video stopped at210 outputs/337 queued while audio reaches1699, valid shown surface, no player error/reconnect/session loss. Preserve failure. Shared PlayerSurfaceView now has API34+ attachment lifetime (official Android/Media3 custom-SurfaceView guidance), nested guarded API helper used by all3 constructors, unchanged API23-33 behavior and background/decoder/seek/audio policy. Source regression failed before and12 background/51 backend checks pass after;7e966a84 build/inspection and guarded install preserve58 prefs. Candidate lifecycle retest active, not a proven fix yet. Both orders reviewed160; only affected API34 rows need refresh, not completed lower-API devices. |
| 159 | 2026-10-06 | [x] Completed ONN current9404 stock175 initial affected rows: Media3 fast CEA/CC cycle/seek/pause with readable HDMI captions/audio; legacy Exo/GDX CEA/control transport and hardware c2.amlogic.mpeg2.decoder; authored DVD root/Languages/root/main A/V; ALADDIN approximate9min landing, pause/resume and1.000726x device-clock cadence over15s with0 dropped/21 skipped video outputs and2 release gaps recorded, not hidden. Settled USB HDMI verifies actual visible/audible GDX DVD despite SDK screencap omitting video. Dedicated tap rates2/4/2/1, held FF/RW256x/release/PLAY cancel and TS separation pass; short Up/Down do not change chapter, held gestures each advance3 cells and restore1x. All58 preferences/power restored. Remaining UK/GSY/lifecycle/232 HTTP work stays active; both orders reviewed159 with completed prerequisites removed. No new runtime/Core/plugin changes justified so far. |
| 158 | 2026-10-06 | [x] ONN non-Pro/v1 .141 authorized and identity verified as sti6140d360/Android14/API34, DEV005; adb_allowed_connection_time=0 and matching USB HDMI launcher verified. Guarded9404 update succeeded over actual0.5.91. Old debug receiver rejected settings_checkpoint as unsupported_op, not a playback failure; all58 XML preference entries privately hashed/read before and after install-r were byte-identical, then new checkpoint/restore passed58. Original app was stopped/Home. No clear/uninstall/new keys/other device or server change. Physical rows active; both orders reviewed158 with blocked prerequisite removed, matrix timing unchanged. |
| 157 | 2026-10-06 | ONN connection-only retries used the same saved keys and disconnected only .141. Before debug toggle it remained unauthorized; afterward .141:5555 repeatedly returned Connection refused and adb mdns services found no advertised endpoint. No approval dialog can be requested through a closed port. Await verified current IP and network/wireless-debug setting/port; no reset, new keys, install or playback mutation. Both orders reviewed157; dependencies/order unchanged, ONN current-APK gate remains first. |
| 156 | 2026-10-06 | Added user-requested latest-APK ONN non-Pro/v1 affected rows to existing MATRIX-003 before publication. Historical September13 ONN passes are not current9404 APK evidence, and Fire TV non-Pro is a different device. dev.cmd connect via onn-v1/stock-compatibility reached192.168.10.141 but returned device unauthorized while reading adb_allowed_connection_time; persistent container keys are preserved, no ADB reset/install/player mutation. Await on-device authorization and verified HDMI route. Both suggested orders reviewed/reordered156 to put this scoped work first; ONN Pro remains pending after publication and previous Shield/Fire TV results are not reopened. |
| 155 | 2026-10-06 | [x] Completed Shield **MATRIX-003 affected rows**, not its independently pending ONN Pro parent. GSY/Media3 owned Transcode now passes twice after the harness reuses the lifecycle stable-idle gate before exact-path Watch and observes the single PAUSE request's completion. Both runs verify owned HTTP at startup and after FF/REW/pause, readable captions and no crash; USB HDMI confirms18.585s video with17.5/18s settled caption rows and non-silent audio. Four isolated producer restarts returned200. Historical retained-session/startup-fallback attempts are recorded separately; no unsupported claim that every I/O failure is fixed, and no new runtime/Core/plugin change beyond the verified shared HTTP opt-in.30 caption/51 backend tests, debug build/inspection and project validation pass; all44 preferences/power restored. User chose ONN Pro pending after publication. Both orders reviewed/reordered155, removing finished Shield prerequisites; raw completed/corrected artifacts retire recoverably after compact evidence. |
| 154 | 2026-10-06 | [x] Completed Shield stock175 affected DVD/menu/cadence/audio, CEA, UK Teletext/DVB, GSY-legacy seek/HOME/manual-pause and updated legacy-Exo CEA rows, restoring all44 preferences and temporary power settings. Shared Android9+ HTTP opt-in fixes the API30 legacy-Fixed fallback: direct Media3/232 now proves owned HTTP, active/readable CEA, seeks/pause and VAAPI decode/encode. Merged9404 APK inspection/build and29 caption/51 backend tests pass; no Core/STV/plugin change. Keep authored-loop cadence and wrong DVB-row assertions as invalid measurements, not decoder failures. GSY/Media3 Direct follow-up remains open for a retained-session restart error and separate Pull fallback; no whole Shield/parent PASS yet. User explicitly chose ONN Pro pending, after publication. Both orders reviewed at154 and completed prerequisites removed from next-action wording. |
| 153 | 2026-10-06 | [x] Shield Tube .68 ADB authorized and USB HDMI capture matched its launcher. Existing Dev0.5.91 updated to inspected38ef APK preserving settings; DEV004 identity and per-command aliases retained. User explicitly authorizes Shield MATRIX-003 affected rows before publication; tests in progress, not PASS from install alone. Both orders reviewed/reordered at153; previous Non-Pro evidence stays complete and ONN Pro remains independently gated. |
| 152 | 2026-10-06 | [x] MATRIX-003 Non-Pro affected caption correction complete. Media3/legacy Exo use a session-owned 33 ms active caption clock instead of the 500 ms timeline tick. Fixed/MIM has one ordered presentation worker independent of its unchanged 250 ms HTTP polling budget; a slow-HTTP regression failed before that separation and passes afterward. Stale generation/bridge responses are rejected, pause holds the real clock, teardown cancels timers. 13 cadence/bridge plus 7 Fixed Java tests and 74 affected Python checks pass; build/APK inspection pass. Candidate38efadaac011562ac9791037ad4a36721d9383cb8463d434f94a3ad05183f5aa installed preserving settings. Stock175 Media3/legacy Pull and232 Media3 Pull/Off-CC1-CC2-Off-CC1, Direct Transcode, GSY legacy/GDX Pull and GSY Media3 Direct show readable 500 ms captions after FF/REW; pause/resume and crash probes pass. Screenshot-free HDMI startup shows video19.520/22.522/25.526s with newest complete captions19/22/25s, and post-seek38.372s with stable37/37.5s rows; no debug logging. Android screencap stalls can give an apparent lead, not a production clock correction. Gray moving rectangles match the source testsrc2 frame and are not caption corruption. Server MIM0.4.9 VAAPI decode/encode remains verified. No Core/STV/plugin/runtime preference change, release, or unrelated matrix rerun. Raw corrected evidence retired recoverably; compact result retained. Parent remains open only for other-device post-publication rows; both execution orders reviewed/reordered at152. |
| 151 | 2026-10-06 | User requested correction of the500ms CEA failure. GDX reproduces it too, ruling out an OpenGL-only fault. Found raw CEA drain shared the500ms timeline tick, batching RU/CR/PAC/text instead of extender-style real-time delivery. Added a dedicated session-owned caption clock to Media3 and legacy Exo, inherited by matching GSY delegates;33ms only during playing/active caption transport,500ms while idle/paused, canceled with progress updates and identity/token guarded. Timeline/growing guard, seeking, decoder and audio clocks unchanged; no Core/plugin patch. Candidate4e1a5a76 builds,11 Java cadence/bridge and22 Python contracts pass, APK inspection passes, settings-preserving Non-Pro install succeeds. Focused physical stock175/232 caption gates in progress; fast visual row remains open until proof. Both orders reviewed at151; no full matrix/publication. |
| 150 | 2026-10-06 | [x] MATRIX-003 focused .232 caption isolation: verified installed modified Sage.jar dc6891c8 and MIM0.4.9 VAAPI/h264_vaapi hardware decode/encode using stored Unraid credentials and SageTVTranscoder launcher. Fresh matched120s fixtures differ only in cue interval:2s displays readable STV CEA on Pull and Direct Transcode before/after FF/REW;500ms Pull repeats empty/gray regions despite event225. Fast tracing-on shows text; same Off/On cycle tracing-off does not, so selection/rearming alone is not the cause and debug logging is not a fix. Generator sends14 field1 pairs per16-character line at29.97fps (~467ms);500ms stress allows almost no settled display, alongside Core300ms roll-up animation. Timing-sensitive roll-up/render failure is isolated, exact faulty component remains unproven; fast stress row stays open. Normal visual controls and GPU sub-gates complete; no runtime patch/Core/STV/plugin change/release or whole MATRIX closure. Every guarded run restored113 preferences; temporary import/files retired, unique open-failure evidence preserved. Both orders reviewed at150 with completed comparisons removed; other devices remain post-publication. |
| 149 | 2026-10-06 | [x] MATRIX-003 Non-Pro affected sub-gates: stock175 Media3/Pull MPEG-2/AC-3 seek/pause/STOP-rewatch and visibly readable CEA/event225 after both seeks pass;232 verified MIM-owned Copy controls and native generated-DVD root/Languages/root/main cycle pass. Every guarded run restored113 preferences; existing manual keep-awake borrowed.232 Transcode wire delivery resumes after seeks, but no captions are visible; ordinary232 Pull reproduces that visual failure, so do not blame Transcode alone or close the caption row. The Copy callback assertion was a wrong contract expectation; local in-band CEA is visibly present, no STV-rendered Copy PASS. Server Transcode GPU execution remains unverified without the status helper's absent SSH identity. Retain open caption evidence; retire only completed-gate raw files. Parent MATRIX-003 stays open, other devices post-publication, DVD-002 closed under revised functional acceptance and DVD-003 still deferred. Both orders reviewed at149 with completed sub-gates removed from next-action wording; no runtime code, Core/STV/plugin change or publication. |
| 148 | 2026-10-06 | [x] Closed DVD-002 - Android ALADDIN DVD playback/cadence and navigation under the user's explicit revised acceptance: DVD need not land on the exact spot; working playback and skipping are sufficient. Real-time source/device-clock progress1.00083x, generated native menu/title cycles, actual audio selection, pause/resume, STOP/exact rewatch, TS adjustment/commit/cancel, dedicated FF/RW tap/hold/release and held chapter controls pass. Optional bounded decoder recovery passes its synthetic retained-sample gate. Stock forward seek was about11s late; accepted as approximate, not changed into a precision PASS. Matched59.94fps HD200 presentation parity remains uncertified and is no longer a functional closure gate under this acceptance. DVD-003 timed-skip timeline remains deferred unchanged. Candidate9c27f55e preserves settings;134 affected Python/MCP tests, build/APK inspection/project validation pass. Began MATRIX-003 planning for affected Non-Pro .25 rows on stock175/232; other devices still await publication. Removed completed DVD-002 from both execution orders, reviewed at148. No Core/plugin/settings reset or release. |
| 147 | 2026-10-06 | [x] DVD-002 optional native retained-sample codec recovery physical sub-gate passed on stock .175/non-Pro: debug output withholding, exactly two initializations/one release, video99->389/audio100->249, FLUSH5 unchanged during post-recovery verification, no error; fault disarmed. [x] Final candidate normal menu/title cycles3, actual English/Spanish/English audio selection, main-title pause/resume and ALADDIN STOP/exact rewatch pass. Final source/device clock ratio1.00083x with638 video/414 audio and no new drops/gaps. Candidate9c27f55e installed preserving settings; APK inspection and114 affected Python contracts pass. The recovery checkbox can restore original Media3 rendering, queueing/decoding/clock stay unchanged, no Core/STV/plugin changes. Parent DVD-002 stays open for proven stock-server forward precision scope and matched HD200 presentation criteria; DVD-003 deferred unchanged and MATRIX-003 not started. Both orders reviewed at147; do not redo completed decoder/context gates. |
| 146 | 2026-10-06 | Reverted the unproven stable-Surface experiment and restored prior queueing. [x] Controlled native decoder cycles pass three times with async and three with restored sync, using existing stock MCP DVD APIs; no causality claim or default change. [x] Default sync Fire TV-key cycles pass three times, and natural title end/root/title restart advances A/V. [x] Debug first-input/output metadata probe passes three further key cycles; it records no payload and runs only in debug APKs. Added default-on Native DVD decoder recovery setting: disable/position-reset guard plus at most one locally queued-sample codec restart for the observed queued-input/no-decoder-output case, never for a held output, empty/slow input or another codec family. Keeps source/Surface/A/V clock and queueing/hardware policy; no server seek. Candidate `9c27f55e072d9aa7e0a188ed62714cba78405f5d49af2f5ada165dce88ab077d` builds/installs preserving settings. Deterministic debug-only local output-withholding fault is under physical validation; stock Sage API cannot control Android codec callbacks, so only the existing local debug receiver was extended, no Core/private event/GFX/socket fault. Both orders reviewed at146; DVD-002 and MATRIX-003 remain open for recovery proof, precision scope and matched presentation evidence. |
| 145 | 2026-10-06 | [x] SageMC embedded-preview/MyTVPopup input gate passes: 452x254 preview, ordinary RIGHT/DOWN focus, advancing video, no TS. A final 5cbf root/submenu/main smoke passed (video252->557/audio149->310), but a later reopen stalled at eight inputs/zero output with 12.4s buffered; playback thread idle, no native flush block. Keep DVD-002 open; earlier three-cycle evidence is limited, not universal closure. Stable-Surface experiment `bcabc9199ea5c89488d00e3ebb12d10e1358b111e9d0d9257d1abc49f566a2bd` builds, passes three policy tests/five contracts and APK inspection; physical cycle initially delayed then recovered, but the stronger bounded fresh-cell gate failed on Languages. Continue packet/decoder attribution rather than calling a setting or accepted key PASS. Added a bounded existing-control authored-cycle harness; both task orders reviewed at145. Retired27 corrected lifecycle/context raw files recoverably after retaining compact results; preserved new failure and unique precision/mixed evidence. No Core/STV/plugin or saved-preference change, no matrix start/publication. |
| 144 | 2026-10-06 | [x] DVD-002 native codec lifecycle sub-gate: release before affected MediaTek MPEG-2 disable and keyframe position reset; three authored root/submenu/root/main cycles pass with advancing A/V. Final APK `5cbf804e7f2f34d5e57a10f721c533c015538c24122773a7744283b346443bbc` removes an unused manual recovery experiment and retains the supported lifecycle hooks. [x] Stock .175 STOP/exact-path restart and SageMC fullscreen popup arrows pass. [x] Stock STV .232 Wide OSD Options and embedded-preview arrows pass; Back, not an assumed Full Screen Off effect, visibly establishes preview. 107 affected Python contracts pass, including four retained-intent cursor tests. Forward TS precision stays FAIL: requested 698170ms, server STC destination 709108ms, decoded anchor about 709166ms; stock VM sector interpolation, not client clock fabrication. Reverse TS and Back/Play cancellation pass. Keep DVD-002 open for scope/deferral, SageMC preview and matched presentation evidence; DVD-003 deferred unchanged and MATRIX-003 not started. Both orders reviewed at 144. Compact result `artifacts/results/DVD-002/native-codec-lifecycle.json`; settings/Core/STV/plugins preserved. |
| 143 | 2026-10-06 | Split the user-deferred timed-skip timeline investigation into unchecked DVD-003; DVD-002 remains open for its other physical criteria. User authorized affected Non-Pro MATRIX-003 rows immediately after DVD-002 closure, with .175/.232 as needed; other-device publication gates stay unchanged. [x] DVD-002 focused diagnostic correction: cadence uses existing device health timestamps rather than ADB delivery latency (three tests); ALADDIN observed 1.00003x with advancing A/V and no new drops/gaps. [x] Focused pause/resume gate passed. Native DVD menu-to-title flush hang was reproduced, and a scoped codec-family renderer workaround builds/passes two policy tests, three contracts, affected JUnit and 80 DVD protocol contracts. First corrected title recovered, but repeat failed at queued input/no video output; no full closure or MATRIX start. Reverted the unproven clock-ring enlargement; source clock behavior stays unchanged. Settings, Core and STV preserved. Both execution orders reviewed at 143. |
| 142 | 2026-10-06 | Deferred DVD-002's SageMC FF/RW timed-skip timeline sub-gate at the user's explicit request; parent DVD-002 remains open and other acceptance criteria are unchanged. Preserved actual frozen-label and backward-clock evidence, diagnostic findings and experimental installed APK identity in HANDOFF.md. Focused tests/build passed but no physical correction is proven; clock-history exhaustion is not established for this sample. Both orders reviewed at 142, excluding this sub-gate until requested; no further test, settings change, Core change, commit or release. |
| 141 | 2026-10-06 | [x] Added/closed UI-003: Last/Previous Channel vector icon fills the middle Page Up/Down cell in shared, TV and no-touch layouts; existing stock event 60 is wired through the normal click handler (three contracts/build pass). Physical non-Pro hierarchy confirms Last at x960..1070/y586..696, between Page Up/Down, and Page Down Up reaches Last. [x] Added/closed UI-004 per revised user requirement: prefer same-axis icons, otherwise choose nearest icon in the requested half-plane; never wrap backwards. Eight focus JUnit tests and real Page Down Right to Video Info / Video Info Up to Page Down checks pass. APK 3eac679559e8c2aa06e05d005a7c7dbbc3b3cc633e419637493c7892b40bf1d5 installed preserving settings. DVD-002 remains open: full-screen/window/popup guards are implemented and three context JUnit plus 16 remote contracts pass, but final physical STV menu ownership approval remains pending; user asked which visible menu still fails. Stock FF/REW API defaults are +/-10000ms; SageMC can intercept them for rate changes. No timed-skip API endpoint was implemented and no SageMC setting changed. Both orders reviewed at 141; targeted menu-context gates precede remaining TS precision/cadence, no broad matrix/Core change/restart/commit/release. |
| 140 | 2026-10-06 | [x] Added/closed UI-002: local icon focus preserves both axes, skips empty rows/columns, excludes hidden/disabled controls and retains focus at edges. Six focus tests and non-Pro hierarchy checks pass: Options Right/Right to Down across gaps; Right/Right to Page Down without leaving the row; Left back to Down; Down/Up across a blank row to Pause and back to Down. [x] DVD-002 mapping default sub-gate: main DVD Playback settings expose default-on arrow navigation and dedicated FF/RW tap-and-hold, with missing values true and disabled choices preserved (two JUnit tests, 15 remote contracts, build PASS). User confirmed the keys work perfectly. Chase-scene Up/Down recheck passes four rows (dedicated-scan-chapter-chase.json); retain the earlier mid-film one-cell compact diagnostic without declaring it a client regression or fixed Core defect. Latest installed APK ded7be21bbe13b167fbf0e7b7e77a71d307d1bdb1afcc53d25fb5ebb3406e813 preserves settings. Both orders reviewed at 140; DVD-002 remains open for forward TS precision, authored menus, actual high-rate throughput and cadence. No Core change/server restart/commit/release. |
| 139 | 2026-10-06 | [x] Implemented the user's dedicated DVD FF/RW tap/hold behavior in a separate foreground gesture controller: one tap step, one-second acknowledged hold ramp capped at signed 256x, hold-release Play, Play cancellation and opposite-direction reduction to logical zero/normal 1x. Removed Android DVD/rate scan banners without removing the STV timeline. Focused policy/build, 14 remote contracts and four MCP held-input contracts pass. Physical non-Pro `.25` / stock `.175` ALADDIN gate passes eight rows: +2/+4 taps, opposite taps to +2/1x, both held ramps reaching signed 256x, release to independently advancing A/V, Play cancelling an active timer, and TS/dedicated-scan separation (`dedicated-scan-hold-stock.json`). HDMI capture confirms no Android rate banner. APK 62f5658ba63c54d026d9d10f2b4a8bc1cb595979bb82b855d4e79c800326993c installed preserving settings. The STV's independent rate label can remain 16x above that range; requested 256x is not measured scan throughput. Held Up/Down recheck pending; forward TS precision, authored menus, high-rate throughput and cadence remain open under DVD-002. Both orders reviewed at 139; focused corrections still precede publication, no broad matrix/Core change/restart/commit/release. |
| 138 | 2026-10-06 | [x] Reconfirmed unchanged Up/Down behavior physically on non-Pro `.25` / unmodified stock `.175`: 200ms Up/Down taps caused no chapter/flush, 3.4s holds repeated next/previous chapters, release restored advancing 1x A/V without player errors (`ts-up-down-chapters-stock.json`, PASS). [x] TS control sub-gates pass: repeated/opposite Left/Right adjusts one cursor, Back/Play cancels without seek/exit, and dedicated FF/RW exits the cursor then scans at +2/-2x. Center causes real FLUSH/replacement A/V in both directions; reverse source-anchor error was -720ms. Forward source-anchor mismatch remains open (+10.3s near the chase; +2.9s/+8.4s late-film examples), so the combined cursor gate and DVD-002 are not closed. The MCP compact snapshot now preserves TS intent fields, with a regression test; initial missing-field failures were test-adapter defects, not proof of cursor failure. APK db6fc4824dda40bcf154a517efead28a616afba30750ba8ea1150a5e8da256e1 installed with settings preserved. Both orders reviewed at 138; next work is precision/menu/cadence, not repeating completed input gates or broad matrices. No server restart/Core change/commit/release. |
| 137 | 2026-10-06 | Revised DVD-002 per user discovery/request: stock Time Scroll enters the cursor, primary Skip -/+ adjusts it, and a second TS commits a real seek. Left/Right uses this sequence; Center accepts, Back/Play cancels. Dedicated FF/RW retains scanning and Up/Down retains deliberate one-second repeating chapters. This replaces the 256x held-arrow approach and its optional Companion seek proposal; no Core/runtime plugin dependency is introduced. Existing MiniClient event 10 is now exposed as time_scroll and the MCP bridge allowlist is extended separately (not deployed). Focused policy/command contracts pass; physical commit/cancel/chapter/FF/menu gates are pending. Both orders reviewed at 137; targeted stock-wire gates still precede publication and no broad matrix is restarted. |
| 136 | 2026-10-05 | [x] Passed DVD-002 held-input sub-gates on non-Pro `.25` / unchanged stock `.175`: short Up/Down caused no chapter/flush, 3.4s holds repeated three chapters, Left/Right reached signed 256x and returned to advancing 1x A/V, client/server clocks agreed, and HDMI capture showed the persistent source-position display. `held-arrows-256-stock.json` reports six passing rows. These do not prove requested scan throughput: measured 64x was 31.47x; a rejected full-pipe experiment measured 39.81/49.19/40.74x for selected 64/128/256x and was reverted. High-speed throughput, final landing, authored menus and cadence remain open under DVD-002. Asked whether optional stock-compatible Companion public-seek coarse navigation is wanted; no server change/deployment. Both orders reviewed at 136; dependencies and broad matrix timing unchanged. |
| 135 | 2026-10-05 | Updated DVD-002 to held-arrow requirements: Left/Right gradual scans through 256x and release-to-Play, short Up/Down ignored, deliberate one-second Up/Down holds repeat chapters, and persistent navigation position display. Superseded approximate virtual tap skips without closing the parent. [x] Stock public exact-seek PES-anchor sub-gate passed (+108/-743ms source-anchor error; resumed normal A/V at 0.99784/0.99377x). Focused held/extractor unit/build, 12 remote contracts and 2 MCP tests pass; high-rate physical and release/display gates remain open. Both suggested orders reviewed at 135; dependencies and broad matrix timing unchanged. No new Sage.jar dependency or deployed companion seek bridge. |
| 134 | 2026-10-05 | [x] Expanded completed FOUND-019 retirement to old run logs/snapshots, corrected-failure captures, obsolete reproduction/build trees, completed temporary fixtures and loose workspace-root captures. Verified clean source commits remain in active Git; preserved settings/keys, original handoffs, ignored source and verification differences before moving caches. Whole obsolete root plugin-repo-pr/dvd-plan-review/teletext and Android quarantine/reports/probe/test-result folders were retired too, with canonical plans and unique differences preserved. Root `deleteme` now holds about 36.9 GiB; current DVD-002 evidence, unresolved OSD/tablet cases and canonical fixtures remain protected. New work uses one workspace temp area, per-task project artifacts/active paths, compact final results and root deleteme; no new quarantine folders or loose screenshots. Both orders reviewed at revision 134: no dependency/matrix-timing change; DVD-002 remains next. |
| 133 | 2026-10-05 | [x] Completed FOUND-019 local artifact retirement and workflow maintenance. Moved superseded release binaries, byte-identical redundant screenshots, and raw captures for completed D6/audio/seek/caption/SMB/plugin-setup cases into workspace-root `deleteme/`, preserving relative paths. Written closure/results remain; corrected failures do not require retaining all raw captures. Current DVD-002/OSD/tablet evidence, fixtures, settings, ADB keys, databases, current release/build, source and unknown mixed folders remain protected. Workspace cleanup report documents historical raw-path retirement and recovery. Added explicit end-of-test and pre-commit/release retirement rules to WORKFLOW/AGENTS. Both suggested orders reviewed: DVD-002 remains first and dependencies/matrix timing are unchanged. |
| 132 | 2026-10-05 | Expanded DVD-002's focused acceptance gates to cover every forward/reverse scan rate, timeline/label agreement, opposite-direction decrease, Play/Pause cancellation, tap skips and chapter/menu arrows. Stock VM evidence selects VOBU-table distances using clamped integer rate/3; Android's fixed 6fps preview undershot actual requested rates. Added source-distance pacing, repeated-PTS bounds, local rate-epoch clock holding, scan audio suspension and a bounded current-DVD rate harness. Focused unit/compile and source-contract gates pass; physical scans exposed forward-8x and reverse-transition failures and remain under correction, not closed. Evidence: local artifacts/dvd002/nonpro-dvd-all-scan-rates-stock-continued.json. Both suggested orders reviewed; targeted DVD-002 gates still precede publication and no broad matrix was restarted. |
| 131 | 2026-10-05 | [x] Closed MIMFIX-003 after completing its final legacy-extender row on a replacement HD200 (`001d6a4bfafe`) against unmodified stock `.175`. The physical HDMI/audio gate passed generated MPEG-2/AC-3/CEA playback and post-seek CC1, H.264/AAC and H.264/AC-3 transition fixtures, generated authored-DVD root/menu/title/chapter/pause/audio/subpicture/return controls, STOP/Home STV repaint with the same connected UI context, and a real growing 5.1-to-7.1 channel transition with distinct advancing A/V. Taskmaster, Breakfast, and Classic Holby retained stable H.264/AC-3 playback and controls; absent Teletext/DVB rendering was classified as the stock 2010-era FFmpeg limitation after direct probe/remux comparison, not an optional-plugin regression. The unexpected shutdown of two HD200 units was traced to the separately installed Automatic Power Off 1.0.7 plugin; after the user removed it and restarted SageTV, its JAR/property were absent and the replacement completed the gates without another policy power-off. Earlier Android cross-player, missing/disabled/old/failed-plugin, Linux/Windows completed/growing, CEA/Teletext/DVB, seek, fallback, restart, and zero-orphan evidence remains applicable. No Exit command was sent and stock `Sage.jar` remained unchanged. Written evidence relocated to `artifacts/results/MIMFIX-003/HD200.md`; completed raw captures were retired to root deleteme, while the ALADDIN comparison remains under `artifacts/active/DVD-002/hd200-reference/`. Suggested order reviewed: removed the completed broad pre-release matrix; DVD-002 remains the next targeted client task and publication follows its focused gates. |
| 130 | 2026-10-05 | Clarified DVD-002 from the physical observation: the slow-looking Android playback was ALADDIN, and the replacement HD200 played that same ALADDIN DVD smoothly. The generated authored fixture remains the copyright-safe measurement oracle, with ALADDIN retained as the real-world confirmation gate. Suggested order and matrix timing are unchanged. |
| 129 | 2026-10-05 | Added DVD-002 after direct physical comparison showed the same authored DVD smooth on an HD200 but apparently uniformly slow on Vibe Android. The task requires a same-fixture 59.94 Hz capture with burned PTS/frame and elapsed-time markers to distinguish real clock-rate error from telecine/interlace/frame-release cadence, followed by a capability-based correction and focused menu/seek/pause/A/V/STOP gates. It is ordered before MIMFIX-003 so any shared presentation change invalidates only the affected final matrix rows instead of forcing a second broad run. |
| 128 | 2026-10-05 | [x] Completed MIMFIX-003's remaining stock-Windows `.185` current-plugin lifecycle portion on non-Pro `.25` without changing stock `Sage.jar`. Media3 hardware Fixed/MIM Direct Transcode and Direct Copy both proved plugin-owned HTTP playback from the mapped `V:/OpenSageTV_Vibe_Tests/VibeSeekTest-1080i-MPEG2-AC3-CC.ts`: Transcode delivered hardware H.264 plus AC-3, while Copy preserved hardware MPEG-2 plus AC-3. The affected gates passed deterministic seek, FF/REW recovery, pause/play, repeated source start, Stop/exact rewatch, crash checks, and restoration of all 110 settings and the prior sleep policy. A real `SageTV64` service restart terminated the active Direct session, the plugin returned `ready` with zero sessions, and a fresh post-restart Direct Transcode session again reached sustained A/V. Final API and Windows process checks showed zero caption/Direct sessions and no `SageTVTranscoder`, MIM, or FFmpeg process. The service remained Running and its LocalSystem-visible persistent `V:` mapping survived restart. Existing Windows QSV/software, CEA/Teletext/DVB, and caption-after-seek evidence remains applicable; unrelated matrices were not repeated. MIMFIX-003 now retains only legacy-client/extender and remaining plugin-state/codec/caption compatibility rows. Suggested order reviewed: the Windows lifecycle sub-gate was removed; broad matrix timing is unchanged. |
| 127 | 2026-10-05 | [x] Closed SEEK-001 without requiring another Pro session. Existing Pro `.29` / stock `.175` evidence already proved exact `180000 ms` Pull and Push landings, an injected physical long-Right landing at the next `420000 ms` marker, fresh Left/Right behavior, retained encoded offset, sustained A/V, and no player error; the user's explicit visible report that long-Right/Comskip works supplies the final Pro acceptance. The remaining focused non-Pro `.25` reference used the generated `VibeSeekTest-1080i-MPEG2-AC3-CC.ts` and its first commercial marker on unmodified stock `.175`: Media3 hardware Pull positioned inside the commercial at `137372 ms`, the real SageTV right/Comskip command requested and landed video/audio exactly at `180000 ms` (`0 ms` error), recovered A/V in `572 ms`, and remained playing with both clocks advancing, no failure, and no backing-up loop. The harness restored all 110 Android settings and the device's existing sleep values. Suggested order reviewed: SEEK-001 was removed and broad matrices remain after release-bound stabilization. |
| 126 | 2026-10-05 | [x] Closed GFX-002 and DVD-001 on Fire TV Pro `.29` against unmodified stock `.175`. The client now discards an interrupted pre-reconnect GFX command and performs a bounded type-5 retry; a debug-only seam rejected the first attempt before contacting the server, then the second attempt was accepted (`reconnect_test_first_attempt_rejected`, socket type 5 accepted) without causing the artificial double server reload from the earlier seam. The stock-compatible Client Extension now verifies the post-reload DVD clock after a three-second settle and retries public `Seek(long)` at most three times when stock DVD Push echoes the request without moving its STC. In the decisive ALADDIN run, the plugin rejected attempts 1 and 2 at `19519 ms`, applied attempt 3 at `520586 ms`, and the client/server timelines later agreed near `580.9 s`; Media3 hardware MPEG-2/AC-3 output remained active with advancing A/V and zero dropped frames/errors. The separate sustained Pro gate positioned near eight minutes, ran at `0.9996x` with zero A/V drops, and prior focused evidence covers Unified Off/On, encoded/PCM A/B, live passthrough offset, and audio-output restart. Stop/Back after both the normal and forced-retry reconnects returned complete SageMC artwork/text; no post-fix deterministic recurrence of the stale/garbled GFX frame occurred across non-Pro and Pro repeats. Stock `Sage.jar` remained SHA-256 `d76ded981b9bc51e25b9cec821b6abeb771b46c2996dc45e453349b5e703fcb0`; plugin JAR `3b51ae250aa845903dfb5e2cc051514d10a06fda3c6fa6f11abf778d6e15b9f5`; debug APK `4a8ccb1309e2c92c8bdd7a7e81087ab3e1608de99d6da7ea7c61e851cd3e75d3`. Per-UI overrides and recovery/trace were restored to blank/false/false, device settings/sleep state were preserved, and temporary on-device captures were removed. Suggested order reviewed: both completed tasks were removed; SEEK-001 is now the first Android action and broad matrices remain after release-bound stabilization. |
| 125 | 2026-10-05 | Passed the focused DVD-001 stock-plugin position-recovery sub-gate on non-Pro `.25` / unmodified `.175`: after moving title selection out of the player's `load()` call, two generated-DVD GFX-socket faults resumed the main title from `14948 ms` and `38471 ms`; server logs confirmed each deferred title selection and resume seek, and a screenshot showed the second run in the later chapter. Stop/Back returned to a complete SageMC start screen. Plugin recovery, tracing, and per-UI player override were restored to pre-test values. This does not close the Pro ALADDIN/type-5 rejection/intentional-restart parent. Suggested order reviewed: the remaining targeted gates still precede the broad matrix; no dependency or matrix-timing change. |
| 124 | 2026-10-04 | Corrected the earlier GFX-002 visual verdict: saved `20261004-221824_gfx-dvd-repeat-mytv.png` is mostly black with fragmented text after authored DVD/GFX testing. Found and fixed a definite MiniClient reader bug that published a partly read old GFX command after installing a new socket. The debug APK built and was installed on non-Pro `.25` with settings preserved; 24 focused connection tests passed. Two post-fix exact generated-DVD/GFX-fault/Stop/Home repeats against stock `.175` returned readable SageMC; the second opened a complete `My TV` list. No server restart or Core change. Parent stays open for natural recurrence/cause confirmation; DVD root-menu reset remains DVD-001. Suggested order reviewed: same targeted-before-matrix dependency, updated next-action evidence only. |
| 123 | 2026-10-04 | Passed GFX-002's focused non-Pro/stock `.175` recovery-path gate: debug APK built and installed without clearing settings, 23 connection source-contract tests passed, exact-server-guarded context trigger logged one fresh session and restored complete SageMC `My TV`; an authored DVD/GFX-read-fault/Stop/Home sequence also returned complete artwork/text. The real fault did not recreate EGL or repeat the original corruption, so root-cause confirmation and GFX-002 remain open. DVD-001 still reset to its root menu after the fault. Suggested order reviewed: targeted graphics investigation remains before DVD-001; broad matrix timing unchanged. |
| 122 | 2026-10-04 | Added GFX-002 after a distinct non-Pro SageMC text/artwork corruption survived navigation but cleared on a fresh Android client connection. The plugin was not selected for that UI. Added a bounded OpenGL context-loss recovery path and a debug-only exact-server trigger; compile/focused/physical gates are pending. Reviewed suggested execution order: this targeted graphics gate precedes DVD-001 and the later broad matrices. |
| 121 | 2026-10-04 | [x] Completed GFX-001, the stock SageMC missing-image recovery found after DVD Stop/GFX reconnect. The OpenGL renderer was receiving `null` image holders for handles such as `-54` and throwing repeated `Failed to Render Texture` errors, leaving artwork and sometimes text blank until a new client connection. The client now skips only absent-image draws, sends bounded standard MiniClient image-unload notifications, and coalesces a full repaint after the frame; handle reload or connection cleanup resets recovery state. The debug APK builds and the three focused recovery-policy JUnit cases pass. On non-Pro `.25` with stock `.175` and unchanged `Sage.jar`, generated DVD Watch/Select/Stop/Home and a separate DVD GFX-read-fault/Stop/Home both returned to complete SageMC artwork and text without clearing app data or reconnecting to repair the UI. No texture-null error appeared in the sampled post-gate log. This focused gate does not close DVD-001's separate reader-position/type-5-rejection requirements. Suggested execution order reviewed: no dependency or broad-matrix timing change. |
| 120 | 2026-10-03 | [x] Closed the focused MIMFIX-003 generated CEA-608 caption-after-seek visual sub-gate on non-Pro `.25` with equal-duration 90-second 0.5-second and 2-second cue fixtures. Stock `.175` Pull, stock Windows `.185` Direct, and Vibe `.232` Direct all retained event-225 traffic after FF and displayed correctly spelled PTS text; the sustained 2-second `.232` Direct screenshot `20261004-025227_caption-media3-fixed-legacy-callback-settled.png` shows 30/32/34 seconds at video 35.9, and stock Windows shows the same 30/32/34 pattern. The fast fixture shows correct text in captured frames but can be blank at a single instant, so it is not a reliable still-frame oracle. Linux Direct's prior malformed slow rows came from lost CEA pairs in the small UDP receive queue; the FFmpeg plugin now requests a bounded 4 MiB buffer before binding and does not advance its cursor past a future decode-order PTS. A temporary test-only class overlay is installed on `.232`, not published. Removed an ineffective 350 ms Android Fixed-caption delay, corrected the bridge flush lock order, and added settled clock/packet telemetry to the harness. Android build, 20 focused Python tests, and targeted core/android-shared JUnit tests pass; the FFmpeg plugin's focused Java suite passes. All 108 settings and device sleep values were restored. Exact generated fixture imports/files were removed and rescanned on `.175`, `.232`, and `.185`; `.232`'s old Core MCP bridge was upgraded to tested 0.1.4 solely to perform stock-API import cleanup. Stock `Sage.jar` and `.185` FFmpeg JAR remained unchanged. The parent MIMFIX-003 matrix remains open. Reviewed suggested order: remove this completed caption row, retain the post-code-freeze matrix timing. |
| 119 | 2026-10-03 | [x] Closed MIMFIX-003's focused stock-Windows exact-path and bounded owned seek/pause sub-gates: a forward-slash Windows path resolved and started through the stock Core MCP plugin; Media3 Fixed/MIM Direct Transcode retained owned HTTP A/V, two STV-authoritative FF/REW seeks recovered event-225 output in 3.282/3.535 seconds, and a separate deterministic-zero session reported seek and pause/play recovery. A third pause-only physical run with the revised harness proved `beforeState=2`, `afterState=2`, `outputHealthy=true`, advancing audio/video, and 3.041 s recovery. The first session's near-EOF resume exposed a harness false positive; the harness now rejects end-of-media state 5, with 38 focused tests passing. The post-seek generated-caption screenshot shows visible but malformed roll-up PTS text, so caption visual quality remains open. The 112,483,408-byte Windows import/file was removed and rescanned; the exact local generated copy is recoverable under `artifacts/cleanup-quarantine/` because direct deletion was blocked. All 108 settings and device sleep values were restored; `cc_debug=false`, stock `Sage.jar`, and the known-working FFmpeg JAR were verified. Reviewed suggested orders: only the completed sub-gate wording changed; matrix timing is unchanged. |
| 118 | 2026-10-03 | Reclassified the 0.5-second generated CEA fixture's blank STV screenshots after a real PBS broadcast visibly rendered CC1 on stock `.175`/Pull and a separate 2-second-dwell generated fixture visibly passed CC1/Off/CC1 on stock Windows `.185`/MIM Direct Transcode. The Windows side channel and event-225 callbacks were active with no Android-local overlay; this closes the visual-display hypothesis, not MIMFIX-003's owned seek/pause or legacy matrix. Added a deterministic caption-side-channel switch to the caption harness (20 focused tests pass). The temporary hash-verified 112,483,408-byte Windows/local fixture was removed, the stock library rescanned, all 108 settings restored, `cc_debug=false` verified, and stock Core/FFmpeg binaries preserved. Windows exact-path Watch failed at the wrapper boundary while MediaFile-ID Watch passed; retain as an open automation sub-gate. Reviewed both suggested orders: dependency/matrix timing unchanged. |
| 117 | 2026-10-03 | Clarified the Windows MIMFIX-003 caption blocker with visual evidence. Direct A/V and 1,807 side-channel CEA packets pass; explicit Android CC1 visibly renders authored text, while stock-STV CC1 shows none after 10-second holds even though event-225 traffic exceeds 2,000 callbacks. The caption harness now distinguishes wire continuity from rendered text. An unproven stock-STV renderer-suppression experiment was reverted; the known-good debug APK was restored with settings preserved. FF/REW each recovered event-225 output in about 2.7 seconds but broader seek stability remains open. The temporary 1.125 GB Windows duplicate and stock-API import were safely removed and rescanned; stock `Sage.jar` and installed FFmpeg plugin stayed unchanged. Reviewed suggested order: no dependency or matrix timing change. |
| 116 | 2026-10-03 | Advanced MIMFIX-003's Windows/non-Pro gate without closing its parent. The stock-compatible Core MCP 0.1.4 bridge is deployed on `.185`, and a local hash-verified generated fixture passed strict Media3 Fixed/MIM Direct-owned A/V startup with deinterlacing Off. One FF/REW attempt failed and a repeat passed, so seek stability remains open. A requested-caption gate attached and activated the side channel with 281 clock updates but rendered zero non-empty CEA cues; added an explicit open sub-gate. The harness now controls the caption-side-channel option for the current gate and restores all 108 settings afterward; 38 focused automation tests pass. The temporary stock-API library import and duplicate fixture were removed, and the known-working FFmpeg JAR was restored after a diagnostic replacement changed Direct startup. Reconciled both suggested orders to remove completed Core deployment/ownership as next actions; the overall matrix timing and dependency graph are unchanged. |
| 115 | 2026-10-03 | [x] Closed SEEK-001's **Restart audio output** sub-gate on the user's explicit physical Pro report that it works. The earlier automated healthy rebuild independently retained encoded passthrough, selected AC-3 stream, `-400 ms` offset, and SageTV-owned playback position without an extra seek; the user's report supplies fault-recovery acceptance that automation could not reproduce. DVD-001 remains open: a debug-build-only, exact-server-guarded GFX socket fault during ALADDIN at about `512790 ms` made stock `.175` accept type-5 on the first attempt and reconnect media, with A/V continuing and no player error, but the DVD timeline restarted near `14629 ms`. Source inspection found that DVD reload captures target time and then suppresses the seek on initial load. This is a failed position-preservation gate and does not prove the transient-rejection retry. Updated both execution orders; no broad matrix was rerun. |
| 114 | 2026-10-03 | [x] Completed SEEK-001's Pro long-Right/fresh-key/encoded-offset sub-gate on stock `.175` with generated `VibeSeekTest-1080i-MPEG2-AC3-CC.ts` and its `120-180`, `360-420`, `660-720` EDL sidecar. Media3 Pull and native Push each requested and landed exactly `180000 ms` from the first commercial, with sustained A/V and no error. A debug preposition to `370000 ms` followed by a real injected long-Right requested exactly `420000 ms`; the burned PTS screenshot showed `00:07:03.256` while playback advanced. Two fresh Left/Right commands caused two additional server seek sequences, and encoded AC-3 retained its saved `-400 ms` offset. The visible Audio settings menu showed encoded passthrough, stream `1 ac3 6ch`, and `-0.400 s`; selecting **Restart audio output** produced `audio_output_live_rebuild`, retained stream index 0 and `-400 ms`, advanced playback without a new server seek or error. This proves the healthy rebuild/preservation path, not recovery from the rare HDMI sync fault because that fault was absent. The generated remote EDL was preserved for repeatable tests; local temporary staging and Pro stay-awake override were cleaned/restored. Non-Pro was offline and is deferred until the user switches it; final user-visible Pro acceptance is still open. The execution order was reviewed and narrowed to the remaining gates. |
| 113 | 2026-10-03 | [x] Closed AUDIO-005 and AUDIO-006 on the current Android build at the user's requested priority. Original TV/surround C920 measurements on stock `.175` / Pro `.29` already covered direct Media3, legacy Exo, and both GSY delegates at `0/-400/+400 ms`, direct Media3 seek/pause response, full-range signed `-3750/+3750 ms` with four-corner registration, visible `-4000/+4000 ms` endpoints, and zero reset; the alternate direct-HDMI PCM A/B and PBS NewsHour speaking-interval comparison also passed. Previously recorded generated dual-AC-3 track switching, PMT/audio-format changes, live 2.1-to-5.1 source replacement, and immediate-open AudioTrack handoff passed on the same stock server. A new focused `--encoded-offset-ms -400` lifecycle gate passed direct Media3, direct legacy Exo, GSY Media3, and GSY legacy Exo: each retained the applied encoded clock path across HOME/return, explicit user pause, second HOME/return, and PLAY, then exited without a new crash; all 234 saved settings and Android sleep policy were restored. The harness assertion initially checked an absent diagnostic capability key; it was corrected to require the reported active offset/path, with no player change. Ten focused background-session tests pass. This completes the current-code audio gate before MIMFIX-003 by explicit user priority; any later shared A/V change requires only affected audio rows to be rerun under MIMFIX-003, not a blanket replay. IJK remains unsupported, the encoded option remains user opt-in, and the exact ±4 s two-second-loop fixture endpoints are not claimed as independent timing measurements. Evidence: `docs/AV_SYNC_PHYSICAL_GATE.md` and private local C920 analyzer reports. Both suggested execution orders were reconciled. |
| 112 | 2026-10-03 | Completed the remaining AUDIO-006 full-range original TV/surround C920 measurement on Pro `.29` / stock `.175`. Direct FFmpeg camera/mic capture resets C920 Zoom/Pan/Tilt before and after graph open; settled 1920x1080 frames show all four marks. The analyzer now ignores transient pre-reset frames and uses warm-color-biased marks so neutral bezel glare does not cause a false crop; a genuinely cropped older capture still fails. Direct Media3 embedded AC-3 measured `-3777.334 ms` for `-3750 ms` requested (27.334 ms residual; 3 pairs) and `+3719.333 ms` for `+3750 ms` requested (30.667 ms residual; 4 pairs), each with the four-corner physical gate true against a nearby zero baseline. Both exact `-4000/+4000 ms` endpoints were accepted and visible on complete-TV C920 frames; timing at those exact two-second multiples is fixture-sequence ambiguous. Zero reset returned to within one C920 frame of the baseline; that retry was diagnostic-only because top-left glare washed its color mark, while an earlier four-corner live reset had passed. Prior four-backend `0/-400/+400 ms` physical rows remain valid. Close/reopen calibration between initial-offset changes: an already-open dialog does not inherit the new player value. Saved encoded `-400 ms` and Android stay-awake settings were restored, playback exited. AUDIO-006 remains active only for focused cross-player encoded lifecycle acceptance; AUDIO-005 remains the post-MIMFIX-003 final matrix. Evidence: `docs/AV_SYNC_PHYSICAL_GATE.md` and private local analyzer JSON. Reviewed the execution order at revision 112; task timing is unchanged. |
| 111 | 2026-10-03 | Completed AUDIO-005's alternate-route webcam/HDMI A/B sub-gate on Pro `.29` and stock `.175`, leaving its final post-MIMFIX-003 lifecycle matrix active. Vibe FFmpeg captured 1920x1080 plus 48 kHz stereo from the USB HDMI device; the full-raster authored-corner gate passed after adding a distinct direct-HDMI analyzer mode that does not require a camera bezel. At Media3 Pull/hardware video/decoded PCM/zero offset, the generated 1080i MPEG-2/AC-3 fixture measured -91.667 ms audio-after-picture across 10 events (4.0 ms standard deviation), versus +628.0 ms on the original TV/surround C920 route. Source-matched PBS NewsHour speech at 23 minutes measured -179.4 ms on HDMI capture with 0.9948 audio and 0.9886 temporal-video correlation, versus +730 ms on the original route; the speech matcher is diagnostic at 200 ms resolution. Live player counters remained zero for audio underruns/output errors with advancing playback. This difference is route-specific evidence, not a fixed Pro-wide correction or proof that the TV/AVR alone caused it because HDMI EDID and capture-card alignment also changed. The Pro's encoded -400 ms setting and Android sleep values were restored, playback exited, and both suggested execution orders now name only AUDIO-005's genuinely open final matrix. Evidence: `docs/AV_SYNC_PHYSICAL_GATE.md` and private local analyzer JSON. |
| 110 | 2026-10-03 | [x] Completed **AUDIO-001 - Pro HDMI-path A/V-sync characterization** and moved it from active work to this ledger, preserving the original parent scope: determine the Pro AFTKRT's output-route delay on stock SageTV without imposing a model-wide correction; compare decoded PCM and DIRECT AC-3, source PTS, decoder/output identity, AudioTrack state/underruns, and synchronized complete-TV webcam video/audio. The user confirmed the C920 captured the original TV/surround path. Full-frame authored 1080i MPEG-2/AC-3 captures measured direct Media3 encoded `0/-400/+400 ms` at `+514.7/+183.0/+974.7 ms`, direct legacy Exo at `+604.7/+201.3/+1048.7 ms`, and both GSY delegates at matching signed directions; decoded PCM zero was `+628.0 ms`. Source-matched PBS NewsHour speech at 23 minutes showed `+662/+288/+119 ms` for encoded `0/-400/-650` and `+730 ms` for PCM zero at diagnostic 200 ms temporal-video resolution. Compiled Vibe FFprobe showed primary AC-3 PTS `1380.000000 s` versus nearby MPEG-2 PTS `1379.995833 s`, not a 500 ms source gap. Live Media3/Pull at that interval and the authored fixture each had `audioUnderrunCount=0`, `audioOutputErrorCount=0`, `errorState=false`; AudioFlinger confirmed DIRECT AC-3 versus PCM mixer identity. The prior immediate-open AudioTrack race gate passed at revision 107. Removed AUDIO-001 from both suggested execution orders. Alternate HDMI-capture PCM comparison and final lifecycle matrix remain AUDIO-005; full-range/end-state encoded offset remains AUDIO-006. Evidence: `docs/AV_SYNC_PHYSICAL_GATE.md` and private local analyzer JSON. |
| 109 | 2026-10-03 | Completed the original TV/surround-path webcam sub-gate for AUDIO-001/AUDIO-005/AUDIO-006 on Pro `.29` and stock `.175`, without closing the parent tasks. The user confirmed the route and centered C920; the bezel-aware four-corner analyzer accepts all new authored captures and still rejects the clipped old capture. Direct Media3, legacy Exo, and both GSY delegates each passed physical `0/-400/+400 ms` encoded rows on the authored 1080i MPEG-2/AC-3 fixture. Direct Media3 decoded PCM zero and a live encoded zero reset also passed. Source-matched PBS NewsHour speech at 23 minutes showed delay in both encoded and decoded output, with the expected signed change as offset moved. AUDIO-001 still needs source-PTS/underrun-counter correlation; AUDIO-005 still needs the alternate HDMI-capture route and final post-MIMFIX-003 lifecycle matrix; AUDIO-006 still needs full-range/end-state acceptance. Reconciled both suggested orders to remove the completed webcam sub-gate as a future action. The Pro's saved -400 ms offset and Android stay-awake values were restored. |
| 108 | 2026-10-03 | Reconciled both suggested Android execution orders after revision 107: the completed AudioTrack handoff and immediate-open regression no longer appear as future prerequisites under AUDIO-001/AUDIO-005/AUDIO-006; the next open work is the repeated synchronized Pro HDMI measurement and zero reset. Parent audio tasks remain unchecked. Added an explicit same-revision order-review stamp and validation gate so a later task-status change cannot leave the execution order silently stale. |
| 107 | 2026-10-03 | Corrected AUDIO-001/AUDIO-005/AUDIO-006 closure scope to the Fire TV Pro's HDMI audio path; non-Pro is no longer a prerequisite. The earlier `FORCE_NONE` inference was wrong: AudioFlinger confirmed an active DIRECT AC-3 thread. The visible client error was `ERROR_CODE_AUDIO_TRACK_INIT_FAILED` followed by `Playback recovery limit reached (AUDIO_OUTPUT)` when a diagnostic AC-3 player opened during an in-flight output rebuild. Media3 and legacy Exo now preserve the diagnostic's exclusive audio suspension across replacement-player setup and audio-track selection; MCP normally waits for the rebuild to settle and has an explicit immediate-open stress gate. Focused 88-test source/automation suite and 60-task debug APK build pass. On Pro `.29` / stock `.175`, the generated AC-3 server fixture started by exact path; the immediate stress gate recorded `diagnostic_audio_suspended` before `audio_output_live_rebuild` and ended at normal EOS with `audioOutputErrorCount=0` and `health_errorState=false`. The new log had no AudioTrack-init failure, all 234 saved settings and stay-awake values were restored. Repeated synchronized receiver measurement remains open. |
| 106 | 2026-10-03 | Corrected the C920 framing root cause and completed the complete-TV camera gate. FFmpeg's DirectShow graph reapplied stale Zoom 144/Pan 1/Tilt -10 after the pre-open reset; the capture helper now performs a verified second reset after graph open, restoring Zoom 100/Pan 0/Tilt 0 for every capture. All four authored corners are visible at 1920x1080/30, including when yellow clips to neutral white under camera exposure. The full-frame embedded zero row measured a stable +611.333 ms physical route baseline; a same-dialog -400 ms change measured +251.333 ms raw, -360 ms baseline-corrected, and a 40 ms residual. Automated MCP tests now snapshot, override, and exactly restore Android stay-awake and screen-timeout settings, with interrupted-session recovery and a manual `test-awake begin/status/end` mode for multi-command gates. This completes framing and prevents idle sleep during tests, but does not close the original encoded receiver/ARC or matched non-Pro rows. |
| 105 | 2026-10-03 | Exhausted the remaining software-only C920 framing and encoded endpoint checks without falsely closing the physical gates. Direct captures at 640x480, 800x600, 960x720, and 1920x1080 retained the same center crop and detected zero of four authored yellow corners; larger raw modes were rejected by the camera driver. The embedded encoded path accepted -4000 ms, reset to zero, and exited without a crash. Its cropped zero capture measured -44.667 ms and its negative endpoint measured -4298.667 ms raw, retained only as diagnostic evidence because exact two-period pairing is ambiguous and the four-corner gate failed. The reusable `mcp-av-sync-screen` command now opens this screen without menu coordinates and can configure the active diagnostic offset. The Pro was restored to encoded -400 ms and stopped. Matched non-Pro and original TV/receiver/ARC closure remain physically blocked: `.25` is reachable on TCP 5555 but ADB remains offline after disconnect and server restart, while Pro reports `mHdmiSystemAudioSupported=false` and `FORCE_NONE` on the present route. |
| 104 | 2026-10-02 | Added the reproducible physical A/V evidence path without closing AUDIO-001/AUDIO-005/AUDIO-006: matching embedded and PBS-profile stock-server fixtures now use a 200 ms post-impact hold plus camera-safe 100 ms motion positions; a direct C920 helper supports a clearly labeled video-only preflight; and the offline analyzer measures signed impact/click offsets from one capture clock. Source self-tests measured the embedded fixture at a 6.166 ms median and the interlaced server fixture at 4.716 ms, both below the C920's one-frame limit. Known-delay controls measured `+400 ms` as `+408.5 ms`, `-400 ms` as `-393.0 ms`, and `+4000 ms` as `+4009.5 ms`; the expected-offset input disambiguates the repeating pattern across the complete slider range. The revised server fixture is installed on stock `.175` with verified SHA-256 `3c81a7447650e8fdc719c9d04d258131db0f1c2496401d74e249c2d5294b8391`. Physical receiver closure remains open because this restricted Windows process cannot open the C920 microphone and the revised APK still requires the normal unified-container build/install gate. |
| 103 | 2026-10-02 | Added a stable Suggested execution order inside this authoritative Android task file without moving the existing task sections. Targeted seek/audio/DVD work precedes broad validation; MIMFIX-003 and AUDIO-005 are the final pre-release matrix phase; publication precedes MATRIX-003/MATRIX-004 affected-device evidence. The workflow requires reviewing this order whenever task status or dependencies change and repeating only evidence invalidated by a late shared-code change. |
| 102 | 2026-10-02 | Completed DIAG-001. The new main Diagnostics Settings screen consolidates the default-on automatic Push-stall switch with existing file-log, log-level, log-share, bundle-export, unmapped-key, aspect, and independent SMB diagnostic controls without changing their keys or saved values. The bounded recorder retains only redacted state/counter samples during an already-ready ordinary-Push rebuffer of at least 1.5 seconds, writes asynchronously, keeps at most four incidents, and includes them in manual and Always-mode exports. Focused Core tests prove identical Push bytes/order and free-space behavior under backpressure; Android compilation, 18 diagnostic/settings tests, strict validation, and a clean 60-task APK build pass. On stock `.175` / non-Pro `.25`, enabled fixed Push captured the real 1.892-second rebuffer plus recovery tail while A/V advanced and no crash occurred; the same playback with the setting disabled passed without creating another file, and all 108 saved settings plus the original enabled value were restored. |
| 101 | 2026-10-02 | Added DIAG-001 after a stock `.175` / Pro `.29` incident showed a 12.47-second ordinary-Push underrun while the source recording continued growing. The task is deliberately client-only and observation-only so the next bundle can distinguish stopped server delivery, stale free-space accounting, blocked client writes, decoder-read starvation, and extractor/render stalls without modifying `sage.jar` or changing playback. |
| 100 | 2026-10-01 | Completed GH-013. Commit `ff2549c` passed the affected source/Core tests, strict validation, the 1,487-file manifest, clean 60-task APK build, strict APK inspection, and the recorded stock `.175` / non-Pro Push physical gate. GitHub repository checks and Pages deployment pass; v0.5.100 targets that exact commit and publishes all five bullet-documented assets. Every public download matches its local SHA-256, the latest-release API returns v0.5.100, and the permanent Pages downloader returns HTTP 200. Final visible Pro Comskip/input/audio-reset acceptance remains open under SEEK-001. |
| 99 | 2026-10-01 | Added GH-013 at user direction after the recovery/audio implementation commit: publish the affected Android changes as v0.5.100 with grouped bullet release notes, deterministic assets, public hash verification, successful repository/Pages workflows, latest-release API confirmation, and permanent downloader validation. SEEK-001 retains its explicit Pro visible-acceptance checks after publication. |
| 98 | 2026-10-01 | Contained the Pro Fire OS stale-long-press case without changing mappings: fresh physical key gestures now discard an abandoned prior hold, so Left/Right returns to configured FF/RW after long-Right Comskip. Added a live **Restart audio output** action for Media3, legacy Exo, and their GSY delegates; it recreates the app-owned player/AudioTrack while retaining transport, selected stream, passthrough policy, offset, and playback position. The affected 188 Linux tests, focused Core JUnit, project validation, and clean 60-task APK build pass; the settings-preserving APK was installed on Pro `.29`. Final visible Pro input/audio acceptance remains explicitly open under SEEK-001. |
| 97 | 2026-10-01 | Completed the SEEK-001 one-shot post-Comskip Push recovery subtask. Media3, legacy Exo, IJK, and their GSY delegates now share a bounded recovery controller that arms only for long-Right, requires the following stock-server FLUSH plus first non-empty Push payload, and may restart only the local reader once without sending another seek or changing the STV-selected destination. Six focused controller tests plus a zero-mux Push-epoch protocol test, 576 repository tests, 104 MCP tests, Core JUnit, validation, and a clean 60-task APK build pass. On non-Pro `.25` against stock `.175`, a real long-Right plus exact stock `Seek(long)` produced arm/FLUSH/zero-mux epoch/first-frame/healthy evidence with advancing A/V and no redundant recovery; the settings transaction restored all 107 values. The settings-preserving APK was also installed on Pro `.29`; final visible Pro landing acceptance remains open under SEEK-001. |
| 96 | 2026-10-01 | Completed ADB-001: every MCP `adb_connect` now sets and verifies device-global `adb_allowed_connection_time=0`, reports the prior/current policy, and fails explicitly if a vendor build does not retain it. The focused 55-test ADB suite passes, and real MCP stdio calls on non-Pro `.25` and Pro `.29` both reported `currentValue=0`, `nonExpiring=true`, and a live persistent shell. This preserves an already-approved workspace key but does not bypass initial user authorization. |
| 95 | 2026-09-30 | Documented the calibrated Logitech C920 as reusable primary physical A/V evidence for AUDIO-001/AUDIO-005/AUDIO-006 and supporting DVD-001 validation. One-device camera/microphone capture can resolve the reported roughly 500 ms receiver-route delay at about 33 ms precision, but does not replace HDMI/client telemetry or certify 25 ms adjustments and 50/59.94 fps cadence. |
| 94 | 2026-09-30 | Normalized pre-commit task maintenance across all active Vibe repositories. Android active sections now contain only unchecked work; all 117 completed checkoffs were moved intact under this ledger with their stable IDs, evidence, source section, and open-parent context. The repository rules now require this cleanup immediately before every commit. |
| 93 | 2026-09-30 | Added deferred follow-ups EXT-005 through EXT-007 without starting implementation: a measured stock-Core-clamped Push-buffer A/B only after a reproduced Push defect, generated malformed-caption regression expansion only after a concrete parser failure or parser change, and individual legacy hardware-output re-evaluation only after an Android problem that existing player/OS controls cannot solve. The HD300 512 KiB value and Sigma/extender identity remain rejected as defaults. |
| 92 | 2026-09-30 | Completed EXT-004. The checksum-verified HD200 ROMFS was extracted read-only; its MiniClient resides inside an encoded `FNIB` kernel payload, so the audit records that clean-room boundary instead of inventing binary evidence. HD300 release/beta symbols and properties were reconciled with the surviving Apache MiniClient/Core source, public firmware/server notes, Android capabilities, and every required behavior domain. No speculative runtime capability was enabled: Sigma output/decoder workarounds remain rejected, the 512 KiB Push advertisement remains deferred, and existing targeted Android behavior stays stock-compatible. A stock `.175` / non-Pro `.25` Media3 hardware session passed seek, FF/REW, large-jump and pause/resume output health with no crash and all 103 settings restored; dynamic mode truthfully negotiated MediaServer Pull. |
| 91 | 2026-09-30 | Completed GH-012. Commits `14eef99` and `fc9aacb` passed focused growth-policy/source tests, strict validation, a clean 60-task build, strict APK inspection, active Live TV and finite completed-recording stock `.175` / non-Pro `.25` gates, deterministic source/review packaging, repository checks, and Pages deployment. All five downloaded public v0.5.99 assets match GitHub SHA-256 digests; the latest-release API and permanent downloader are correct. The root cause, validation, and release link were posted to issue #3, which remains open for reporter confirmation. |
| 90 | 2026-09-30 | Added GH-012 from the reporter's post-v0.5.98 diagnostic bundle. The log proved an ambiguous stock `stv://` source still ran its one-shot MediaServer growth probe on Android's main thread; the swallowed `NetworkOnMainThreadException` resolved the active recording as completed and exposed only its roughly 1.2 MiB opening snapshot. Prebuild is now nonblocking, and the retained datasource performs the bounded proof on Media3's loader. Focused tests and affected stock `.175` / non-Pro `.25` physical gates pass: Live TV sustains fullscreen A/V, while the finite 899,959 ms completed control passes FF/REW recovery with no player error/crash and all 103 settings restored. Publication and reporter confirmation remain. |
| 89 | 2026-09-30 | Completed GH-011. Commit `5251547` passed the affected source/Core/Media3 tests, deterministic manifest, clean APK build, strict debug APK inspection, repeated `.232` / non-Pro Direct starts, and the matched Pull control. The public v0.5.98 APK/source/review/manifest/hash assets match local SHA-256 values; repository and Pages checks pass; the tag, latest-release API, and permanent downloader are correct. The evidence-backed result was posted to issue #3 without closing it, pending reporter confirmation. |
| 88 | 2026-09-30 | Closed the already-published GH-010 and added GH-011 after reproducing issue #3 on v0.5.97. The Direct-growing startup path performed a UI-thread source probe while a connection replacement could clear Media3's mutable datasource, causing `NetworkOnMainThreadException`, a null datasource factory result, and a fatal setup exit. The candidate trusts explicit active metadata, snapshots the setup datasource, and enters the existing bounded stock-Fixed reconnect if synchronous fallback setup still has no source. Publication remains open pending repeated `.232` / non-Pro physical gates. |
| 87 | 2026-09-29 | Closed the Linux MIMFIX-003 growing/transition row with impact-only validation. The plugin now receives active-file state, retries one stale active hint, rejects incomplete/unreadable startup media, accepts valid duplicate MPEG-TS FFprobe records, and returns an effective bounded live-edge offset. Non-Pro `.25` / `.232` passed hardware Direct Transcode startup, a 24-hour live-edge clamp, REW/FF recovery, two owned channel transitions, zero-session teardown, and restoration of all 103 settings. |
| 86 | 2026-09-29 | Ran only the focused clean-Windows DVD ownership boundary instead of repeating the completed Windows/general or Linux/device matrices. Stock-Core `.185` started the authored DVD through the Core-MCP `Watch` path, but did not negotiate `DVD_DISC_*`; the client correctly remained native hardware MPEG-2 with `discTransformedTransport=false`. The no-false-pass gate rejected the 0.168x native cadence as not being plugin-owned Direct Transcode, restored all 103 settings, and leaves the Windows DVD portion explicitly open without weakening the already-passed ordinary-video QSV Direct result. |
| 85 | 2026-09-29 | Closed the DVD-specific MIMFIX-003 failure row. Against unmodified stock `.175` with no FFmpeg plugin, a requested Direct Copy reported `unavailable_stock_fixed`, retained native hardware-decoded MPEG-2, and passed authored menu activation plus pause/resume. On `.232`, a guarded DVD-only provider shim first exited before input and then, in a separate gate, consumed 2 MiB before failing; both conditions set `discTransformRuntimeFallback`, restored native MPEG-2 with advancing A/V and working pause/resume, produced no crash/black screen, and restored all 103 settings. The original MIM executable was restored at mode 755 and its exact SHA-256 reverified. |
| 84 | 2026-09-29 | Closed the four locally executable MIMFIX-003 owned-DVD success rows on non-Pro `.25` / `.232`. Direct Copy passed authored root/submenu highlight and repeated navigation, menu/title/return transitions, main-title STOP/restart, chapters, repeated FF/REW, exact seek, pause/resume, and clean session reuse. STV-issued track commands selected Spanish audio `48513`, English subpicture `64`, Spanish `65`, then Spanish-off `129` without changing audio, with A/V recovery after every flush/reseek. Direct Copy reported execution path `copy`; Direct Transcode reported `full_gpu`, transport `dvd_mim_transcode_v1`, AVC output, 1.009x 30-second cadence with advancing video/audio, clean STOP, and restoration of all 103 settings. Per release policy, these were the affected DVD gates; no unrelated full matrix was rerun. |
| 83 | 2026-09-29 | Completed GH-009: published v0.5.96 after the focused late-Direct-fallback physical gate, affected APK/AAB/source/MCP/player/Core validation, and deterministic packaging. All downloaded public assets match local SHA-256 values; repository and Pages checks pass; the latest-release API returns v0.5.96; and the permanent downloader returns HTTP 200. The release policy now defaults every future release to affected gates only unless a full matrix is explicitly requested. |
| 82 | 2026-09-29 | Closed the MIMFIX-003 late-start fallback row. A pre-first-frame Direct/Pull failure now retires Direct only for the current connection and uses the existing native MiniClient GFX/media reconnect to renegotiate ordinary Fixed/Pull without replacing the Activity, UI, or watch session. The one-shot debug fault passed physically on non-Pro `.25` / `.232` with `connectionGeneration=1`, reconnect activity, `SAGETV_PULL`, advancing hardware video/audio, no crash/exit, and restoration of all 103 preferences. The exact-path MCP verifier was narrowed to wait through only the named reconnect state; its 18 focused playback-health tests pass. Added the workspace-wide impact-based release rule: rerun affected gates by default and full matrices only by explicit request or documented broad-change necessity. |
| 81 | 2026-09-28 | Added the missing persistent `Deinterlace` selector to Fixed Transcoding Settings. Its saved Auto/On/Off value is the baseline sent to each new plugin-owned Direct Transcode session; the live Video-menu selection remains an explicit current-session override. The settings-preserving APK build passed, was installed on non-Pro `.25`, and the physical preference screen showed the selector and current Auto value. All 575 Android/source tests, 99 MCP tests, Core JUnit, the strict validator, the 1,483-file manifest, and diff checks pass. |
| 80 | 2026-09-28 | Added and physically validated Fixed/MIM deinterlace Auto/On/Off. Direct Transcode with Off reached full-GPU VAAPI on Linux `.232` and full-GPU QSV on Windows `.185`; non-Pro `.25` passed owned startup, hardware decode, seek, pause/resume, and crash gates on both. Fixed a Linux-only duplicate-caption race by reapplying the server-published STV CC state when Fixed side-channel evidence arrives and disabling the preserved local CEA renderer. Event-225 CC1/CC2/Off cycling and visual CC1/Off evidence pass with empty local cue state, clean teardown, zero orphan sessions/processes, and all 102 settings restored. Windows AC standby was restored to 10 minutes and only the two verified deinterlace staging files were removed. |
| 79 | 2026-09-28 | Corrected and physically passed Direct-transcode CEA selection and seek continuity on non-Pro `.25` / `.232`. Asynchronous Media3/legacy-Exo track publication now preserves an explicit active-session subtitle choice instead of letting an unrelated saved DVB/CC mode turn it off; backend release clears only applied selection state so the requested track and overlay are rebound after a Direct seek. The debug seek gate now tolerates only transient segmented-stream BUFFERING within its existing bounded recovery deadline while retaining strict decoder-progress, surface, and error requirements. The generated MPEG-2/AC-3/CEA fixture passed discovery, timestamped rendering, Off/On, continuous cues, FF A/V plus caption recovery, and 102-setting restoration. Added the requested complete owned-stream DVD menu, control, audio/subpicture, Copy/Transcode, transition, cadence, teardown, and failure-fallback gates under MIMFIX-003. |
| 78 | 2026-09-28 | Completed the locally available MIMFIX-003 compatibility conditions on non-Pro `.25` / `.232`. A disabled plugin and a real pre-Direct caption-plugin JAR both reported `unavailable_stock_fixed` and retained ordinary `SAGETV_PUSH`; playback, pause, STOP/restart where exercised, crash checks, exit, and restoration of all 102 client settings passed. A deliberately non-executable MIM binary kept the current API available but forced Direct session creation to fail; the client reported `start_failed_pull_fallback`, played the server-exposed source through `SAGETV_PULL`, and passed FF/REW, pause, crash, and exit gates. Every server file/mode was restored to its exact prior SHA-256/mode and temporary backups were removed. MIMFIX-003 stays open because late failure does not yet renegotiate ordinary Fixed when the Pull source itself is unusable, and Windows/legacy/growing/transition rows remain. |
| 77 | 2026-09-28 | Completed the non-Pro `.25` / `.232` MIMFIX-003 cross-player sub-gate. Media3, legacy Exo, and both GSY Media3/legacy-Exo delegates pass Direct Copy and Direct Transcode with advancing A/V, pause recovery, crash checks, and teardown. IJK passes Direct Copy; its frozen 0.8.8 MediaCodec path cannot consume the proven Direct Transcode output, so an explicit Transcode request now reports `unsupported_player_stock_fixed` and safely retains ordinary SageTV Fixed/Push, which passed the same physical gate. A shared replacement-player race was also corrected so release of the old player cannot erase a new-generation `SETVIDEORECT` and strand legacy/GSY playback in preview. MIMFIX-003 remains open for stock Windows, old/disabled/failed-plugin, legacy-client, and the remaining media/lifecycle matrix. |
| 76 | 2026-09-28 | Completed MIMFIX-001 and MIMFIX-002. The tokenless LAN-scoped Standard-plugin API now supports bounded caption reservations and explicit Direct Copy/Direct Transcode sessions without changing `Sage.jar`. Direct MPEG-TS segments retain CEA, Teletext, and DVB streams; Media3 observes Direct segment bytes for Android-local caption decoding. Non-Pro `.25` / `.232` passed Copy, full-GPU Transcode, CEA Off/On, Teletext CC1/CC2/Off cycling, DVB Off/On continuity, Direct/Pull visual comparison, pause/restart/reconnect/teardown, and settings restoration. Stock `.175` without the optional plugin reported `unavailable_stock_fixed`, retained ordinary SageTV Push with hardware video decode, passed pause/restart, and produced no crash signature. MIMFIX-003 remains open for the broader stock-Windows, old/disabled/failed-plugin, legacy-client, and cross-player matrix. |
| 75 | 2026-09-27 | Added MIMFIX-001 through MIMFIX-003 at user direction: first add a caption-only MIM side channel that permits full GPU Fixed transcoding, then an optional plugin-owned MIM Direct transport with explicit no-decode/no-encode Direct Copy and Direct Transcode policies, and finally the stock/legacy/cross-player matrix. Every mode requires an unmodified stock `Sage.jar`, explicit capability negotiation, and automatic fallback to ordinary Fixed when the optional Standard plugin path is absent or fails. |
| 74 | 2026-09-27 | Completed PULL-002. Media3 now performs stock-server SIZE-growth classification over a separate one-shot MediaServer connection before player construction and relaxes only the inapplicable 60-second `StuckPlayingNotEnding` detector for proven growing Pull media. The completed BargainHunt recording and a greater-than-60-second real Live TV run passed Media3 Pull/hardware A/V on non-Pro `.25` against stock `.175`/SageMC with no timeout, retry, jump-back, datasource error, or settings loss. |
| 73 | 2026-09-27 | Completed FOUND-018: removed 282 generated test files from the non-Pro shared-storage root, reclaimed about 202 MB plus an 11 MB test-tool ART cache, and changed MCP screen recording to use a unique dedicated device temporary path with unconditional non-recursive cleanup. Fifty MCP ADB tests and a physical one-second capture/cleanup gate passed. |
| 72 | 2026-09-27 | Added PULL-002 after the supplied affected-session log and screen recording proved Media3 1.11 raises `STUCK_PLAYING_NOT_ENDING` after its initial finite TS duration becomes stale during actively growing stock-server Pull playback, then generically reprepares from 392.261 seconds and lands at 332.272 seconds. |
| 71 | 2026-09-22 | Completed GH-008: pushed implementation/release commits `f203a1f` and `98ad7f6`, passed primary and independent Git-less source/APK gates, published five v0.5.95 assets with grouped bullet notes, matched every downloaded public asset hash, and verified successful repository checks, Pages deployment, latest-release API, tag target, and HTTP 200 downloader. SEEK-001 retains final visible Pro Comskip landing acceptance as an explicit open item. |
| 70 | 2026-09-22 | Added GH-008 to publish the completed SMB focus, settings-preserving automation, and two bounded ordinary-Push timeline corrections as v0.5.95 while retaining the final user-visible Pro Comskip landing acceptance as an explicit open gate. |
| 69 | 2026-09-21 | Corrected the remaining SEEK-001 timeline basis without changing keys. Stock SageTV reports detailed Push mux time at the end of the queued bytes, while Android players report from the start of the post-FLUSH epoch; the client now subtracts a bounded MPEG-TS PES-PTS span, emits raw/effective anchor evidence, and safely retains the old value for DVD Push, Pull/SMB, malformed, discontinuous, or non-TS input. Core unit tests cover the estimator and end-to-end GETMEDIATIME result; Pro user acceptance remains open. |
| 68 | 2026-09-21 | Completed SMB-002 and implemented the shared SEEK-001 correction. Server and mapping editors now enter every enabled control by D-pad on Pro `.29`. Ordinary Push now holds only its last backend-proven media time between FLUSH and the replacement timestamp anchor, preventing a rapid second skip from being based on transitional zero; Pull/SMB, initial loads, and DVD Push retain existing semantics. Pro stock-server stress produced one bounded hold for each of 10 sampled FLUSHes and sustained A/V after 20 physical FF/REW commands; the affected `.25` Fixed/Push FF, REW, large-jump, and both Comskip reference session completed without a crash. Exact user-visible Pro landing acceptance remains open because HDMI was not routed to `.29`. |
| 67 | 2026-09-21 | Added SMB-002 and SEEK-001 for the reported Fire TV Pro SMB-editor focus trap and repeated backward/wrong landing after seek or commercial skip. |
| 66 | 2026-09-21 | Completed GH-007: passed primary and independent Git-less source/APK gates, pushed `0e70947`, published five v0.5.94 assets with grouped bullet notes, matched every downloaded public asset hash, and verified green repository/Pages checks plus the latest-release API and downloader. |
| 65 | 2026-09-21 | Added GH-007 after confirming that five post-v0.5.93 commits changed Android runtime and protocol code and therefore require a new APK release rather than only a source push. |
| 64 | 2026-09-20 | Completed FOUND-017: Android now advertises only the provider-neutral `dvd_mpegts_v1` transport and `transformed_main_feature` policy, retains bounded old-value migration compatibility, and passes focused protocol/policy tests against the generic Core SPI and plugin-owned MIM implementation. |
| 63 | 2026-09-20 | Completed FOUND-016: replaced Vibe-branded DVD/playback-rate wire names with functional names and no legacy aliases, added explicit unknown-property fail-safe tests, passed Core/Android builds, and installed/launched the preserved-data APK on `.25` and `.29`. |
| 61 | 2026-09-20 | Completed FOUND-014: removed Android/Core private commissioning events 230-232 after their stock-plugin `Watch`, from-beginning, and `ChannelSet` replacements passed on `.175`; routed MCP seek through public `Seek(long)` and physically proved stable ALADDIN DVD Push forward/backward seeks. |
| 62 | 2026-09-20 | Completed FOUND-015: replaced event-233 DVD reload with a client-local Media3 Surface refresh that performs no seek or transport replacement, removed the event from Android/Core, and added bounded MCP verification for the stock-server/unified-off physical gate. |
| 58 | 2026-09-19 | Completed GH-006: pushed implementation/release commits `3cf637d` and `6c4b890`, passed the primary and fresh Git-less source/APK gates, published five v0.5.93 assets with grouped bullet notes, matched every downloaded public asset to its local SHA-256, and verified successful repository checks, Pages deployment, latest-release API, and HTTP 200 downloader. |
| 57 | 2026-09-19 | Added GH-006 after explicit user approval to publish the accumulated 0.5.93 playback update, including grouped bullet-formatted release notes and public artifact/workflow/Pages verification. |
| 56 | 2026-09-19 | Completed UI-001: consolidated the long-press Video/Audio/Subtitles-CC/Aspect controls, flattened the Video settings rows, removed duplicate and obsolete shortcuts, added explicit GSY delegate choices, prevented label/value truncation, combined Video Information with Vibe diagnostics, and fixed its themed-context Activity crash. |
| 55 | 2026-09-19 | Corrected the embedded A/V sync calibration path after proving that a fully buffered fixture could retain already-extracted timestamps. Every settled adjustment now recreates the local source at the same position so samples are extracted with the new offset; both decoded and encoded calibration routes use the byte-preserving timestamp controller, and a quiet continuous pilot tone keeps HDMI/receiver audio paths awake between clicks. Pro `.29` ADB evidence proved `+1.125 s` shifted audio, `-1.125 s` delayed video, zero reset, and clean return to the MiniClient. USB HDMI was not routed to the Pro, so audible receiver synchronization remains explicitly open. The full 562 client, 87 MCP, and core Java gates pass. |
| 54 | 2026-09-19 | Increased the DVD-only Media3 Push startup/rebuffer reserve to 5 seconds after reproducing ALADDIN's opening READY/BUFFERING oscillation; Pro `.29` / stock `.175` then ran for more than 60 seconds without another transition or AudioTrack underrun while preserving the menu-cell drain bypass. The embedded A/V sync fixture also regained its full-height bounce, moved text to side columns, and reduced the bottom slider panel. Its initial UI/process check was on-device only; revision 55 records the corrected timestamp proof and explicitly leaves HDMI/receiver validation open. |
| 53 | 2026-09-19 | DVD-001 now has controlled Pro `.29` / stock `.175` evidence. Unified remained off. A DVD-specific Media3 load control keeps a 750 ms rebuffer reserve during titles but bypasses it when a reader generation must drain. ALADDIN passed the 8:00 seek and 60-second cadence gate at 0.933x with zero A/V drops; a live encoded +500 ms offset remained stable, and the authored root/Languages menus still rendered across short cells. Exact forced GFX type-5 recovery, Stop/teardown, and Unified On remain open. |
| 52 | 2026-09-19 | Added DVD-001 after reproducing the Fire TV Pro ALADDIN exit. The captured session had Unified graphics disabled and negotiated legacy `SEPARATE`; a ZLIB GFX failure was followed by a transient stock-server type-5 reconnect rejection, player teardown, and a secondary Media3 track-diagnostics null dereference. The task also retains the separate encoded-passthrough/DVD AudioTrack-underrun A/B rather than incorrectly blaming the offset from TV-video evidence. |
| 51 | 2026-09-19 | Added the built-in bouncing-ball A/V synchronization test and deterministic embedded media generator. The local Media3 test exercises H.264 decode plus the selected PCM/AC-3 output route, aligns impact/flash/click, supports live 25 ms correction and zero reset, restores the underlying program mute state, and applies the result to the session on Back. Host generation/probe/contracts/build pass; physical receiver calibration remains open. |
| 50 | 2026-09-19 | Pro `.29` / stock `.175` physically passed the AUDIO-006 ANR regression through both debug stress and the real on-screen offset slider. Rapid `8x` right/left adjustment plus Back/Save retained the process and active playback with no new ANR/fatal exception; cleanup restored decoded PCM/off/zero. The broader receiver/ARC lifecycle matrix remains open. |
| 49 | 2026-09-19 | Reproduced the Pro passthrough-offset failure as repeated Fire OS input-dispatch ANRs, not a Java exception. Offset/toggle changes no longer release and rebuild encoded player/AudioTrack state on the UI thread; the existing atomic extractor controller updates in place and one debounced same-position seek flushes old timestamps. Output-mode changes still use the required rebuild. |
| 48 | 2026-09-19 | Added and physically proved debug-only MCP `dev_set_active_audio`, removing menu-coordinate dependence from future AUDIO-006 receiver/ARC tests. The rebuilt settings-preserving APK leaves the live session at decoded PCM, zero offset, and passthrough offset off. |
| 47 | 2026-09-19 | AUDIO-006 passed its first physical client-path smoke on non-Pro `.25` / stock `.175`: direct Media3 and legacy Exo Pull each applied `+25 ms` to audio timestamps, `-25 ms` to video timestamps, reset to zero, remained healthy, and returned to decoded PCM/off. The real encoded receiver/ARC lifecycle matrix remains open. |
| 46 | 2026-09-19 | Started AUDIO-006: added the default-off encoded-passthrough offset menu contract, byte-preserving Media3/legacy-Exo timestamp adapters (GSY inherits; IJK stays unavailable), debounced same-position re-anchor, diagnostics, and automated tests. The task remains open and the saved default remains off pending real TV/receiver/ARC validation of both signs and lifecycle transitions. |
| 45 | 2026-09-19 | Completed the Kodi-inspired AUDIO-002 UI refinement while retaining Vibe colors: compact two-column Audio settings, top live offset slider, `25 ms` increments across `-4.000..+4.000 s`, Back-to-parent session behavior, and an explicit device-default action. Stock `.175` / non-Pro `.25` physical validation confirmed adjustment, reset, focus return, and navigation. AUDIO-006 remains open for a separately proven encoded-passthrough player-clock implementation. |
| 44 | 2026-09-19 | Added AUDIO-006 for a truthful Kodi-style encoded-passthrough A/V clock offset and Audio settings option. The task preserves encoded bursts, handles positive/negative correction at the appropriate audio/video scheduling layer, requires Media3/legacy-Exo plus lifecycle/receiver validation, and leaves unsupported backends disabled rather than reporting a false offset. |
| 43 | 2026-09-19 | Refined AUDIO-002 UI: Audio Output & Sync and every nested output/offset/track chooser now use the compact caption-dialog layout. Hardware Back and the Back button return to the prior audio level, and completed selections reopen the parent audio menu. Python/Android build gates and stock `.175` / non-Pro `.25` physical navigation passed; clean APK SHA-256 `bb0e513db8f2b739283a15c908ecb632bb95f36eb314cab22fb724f37fc5120d`. |
| 42 | 2026-09-19 | Completed AUDIO-002 through AUDIO-004: added the dedicated long-press Audio Output & Sync icon/menu, forced stereo PCM plus bounded signed live offset in direct Media3/legacy Exo and their GSY delegates, truthful IJK/system capability handling, live same-position output rebuild, and debug/stats export. Recorded Pro/non-Pro stock-server physical results while leaving the original surround-path synchronized measurement and full lifecycle pulse matrix open under AUDIO-001/AUDIO-005. |
| 41 | 2026-09-19 | Expanded AUDIO-001/AUDIO-005 after the Fire TV Pro became synchronized through the HDMI capture: require an A/B against the original TV/surround/ARC chain. Fire OS changed encoded-surround policy from `FORCE_ENCODED_SURROUND_ALWAYS` to `FORCE_NONE`, and the capture route exposes active 48 kHz stereo PCM, so no model-wide `+500 ms` correction may be inferred. |
| 40 | 2026-09-19 | Added AUDIO-001 through AUDIO-005 for the reported Fire TV Pro `PBSNewsHour` approximately `+500 ms` device/output-path offset: require matched Pro/non-Pro characterization, decoded-PCM Media3/legacy-Exo implementation, truthful GSY/IJK capability, encoded-passthrough safety, and physical HDMI regression without model-specific automatic offsets. |
| 39 | 2026-09-19 | Completed CC-007. DVB is no longer a CC1/CC2 type or Auto candidate; one top-level DVB selection now owns bitmap captions. Legacy slot-DVB preferences normalize to Auto. Stock `.175` / non-Pro `.25` selected DVB track 2 with local bitmap cues and no Teletext overlay. APK SHA-256 `e5551f9b1af0dd178aae86b12f05702b2ef1352646d95f1e0b7d6eb26db31944`. |
| 38 | 2026-09-19 | Completed CC-006. Explicit local CC1/CC2/DVB now has exclusive renderer ownership and sends a one-time legacy CC reset, preventing simultaneous STV Teletext and Android DVB captions. Stock `.175` / non-Pro `.25` Media3 Pull selected DVB track 2 and rendered one caption surface. APK SHA-256 `b8dc2dd5a16e900dba06086b9b5e221c6fe8ebe83323bcadda1b8b12241249f4`. |
| 37 | 2026-09-19 | Completed CC-005. Broadcast CC and SRT/DVD subtitle selection are now independent; Auto ignores synthetic CEA tracks until real CEA samples are observed, allowing stock UK DVB/Teletext streams to resolve correctly. Full 552 Python, 86 MCP, 238 Core, static validation, clean build, settings-preserving install, and stock `.175`/non-Pro `.25` Media3 Pull hardware caption-cycle gate passed. APK SHA-256 `c51ce222718d4f44694c05db3ac81c5416c8d3c1666065e32ff4a3445533b6a5`. |
| 36 | 2026-09-19 | Added CC-005: separate STV broadcast CC1/CC2 resolution from the ordinary SRT/PGS/DVD subtitle preference, remove subtitle-language fallback from CC slots, and clarify the long-press/settings labels. Physical stock `.175` / non-Pro `.25` validation remains pending. |
| 60 | 2026-09-20 | Completed FOUND-013: reproduced the Fixed Transcoding Settings exit as an AndroidX `ListPreference` integer/string `ClassCastException`, added a pre-inflation value-preserving migration and dual-form runtime reads, changed debug writes to the canonical string form, and physically proved the preserved `.25` settings/activity/chooser with no fatal exception. |
| 59 | 2026-09-20 | Completed FOUND-012: fixed updated Core DVD transcoder resolution to honor the stock `SageTVTranscoder`-first path, made Android diagnostics/harness distinguish real MIM from Native fallback, and passed the generated authored DVD on `.232` / `.25` through VAAPI `h264_vaapi` and hardware AVC at 1.002x with zero drops plus control/STOP recovery. Stock `.175` and stock `ffmpeg` remained untouched. |
| 35 | 2026-09-16 | Completed UNIFIED-001: regenerated the 1,449-file manifest, rebuilt/installed APK `0f827b7b3955594e67fef4a763b5644c8fca5a555bfc81b63262b7bfe2769489`, passed 552 static tests, 86 MCP tests, Core/Android tests, and physical unified-graphics OFF/ON stock `.175` sessions on non-Pro `.25`; fixed subsequent format-256 GDX texture rows and documented the HD300 video-plane fallback. |
| 34 | 2026-09-16 | Added UNIFIED-001: opt-in stock HD200/HD300 unified graphics capability, format-256 Y/UV image bridge, safe video-plane fallback, Playback Settings switch, and MCP A/B control. |
| 33 | 2026-09-16 | Fixed CC-004 startup timing: Media3 and legacy Exo reapply the persisted caption slot when asynchronous subtitle tracks are discovered, so DVB captions activate automatically on a new playback session without reselecting the menu item. |
| 32 | 2026-09-16 | Fixed CC-004 follow-up: preserve the stored `dvb` mode in the MediaCmd getter and show SageTV authority feedback only for explicit STV selection, so the caption menu no longer reverts DVB to the previous mode. Rebuilt and installed in-place on non-Pro `.25` without clearing settings. |
| 31 | 2026-09-16 | Completed CC-004: added explicit Android-local DVB caption mode beside OFF/CC1/CC2/STV, prevented server caption state and Teletext fallback from replacing it, and kept the UI/diagnostics truthful about DVB bitmap versus Teletext. |
| 30 | 2026-09-14 | Completed TTX-003 on stock `.175` / non-Pro `.25`: compact persistent CC1/CC2 profile UI, verified stream inventory, asynchronous re-resolution, continuous Teletext delivery, and physical Off/CC1/CC2/Off/CC1 evidence all pass. A caption-scoped HD300 binary/source audit proved DVB bitmaps were decoded to a local surface and selected separately by command 36/type 1; Android now accepts that PID command without falsely advertising the HD300 unified-YUV graphics cache. The broader EXT-004 audit remains deferred and phase #5 remains stopped. |
| 29 | 2026-09-14 | Added deferred EXT-004 at user direction: perform a complete clean-room HD200/HD300 firmware and legacy-extender behavior audit for reusable Android features after current caption/release work; do not start it during TTX-003. |
| 28 | 2026-09-14 | Added TTX-003 at user direction: make CC1/CC2 virtual stream-aware slots, expose dynamic type/language controls, and add a read-only current-video inventory plus resolved-service diagnostics. Phase #5 remains stopped. |
| 27 | 2026-09-14 | Completed TTX-002 on stock `.175` / non-Pro `.25`: independent Level-1 Teletext decoding, CC1/CC2 event-225 mapping, direct device rendering, long-press CC selection, lifecycle resets, ordered concurrent delivery, and an independent player-clock pump. Fixed the reported intermittent caption freeze caused by idle STV OSDs stopping `GETMEDIATIME`; HDMI, pause/resume, seek, Breakfast, and Classic Holby evidence pass. Phase #5 remains stopped. |
| 26 | 2026-09-14 | Added TTX-002 at user direction as the active post-release feature: independently implement and physically validate stock-server DVB Teletext subtitle-page decoding, timing, selection, shared rendering, and lifecycle safety without copying GPL reference-player decoder code. Phase #5 remains stopped. |
| 25 | 2026-09-14 | Completed TTX-001. Fixed a case-sensitive Media3 FFmpeg MPEG-L2 capability alias that had made stock `.175` reject otherwise supported Pull playback and fall back to a 352x240 MPEG-2 transcode. On non-Pro `.25`, the corrected APK played the original H.264 TS with hardware AVC and physically passed bounded Teletext preservation for Breakfast (PID `0x157f`, page 888, 446 timestamped PES/1,338 units) and Classic Holby (PID `0x0947`, page 888, 76 timestamped PES/98 units), both with zero PTS regressions and continuity errors. Taskmaster played through an exact stock MediaServer path and correctly returned `not-detected` as the DVB-bitmap-only negative control. Phase #5 remains stopped. |
| 24 | 2026-09-14 | Added TTX-001 at user direction: implement the bounded pre-decoder Teletext PES preservation test inside Test Current Video and physically validate the two Teletext-positive USER_TEST recordings plus the Taskmaster negative control on non-Pro `.25` against stock `.175`. Phase #5 remains stopped. |
| 23 | 2026-09-13 | Completed GH-005: committed the SMB implementation and v0.5.92 release state as `d7dda33` and `8a3def2`, passed the primary and fresh Git-less source test/validation/clean-build gates, published five bullet-documented assets at `v0.5.92`, re-downloaded and verified the public APK SHA-256, confirmed successful GitHub source contracts, and verified the Pages latest-release endpoint. Phase #5 remains stopped. |
| 22 | 2026-09-13 | Added GH-005 after explicit user approval to publish the completed SMB-001 work as GitHub source/APK release v0.5.92; phase #5 remains stopped. |
| 21 | 2026-09-13 | Completed SMB-001: added reusable authenticated/anonymous server-share profiles, compact labeled server editor, separate server and folder chooser dialogs, folder and parent icons, root-parent return to server selection, mapping-local edit resolution, port-445 default/custom-port parsing, compatibility materialization for all SMB consumers, and settings-preserving APK updates. Static validation, 51 focused Linux tests, Core/Android JUnit, a 63-task Android build, physical `.25` browsing/Test/Apply against stock `.175`, and preserved-settings reinstall all passed. |
| 20 | 2026-09-13 | Added SMB-001 at user direction after the published GitHub release while keeping phase #5 stopped: redesign normal SMB setup around reusable servers, separate mapping/folder dialogs, and compatibility-preserving derived values. |
| 19 | 2026-09-13 | Completed GH-004: created the excluded temporary ready-to-paste forum announcement under workspace `artifacts/temp`, directing playback reports to the GitHub issue form and documenting Test Current Video plus no-email SMB diagnostic export. All four tightly cropped generated-fixture screenshot URLs returned HTTP 200. Also published a separate tested New feature request form and provisioned the playback labels referenced by the existing issue form. |
| 18 | 2026-09-13 | Completed GH-003: published three logical commits through `71401a4`, observed successful repository source-contract, build, status, and Pages checks, created the public `v0.5.91` release with bullet-formatted notes and five APK/source/hash/manifest assets, downloaded and re-hashed the public APK, and verified that the Pages endpoint returns HTTP 200 and resolves `v0.5.91`. |
| 17 | 2026-09-13 | Completed GH-002: the primary tree passed full validation, a clean 60-task APK build, strict APK inspection, and handoff/GitHub bundle creation. A fresh Windows-extracted, Git-less source archive then passed its 1,423-file manifest, 537 scaffold/static tests (one Git-metadata-only skip), 84 MCP tests, Core JUnit, full validation, and an independent clean 60-task APK build. The gate also fixed parent-Git index inheritance in extracted manifest checks. |
| 16 | 2026-09-13 | Completed GH-001: consolidated the Unreleased changelog, recorded ONN/DVD and exact-path evidence, published cropped generated-fixture diagnostic screenshots and GitHub issue instructions, verified `VERSION=0.5.91`/`REQUIRES_BUILD=true`, scoped raw ADB to the selected device, and regenerated the complete 1,423-file manifest after 536 static/scaffold, 84 MCP, and Core JUnit tests passed. |
| 12 | 2026-09-13 | At user direction, kept MATRIX-002 active through ONN closure, moved GitHub documentation/issue-submission/release preparation immediately afterward, and deferred a reduced affected-row MATRIX-003 plus final cross-device synchronization until after the GitHub refresh. |
| 13 | 2026-09-13 | Made the ordering gate explicit: MATRIX-003 cannot start until the current GitHub release, commits, repository update, and issue/diagnostic submission page updates are complete. |
| 14 | 2026-09-13 | Closed MATRIX-002 from ONN v1 stock-server evidence: authored DVD, physical SCOOBY menus, exact 8:00 ALADDIN seek/cadence/control recovery, native fallback, and teardown all passed. GitHub release work is now the active phase. |
| 15 | 2026-09-13 | Added GH-004 after GitHub publication: a temporary, screenshot-backed forum post under workspace artifacts/temp that directs playback discussion and diagnostic submissions to the new GitHub issue workflow. |
| 11 | 2026-09-13 | Connected the DISC harness to mode-discovered TOML fixtures with stock-Web versus Vibe exact-path selection, added the representative physical-menu DVD fixture, and completed the authored-DVD ONN/stock-server sub-gate. |
| 10 | 2026-09-13 | Completed MATRIX-001 after the enabled Scream MKV was discovered by mode and passed seven stock-server Pull configurations plus 28 control recoveries on ONN v1 with no slow/error/watchdog result. |
| 9 | 2026-09-13 | Explicitly bounded MATRIX-001 long-recording Comskip recovery with a focused physical ONN run (7.030s, retained hardware decoder, no crash/watchdog, Pull read wait dominant) and added the configured third MKV closure case as MATRIX-001-MKV3. |
| 8 | 2026-09-13 | Completed the adaptive cold-storage gate on ONN v1: normal-first, recent-file, and forced slow-discard/retry paths all produced healthy hardware A/V with zero infrastructure/startup failures; reports now count every sliding-TTL refresh. |
| 7 | 2026-09-13 | Completed FOUND-011: replaced role-specific fixture keys with a validated multi-fixture/multi-mode registry, added mode-driven discovery, server selection/Web/extension metadata, device/server STV expectations, expected media traits, and configurable adaptive-storage defaults. |
| 6 | 2026-09-13 | Completed D6 physical hardware validation. Non-Pro MediaTek passed the full Media3, legacy Exo, GSY/Media3, and GSY/legacy-Exo codec/transition matrices plus seek/FLUSH and HOME/return gates. Shield Tube and ONN v1 codec/delegate coverage passed through full and focused-resume evidence. FFmpeg HDMI review found the matrix-only SageMC stopped-popup race; cleanup is now opt-in and guarded by the replacement MediaFile ID plus active player. |
| 5 | 2026-09-12 | Completed D5 instrumentation and fixtures: both Exo generations expose bounded audio underrun/output error plus track/format transition events, and FFmpeg generation now proves TS timestamp discontinuity, PMT audio-type change, and MPEG-2 sequence-resolution change fixtures. Forty-seven focused tests, fixture generation, Android compilation, and diff checks pass. |
| 4 | 2026-09-12 | Completed D4: only a classified fatal runtime video-codec failure can exclude the selected decoder for the current playback session and trigger one position-preserving renderer/codec reconstruction; static/Core/Android compilation gates pass and physical proof remains in D6. |
| 3 | 2026-09-12 | Marked D3 complete after Core telemetry tests, 40 player-backend static tests, and Android TV Java compilation passed; stats, MCP, Test Current Video, and diagnostic exports share the bounded telemetry. |
| 2 | 2026-09-12 | Added DEVICE-001 at the user-requested end of active work for Android 8 tablet MPEG-2/H.264 cadence, Dolby Digital silence, and Android 5 install compatibility. |
| 1 | 2026-09-12 | Converted the volatile active-only backlog into a stable, ID-based master checklist at the user's request; retained completed foundation work, marked D1/D2 complete from passing code/static/build evidence, and preserved every active/deferred task in its existing dependency order. |

### Archived completed checklist items (2026-09-30)

These completed items were moved from active task sections immediately
before commit. Stable IDs, acceptance evidence, and source context are
preserved; active sections contain unchecked work only.

#### From `## 0. Completed foundation retained for continuity`

- [x] **FOUND-001 - Stock-server-first compatibility.** Make the unmodified
  SageTV server the first playback gate and keep optional Sage.jar/MIM/FFmpeg
  extensions negotiated with safe fallback.

- [x] **FOUND-002 - Universal playback diagnostics overlay.** Provide dynamic
  player/source/decoder/audio/buffer/network/CPU diagnostics and MCP control
  without continuously instrumenting playback.

- [x] **FOUND-003 - Test Current Video.** Provide a bounded, reversible
  in-client playback test whose redacted result is included in diagnostic
  exports.

- [x] **FOUND-004 - Diagnostic bundle export.** Support manual and automatic
  export, independent authenticated/anonymous diagnostic SMB destinations,
  connection tests, and exit-time flushing for Always mode.

- [x] **FOUND-005 - Generated regression fixtures.** Maintain MPEG-2/AC3/CC,
  seek/comskip, live, discontinuity, and authored-DVD fixtures and their
  reproducible generation scripts under the shared test directory.

- [x] **FOUND-006 - DVD Native and compatibility foundation.** Implement DVD
  menu/title/audio/subtitle/chapter controls, main-feature behavior, hardware
  playback, Hybrid/MIM option, and safe stock-server fallback.

- [x] **FOUND-007 - Player and remote control foundation.** Preserve Media3,
  legacy ExoPlayer, IJK, and GSY delegates with play/pause/seek/FF/RW/Stop,
  captions, lifecycle recovery, fullscreen, and long-press diagnostics.

- [x] **FOUND-008 - ONN v1 commissioning and basic hardware matrix.** Commission
  ADB/MCP/HDMI and prove applicable Media3, legacy Exo, IJK, and both GSY
  delegates can start, play audio, seek, pause, and recover on stock-server
  MPEG-2 content.

- [x] **FOUND-009 - Same-file Pull seek investigation.** Prove repeated PCR
  timestamp discovery, not repeated decoder discovery, dominates distant seeks;
  retain the validated 256 KiB/16x search and bounded 8 MiB exact-byte cache.

- [x] **FOUND-010 - Long-recording control test.** Exercise a completed 5.5-hour
  recording on stock and Vibe servers with Wait-for-playback On/Off, shuttle,
  Stop, and restart; record that ONN v1 did not reproduce the reported stuck
  OSD.

- [x] **FOUND-011 - Durable fixture registry.** Store every durable physical
  fixture as a named TOML record with a generic path, path interpretation,
  per-fixture and per-mode switches, expected media metadata, and comments.
  Discover enabled tests by mode rather than hard-coded fixture IDs; record
  server stock/Vibe selection, Web-control capability, expected extensions,
  device/server STV, and adaptive storage defaults.

- [x] **FOUND-012 - DVD MIM plugin integration.** Route the updated Core DVD
  transform through SageTV's stock transcoder-path precedence, expose the real
  negotiated MIM transport in Android diagnostics, apply transport-specific
  DISC gates, and physically prove the generated authored DVD through the
  optional FFmpeg plugin on isolated `.232` / non-Pro `.25` without replacing
  stock `ffmpeg` or modifying stock `.175`.

- [x] **FOUND-013 - Fixed-transcoding settings type migration.** Normalize
  legacy integer bitrate preferences to AndroidX list strings before screen
  inflation, preserve their exact values and every unrelated setting, make
  runtime integer reads accept both representations, and prove the retained
  `.25` preferences render and remain selectable without a process exit.

- [x] **FOUND-014 - Stock API commissioning-event replacement.** Remove private
  MiniClient events 230-232 from Android/Core after exact indexed watch,
  from-beginning, and dotted-channel controls pass through the stock-compatible
  Core MCP plugin. Route automation seeks through public `Seek(long)` and prove
  stable stock DVD Push seeks physically.

- [x] **FOUND-015 - Stock-compatible local DVD output refresh.** Replace the
  event-233 server-seek decoder-reload handshake with a bounded Media3 Surface
  refresh that retains the player, Push datasource, DVD logical clock, audio,
  and playback intent. Remove event 233 from Android and Core, expose a bounded
  MCP verification control, and gate it on stock Core with unified graphics
  disabled.

- [x] **FOUND-016 - Functional capability protocol names.** Replace the
  Vibe-branded DVD and general playback-rate properties with the functional
  `DVD_DISC_*` and `VIDEO_PLAYBACK_RATE` names without legacy wire aliases,
  make unknown GET/SET properties fail safe, rebuild Core and Android, and
  install/launch the settings-preserving APK on Pro and non-Pro Fire TVs.

- [x] **FOUND-017 - Provider-neutral DVD transform.** Replace MIM-specific DVD
  transport and policy values with `dvd_mpegts_v1` and
  `transformed_main_feature`, preserve only bounded saved-setting/URL migration
  compatibility, and prove negotiation and fallback with focused tests. Core
  owns only the generic SPI; the optional FFmpeg plugin owns MIM execution.

- [x] **FOUND-018 - Device test-artifact hygiene.** Remove accumulated
  root-level screenshots, UI dumps, logs, and screen recordings from the
  non-Pro test device. Capture screenshots directly to the host and stage
  screen recordings only in a dedicated device directory that is removed in a
  `finally` block after pull success or failure. Preserve app settings,
  diagnostics, unrelated media, and other applications.


#### From `## 1. ONN hardware MPEG-2 and long-recording UI regression`

- [x] **ONN-001 - Universal hardware correction.** Make the correction universal by container/stream/decoder capability or
  decoder implementation family. Do not key production behavior to ONN model
  `100026240` unless no technically accurate runtime signal exists; retain
  Fire TV, NVIDIA H.264/H.265, captions, seeking, and file-transition behavior.
  Completed with no production model-name branch: decoded-PCM AC-3 policy and
  strict hardware video selection pass MediaTek Fire TV, Amlogic ONN v1, and
  NVIDIA Shield physical matrices across Media3, legacy ExoPlayer, and both
  GSY delegates. Resolution/PMT transitions, malformed containment, captions,
  seeking, and lifecycle evidence remain green or explicitly hardware-skipped.

- [x] **ONN-002 - Stop-key compatibility.** Verify Android `KEYCODE_MEDIA_STOP` and relevant remote scan/key events
  reach the SageTV Stop command without changing D-pad behavior or swallowing
  keys owned by DVD menus. Cover the Control4 report with raw key telemetry and
  a physical Stop/playback teardown gate where that remote is available.
  The shared Activity/key-map path now records key code/name, scan code, action,
  repeat count, source, device ID, long-press state, and mapped Sage command.
  ONN v1 physically passed injected Android `KEYCODE_MEDIA_STOP` -> SageTV
  `STOP` -> quiescent player teardown. A Control4 diagnostic bundle can now
  prove whether its Android TV driver emits key code 86 or a different event;
  no DVD D-pad mapping was changed.

- [x] **PULL-001 - Growing-recording backward-position guard.** Protect
  Media3 Pull playback when a growing MPEG-TS reports an unexplained large
  backward position jump: preserve the last stable position and recover the
  source once without changing explicit seeks or completed-file behavior.
  Unit coverage, Android shared Gradle tests, and a direct stock-server
  non-Pro `.25` run of `TheChase-26742651-0` passed; the 90-second observation
  advanced monotonically with no reset. The original 10--20 minute report was
  not reproduced, so retain it as affected-device follow-up evidence rather
  than treating this focused gate as proof of universal closure.

- [x] **PULL-002 - Growing-recording stale-duration timeout.** Correct the
  Media3 1.11 `STUCK_PLAYING_NOT_ENDING` false positive on stock-server
  timeshifted Pull playback. A growing TS may continue delivering and rendering
  appended bytes after Media3's initial finite period duration; the generic
  60-second detector must not show `ERROR_CODE_TIMEOUT` and reprepare at an
  approximate TS sync point. Preserve every other stuck-player detector,
  completed-file behavior, explicit seeks, and non-Pull transports. Validate
  the supplied `BargainHunt-Naseby31-26776208-0.ts` evidence and a real growing
  recording on stock `.175`, SageMC, and non-Pro `.25` without changing Core.

- [x] **CC-004 - Explicit DVB caption mode.** Add `DVB` beside `OFF`, `CC1`,
  `CC2`, and `STV` in the Android caption selector. DVB selects a local bitmap
  subtitle track, bypasses server CC-state and Teletext fallback while active,
  and keeps the displayed mode truthful. STV remains server/STV-controlled and
  actual Teletext is only bridged when a Teletext track is selected.

- [x] **CC-005 - Separate broadcast CC from ordinary subtitles.** Ensure stock
  SageTV `VIDEO_CC_STATE`/CC1/CC2 resolves only broadcast caption services,
  never the generic SRT/PGS/DVD subtitle preference. Label the
  long-press UI and playback settings so users can tell **Broadcast captions
  (CC)** from **Subtitles (SRT/DVD)**, preserve English-first Auto behavior,
  and validate the fix on stock `.175` / non-Pro `.25` without clearing data.
  Completed with evidence-based Auto fallback for synthetic CEA tracks: the
  stock UK Breakfast stream selected Teletext for the legacy event-225 path,
  passed continuous clock delivery, and passed Off/CC1/CC2/Off/CC1 cycling.

- [x] **CC-006 - Single caption renderer and truthful stock-DVB ownership.**
  When stock SageTV has no `VIDEO_CC_STATE`, make explicit local CC1/CC2/DVB
  selection disable and flush the event-225 Teletext bridge before Android
  renders Teletext or DVB. Label stock STV DVB as `STV Subtitles`, omit
  synthetic/unobserved CEA services from the active inventory, and prevent a
  previously selected STV CC channel from remaining as a second caption.
  Non-Pro `.25` / stock `.175` Media3 Pull hardware playback selected DVB track
  2 and rendered one bitmap-caption surface; evidence is
  `artifacts/firetv/20260919-152730_caption-media3-pull-visible.png`.

- [x] **CC-007 - Make DVB an explicit mode, not a CC1/CC2 mapping.** Remove
  DVB from both virtual-slot type menus and from CC1/CC2 Auto resolution.
  Preserve CEA/Teletext virtual slots, show DVB in the inventory with a direct
  `select DVB` instruction, and normalize the short-lived saved CC-slot DVB
  value to Auto. Selecting the one top-level `DVB` mode remains the only local
  bitmap override. Core policy tests, 92 focused Python tests, source-contract
  validation, clean build, and stock `.175` / non-Pro `.25` Media3 Pull passed;
  DVB mode selected track 2 with bitmap cues and no Teletext overlay.

- [x] **UNIFIED-001 - Opt-in HD media-player graphics capability.** Audit the
  stock SageTV `GFX_YUV_IMAGE_CACHE=UNIFIED` contract and implement it behind a
  persisted Playback Settings switch. When enabled, negotiate the stock
  unified capability, retain DVB/TS behavior, decode format-256 Y/UV image
  lines through the Android renderers, and diagnose/fail safely for an
  unsupported HD300 video-plane handle. When disabled, preserve the existing
  handshake exactly. Validate the setting and MCP control on non-Pro `.25`
  against stock `.175`, including reconnect, ordinary playback, DVB captions,
  seek, and renderer fallback. Completed: Core/Android unit tests, 552 static
  tests, 86 MCP tests, clean APK build/install, and stock `.175`/non-Pro `.25`
  physical OFF/ON sessions all passed playback, audio, fullscreen, seek,
  pause/resume, stop/teardown, reconnect, and error-state gates. The GDX
  renderer now updates subsequent format-256 Y/UV rows in the existing texture;
  unsupported HD300 handles remain a safe logged SurfaceView fallback.


#### From `## 2. Kodi/VLC/FFmpeg-derived hardware-decoder stability phase`

- [x] **D1 - Playback error classification.** Classify datasource/open/read,
  container/parser, codec initialization, fatal runtime codec, audio output,
  and active seek/flush/teardown errors. Unit-test recovery and presentation
  decisions before changing player listeners.

- [x] **D2 - Policy-filtered initialization fallback.** Let Media3 and legacy
  Exo walk the already-filtered candidate list. Prove strict `Hardware` remains
  hardware-only and strict `Software` remains software-only; GSY delegates
  inherit the change and IJK remains unchanged.

- [x] **D3 - Decoder-attempt telemetry.** Expose ordered candidates, attempted
  and selected decoder, initialization failures, session exclusions, fallback
  reason, codec-error count, and recovery result through stats, MCP, Test
  Current Video, and diagnostic exports.

- [x] **D4 - Session-local fatal-decoder quarantine.** Only after D1/D3 prove a
  fatal codec error, exclude that decoder for this playback session, rebuild
  once at the preserved position, and try the next policy-eligible candidate.
  Never persist an automatic exclusion or quarantine datasource/parser/seek/
  flush/teardown failures.

- [x] **D5 - Transition/audio evidence.** Add bounded audio-underrun,
  audio-output-error, program/track-change, and format-change counters. Extend
  generated TS discontinuity, PMT/track-change, MPEG-2 sequence-change, and
  seek/flush tests; make no new behavior rule without a failing fixture.

- [x] **D6 - Hardware-only regression matrix.** Validate Media3, legacy Exo,
  and their GSY delegates using MPEG-2 1080i/720p59.94, H.264, HEVC, TS
  discontinuity, seek/flush, file transition, and HOME/return cases. Commission
  MediaTek Fire TV first; NVIDIA and ONN/Amlogic sign-off require those physical
  devices and must not block unrelated work. MediaTek `.25` passed all four
  backend/delegate codec matrices, the four-configuration seek/FLUSH matrix,
  and all four HOME/return lifecycle cases. NVIDIA Shield Tube and ONN v1
  physically passed the same codec/delegate coverage; isolated resume reports
  close rows affected by stock-server control timeouts in their original runs.
  A guarded test-only stale-StopPopup cleanup now waits until the replacement
  MediaFile is current and active, so it cannot close the SageMC context before
  Watch. Unsupported profiles remain explicit skips rather than false passes.


#### From `## 2. Kodi/VLC/FFmpeg-derived hardware-decoder stability phase`

Parent context: `- [ ] **AUDIO-001 - Matched Pro/non-Pro A/V-sync characterization.** Determine`

  - [x] Pro A/B establishes that the delay follows the external surround/output
    route: Fire OS PCM and the HDMI-capture route are synchronized, while Best
    Available through the original surround path exposes the reported delay.


#### From `## 2. Kodi/VLC/FFmpeg-derived hardware-decoder stability phase`

- [x] **AUDIO-002 - Runtime decoded-PCM audio offset.** Implement a bounded,
  timestamp-aware signed audio offset for Media3 and legacy ExoPlayer using
  their supported audio-sink/renderer contracts rather than adding a second
  master clock or an unbounded sleep. Match Kodi's user-facing sign convention,
  provide a `-4000..+4000 ms` range in `25 ms` increments, apply changes to active playback,
  and preserve SageTV's media timeline, seeking, pause/resume, track switching,
  growing-stream, and lifecycle ownership.
  - [x] Replace the generic full-size audio dialogs with a Kodi-inspired
    two-column Audio settings panel while retaining Vibe colors. The live
    offset editor is a compact top slider with `25 ms` Left/Right increments
    over `-4.000..+4.000 s`; Back keeps the current-playback value and returns
    to Audio settings, while **Set as default for all media** is the separate
    persistent action. Physical non-Pro validation confirmed the layout,
    focus return, live adjustment, zero reset, and Back navigation at 1080p.

- [x] **AUDIO-003 - Backend delegation, scope, and truthful capability.** Make
  GSY Media3 and GSY legacy-Exo delegates inherit the proven offset behavior;
  preserve session-only and saved-device-default scopes and export requested,
  effective, and applied offsets through stats/MCP/diagnostic bundles. Keep IJK
  unavailable unless its real output API can apply the same contract; never
  report success for a backend that ignored the setting.

- [x] **AUDIO-004 - Encoded-passthrough safety boundary.** Support audio offset
  first for decoded PCM. When AC-3/E-AC-3/DTS encoded passthrough is active,
  either use a separately proven timestamp-safe mechanism or fail closed with
  a precise explanation. Do not silently disable passthrough, corrupt IEC61937
  bursts, or apply an automatic Fire-TV-model offset.


#### From `## 2. Kodi/VLC/FFmpeg-derived hardware-decoder stability phase`

- [x] **AUDIO-005 - Physical offset and regression gates.** On Fire TV Pro and
  unmodified stock `.175`, measure the original TV/surround route and compare
  the alternate HDMI-capture PCM route with the authored pulse fixture and the
  PBS NewsHour speaking interval. Test seek, pause/resume, audio-track and
  PMT/format transitions, live replacement, HOME/return, and teardown across
  direct Media3, direct legacy Exo, and their GSY delegates. The current-code
  gate passed using same-clock C920 video/microphone evidence plus the focused
  four-backend encoded lifecycle checks at revision 113. The user prioritized
  completion before MIMFIX-003; only a later change touching the A/V path
  invalidates the affected rows.

Parent context: `- [x] **AUDIO-005 - Physical offset and regression gates.** On Fire TV Pro,`

  - [x] Pro `.29` / stock `.175` Media3 Pull changed decoded PCM -> encoded
    passthrough -> decoded PCM during active playback, preserved position, and
    changed telemetry between software AC-3 decode and hardware passthrough.

  - [x] Pro live `+250 ms` application and reset to `0 ms` completed without a
    playback restart or error.

  - [x] Non-Pro `.25` / stock `.175` passed Media3, legacy Exo, IJK, and GSY
    Auto startup with decoded audio; legacy Exo also passed the live
    decoded/passthrough/decoded transition.

  - [x] Add a server-independent, in-client bouncing-ball calibration test to
    Audio settings. Its reproducible embedded 1280x720/59.94 H.264 plus 48 kHz
    stereo AC-3 fixture aligns ball impact and a 25 ms click; it
    loops through Media3 using the selected decoded/passthrough route, adjusts
    in `25 ms` steps, restores the program mute state, and applies the selected
    session offset on Back. Host generation, probe, contracts, and APK build
    pass; physical receiver/display calibration remains part of the open gate.

  - [x] Restore the full-height bounce path, move all fixture identity and
    impact instructions into the unused left/right side columns, and move the
    compact slider panel into the lower-right side column so it cannot cover
    the impact travel. A Pro `.29` screenshot confirmed the center path remained
    clear. On-device ADB/log validation confirmed that `+1.125 s` shifted 1,742
    audio samples, `-1.125 s` delayed 3,555 video samples, Center reset to
    `0.000 s`, and Back returned to the active MiniClient without a fatal
    exception. This is internal timestamp proof, not HDMI/receiver audible
    synchronization evidence.


#### From `## 2. Kodi/VLC/FFmpeg-derived hardware-decoder stability phase`

- [x] **AUDIO-006 - Encoded-passthrough A/V clock offset.** The opt-in
  Media3/legacy-Exo timestamp paths shift audio for positive and video for
  negative correction without changing encoded sample bytes; their GSY
  delegates inherit the policy. The original Pro TV/surround C920 measurements
  passed both signs, near-full-range values, visible endpoints, and zero reset.
  The four-backend stock-server lifecycle gate retained an applied `-400 ms`
  encoded path through HOME, user pause, return, PLAY, and teardown at revision
  113. IJK remains unavailable; the saved default remains off.

Parent context: `- [x] **AUDIO-006 - Encoded-passthrough A/V clock offset.** Add an Audio`

  - [x] Add an opt-in, default-off Audio settings toggle and preserve the
    existing fail-closed behavior when the active backend cannot support it.

  - [x] Implement independent Media3 and legacy-Exo extractor timestamp
    adapters. Positive values shift audio presentation timestamps; negative
    values shift video presentation timestamps; encoded sample bytes continue
    through the original `sampleData` path unchanged. GSY inherits the active
    delegate and IJK remains unavailable.

  - [x] Apply offset/toggle changes to the active atomic timestamp controller,
    then perform one debounced same-position seek to flush pre-change queued
    samples. Do not release/rebuild the encoded player or AudioTrack for an
    offset-only change; cancel pending work at teardown and preserve existing
    source-replacement, track, format, seek, and pause/resume lifecycle paths.

  - [x] Export requested/applied path, enabled state, and shifted-sample
    counters through Playback Stats, debug/MCP state, and diagnostic bundles;
    add controller unit and source-contract tests.

  - [x] On non-Pro `.25` against stock `.175`, Media3 Pull and legacy Exo Pull
    both passed live `+25 ms` audio-delay, `-25 ms` video-delay, and zero-reset
    smoke checks on indexed `Scream_1`. Debug counters proved the intended
    timestamp side changed, playback remained active without an error, and the
    session was restored to decoded PCM with passthrough offset off. This is a
    client-path smoke check, not the receiver/ARC synchronization gate below.

  - [x] Add debug-only MCP `dev_set_active_audio` control for deterministic
    output-mode, enable/disable, and signed-offset changes. Tool discovery and
    a live Media3 `+25 ms` application/reset passed on `.25`; the final state
    was decoded PCM, zero offset, passthrough offset off, and healthy playback.

  - [x] Reproduce the Pro `.29` failure as a Fire OS input-dispatch ANR while
    the old offset-only path released/rebuilt the encoded player and AudioTrack
    on the UI thread. With the in-place controller/re-anchor fix installed,
    direct Media3 Pull on stock `.175` passed rapid debug changes and the real
    on-screen slider (`8x` right, `8x` left, Back/Save): the PID remained
    stable, playback stayed active, and clean logcat contained no new ANR or
    fatal exception. The session was restored to decoded PCM, offset disabled,
    and `0 ms`.


#### From `## 2. Kodi/VLC/FFmpeg-derived hardware-decoder stability phase`

Parent context: `- [ ] **DVD-001 - Fire TV Pro sustained ALADDIN playback regression.** Fix the`

  - [x] Proved the captured exit was not caused by Unified graphics: the
    failing session had `unifiedGraphicsSurfaces=false` and negotiated the
    legacy `SEPARATE` connection path.

  - [x] Added bounded stock-server type-5 GFX reconnect retries and made
    Media3/legacy-Exo track diagnostics change-driven and teardown-safe.

  - [x] Replaced Media3 DVD Push's zero/short rebuffer threshold with a
    `5,000 ms` startup and rebuffer reserve (`12,000 ms` maximum) while
    explicitly bypassing that reserve when a DVD reader generation must drain.
    This preserves short authored menu cells.

  - [x] Pro `.29` / stock `.175` Media3 hardware ALADDIN sought to `479846 ms`
    and advanced `56123 ms` in `60145 ms` (`0.933x`) with zero dropped video
    or audio frames and no process exit. A live encoded `+500 ms` offset also
    remained active for the follow-up observation with zero drops.

  - [x] Physically rendered the authored fixture root menu and Languages
    submenu after the load-control change, proving the segment-drain bypass
    retained short-cell navigation.

  - [x] Reproduced the opening READY/BUFFERING oscillation on Pro `.29` against
    stock `.175`, then repeated ALADDIN with the five-second reserve for more
    than 60 seconds. No READY/BUFFERING transition or AudioTrack underrun was
    observed after startup; decoded media stayed roughly `5.7..13.5 s` ahead.


#### From `## 2. Kodi/VLC/FFmpeg-derived hardware-decoder stability phase`

Parent context: `- [ ] **DEVICE-001 - Android tablet compatibility report.** After D6, diagnose`

  - [x] Built-APK inspection proves `minSdkVersion=23`, target API 36, and both
    ARM32/ARM64 ABIs. Documentation now states Android 6.0+ accurately; Android
    5 API 21/22 is an explicit unsupported install boundary.

  - [x] The diagnostic contract documents the exact device, decoder, cadence,
    AudioTrack, passthrough, underrun, buffer, and current-video evidence an
    Android 8 reporter can export without ADB.


#### From `## 3. Final physical playback matrix and release gate`

- [x] **MATRIX-001 - ONN v1 video matrix.** Run the consolidated video matrix on ONN v1: generated MPEG-2/AC3/CC,
  long OTA MPEG-2 TS, UK H.264/AC3/DVB/Teletext samples, H.264/H.265 fixtures,
  TS discontinuity/file transition, and stock-server MKV seek cases. Cover
  Media3, legacy ExoPlayer, IJK, and applicable GSY delegates with native
  hardware video decoding; verify startup, sustained cadence, audio, captions,
  pause/resume, seek/FF/RW/Stop, transition, and HOME/return.
  - [x] Taskmaster filtered UK HD H.264 sample: 5 hardware configurations and
    30 control recoveries passed on ONN v1.
  - [x] Breakfast UK HD H.264/AC3/multi-subtitle sample: 5 hardware
    configurations and 30 control recoveries passed on ONN v1.
  - [x] Classic Holby City UK SD H.264/multi-stream sample: 5 hardware
    configurations and 30 control recoveries passed on ONN v1.
  - [x] Generated 1080i MPEG-2/AC3/CC fixture: ONN v1 used the Amlogic
    hardware MPEG-2 decoder and passed 5 configurations/30 control recoveries.
  - [x] Long OTA MPEG-2 recording matrix executed: all 30 operations recovered
    with no crash/watchdog, while 4 large comskip-right recoveries consistently
    exposed a 6.1-6.6 second Pull/extractor read-amplification bottleneck.
  - [x] Correct or explicitly bound the long-recording large-jump recovery
    bottleneck, then rerun its focused hardware gate. The final focused ONN
    Media3 run recovered hardware video plus audio in 7.030 seconds with one
    retained decoder initialization/no release and no crash/watchdog. Its
    40.6 MiB/155-read delta spent 6.203 seconds in Pull reads, explicitly
    bounding the remaining stock MediaServer/MPEG-TS timestamp-search cost.
  - [x] Stock-server Beauty and the Beast MKV seek case: 5 ONN hardware
    configurations and 20 startup/seek/pause recoveries passed.
  - [x] Stock-server Lion King MKV seek case: legacy/IJK/GSY rows passed and a
    focused warm Media3 retry passed startup plus all seek/pause checks.
  - [x] **MATRIX-001-MKV3 - Stock Scream MKV.** Run the enabled third
    independently authored MKV through the stock-server hardware Pull
    startup/timeline/seek/pause gate so the MKV conclusion is not based on two
    files alone. Seven configurations passed startup and all 28 absolute-seek,
    forward/backward-skip, and pause/resume recoveries with no slow recovery,
    watchdog, crash, startup failure, or infrastructure failure.
  - [x] Validate cold-storage/HDD-spin-up startup tolerance; retain the first
    Lion King Media3 timeout as transient evidence until that gate is proven.
    - [x] Add an adaptive per-server/per-file first-use allowance: keep a
      normal first startup as measured, but discard/retry only a proven slow
      first startup; refresh a sliding recent-use timeout after every success.
    - [x] Physically prove normal-first, slow-discard/retry, and recent-file
      paths on ONN v1 without rerunning the completed full matrix. Beauty and
      the Beast Media3 hardware Pull passed at 7.354 seconds as the retained
      first result, passed the recent-file path, and passed a forced-threshold
      discard/retry at 7.488/7.706 seconds with two sliding-TTL refreshes.

- [x] **MATRIX-002 - ONN v1 DISC matrix.** Run the consolidated DISC matrix on ONN v1: authored diagnostic DVD plus
  representative menu and menu-less physical DVDs. Verify menu navigation,
  main-title selection, audio/subtitle changes, chapters, seek, sustained
  cadence, teardown, and native compatibility fallback.
  - [x] Authored diagnostic DVD on stock `.175`: normal Web MediaFile Watch,
    hardware MPEG-2, root/submenu/title navigation, chapter/audio/subtitle
    controls, pause/resume recovery, 69 decoded SPU events with zero malformed
    packets, screenshots, and complete Stop teardown passed.
  - [x] Representative physical menu DVD on stock `.175`: three focused
    SCOOBY runs passed 22 remote commands, root/title-menu/return transitions,
    hardware MPEG-2 plus AC-3 rendering, decoded menu SPU with zero malformed
    packets, and complete teardown. ONN ADB screenshots do not capture the
    separate video Surface, so the protocol/decoder/menu-overlay counters are
    the retained device evidence rather than interpreting black ADB frames.
  - [x] Menu-less ALADDIN motion/seek/sustained-cadence gate on stock `.175`:
    stock Sagex positioned the title at 483,583 ms for the 480,000 ms target;
    FF/REW, chapter, pause/play recovery, two-minute cadence, hardware MPEG-2,
    AC-3 rendering, and STOP teardown passed.
  - [x] Consolidate native fallback and teardown evidence and close MATRIX-002.
    Every retained authored/physical run used the stock `.175` Web/Sagex Watch
    path and native compatibility fallback, and ended with both `playerActive`
    and `dvdSessionPending` false.
---


#### From `## 4. GitHub source and APK refresh after active phases`

- [x] **GH-001 - Release documentation and metadata.** Update `CHANGELOG.md`, `HANDOFF.md`, durable compatibility/diagnostic
  documentation, task state, release metadata, and complete manifests from the
  final validated tree. Update the GitHub issue/reporting instructions and
  screenshots to show Test Current Video and diagnostic ZIP export/upload.

- [x] **GH-002 - Independent release verification.** Build and verify the clean APK, source archive, handoff/update bundle,
  checksums, and GitHub workflow from an independent checkout.

- [x] **GH-003 - Approved GitHub publication.** After explicit approval only, create logical commits, push `main`, create
  the release tag, attach the versioned APK/source artifacts, and verify the
  public download hashes and GitHub Pages latest-APK redirect.

- [x] **GH-004 - Temporary forum migration post.** After GH-003 and the updated
  GitHub issue workflow are publicly verified, create a ready-to-paste Markdown
  post explaining that playback discussion and issue submission should move to
  GitHub Issues. Include the Test Current Video and diagnostic-export process
  with screenshots. Store it only under the workspace `artifacts/temp`
  directory so it is excluded from project source/releases and can be deleted
  after use.


#### From `## 4A. Active post-release feature work`

- [x] **SMB-001 - Server-first SMB setup and folder browser.** Replace normal
  raw URL/credential/mapping entry with reusable device-local SMB server/share
  profiles. Provide separate server management, media-mapping, server-choice,
  and remote-folder dialogs; persistent folder and parent icons; implicit port
  445 with optional `host:port`; authentication-controlled credential fields;
  per-profile playback credentials; and compatibility materialization for the
  existing media, configuration, and diagnostic SMB implementations. Complete
  unit/static/build gates and physical non-Pro `.25` acceptance against the
  stock `.175` share. Phase #5 remains stopped by user direction.

- [x] **GH-005 - Publish v0.5.92 SMB release.** Synchronize release metadata,
  changelog, handoff, task state, and complete manifest; run full and
  independent source/APK gates; create logical commits; push `main`; publish
  the versioned APK/source/checksum/manifest assets with bullet-formatted
  notes; and verify public hashes, GitHub checks, and the Pages latest-APK
  redirect. Do not start the stopped phase #5 matrix as part of this release.

- [x] **TTX-001 - Bounded DVB Teletext PES preservation test.** Extend Test
  Current Video with a user-initiated, metadata-only MPEG-TS probe that proves
  PAT/PMT Teletext descriptor discovery, subtitle-page identity, Teletext PES
  and data-unit delivery, PTS presence/progression, continuity, and active
  Pull/Push/SMB transport. Keep the probe dormant outside the bounded test and
  never retain media payload or decoded text. Validate positive
  `Breakfast-26711345-0.ts` and `ClassicHolbyCity-SinsoftheFather-26696712-0.ts`
  plus negative-control `Taskmaster-ThisIsFoodGlue-26714235-0.ts` from stock
  `.175` on non-Pro Fire TV `.25`, and retain the results in diagnostic export.

- [x] **TTX-002 - DVB Teletext subtitle-page decoding and rendering.** Build an
  independently implemented, stock-server-compatible Level 1 subtitle-page
  path on top of the proven TTX-001 transport parser. Discover type-2/type-5
  subtitle services, decode Hamming-protected packet/page/row identity and the
  Latin G0 character/control subset needed by broadcast subtitle page 888,
  synchronize page updates and clears from PES PTS, and render through one
  Android overlay shared by Media3, legacy Exo, IJK, and GSY delegates. Expose
  Teletext tracks in the long-press subtitle selector, honor Off and preferred
  language without changing DVB bitmap or CEA behavior, reset safely on seek,
  flush, source replacement, and teardown, and retain bounded diagnostics.
  Validate Breakfast and Classic Holby on non-Pro `.25` against stock `.175`
  over original-TS Pull, including visible text, timing, Off/On, seek recovery,
  and no regression to hardware video or audio playback. Do not copy GPL
  decoder source; record the standards/reference behavior and implementation
  provenance. Completed with an independent Level-1/page-888 decoder, stock
  event-225 CC1/CC2 bridge, optional device overlay, direct long-press CC
  selector, independent 100 ms player-clock delivery, ordered cross-thread
  draining, and bounded diagnostics. Breakfast and Classic Holby physically
  pass original-TS hardware Pull on non-Pro `.25` against stock `.175`;
  Breakfast additionally passes continuous HDMI evidence, pause/resume, and
  large-seek recovery without relying on the SageTV OSD clock.

- [x] **TTX-003 - Stream-aware virtual CC1/CC2 controls.** Replace the crowded
  long-press caption selector with persistent virtual CC1/CC2 profiles for
  Auto, Teletext, DVB, CEA-608, and CEA-708 plus discovered-language choices.
  Show a read-only inventory of caption services in the active video and the
  actual service resolved for each slot, never infer a CEA-608 language, keep
  STV authority separate, and re-resolve profiles after asynchronous track
  discovery. Validate the UI and selection on non-Pro `.25` against stock
  `.175` without regressing continuous Teletext delivery. Completed with
  compact nested dialogs that remain open across selections, dynamically
  filtered type/language choices, verified service inventory, and distinct
  virtual-slot resolution. Stock `.175` on non-Pro `.25` physically passed
  Off/CC1/CC2/Off/CC1 with continuous event-225 delivery; CC2 visibly rendered
  the sole Teletext service and Off visibly removed it. A caption-scoped HD300
  binary audit also proved DVB bitmaps used a separate local surface and server
  command 36/type 1, not event 225. Vibe accepts that ordinary-video PID/disable
  command without changing DVD SPU behavior and retains client-local DVB
  selection when stock SageTV suppresses the command for non-HD300 graphics
  capabilities. Phase #5 remains stopped.

- [x] **UI-003 - Last-channel quick action.** Add a matching white vector icon
  between Page Up and Page Down in every active menu layout, labelled Last
  (Previous Channel), using the existing stock prev_channel event 60. Source
  binding/layout/vector contracts, compile and physical middle-cell focus pass.
  No new server endpoint or two-channel playback matrix is required for this
  UI addition; an actual live-TV recall was not performed in this gate.

- [x] **UI-004 - Nearest icon fallback.** Preserve the requested row/column
  when possible; otherwise choose the closest visible enabled focusable icon
  ahead in any row/column. Keep focus only if nothing exists in that direction.
  Eight unit tests and physical non-Pro horizontal/vertical fallback checks
  pass. This supersedes UI-002's strict empty-axis edge behavior without
  discarding its historical completion evidence.

- [x] **UI-002 - Sparse long-press menu focus.** Up/Down retains the column
  across empty rows; Left/Right retains the row across empty columns. Select
  the nearest visible, enabled, focusable icon along that axis; no candidate
  retains focus rather than wrapping. Scope this to the local icon dialog;
  preserve Center activation, Back and playback/STV arrows. Six policy JUnit
  tests, build, and physical non-Pro `.25` hierarchy checks pass (2026-10-06,
  APK ded7be21). Raw XML is retired after this written completion record.

- [x] **UI-001 - Consolidated playback controls and video information.** Keep
  Aspect ratio and place Video, Audio, and Subtitles/CC together in the
  long-press row; remove the redundant player-switch and four-arrow shortcuts;
  remove audio/caption/stats/test duplicates from Video settings; expose
  Player, Decoding, Codec Queueing, Source buffering, Display, DVD playback,
  decoder restart, and reset in a compact non-truncating panel; identify each
  GSY delegate; and make the triangle open the combined compact SageTV Video
  Information and Vibe Diagnostics screen without the themed-context crash.
  Focused contracts and the complete project/MCP/Core/build gates pass.

- [x] **GH-006 - Publish v0.5.93 playback update.** Synchronize release
  metadata, changelog, handoff, task state, and complete manifest; run primary
  and fresh Git-less source/APK gates; create logical commits; push `main`;
  publish the versioned APK, source, checksums, manifest, and review bundle;
  use concise bullet-formatted release notes grouped by Changes, Fixes,
  Compatibility, Validation, and Known limitations; then verify public hashes,
  GitHub checks, and the Pages latest-APK redirect.

- [x] **GH-007 - Publish v0.5.94 compatibility update.** Package the completed
  stock Core MCP bridge, private-event removal, Fixed Transcoding preference
  migration, functional capability names, and provider-neutral DVD transform
  negotiation. Run primary and independent Git-less source/APK gates; publish
  versioned APK/source/checksum/manifest/review assets with grouped bullet
  notes; verify public hashes, repository checks, and the Pages latest-APK
  redirect.

- [x] **SMB-002 - Fire TV Pro SMB editor D-pad focus.** Correct the reusable
  SMB server and media-mapping dialogs so remote focus starts on the first
  editable field, follows enabled authentication/folder controls, and reaches
  action buttons without a layout container stealing focus. Preserve all
  installed settings and validate the complete field path on Pro `.29`.


#### From `## 4A. Active post-release feature work`

Parent context: `- [x] **SEEK-001 - Fire TV Pro skip and Comskip landing regression.** Preserve`

  - [x] Correct the transitional-zero Push timeline defect and pass Pro stress
    plus the affected non-Pro stock-server reference.

  - [x] Correct the stock Push mux-end versus decoder epoch-start mismatch from
    a bounded MPEG-TS PTS span, with raw fallback and no remote-key changes.


#### From `## 4A. Active post-release feature work`

- [x] **GH-008 - Publish v0.5.95 focus and Push-timeline update.** Package the
  Fire TV SMB D-pad focus correction, settings-preserving automated-test
  transaction, ordinary-Push FLUSH continuity, and bounded MPEG-TS mux-end
  calibration. Run primary and independent Git-less source/APK gates; publish
  the versioned APK/source/checksum/manifest/review assets with grouped bullet
  notes; verify public hashes, repository checks, and the Pages latest-APK
  redirect. Keep final user-visible SEEK-001 Pro landing acceptance explicit
  as pending rather than claiming it passed.

- [x] **MIMFIX-001 - Optional stock-server Fixed caption side channel.** When
  Fixed is selected, capability-probe the separately installed OpenSageTV Vibe
  FFmpeg Standard plugin and optionally bind to its LAN-scoped, bounded
  caption session. Keep video on the established SageTV Fixed transport while
  consuming synchronized CEA-608/708 records extracted before GPU decode.
  Reset/rebind on seek, FLUSH, pause/resume, source/program replacement,
  reconnect, and teardown. Never require a modified `Sage.jar`, private
  MiniClient event, or Core protocol extension. Plugin absent/old/disabled,
  connection failure, malformed data, or caption timeout must retain ordinary
  Fixed playback and existing Android-local/STV caption behavior.

- [x] **MIMFIX-002 - Optional MIM Direct Fixed transport.** Only after
  MIMFIX-001 passes, add a separately visible `MIM Direct` option under Fixed.
  Negotiate a plugin-owned media session and consume its synchronized media,
  captions/subtitles, status, buffer, seek, reconnect, and teardown endpoints
  while preserving SageTV UI/OSD, watched state, and control authority. Show
  explicit `Direct Copy` and `Direct Transcode` choices. Direct Copy owns the
  stream but performs no video/audio decode or encode; it preserves source
  streams and captions/subtitles and permits only container remuxing required
  by the negotiated client contract. Direct Transcode shows the actual
  full-GPU, mixed, or software fallback stage in diagnostics. An incompatible
  Copy request must fall back rather than silently transcode unless an explicit
  Auto policy permits it. Auto must never select an unproven transport, and any
  startup/runtime failure must fall back safely to ordinary stock Fixed without
  a crash or lost session.


#### From `## 4A. Active post-release feature work`

Parent context: `- [ ] **MIMFIX-003 - Cross-player and stock compatibility gates.** On an`

  - [x] Complete the non-Pro cross-player Direct Copy/Transcode sub-matrix,
    including the bounded IJK Transcode fallback.

  - [x] Prove missing, disabled, and pre-Direct old-plugin negotiation retains
    ordinary Fixed/Push with advancing A/V, lifecycle recovery, no crash, and
    settings restoration.

  - [x] Prove a deliberately failed post-negotiation MIM launch remains
    playable through the stock-compatible Pull source, including FF/REW and
    pause recovery, then restore the exact executable mode and hash.

  - [x] Correct Direct-transcode caption selection/rebind across asynchronous
    track publication and backend replacement. On non-Pro `.25` / `.232`, the
    generated MPEG-2/AC-3/CEA fixture passed timestamped CEA rendering,
    same-session Off/On, continuous cues, FF A/V recovery, post-seek caption
    recovery, crash-free teardown, and restoration of all 102 settings.

  - [x] Add persistent Fixed Transcoding Settings and session-scoped live
    Fixed/MIM deinterlace `Auto` / `On` / `Off` controls
    and prove Direct Transcode with deinterlacing Off uses full hardware decode
    and encode on Linux VAAPI `.232` and Windows QSV `.185`. On non-Pro `.25`,
    both platforms passed owned-stream startup, hardware Android decode,
    seek, pause/resume, and crash gates. Correct STV-authority ownership so an
    active Fixed caption side channel feeds only SageTV event 225 and never
    also selects the preserved CEA track locally; Linux CC1/CC2/Off cycling,
    visual CC1/Off evidence, teardown, and 102-setting restoration pass.

  - [x] Close the late-start fallback gap: if the exposed Pull source is not
    playable, use SageTV's existing GFX/media reconnect to renegotiate and
    reopen ordinary Fixed/Pull without replacing the Activity, UI, watch
    session, or saved Direct preference. A debug-only one-shot fault forced
    both Direct creation and its first Pull source to fail on non-Pro `.25`
    against `.232`; the same connection generation reconnected its sockets,
    resumed advancing hardware video/audio through `SAGETV_PULL`, remained
    fullscreen and crash-free, and restored all 103 settings. The MCP exact-
    path verifier now recognizes only this named transition and still treats
    unrelated player errors as terminal.

  - [x] Run the complete owned-stream DVD startup and menu gate, including
    root/submenu presentation, highlight/cursor placement, activation, return,
    repeated submenu entry, menu/title transitions, and end-of-title return.

  - [x] Run owned-stream DVD playback controls: main-title start, STOP/restart,
    chapter next/previous, repeated FF/REW, exact seek, pause/resume, and
    repeated playback without stale sessions or incorrect timeline landing.

  - [x] Run owned-stream DVD audio/subpicture gates: audio-language changes,
    subtitle-language changes, Off and STV authority, timestamp/sync evidence,
    and no accidental audio change when selecting a subtitle.

  - [x] Run DVD Direct Copy and Direct Transcode policy gates. Prove no
    decode/encode in Copy, actual GPU/mixed/software stages in Transcode,
    stable A/V cadence, no nuisance error overlays, and preserved settings.

  - [x] Run DVD owned-stream failure gates with the plugin unavailable and with
    deliberate session-start/runtime failure. Preserve menu/control authority
    and fall back safely without a crash, black screen, or lost session.

  - [x] Complete the Linux growing-media and channel-transition row. Non-Pro
    `.25` / `.232` passed active Direct Transcode startup, hardware A/V, a
    bounded 24-hour live-edge request, REW/FF recovery, two channel changes,
    retained ownership, clean teardown, and 103-setting restoration.


#### From `## 4A. Active post-release feature work`

- [x] **GH-009 - Publish v0.5.96 Direct fallback update.** Build and inspect
  the affected APK/AAB boundaries, run only impacted source/MCP/player/Core
  gates, publish the APK/source/manifest/review assets with bullet-formatted
  notes, verify every downloaded hash and successful repository/Pages checks,
  and confirm the latest-release API plus permanent downloader endpoint.

- [x] **GH-010 - Publish v0.5.97 growing-stream update.** Package the validated
  MIM Direct active/growing client correction, run only its affected
  source/MCP/player/build/archive gates, publish the versioned APK and source
  assets with grouped bullet notes, and verify public hashes, repository and
  Pages checks, the latest-release API, and permanent downloader endpoint.

- [x] **GH-011 - Publish v0.5.98 in-progress recording recovery.** Correct the
  Direct-growing startup/fallback race reproduced from issue #3, run repeated
  Fixed/MIM starts and the matched ordinary-Pull control on non-Pro `.25`
  against `.232`, publish affected APK/source assets with bullet-formatted
  notes, verify public hashes and workflows, and comment the evidence and
  release link on the issue.

- [x] **GH-012 - Publish v0.5.99 stock growing-Pull correction.** Use the
  reporter's post-v0.5.98 diagnostic bundle to remove the remaining UI-thread
  legacy growth probe, defer real size classification to Media3's loader,
  preserve finite completed-recording seek behavior, run only the affected
  stock `.175` / non-Pro `.25` gates, publish bullet-formatted APK/source
  assets, verify public hashes and workflows, and comment on issue #3 without
  closing it.


#### From `## 6. Requires hardware, fixtures, credentials, or user decisions`

- [x] **EXT-004 - Complete legacy-extender firmware behavior audit.** After the
  active caption work and release gates, analyze the archived HD200/HD300
  firmware binaries, the surviving MiniClient/server source, exported symbols,
  capability negotiation, and public behavior reports for reusable Android
  improvements beyond captions and DISC. Cover buffering/bandwidth adaptation,
  growing/live files, seek/skip and A/V sync, decoder/timestamp/subtitle paths,
  aspect/interlace/output modes, standby/reconnect, remote input, fast switching,
  and server-side extender compatibility branches. Distinguish proven protocol
  and binary evidence from inference, do not copy proprietary/vendor code, and
  place each useful implementation behind existing physical playback and stock-
  compatibility gates.
  - [x] Start the audit after TTX-003 and the affected release gates; hash the
    archived images, verify their manifests, and extract the HD300 release and
    latest archived beta only into workspace temporary storage.
  - [x] Establish the evidence rubric and reconcile the first HD300 exported-
    symbol/property inventory with surviving MiniClient/Core source, current
    Android capability replies, and public SageTV release/firmware reports.
  - [x] Extract the HD200 compressed ROMFS payload without altering the archive,
    then compare its MiniClient behavior surface with HD300 release and beta.
  - [x] Complete domain-by-domain call/branch tracing for buffering and
    bandwidth, growing/live files, seek/skip and A/V sync, decoder/timestamp and
    subtitle paths, aspect/interlace/output, standby/reconnect, remote input,
    fast switching, and every server-side extender compatibility branch.
  - [x] Convert only corroborated, currently useful findings into focused
    Android candidates. Reject hardware/vendor-only behavior and keep each
    accepted change stock-compatible and behind its affected physical gate.
  - [x] Run the affected physical/stock-server gates, synchronize the durable
    compatibility and handoff evidence, and remove the temporary extraction.
