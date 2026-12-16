#!/usr/bin/env python3
from __future__ import annotations
import csv
import json
import os
import re
from pathlib import Path

DEFAULT_WORKSPACE = Path(__file__).resolve().parents[1]
WORKSPACE = Path(os.environ.get("SAGETV_WORKSPACE", str(DEFAULT_WORKSPACE)))
SRC = Path(os.environ.get("SAGETV_DEV_SOURCE", str(WORKSPACE / "source/dev")))
EXISTING = Path(os.environ.get("SAGETV_EXISTING_SOURCE", str(WORKSPACE / "source/existing")))
FROZEN_BASELINE = Path(os.environ.get("SAGETV_FROZEN_BASELINE", str(WORKSPACE / "source/FROZEN_BASELINE.sha256")))

from task_order_check import check_task_order


def unified_dockerfile() -> Path:
    candidates: list[Path] = []
    configured = os.environ.get("OPENSAGETV_VIBE_BUILD_ENV_ROOT")
    if configured:
        candidates.append(Path(configured) / "Dockerfile")
    candidates.extend(
        (
            WORKSPACE.parent / "opensagetv-vibe-build-env" / "Dockerfile",
            WORKSPACE.parent / "release-manifest" / "Dockerfile",
        )
    )
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    fail("opensagetv-vibe-build-env/Dockerfile is unavailable")
    raise AssertionError("unreachable")


def fail(msg: str) -> None:
    print(f"FAIL: {msg}")
    raise SystemExit(1)


def load_sha256_manifest(path: Path) -> dict[str, str]:
    entries: dict[str, str] = {}
    for raw in path.read_text(encoding="ascii").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2 or len(parts[0]) != 64:
            fail(f"invalid frozen baseline manifest line: {raw}")
        digest, rel = parts
        entries[rel.lstrip("*").replace("\\", "/")] = digest.lower()
    return entries


def active_firebase_hits(root: Path):
    excluded_dirs = {".git", ".gradle", "build", "playstore"}
    include_suffixes = {".java", ".kt", ".gradle", ".xml", ".properties", ".yml", ".yaml"}
    include_names = {"Jenkinsfile", ".gitignore"}
    # Generated container build trees are not source. Prune before traversal/
    # stat: Windows cannot dereference some Linux FFmpeg build symlinks, and
    # checking is_file before the old exclusion both failed and scanned them.
    for directory, subdirectories, filenames in os.walk(root, followlinks=False):
        subdirectories[:] = [name for name in subdirectories if name not in excluded_dirs]
        for name in filenames:
            p = Path(directory) / name
            if name == "verification-metadata.xml": continue
            if p.suffix.lower() not in include_suffixes and name not in include_names: continue
            if not p.is_file(): continue
            for i, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
                low = line.lower()
                if "firebase" in low or "crashlytics" in low or "google-services.json" in low:
                    yield p.relative_to(root), i, line.strip()


def native_surface_binding_present(player_source: str) -> bool:
    """Retain the native SurfaceView contract after guarded GPU binding extraction."""
    return ("player.setVideoSurfaceView((SurfaceView) context.getVideoView())" in player_source
            or all(marker in player_source for marker in (
                "private void bindVideoOutput(final ExoPlayer expected)",
                "bindVideoOutput(player);",
                "expected.setVideoSurfaceView((SurfaceView) context.getVideoView());")))


def main() -> int:
    try:
        print(check_task_order(WORKSPACE))
    except ValueError as exc:
        fail(f"Android execution-order review is stale: {exc}")
    if not SRC.exists() or not (SRC / ".dev-refactor.json").exists():
        fail("Dev source/refactor is missing. The full project should include source/dev.")
    full_existing = EXISTING.exists() and (EXISTING / "gradlew").exists()
    if not full_existing and not FROZEN_BASELINE.exists():
        fail("Neither full source/existing nor source/FROZEN_BASELINE.sha256 is available.")
    frozen_hashes = {} if full_existing else load_sha256_manifest(FROZEN_BASELINE)

    report = json.loads((SRC / ".dev-refactor.json").read_text())
    tv = (SRC / "android-tv" / "build.gradle").read_text(errors="ignore")
    if 'applicationId "opensagetv.vibe.miniclient"' not in tv:
        fail("development applicationId not set")
    if tv.count("OpenSageTV Vibe") < 2:
        fail("development app label not set")
    if report.get("expected_debug_application_id") != "opensagetv.vibe.miniclient.debug":
        fail("unexpected Dev debug package identity in refactor report")
    if report.get("behavioral_player_code_modified") is not False:
        fail("source-import baseline refactor unexpectedly reports player behavior changes")
    if report.get("firebase_removed_from_active_code") is not True:
        fail("refactor report does not confirm complete active Firebase removal")

    hits = list(active_firebase_hits(SRC))
    if hits:
        rel, line, text = hits[0]
        fail(f"active Firebase/Crashlytics reference remains: {rel}:{line}: {text}")

    logger = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/util/Logger.java").read_text(errors="ignore")
    if "FirebaseCrashlytics" in logger:
        fail("Logger still references FirebaseCrashlytics")
    if 'log.error("Unhandled exception", t);' not in logger:
        fail("Logger no longer preserves exception stack traces locally")
    if 'ILogger getLoggerInstance(String name)' not in logger:
        fail("Logger does not implement ILogger.getLoggerInstance(String)")
    if 'ILogger getLoggerInstance(Class cls)' not in logger:
        fail("Logger does not implement ILogger.getLoggerInstance(Class)")
    if 'boolean isTraceEnabled()' in logger or 'boolean isDebugEnabled()' in logger:
        fail("Logger contains @Override methods not present in the current ILogger contract")


    client_gen = (SRC / "core/src/main/java/opensagetv/vibe/miniclient/util/ClientIDGenerator.java").read_text(errors="ignore")
    ui_lifecycle = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/UIActivityLifeCycleHandler.java").read_text(errors="ignore")
    connection = (SRC / "core/src/main/java/opensagetv/vibe/miniclient/MiniClientConnection.java").read_text(errors="ignore")
    random_resolver = (SRC / "core/src/main/java/opensagetv/vibe/miniclient/util/RandomMACAddressResolver.java").read_text(errors="ignore")
    settings = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/ui/settings/SettingsFragment.java").read_text(errors="ignore")
    if "DEV_FIXED_CLIENT_ID" in client_gen:
        fail("ClientIDGenerator still forces the old Dev test client ID")
    if "id = gen.generateId();" not in ui_lifecycle or "client.properties().setString(Keys.client_id, id);" not in ui_lifecycle:
        fail("Android client ID resolver does not use generated/persisted original behavior")
    if "id = gen.generateId();" not in random_resolver or "prefStore.setString(PrefStore.Keys.client_id, id);" not in random_resolver:
        fail("shared client ID resolver does not use generated/persisted original behavior")
    if "this.myID = myID;" not in connection or "this.myID = msi.macAddress;" not in connection:
        fail("MiniClientConnection no longer preserves original base/per-server client ID behavior")
    if "clientid.setEnabled(false);" in settings:
        fail("client ID preference is incorrectly disabled")
    if "clientid.setOnPreferenceChangeListener" not in settings:
        fail("client ID preference is no longer editable")
    if report.get("client_id_mode") != "generated_persisted_with_cli_override":
        fail("refactor report does not record generated/persisted client ID mode")
    if report.get("automated_test_client_id_default") != "44:45:56:30:30:31":
        fail("refactor report does not record the deterministic automated-test client ID")
    dev_sh = (WORKSPACE / "dev.sh").read_text(errors="ignore")
    if 'configured_automated_client_id()' not in dev_sh or 'identity.automated_client_id' not in dev_sh:
        fail("automated MCP/player tests no longer resolve their client ID from the shared TOML")
    if 'run_automated_mcp_test()' not in dev_sh or not re.search(
        r'mcp_client_id\.py"? --ensure "\$client_id" --quiet', dev_sh
    ):
        fail("automated MCP/player test client-ID ensure wrapper is missing")
    if 'run_scripted_launch()' not in dev_sh or 'run_scripted_launch "$@"' not in dev_sh:
        fail("scripted launch client-ID wrapper is missing")
    if 'SCRIPTED LAUNCH CLIENT ID' not in dev_sh:
        fail("scripted launch no longer reports its deterministic client ID")

    pref_store = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/prefs/AndroidPrefStore.java").read_text(errors="ignore")
    prefs_xml = (SRC / "android-shared/src/main/res/xml/prefs.xml").read_text(errors="ignore")
    if 'STREAMING_MODE_DEFAULT = "dynamic";' not in pref_store:
        fail("Dev streaming mode default is not dynamic in AndroidPrefStore")
    streaming_match = re.search(r'<ListPreference\b[^>]*android:key="streaming_mode"[^>]*/>', prefs_xml, flags=re.S)
    streaming_block = streaming_match.group(0) if streaming_match else ""
    if 'android:defaultValue="dynamic"' not in streaming_block:
        fail("Dev streaming_mode preference XML default is not dynamic")
    if report.get("default_streaming_mode") != "dynamic":
        fail("refactor report does not record dynamic Dev streaming mode default")

    adb_py = (WORKSPACE / "mcp/src/sagetv_dev_mcp/adb.py").read_text(errors="ignore")
    install_block = adb_py.split("def install_dev_apk", 1)[-1].split("\n    def ", 1)[0]
    if '["install", "-r", str(apk)]' not in install_block:
        fail("Dev APK installer does not preserve settings during ordinary updates")
    if "if clean:" not in install_block or '["uninstall", self.dev_package]' not in install_block:
        fail("Dev APK installer lacks an explicit clean-install reset path")

    # Keep the shared SageTV player lifecycle frozen while allowing backend-specific
    # codec selector/refactor work. Both GDX and OpenGL renderers must route through
    # the centralized four-backend PlayerFactory. Internal telemetry remains prohibited.
    import hashlib

    frozen_legacy_rels = (
        (
            "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/BaseMediaPlayerImpl.java",
            "android-shared/src/main/java/sagex/miniclient/android/video/BaseMediaPlayerImpl.java",
        ),
    )
    for rel, baseline_rel in frozen_legacy_rels:
        # The active application owns the new OpenSageTV Vibe namespace. Normalize
        # only that mechanical namespace migration before comparing the frozen
        # behavioral player implementation with the known-good source baseline.
        src_bytes = (SRC / rel).read_bytes().replace(
            b"opensagetv.vibe.miniclient", b"sagex.miniclient"
        )
        src_digest = hashlib.sha256(src_bytes).hexdigest()
        if full_existing:
            baseline_path = EXISTING / baseline_rel
            if not baseline_path.exists():
                fail(f"full source/existing is missing frozen baseline file: {baseline_rel}")
            baseline_digest = hashlib.sha256(baseline_path.read_bytes()).hexdigest()
        else:
            baseline_digest = frozen_hashes.get(baseline_rel)
            if not baseline_digest:
                fail(f"frozen baseline manifest is missing: {baseline_rel}")
        # Reviewed BaseMediaPlayerImpl exceptions are pinned by whole-file hash:
        # embedded-preview fullscreen promotion, clearing old-session EOS after
        # release, the state-aware delayed promotion that cannot toggle an
        # existing SageTV OSD back to Main Menu, and the explicitly authorized
        # generation-based session controller that rejects stale queued work,
        # the capability-negotiated DVD highlight lifecycle which is
        # attached/detached with the owning playback session, and the bounded
        # read-only DVD presentation diagnostics accessor. The newest reviewed
        # form adds only negotiated DVD MIM transport identification and routes
        # its DVB subtitles through the ordinary player track selector.
        reviewed_digests = {
            # TRANSPORT-012: identify the caller in the two existing continuous
            # Push callback/report forwards; stale players cannot reset or
            # inject another source's pressure. No timer or media/clock change.
            "0407dff308dc94d0b1b4965f270b7f3a23ea076951a19d9bc29f300dace3b297",
            # AUDIO-007: retained HLS seek cannot reuse old-track decoder bytes
            # while an explicit source-audio replacement is pending. This only
            # adds the ownership guard before the established seek policy.
            "f8b090262beb9107cf7c8063e3fc6d6514e2d5a30c14a631aa5d65d9bfd5f424",
            # TRANSPORT-012: three-line forwarding of existing, identity-fenced
            # buffering callbacks into the optional report-window witness.
            # Removing only these lines yields reviewed5cb377bf; no new timer,
            # player getter, recovery command or changed buffering policy.
            "85120d64e00e0b3231f28386c19c2bc022d755ecf1156af30e48e29dab4b42dc",
            # TRANSPORT-003: optional continuous-Push control reports reuse
            # affinity-thread progress callbacks and real first-frame warmup.
            # No media/clock/seek ownership, timer or ordinary-path change.
            "5cb377bf37355da5212f151e3f09a5f076cb4513254145d9b3dc0b19dfef3587",
            # TRANSPORT-002: action-only phase markers and explicit retained
            # completed-HLS forward seek. Preserve producer/tap/clock custody,
            # future CEA captions, current-frame fence and adaptive warmup.
            # Discovered raw Teletext retains producer replacement because its
            # framing/cues cannot be replayed from the player's buffered bytes.
            # No timer or unrelated lifecycle change.
            "6811d6ca2a0a98cf03130045a8f8f5e211af62e1ce838e8f9874a5006de2f300",
            # HLS-008: requested/accepted pending marker only for an owned
            # Direct replacement, explicitly distinct from decoded-frame time;
            # current-frame fence/cancellation unchanged. Existing callbacks
            # reset startup buffering and gate adaptive reports for ten seconds
            # after first frame. Focused JVM/host tests pass; physical gate
            # remains separate. This exact pin never blesses arbitrary edits.
            "36b596bc38a3fddfec7379b2c750d61a0e14f8c061e33d39f44303260a1aef49",
            # HLS-006: bounded latest-intent Direct HTTP seek off the protocol
            # thread, old-output suspension, confirmed-clock hold until the
            # identity-fenced replacement frame. Load/Stop/free cancel pending
            # work; original audio/native libraries remain unchanged.
            "2ca61fe9f4a8493d60c6388491b0eaf34406d9c27401fefb311d8e2ce46641dd",
            # SETTINGS-003: refuse an explicit encoder/output failure before
            # any native fallback can violate Hardware Only / Software Only.
        "fc6b21938286a6e62473a7ceaac1b814a638754cdbf777e8b10a296099420c8c",
            # EXPERIENCE-001/002 reviewed development candidate: bounded trace,
            # opt-in Direct quality custody/rebind/clock hold and current-player
            # frame ACK. Existing stock transport/key behavior is unchanged.
            # Exact pin permits build, NOT a claim of physical qualification.
            # Adds only a fresh reserve cache from existing backend progress
            # callbacks for ceiling-bounded quality recovery; no new polling.
            # Current Direct replacement frame also clears its own seek guard;
            # a rebuild does not emit Exo's seekTo discontinuity callback.
            # Preserve continuously buffering state for opt-in measurements;
            # stalled quality warmup may start at its current, not future, clock.
            "23e6f24b66723215dff135db2746cbad57827d35bdfbf7f3800fa9eeb6ff354d",
            # EXT-010 real-transport command29 safety guard; physical19
            # playing/paused rejection preserves time and zero-byte framing.
            "0807272d6338a00436ad73b8aa202fb8c334f16750121cdd5fed9bcdc92d98a0",
            baseline_digest,
            # Reviewed STOP/FLUSH/PLAY video-surface restoration. Shared PLAY
            # restores only GONE (STOP), never background INVISIBLE, under a
            # current-session/state guard. No seek, decoder or clock change.
            "98db97f735656e7f41f012822f5d3eb472125e140619fdf2a802c0a91802470c",
            # EXT-010 reviewed paused-zero acknowledgement, not a synthetic
            # clock: current-period renderer time after the Push reset, no
            # native progress, logical PAUSE and known zero anchor are required.
            "84b809349b263a0a367f5b507e309a935f7f1d08ed69cc0bfbeb374efd58643b",
            "d270708006d02379b2ebcbc2ff5390a17d303ab22cf7072c31de9ab43adea3b4",
            "a4a2cd8ca0ffca84cc9b5dccb8681d5acabbdf3df7a8e3798e464d7d31e18494",
            "5697071e39aa4fa5366a8142609539b7fa1745968c597395ea7cb809d6d19b45",
            "acfb0c04c5dc3c967a5eaac9b814a5274fbe1534f3fd8fadf1c7067bd5f0a0a8",
            "8665d330cf3864e1564a1bcb4e1d5ac5d718816bbf15985c9bd5e86729b6f253",
            "63fc269f13e7e5a75f4e55b8e3b39016e9056ffc6c71baf117e6c8b596ebc9dd",
            # DVD overlay scheduling diagnostics used to prove buffered SPU
            # generation/clock behavior on the physical Fire TV gate.
            "adfd6d1d958a438ddaf1d0cfffabf88e7ff93b9357891455f74491b7b63d41bc",
            "5f3222fe3ae48b589793b74c33c93348a743f5c48c869754b1c09d97836dd2e8",
            # Reviewed DVD presentation form after the complete remote-DVD
            # implementation: session ownership, negotiated Native/MIM
            # transport identity, clocked SPU/highlight scheduling, and
            # read-only presentation diagnostics. Codec timing repair remains
            # below the backend/extractor layer and does not alter this pin.
            "a9f89123ce37b9cf0bbe9071f18a6bdd8dc670a1dc6ecaf1870b212e5428529d",
            # Reviewed Active Player Adjustments form: bounded subtitle
            # presentation offset, session-scoped runtime tuning, and
            # current-resolution display refresh apply/restore. These remain
            # presentation-only and preserve the playback-session generation,
            # transport, seek, and fullscreen ownership invariants above.
            "61f477c818b640ac2f4cba547baa5db38717319efe2104314e1bbb2ff97c5afe",
            # Reviewed legacy-extender caption callback form. The only shared
            # lifecycle change is a protected per-load hook used by extractor
            # backends to flush caption state before a new playback session.
            "f34e82d2118603672a02ef1a5141603d0387f3c21b53ea0aa989706b3f5337f8",
            # Reviewed OPENURL load-transition guard. Releasing the previous
            # Android player must not expose a transient -1/EOS media time to
            # stock SageTV while the replacement is created on the UI thread.
            "e43f76c591d802b31eab760018e8c5985596ce67f52e990aa695b7ab2e1fe712",
            # Reviewed stock-server Stop/Restart lifecycle. STOP preserves the
            # loaded playback generation so a retained SEEK/PLAY reaches the
            # backend; MEDIACMD_DEINIT/FREE remains the invalidation boundary.
            "a24f1d8c24b921de8d98962d7a018fbf235b6533405a5b9aab356cf004232bd7",
            # Reviewed diagnostic-spool checkpoint. The only change from the
            # lifecycle form above is a nonblocking Always-mode diagnostic
            # checkpoint at STOP; playback/session behavior is unchanged.
            "dc7a77d1ec8cf323e6ea2b5ae9380fdc26a078574416725c7cc13593de4fc12e",
            # Reviewed bounded fullscreen retry. PLAY/SETVIDEORECT can precede
            # decoder readiness on slower devices; one serialized check is
            # retried within the same generation and still emits at most one
            # TV toggle for an actual embedded preview.
            "1fe3cbea3cf8d22e9a473d1e1f3df6f3676947a4ae24e6c125dada888c17bba3",
            # Reviewed DVB Teletext presentation lifecycle. Decoder-owned
            # overlays are generation-bound and removed before SageTV menus
            # are exposed; media transport and decoder selection are unchanged.
            "e88007a3567707106a49a81d0ed850b9c2ba866a696ed62bd9286070e7489048",
            # Reviewed virtual-caption-slot resolver. This adds only a
            # preference-driven subtitle-track selection layer over the
            # existing Teletext/bitmap/CEA paths and leaves video/audio
            # transport, lifecycle, and decoder ownership unchanged.
            "7c1d584a4b9c91b04a686402dfcbdb258d36d07fcf0a6f1b4f2a16cf0a46cb0e",
            # Reviewed mixed DVB/Teletext virtual-slot correction. The
            # Teletext callback bridge now maps only slots whose complete
            # stream-policy result is actually Teletext, preventing a sole
            # Teletext service from occupying both CC1 and CC2 and being
            # discarded by duplicate-channel protection.
            "7ad5ba35bd3396e482482444026cd10c98a9f696a4e325202b1b081ff3bc197b",
            # Reviewed asynchronous native-track publication correction. A
            # decoded Teletext cue re-resolves the same bounded virtual-slot
            # policy before enqueue, so an early provisional mapping cannot
            # survive after Media3/Exo publishes the DVB service inventory.
            "c3857239090398405b5f7053033103a34a5260fce116855ecba53d9f6bc67a73",
            # Reviewed stock-server Teletext compatibility mirror. When the
            # server cannot publish VIDEO_CC_STATE or accept DVB bitmaps, a
            # sole decoded Teletext service is carried on both legacy CC1 and
            # CC2 channels; local modern subtitle selection is unchanged.
            "54e47e35beec7142656e971989571ececb425376d5b72db2b4d976d69d0f6dbe",
            # Reviewed original-HD300 DVB subpicture command port. For
            # non-DVD MPEG-TS only, command 36/type 1 is resolved by source
            # PID into the existing local subtitle renderer. The dedicated
            # DVD-SPU path and video/audio transport are unchanged.
            "4b4c70e3728f3c9e58964b2b0cf5784a31d430e4ad06deb7600b30b0116e19b7",
            # Reviewed explicit DVB caption mode. This keeps DVB bitmap
            # selection client-local, bypasses server caption-state/Teletext
            # fallback while selected, and never relabels DVB as Teletext.
            "49a34f00f0abd95dc169f06ae9b835ee805fc529e4f6deeedb108dddb607a46b",
            # Reviewed stock-STV virtual-slot mapping. When VIDEO_CC_STATE
            # selects CC1/CC2, an explicit per-slot DVB/Teletext/CEA type is
            # resolved after track discovery and when the live setting changes.
            "f70e707942f2492eac331623e47183d501712b8f7cced6a4dfaee3d113ff7e24",
            # Reviewed broadcast-CC separation. VIDEO_CC_STATE/CC1/CC2 now
            # resolve only broadcast services and never the SRT/PGS/DVD
            # subtitle preference.
            "709df6c7d2cec94a12a109be55cd3b145897531e3c842a3c7b6c7ad381647689",
            # Reviewed Auto caption evidence fallback. Synthetic CEA tracks
            # are ignored until real CEA samples are observed, allowing UK
            # DVB/Teletext streams to select their actual broadcast service.
            "42a1ee6c51bfd5e732d4398c9ded5e2ff00831aa356d90cdab4d12eb8708cd80",
            # Reviewed explicit-slot/subpicture precedence correction. Stock
            # command 36 remains authoritative in STV mode, while an explicit
            # local CC1/CC2/DVB mode is no longer erased by Subtitles-off.
            "05c2c2cc0b2482a55a17547e2bc61106d20e55291fbcf0ca9ca39f6397d34f9f",
            # Reviewed single-renderer caption ownership. On a stock server,
            # explicit local CC1/CC2/DVB selection disables and flushes the
            # legacy event-225 Teletext bridge before the Android Teletext or
            # DVB renderer is selected, preventing duplicate captions.
            "07192add698b1613dc23e8a86d9f615d10f94844ec33de9432e8cf8812ccb9d9",
            # Reviewed caption-surface simplification. Virtual CC1/CC2 slots
            # now exclude DVB bitmap services; DVB is selected only through
            # the explicit local DVB mode or the original STV Subtitles PID
            # command. Video/audio transport and lifecycle remain unchanged.
            "6ac992f59c957abb50aba034ceeea9aec808c27a9f2127ea6689e7f6aacbfe68",
            # Reviewed read-only DVD MIM diagnostics getter. It exposes the
            # transport flag already selected from OPENURL and changes no
            # playback, datasource, scheduling, or decoder behavior.
            "44e6f299820e26debf4e892eb1b99ad93f9a1aefb4a797901a16ccd4c2765bd3",
            # Reviewed provider-neutral DVD transport naming. This accepts the
            # generic dvd_mpegts_v1 OPENURL marker plus the former marker for
            # receive-only compatibility and changes no timing or decoder path.
            "3a7986225cd345a5958c1240d536e52a5d058e7e46e5c2efdb9dcc864e570ebe",
            # Reviewed ordinary-Push FLUSH timeline continuity. Until the
            # replacement mux anchor arrives, retain only a time already
            # proven by the active backend. New OPENURL, initial startup,
            # Pull/SMB, and DVD Push keep their previous zero/VM semantics.
            "709ee87b2af9a7c245d923a80fb45278d78b296370fc963cbc58d57e3336d80e",
            # Reviewed rapid-seek continuation. Once the first replacement
            # PUSHBUFFER supplies its positive mux anchor, report that new
            # anchor immediately rather than the pre-seek stable value. This
            # permits both forward and backward chained seeks without changing
            # Pull/SMB, initial startup, or DVD Push timeline ownership.
            "b0325f89b65b004222699656d6cabf470b51e8560067effd9846edfebfce861d",
            # Reviewed caption-authority correction. Explicit Android Off,
            # CC1, CC2, and DVB modes remain client-owned after asynchronous
            # track discovery; only STV mode consumes VIDEO_CC_STATE. This
            # changes no playback-session, transport, or decoder lifecycle.
            "ba481dbbfb8b90e9ae635991190b10a7de9ee63916982ba333fbd1fb9e5afb6b",
            # Reviewed local-to-STV caption ownership handoff. When an STV
            # Teletext callback takes ownership after local DVB/Teletext, the
            # previously selected local subtitle renderer is disabled before
            # returning to event-225 delivery. This prevents simultaneous
            # bitmap/local and SageTV-rendered captions after a live mode
            # change and leaves video/audio transport untouched.
            # Hashes in this set are calculated after normalizing the Vibe
            # Java namespace to the frozen upstream namespace. Keep the
            # reviewed caption-handoff pin in that same canonical form.
            "dd0fe29e57ebd55cf77395faf34266c490d7763298bceb51656c0ba0b8a26f1a",
            # Reviewed optional Fixed caption-session lifecycle. A separately
            # authenticated FFmpeg-plugin session attaches only in explicit
            # Fixed mode, forwards timed CEA records through the established
            # legacy-extender callback bridge, resets on the existing
            # seek/FLUSH boundaries, and detaches on FREE. Plugin absence or
            # failure leaves the established media transport unchanged.
            "c69eda0822db8a9aafb1984e9879112ca88bc3eb59629f38ba78c83372caf637",
            # Reviewed optional MIM Direct transport. Fixed playback switches
            # to the plugin-owned HLS URL only after the LAN-scoped plugin
            # contract is proven before connection negotiation; ordinary
            # Fixed remains unchanged when the option or endpoint is absent.
            "554fb67ccbb147d812b77f1726361d916e16d939c9b81ba1225e549bc1eee6ef",
            # Reviewed MIM Direct no-op startup-seek guard. Bounded redundant
            # same-position seeks sent immediately after OPENURL are consumed
            # before they can retire the playlist being opened; later or
            # different-position seeks keep the normal restart path.
            "1785d2a400d632ac33230bbe27eda69eed404204ba29520b4a47de3b137326bc",
            # Reviewed Direct Transcode caption tap handoff. The plugin owns
            # one original-video caption session and the client attaches that
            # claimed token to the established caption bridge; the media URL,
            # decoder lifecycle, and stock-server fallback remain unchanged.
            "d6e887e3afa9ba3222bed7ab44685e5b77de5e53dfca4fba3365fb2e92fef9c9",
            # Reviewed Direct seek/rebind ordering. PLAY/PAUSE may follow a
            # committed server-side replacement without canceling its UI
            # rebind; a newer seek or playback session still supersedes it.
            "4989d92a5440bc7ba57fecdea6a491f332348ab605daa79c2986a0e1d7d4b032",
            # Reviewed Direct caption evidence integration. The already
            # claimed original-video bridge can prove CEA data for Auto slot
            # selection without changing Teletext/DVB preference ordering.
            "0851c8997972830bdd0c77d5c5459fd35c7ed5cd0af1058f672ccd80cddd9b5f",
            # Reviewed one-shot Direct caption evidence refresh. Async track
            # publication can precede the first CEA sample, so that first
            # sample reapplies the configured CC slot once per load/seek.
            "add85e50b1a2d0a329a26835ee1a85087b8a8c6e0234c4164e99390949863457",
            # Reviewed delayed-inventory Direct caption refresh. Do not
            # consume the one-shot evidence refresh before Media3 publishes
            # a track that the configured virtual CC slot can resolve.
            "b8d9c7151bc380fe4eeac72e614b2c00239c77fa79e61e5a1e1bcd5f8de5c5de",
            # Reviewed independent Direct caption clock. Fixed side-channel
            # captions must continue to drain after the STV hides its OSD and
            # stops issuing GETMEDIATIME requests.
            "2c9f64058ce252ec684c09bec9376ea682632bbe6135c6f1ebc796261230f7ee",
            # Reviewed on-request Direct caption refresh diagnostics. These
            # counters are sampled only by the debug receiver and do not add
            # callbacks or continuous telemetry to playback.
            "b9eebcfe5fb6e445619931bbb689ad31ae7b5836990685d14690921abadf7d82",
            # Reviewed single-renderer ownership for Direct captions. When an
            # authenticated Fixed/MIM side channel actively forwards CEA data
            # to SageTV event 225 in STV mode, the preserved media CEA track is
            # disabled locally. Explicit Android CC/DVB choices and every
            # stock/plugin-absent fallback retain their established behavior.
            "c87e135beda0d711e5f41de6303f06c8a4ea9e13af077bd6f8150343099cae09",
            # Reviewed late Direct-start/Pull-start recovery. It is bounded to
            # pre-first-frame failure, requests one stock-compatible reconnect,
            # and suppresses Direct for only that replacement connection.
            "395593645c2a5a8bacb151853cf98e45196cc71a14e7e8d6535ed58a2fb6a7f9",
            # HLS-005: existing affinity-thread reserve callback reports to
            # shared MIM policy; pause/seek/session guards, no local bitrate policy.
            "566b0deca012e49844e0ba1be5ebf48bf2cbf9abd6bd93f0acfc4cf748eeb264",
            # Reviewed Direct MIM segment observation. Playback source state
            # is explicit and only plugin-owned MPEG-TS segment bytes enter
            # the existing Teletext bridge; unrelated HTTP media is ignored.
            "288aeb3e3273e2def32e35f5a1043d768669b438e8cb8358a5119a670eee2fd1",
            "69d4ad1fe65168340dceee60ff479c56543c871ac46f564eae6202c3e7c62ce1",
            # Reviewed provider-owned DVD transport selection. The shared
            # lifecycle records only the negotiated Copy/Transcode transport
            # carried by the server-owned DVD VM; menu navigation, timing,
            # seeking, and fallback remain under the existing DVD session.
            "77798f00a04ec505154351958d6178da6ab5ed0bf2da0782a8d57c3ba98b9871",
            # Reviewed bounded fullscreen transient retry. A temporary popup or
            # incomplete SETVIDEORECT no longer consumes the only opportunity
            # to promote a later stable embedded preview. The existing
            # generation guard, 24-check bound, consecutive-sample rule, and
            # one-toggle limit remain authoritative.
            "411cd77d75b5692fe45dd07d9c6004524846ea34709aee7aad41d893e68709d0",
            # Reviewed Direct growing-source propagation. The existing
            # SageTV active/timeshifted declaration is passed only to the
            # optional MIM Direct session so its server-side follower and
            # live decoder policy match the media Core actually opened.
            "09e0b084e3bf3c147cbea6716866d453bf6a37b6521d7d94962caa3cc729a63c",
            # Reviewed MIM Direct live-edge clamp evidence. The plugin's
            # effective seek offset is retained as the timeline anchor and
            # the existing debug trace records when it differs from SageTV's
            # requested position; ordinary player seeks are unchanged.
            "e02435aa0f010e691efa29c7e631b5116b58cf947149d69c05361e9a76760448",
            # Reviewed Direct-growing startup recovery. A synchronous missing
            # datasource during the original Pull fallback now enters the
            # existing bounded stock-Fixed reconnect instead of terminating
            # setup before that recovery can run.
            "61b0f24e9735b1c1ae24c5a1d50e3532af2164c8b082764fcfcff789c88cd256",
            # Reviewed post-Comskip ordinary-Push recovery. A client intent,
            # stock server FLUSH, and replacement timestamp anchor are all
            # required before a one-shot local reader reprepare can occur.
            # The server retains seek-target ownership, and Pull, Direct,
            # DVD, external, and System-player paths remain unchanged.
            "c0dfac43c638649c6e9a2e1b0314f8a2fc3602578a9e8d2b283c5a9b7c6d39d6",
            # Reviewed bounded Push-stall diagnostics hook. Existing backend
            # BUFFERING/READY callbacks supply observation-only state to a
            # default-on but independently switchable incident recorder. It
            # performs no healthy-playback sampling, changes no player or
            # datasource control, and resets with the owning load/release.
            "8935ae7abd9bc592f67f0c874df8875e1d6b0298ae284712b152fc07251c3f39",
            # Reviewed Fixed/MIM Direct caption-clock conversion. The server
            # tap restarts its PTS at each owned seek while SageTV continues
            # to report absolute media time; only the optional caption clock
            # is translated back to that Direct-session-relative domain.
            "247cf3afce63f160dc99c61678b1c8fa1d2da073687d6c59ae1b917e2a1c249c",
            # Reviewed failed Direct restart handling: retain the owned HLS
            # epoch without falling through to an absolute backend seek of
            # that old representation. Clear pending intent/report rejection;
            # ordinary stock/DVD/Pull paths and server target ownership remain.
            "a8655ada8abaa8f360ac466a20d32deb1e1719dbe61b270467a208c591fdf3f4",
            # Inventory-only default-no-op hook; only IJK retries its virtual
            # caption slot. MINIMX-IJK-CC-001 physical gate remains required.
            "4bd416002e9588e3dcc761a3e459b43287d28718dc4c6e53e0fe3e227ea0eff5",
            # Scoped optional plugin recovery observes source/seek/play/pause
            # intent and actual new-decoder video, then worker-captured custody
            # authorizes one fresh Activity. Ordinary stock paths unchanged.
            "d476abd9eee605c906047cc1a84551a841353d48c775c214b9c8238bf0932367",
            # Reviewed STOCKDVD-001/002 and VCE-016 migration: current-load
            # datasource retirement containment, negotiated physical DVD SPU
            # ordinals/viewport custody, deferred Surface detach until codec
            # release, and separate local DVB bitmap/STV caption authority.
            # Compact VCE-003/014/016 results retain physical scope; this exact
            # pin does not relax the baseline or accept arbitrary player edits.
            "1dbb7f14138ae860d4705a285b1dc061a4fe13b7c6da00448a7fbbf1102aa0a0",
        }
        if src_digest not in reviewed_digests:
            fail(f"known-good legacy playback runtime changed: {rel}")

    exo_rel = "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/exoplayer2/Exo2MediaPlayerImpl.java"
    ijk_rel = "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/ijkplayer/IJKMediaPlayerImpl.java"
    gsy_rel = "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/gsy/GSYMediaPlayerImpl.java"
    exo_text = (SRC / exo_rel).read_text(errors="ignore")
    ijk_text = (SRC / ijk_rel).read_text(errors="ignore")
    gsy_text = (SRC / gsy_rel).read_text(errors="ignore")
    prohibited_continuous_telemetry = (
        "PlayerTelemetry", "telemetryProcessedFrames", "telemetrySnapshotDue",
        "telemetryLoadStartMonoMs", "telemetrySeekRequestMonoMs",
    )
    for rel, text in ((exo_rel, exo_text), (ijk_rel, ijk_text), (gsy_rel, gsy_text)):
        if any(marker in text for marker in prohibited_continuous_telemetry):
            fail(f"playback runtime contains prohibited continuous telemetry hooks: {rel}")

    player_backend = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/PlayerBackend.java").read_text(errors="ignore")
    player_factory = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/PlayerFactory.java").read_text(errors="ignore")
    opengl_renderer = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/opengl/OpenGLRenderer.java").read_text(errors="ignore")
    gdx_renderer = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/gdx/MiniClientGDXRenderer.java").read_text(errors="ignore")
    for backend_id in ('EXOPLAYER("exoplayer"', 'MEDIA3("media3"', 'IJKPLAYER("ijkplayer"', 'GSYPLAYER("gsyplayer"'):
        if backend_id not in player_backend:
            fail(f"PlayerBackend missing stable backend ID: {backend_id}")
    if 'DEFAULT_PREFERENCE = "exoplayer"' not in player_backend:
        fail("known-good legacy ExoPlayer is not the default backend")
    for marker in ("new Exo2MediaPlayerImpl(activity)", "new Media3MediaPlayerImpl(activity)", "new IJKMediaPlayerImpl(activity)", "new GSYMediaPlayerImpl(activity)"):
        if marker not in player_factory:
            fail(f"PlayerFactory backend mapping missing: {marker}")
    for name, renderer in (("OpenGLRenderer", opengl_renderer), ("MiniClientGDXRenderer", gdx_renderer)):
        if "PlayerBackend.fromPreference" not in renderer or "PlayerFactory.create" not in renderer:
            fail(f"{name} bypasses centralized four-backend PlayerFactory")

    media3_dir = SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/media3"
    media3_files = list(media3_dir.glob("*.java"))
    if not media3_files or not (media3_dir / "Media3MediaPlayerImpl.java").exists():
        fail("Media3 backend source is missing")
    media3_text = "\n".join(f.read_text(errors="ignore") for f in media3_files)
    if "androidx.media3" not in media3_text:
        fail("Media3 backend does not use AndroidX Media3")
    if "com.google.android.exoplayer2" in media3_text:
        fail("Media3 backend is source-coupled to legacy ExoPlayer")
    if any(marker in media3_text for marker in prohibited_continuous_telemetry):
        fail("Media3 backend contains prohibited continuous telemetry hooks")
    for required in ("DecoderAttemptTelemetry", "MAX_EVENTS = 12"):
        source = media3_text if required == "DecoderAttemptTelemetry" else (
            SRC / "core/src/main/java/opensagetv/vibe/miniclient/video/DecoderAttemptTelemetry.java"
        ).resolve().read_text(errors="ignore")
        if required not in source:
            fail(f"bounded decoder telemetry contract missing: {required}")
    if 'setLibraries("ffmpegJNI")' in media3_text or 'loadLibrary("ffmpegJNI")' in media3_text:
        fail("Media3 backend is coupled to the legacy ExoPlayer FFmpeg JNI name")
    if "FfmpegLibrary" in media3_text:
        media3_ffmpeg = (media3_dir / "Media3FfmpegAudioSupport.java").read_text(errors="ignore")
        media3_factory = (media3_dir / "Media3AudioExtensionRenderersFactory.java").read_text(errors="ignore")
        if ('NATIVE_LIBRARY = "media3ffmpegJNI"' not in media3_ffmpeg
                or "FfmpegAudioRenderer" not in media3_factory
                or "EXTENSION_RENDERER_MODE_OFF" not in media3_factory):
            fail("Media3 FFmpeg extension is not isolated to its audited audio fallback")

    media3_player = (media3_dir / "Media3MediaPlayerImpl.java").read_text(errors="ignore")
    if not native_surface_binding_present(media3_player):
        fail("Media3 does not bind a SurfaceView video output")

    gdx_activity = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/gdx/MiniClientGDXActivity.java").read_text(errors="ignore")
    if "glView.setZOrderMediaOverlay(true)" not in gdx_activity or "PixelFormat.RGBA_8888" not in gdx_activity:
        fail("GDX video/OSD media-overlay ordering is missing")
    if "glView.setZOrderOnTop(true)" in gdx_activity:
        fail("GDX UI is above normal Android caption overlays")
    for player_name in ("exoplayer2/Exo2MediaPlayerImpl.java", "media3/Media3MediaPlayerImpl.java"):
        player_text = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video" / player_name).read_text(errors="ignore")
        if ("subView.bringToFront();" not in player_text
                or "subView.setElevation(100.0f);" not in player_text
                or "findViewById(android.R.id.content)" not in player_text):
            fail(f"caption overlay ordering is incomplete in {player_name}")

    player_diag = (WORKSPACE / "scripts/player_diagnostics.py").read_text(errors="ignore")
    if "dumpsys SurfaceFlinger" not in player_diag or "adb.logcat_tail(10000)" not in player_diag:
        fail("external player diagnostics script is missing crash/surface collection")

    root_gradle = (SRC / "build.gradle").read_text(errors="ignore")
    core_gradle = (SRC / "core/build.gradle").read_text(errors="ignore")
    shared_gradle = (SRC / "android-shared/build.gradle").read_text(errors="ignore")
    canonical_gradle_path = WORKSPACE / "config/dev-root-build.gradle.canonical"
    if not canonical_gradle_path.is_file():
        fail("Canonical Dev root Gradle recovery file is missing")
    canonical_gradle = canonical_gradle_path.read_text(errors="ignore")
    if root_gradle != canonical_gradle:
        fail("Dev root build.gradle does not match the canonical recovery copy; run ./dev.sh validate again to auto-repair")
    if 'apply plugin: "java"' in root_gradle or root_gradle == core_gradle:
        fail("Dev root build.gradle appears to have been replaced by core/build.gradle")
    if "buildscript {" not in root_gradle:
        fail("Dev root build.gradle is missing the Android buildscript block")
    wrapper = (SRC / "gradle/wrapper/gradle-wrapper.properties").read_text(errors="ignore")
    dockerfile = unified_dockerfile().read_text(errors="ignore")
    if "media3Version = '1.11.0'" not in root_gradle:
        fail("Media3 is not pinned to 1.11.0")
    if "exoVersion = '2.18.1'" not in root_gradle:
        fail("known-good legacy ExoPlayer 2.18.1 baseline changed")
    if "details.requested.group == 'com.google.android.exoplayer'" not in root_gradle or "details.useVersion exoVersion" not in root_gradle:
        fail("legacy ExoPlayer dependency graph is not strictly version-aligned")
    legacy_exo_modules = (
        "exoplayer-common", "exoplayer-extractor", "exoplayer-core", "exoplayer-ui",
        "exoplayer-datasource", "exoplayer-decoder", "exoplayer-dash", "exoplayer-rtsp",
        "exoplayer-transformer", "exoplayer-smoothstreaming", "exoplayer-hls",
    )
    for module in legacy_exo_modules:
        coordinate = f"com.google.android.exoplayer:{module}:${{exoVersion}}"
        if coordinate not in shared_gradle:
            fail(f"legacy ExoPlayer dependency missing: {module}")
        if coordinate + "@aar" in shared_gradle:
            fail(f"legacy ExoPlayer {module} still uses artifact-only @aar notation")
    if "exoplayer-testutils" in shared_gradle:
        fail("ExoPlayer testutils is packaged in the production android-shared module")
    if 'api(name: "ijkplayer-exo-' in shared_gradle:
        fail("obsolete IJK Exo wrapper is still packaged and can introduce legacy Exo API coupling")
    if "ijkVersionDev = '0.8.8-SNAPSHOT'" not in root_gradle:
        fail("legacy IJK 0.8.8-SNAPSHOT baseline changed")
    if 'androidMinSdkVersion = 23' not in root_gradle:
        fail("Media3-capable minSdk 23 not configured")
    if 'androidCompileSdkVersion = 36' not in root_gradle or 'androidBuildToolsVersion = "36.0.0"' not in root_gradle:
        fail("Android SDK 36 / Build Tools 36.0.0 modernization missing")
    if "com.android.tools.build:gradle:8.13.2" not in root_gradle:
        fail("Android Gradle Plugin 8.13.2 not configured")
    if "gradle-8.13-bin.zip" not in wrapper:
        fail("Gradle wrapper is not 8.13")
    if not re.search(r"ARG ANDROID_JDK17_IMAGE=eclipse-temurin:17-jdk-jammy@sha256:[0-9a-f]{64}", dockerfile):
        fail("Docker Dev build image is not digest-pinned JDK 17")
    if (
        not re.search(
            r"ARG ANDROID_JDK8_IMAGE=eclipse-temurin:8-jdk-jammy@sha256:[0-9a-f]{64}",
            dockerfile,
        )
        or "/opt/java/jdk8" not in dockerfile
    ):
        fail("Docker image does not preserve digest-pinned JDK 8 for baseline builds")
    for sdk_marker in ('"platforms;android-29"', '"build-tools;29.0.2"', '"platforms;android-36"', '"build-tools;36.0.0"'):
        if sdk_marker not in dockerfile:
            fail(f"Docker dual Android SDK toolchain missing: {sdk_marker}")
    for module in ("media3-common", "media3-datasource", "media3-exoplayer", "media3-ui"):
        if f"androidx.media3:{module}:${{media3Version}}" not in shared_gradle:
            fail(f"Media3 dependency missing: {module}")
    if "gsyVersion = '13.1.0'" not in root_gradle:
        fail("GSYVideoPlayer is not pinned to 13.1.0")
    for coordinate in ("io.github.carguo:gsyvideoplayer-java:${gsyVersion}", "io.github.carguo:gsyvideoplayer-exo2:${gsyVersion}"):
        if coordinate not in shared_gradle:
            fail(f"GSY framework dependency missing: {coordinate}")
    if "gsyvideoplayer-ex_so" in shared_gradle:
        fail("GSY IJK ex_so must not be packaged next to legacy IJK")
    if 'exclude group: "io.github.carguo", module: "gsyijkjava"' not in shared_gradle:
        fail("GSY modern IJK Java bridge is not excluded")
    for legacy_ijk in ('api(name: "ijkplayer-java-${ijkVersionDev}"', 'api(name: "ijkplayer-armv7a-${ijkVersionDev}"', 'api(name: "ijkplayer-arm64-${ijkVersionDev}"'):
        if legacy_ijk not in shared_gradle:
            fail("legacy IJK 0.8.8 ARM runtime is not fully restored")
    if 'api(name: "ijkplayer-x86-${ijkVersionDev}"' in shared_gradle:
        fail("unsupported incomplete x86 IJK runtime is still packaged")
    if "org.slf4j:slf4j-api:1.7.6" not in shared_gradle:
        fail("android-shared does not explicitly depend on SLF4J under Gradle 8")
    if "androidx.appcompat:appcompat:1.3.1" not in shared_gradle:
        fail("android-shared does not explicitly depend on AppCompat for its dialog theme")
    auto_connect = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/AutoConnectDialog.java").read_text(errors="ignore")
    if "androidx.appcompat.R.style.Theme_AppCompat_Dialog" not in auto_connect:
        fail("AutoConnectDialog still relies on a transitive/internal AppCompat R style")
    if "R.style.Base_Theme_AppCompat_Dialog" in auto_connect:
        fail("AutoConnectDialog still references removed Base_Theme_AppCompat_Dialog")

    tv_resource_files = [
        SRC / "android-tv/src/main/java/opensagetv/vibe/miniclient/android/phone/ServersAdapter.java",
        SRC / "android-tv/src/main/java/opensagetv/vibe/miniclient/android/tv/MainFragment.java",
        SRC / "android-tv/src/main/java/opensagetv/vibe/miniclient/android/tv/ServerItemPresenter.java",
    ]
    tv_resource_text = "\n".join(path.read_text(errors="ignore") for path in tv_resource_files)
    for drawable in ("iconbutton_background", "ic_add_to_queue_white_60dp", "ic_tv_white_60dp", "sage_logo_256"):
        shared_ref = f"opensagetv.vibe.miniclient.android.R.drawable.{drawable}"
        if shared_ref not in tv_resource_text:
            fail(f"android-tv does not reference shared drawable through android-shared R: {drawable}")
        stripped = tv_resource_text.replace(shared_ref, "")
        if f"R.drawable.{drawable}" in stripped:
            fail(f"android-tv still relies on transitive R for android-shared drawable: {drawable}")

    ijk_player = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/ijkplayer/IJKMediaPlayerImpl.java").read_text(errors="ignore")
    ijk_options = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/ijkplayer/IjkDecoderOptions.java").read_text(errors="ignore")
    decoding_method = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/DecodingMethod.java").read_text(errors="ignore")
    pref_store_keys = (SRC / "core/src/main/java/opensagetv/vibe/miniclient/prefs/PrefStore.java").read_text(errors="ignore")
    ijk_prefs = (SRC / "android-shared/src/main/res/xml/ijkplayer_prefs.xml").read_text(errors="ignore")
    gsy_prefs = (SRC / "android-shared/src/main/res/xml/gsyplayer_prefs.xml").read_text(errors="ignore")
    if 'String decoding_method = "decoding_method"' not in pref_store_keys:
        fail("shared Decoding Method preference key is missing")
    if 'DEFAULT_PREFERENCE = "hardware"' not in decoding_method:
        fail("Decoding Method does not default to Hardware")
    for marker in ('HARDWARE("hardware", "Hardware")', 'SOFTWARE("software", "Software")', 'HARDWARE_PREFERRED("hardware_preferred", "Fallback")'):
        if marker not in decoding_method:
            fail(f"Decoding Method option missing: {marker}")
    if "IjkDecoderOptions.apply" not in ijk_player:
        fail("IJK backend does not use the shared decoder option mapper")
    for marker in ('"mediacodec-mpeg2", mpeg2Hardware ? 1 : 0', 'CodecSelector.isKnownBrokenMpeg2HardwareDevice()', 'PrefStore.Keys.ijk_mediacodec_mpeg2'):
        if marker not in ijk_options:
            fail(f"maintained IJK hardware/fallback option missing: {marker}")
    for filename, text in (("ijkplayer_prefs.xml", ijk_prefs), ("gsyplayer_prefs.xml", gsy_prefs)):
        if 'android:key="decoding_method"' not in text or 'android:defaultValue="hardware"' not in text:
            fail(f"{filename} does not expose Hardware-default shared Decoding Method")
    if "return true;" not in ijk_player.split("setOnErrorListener", 1)[-1].split("});", 1)[0]:
        fail("IJK player error callback is not marked handled")

    gsy_impl = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/gsy/GSYMediaPlayerImpl.java").read_text(errors="ignore")
    gsy_engine = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/gsy/GSYPlayerEngine.java").read_text(errors="ignore")
    gsy_system = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/gsy/GSYSystemMediaPlayerImpl.java").read_text(errors="ignore")
    if "extends IJKMediaPlayerImpl" in gsy_impl or "useGsyProfile" in gsy_impl:
        fail("GSY backend still inherits or configures legacy IJK")
    if "PrefStore.Keys.gsy_player_engine" not in gsy_impl:
        fail("GSY engine selector preference is not used")
    for marker in ('AUTO("auto"', 'MEDIA3("media3"', 'SYSTEM("system"', 'LEGACY_EXO("legacy_exo"'):
        if marker not in gsy_engine:
            fail("GSY selectable engine missing: " + marker)
    if "MediaDataSource" not in gsy_system or "IJKMediaPlayerImpl" in gsy_system:
        fail("GSY System engine is not independently SageTV data-source aware")
    ijk_selector = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/video/ijkplayer/CodecSelector.java").read_text(errors="ignore")
    if "com.google.android.exoplayer2.util.Util" in ijk_selector or "Util.SDK_INT" in ijk_selector:
        fail("IJK codec selector still depends on legacy ExoPlayer Util")
    if "Build.VERSION.SDK_INT" not in ijk_selector:
        fail("IJK codec selector Android API decoupling missing")
    if "isKnownBrokenMpeg2HardwareDevice()" not in ijk_selector:
        fail("IJK Fire TV mantis MPEG-2 safety fallback is missing")
    if '"mantis".equalsIgnoreCase(Build.DEVICE)' not in ijk_selector or '"AFTMM".equalsIgnoreCase(Build.MODEL)' not in ijk_selector:
        fail("IJK Fire TV AFTMM/mantis safety guard is missing")
    if "Rejecting broken Amazon AFTMM/mantis MPEG-2 MediaCodec" not in ijk_selector:
        fail("IJK Fire TV MPEG-2 rejection log is missing")
    if "FIRE_TV_MANTIS_MPEG2_CODEC" in ijk_selector:
        fail("IJK still force-selects the confirmed-broken Fire TV MPEG-2 hardware decoder")

    prefs_xml = (SRC / "android-shared/src/main/res/xml/prefs.xml").read_text(errors="ignore")
    arrays_xml = (SRC / "android-shared/src/main/res/values/arrays.xml").read_text(errors="ignore")
    if 'android:defaultValue="exoplayer"' not in prefs_xml:
        fail("player preference default is no longer legacy ExoPlayer")
    for value in ("exoplayer", "media3", "ijkplayer", "gsyplayer"):
        if f">{value}<" not in arrays_xml:
            fail(f"player preference value missing: {value}")
    if 'android:key="selected_player_settings"' not in prefs_xml:
        fail("selected-player settings entry missing")
    settings_router = (SRC / "android-shared/src/main/java/opensagetv/vibe/miniclient/android/ui/settings/SettingsFragment.java").read_text(encoding="utf-8")
    for screen in ("ExoPlayerSettingsActivity", "Media3PlayerSettingsActivity", "IJKPlayerSettingsActivity", "GSYPlayerSettingsActivity"):
        if screen not in settings_router:
            fail(f"selected-player settings route missing: {screen}")
    if 'android:key="decoding_method"' not in prefs_xml or 'android:defaultValue="hardware"' not in prefs_xml:
        fail("global Decoding Method preference is missing or not Hardware-default")
    for settings_xml in ("exoplayer_prefs.xml", "media3player_prefs.xml", "ijkplayer_prefs.xml", "gsyplayer_prefs.xml"):
        text = (SRC / f"android-shared/src/main/res/xml/{settings_xml}").read_text(errors="ignore")
        if 'android:key="decoding_method"' not in text or 'android:defaultValue="hardware"' not in text:
            fail(f"shared Decoding Method missing from {settings_xml}")
    entrypoint = (WORKSPACE / "docker/entrypoint.sh").read_text(errors="ignore")
    if not re.search(r'\./gradlew --no-daemon(?: --project-cache-dir "[^"]+")? clean :android-tv:assembleDebug', entrypoint):
        fail("Dev APK build is not configured as a clean deterministic build")
    if not re.search(r'JAVA_HOME=/opt/java/jdk8 PATH=/opt/java/jdk8/bin:\$PATH \./gradlew --no-daemon(?: --project-cache-dir "[^"]+")? :android-tv:assembleDebug', entrypoint):
        fail("untouched baseline build is not pinned to bundled JDK 8")

    inventory_path = WORKSPACE / "third_party/RUNTIME_DEPENDENCIES.csv"
    if not inventory_path.is_file():
        fail("complete runtime dependency inventory is missing")
    with inventory_path.open(encoding="utf-8", newline="") as source:
        runtime_inventory = list(csv.DictReader(source))
    if len(runtime_inventory) != 123:
        fail(f"runtime dependency inventory count changed: {len(runtime_inventory)}")
    for row in runtime_inventory:
        if not row.get("license") or "UNKNOWN" in row["license"].upper():
            fail(f"unreviewed runtime dependency license: {row.get('coordinate')}")
        if "ostermiller" in row.get("coordinate", "").lower():
            fail("removed GPL Ostermiller dependency remains in runtime inventory")
        for license_file in row.get("license_files", "").split(";"):
            if not license_file or not (WORKSPACE / license_file).is_file():
                fail(f"runtime dependency license file is missing: {license_file}")
    for required_release_file in (
        "THIRD_PARTY_NOTICES.md",
        "third_party/source-offers/README.md",
        "scripts/create_github_release_bundle.py",
    ):
        if not (WORKSPACE / required_release_file).is_file():
            fail(f"release dependency material is missing: {required_release_file}")

    provenance = EXISTING.parent / "SOURCE_IMPORT.json"
    if not provenance.exists():
        fail("source/SOURCE_IMPORT.json provenance metadata missing")

    if full_existing:
        print("PASS: full source trees present")
    else:
        print("PASS: compact AI handoff source present; frozen baseline verified by source/FROZEN_BASELINE.sha256")
    print("PASS: Dev application identity isolated from existing MiniClient")
    print("PASS: active Firebase/Crashlytics/Google Services references removed")
    print("PASS: shared BaseMediaPlayerImpl is pinned to a reviewed known-good form")
    print("PASS: legacy ExoPlayer modules strictly aligned to 2.18.1; obsolete Exo wrappers/testutils removed")
    print("PASS: four-backend PlayerFactory configured for both GDX and OpenGL renderers")
    print("PASS: Media3 1.11.0 backend isolated from legacy ExoPlayer/FFmpeg; bounded decoder telemetry verified")
    print("PASS: IJK codec selection decoupled from legacy ExoPlayer utility classes")
    print("PASS: shared Decoding Method configured: Hardware / Software / Fallback (Hardware default)")
    print("PASS: GSYVideoPlayer 13.1.0 selector is isolated from legacy IJK and offers Auto/Media3/System/Legacy Exo")
    print("PASS: original IJK 0.8.8 runtime restored with legacy-only decoder policy and AFTMM MPEG-2 guard")
    print("PASS: dual Docker toolchain preserves JDK 8/SDK 29 baseline and JDK 17/SDK 36 Dev build")
    print("PASS: Dev uses AGP 8.13.2 / Gradle 8.13 for Media3 modernization")
    print("PASS: android-shared explicitly carries SLF4J and public AppCompat dialog resources")
    print("PASS: android-tv explicitly references android-shared drawables through the shared R class")
    print("PASS: original generated/persisted SageTV client ID behavior configured; CLI override supported")
    print("PASS: fresh Dev installs default to dynamic streaming mode")
    print("PASS: Dev APK updates preserve settings; clean reset is explicit")
    print("PASS: clean deterministic Dev APK build configured")
    print("PASS: legacy Exo remains the default known-good playback backend")
    print("PASS: local SLF4J exception logging retained")
    print("PASS: 123-coordinate runtime license inventory and native source material packaged")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
