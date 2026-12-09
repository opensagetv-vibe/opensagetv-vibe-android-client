package opensagetv.vibe.miniclient.android.tv.debug;

import static opensagetv.vibe.miniclient.android.tv.debug.DebugValueParser.*;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import java.io.File;
import opensagetv.vibe.miniclient.android.MiniclientApplication;
import opensagetv.vibe.miniclient.android.ui.settings.DiagnosticsSettingsActivity;
import opensagetv.vibe.miniclient.android.video.PlayerRuntimeTuning;
import opensagetv.vibe.miniclient.util.VerboseLogging;

/**
 * Debug-build-only control surface used by the SageTV MCP/ADB regression tools.
 *
 * This receiver intentionally does not subscribe to player callbacks or emit continuous
 * telemetry.  It reads existing state only when ADB/MCP explicitly asks for a snapshot,
 * which avoids the playback regressions caused by the earlier callback telemetry experiment.
 */
public final class DevTestReceiver extends BroadcastReceiver
{
    public static final String ACTION = "opensagetv.vibe.miniclient.DEBUG_CONTROL";

    private static final int RESULT_OK = 1;
    private static final int RESULT_ERROR = -1;
    private static final int MAX_RECOVERY_WATCHDOG_MS = 300000;

    @Override
    public void onReceive(Context context, Intent intent)
    {
        if (intent == null || !ACTION.equals(intent.getAction()))
        {
            fail("invalid_action");
            return;
        }

        try
        {
            String op = clean(intent.getStringExtra("op"));
            if ("snapshot".equals(op))
            {
                ok(DebugStateProvider.snapshot(context, MAX_RECOVERY_WATCHDOG_MS));
            }
            else if ("push_stall_probe".equals(op))
            {
                DebugStallEvidenceProbe.run(this, context);
            }
            else if ("events".equals(op))
            {
                ok(PlaybackEventTraps.compactWire());
            }
            else if ("events_clear".equals(op))
            {
                ok(PlaybackEventTraps.clearWire());
            }
            else if ("trace_status".equals(op))
            {
                ok(PlaybackEventTraps.traceStatusWire(context));
            }
            else if ("trace_clear".equals(op))
            {
                ok(PlaybackEventTraps.clearTraceWire(context));
            }
            else if ("trace_enable".equals(op))
            {
                boolean enabled = parseBoolean(clean(intent.getStringExtra("enabled")), true);
                ok(PlaybackEventTraps.setTraceEnabledWire(context, enabled));
            }
            else if ("config".equals(op))
            {
                ok(DebugPlayerConfigCommands.configure(context, intent));
            }
            else if ("mim_direct_late_fallback_fault".equals(op))
            {
                boolean enabled = parseBoolean(clean(intent.getStringExtra("enabled")), true);
                boolean failPull = parseBoolean(clean(intent.getStringExtra("fail_pull")), true);
                ok("op=mim_direct_late_fallback_fault;" + MiniclientApplication
                        .get(context).getMimDirectSession()
                        .setDebugLateFallbackFailure(enabled, failPull));
            }
            else if ("settings_checkpoint".equals(op))
            {
                ok(DebugSettingsCheckpoint.checkpoint(context));
            }
            else if ("settings_restore".equals(op))
            {
                ok(DebugSettingsCheckpoint.restore(context));
            }
            else if ("tuning".equals(op))
            {
                ok(DebugTuningCommands.configure(intent));
            }
            else if ("tuning_get".equals(op))
            {
                ok("op=tuning_get;" + PlayerRuntimeTuning.compactWire());
            }
            else if ("native_dvd_codec_fault".equals(op))
            {
                boolean enabled = parseBoolean(clean(intent.getStringExtra("enabled")), false);
                if (!opensagetv.vibe.miniclient.android.video.media3.NativeDvdCodecStartupFault.arm(context, enabled))
                    throw new IllegalStateException("Native DVD codec fault requires a debug application");
                ok("op=native_dvd_codec_fault;armed=" + enabled + ";oneShot=true;appliesNextNativeCodec=true");
            }
            else if ("capture_datasource".equals(op))
            {
                boolean enabled = parseBoolean(clean(intent.getStringExtra("enabled")), false);
                VerboseLogging.LOG_DATASOURCE_BYTES_TO_FILE = enabled;
                // Keep debug captures in credential-protected app storage. On
                // Android 11/Fire OS, ADB cannot reliably read app-specific
                // external storage even through run-as; internal debug data is
                // deterministic and can be exported without storage permission.
                File captureDir = new File(context.getFilesDir(), "captures");
                boolean captureDirReady = captureDir.isDirectory() || captureDir.mkdirs();
                File captureFile = captureDirReady
                        ? new File(captureDir, "sagetv-push-capture.ts") : null;
                VerboseLogging.DATASOURCE_CAPTURE_PATH = enabled && captureFile != null
                        ? captureFile.getAbsolutePath() : "";
                ok("op=capture_datasource;enabled=" + enabled
                        + ";path=" + safe(VerboseLogging.DATASOURCE_CAPTURE_PATH)
                        + ";appliesNextPlayback=true;maxBytes="
                        + VerboseLogging.DATASOURCE_CAPTURE_MAX_BYTES);
            }
            else if ("codec_capabilities".equals(op))
            {
                ok(DebugCodecCapabilityCommands.snapshot(context));
            }
            else if ("gpu_filter_self_test".equals(op))
            {
                // Finite offscreen pixel checks only; no video readback,
                // player mutation or new background listener.
                ok(opensagetv.vibe.miniclient.android.video.GpuDeinterlaceSelfTest.run());
            }
            else if ("gpu_profile_arm".equals(op))
            {
                opensagetv.vibe.miniclient.android.video.GpuDeinterlaceOutput.armDebugProfile();
                ok("op=gpu_profile_arm;accepted=true;maxFrames=240;playbackReadback=false;nextOutput=true");
            }
            else if ("gpu_profile".equals(op))
            {
                opensagetv.vibe.miniclient.MiniClient client=MiniclientApplication.get().getClient();
                opensagetv.vibe.miniclient.MiniPlayerPlugin player=client==null || client.getCurrentConnection()==null
                        || client.getCurrentConnection().getMediaCmd()==null ? null
                        : client.getCurrentConnection().getMediaCmd().getPlaya();
                opensagetv.vibe.miniclient.android.video.GpuVideoOutputOwner owner=
                        opensagetv.vibe.miniclient.android.video.ClientDeinterlaceStatus.gpuOwner(player);
                boolean accepted=owner!=null && owner.gpuVideoOutput()!=null
                        && owner.gpuVideoOutput().profileNextFrames(240);
                ok("op=gpu_profile;accepted="+accepted+";maxFrames=240;playbackReadback=false");
            }
            else if ("gpu_field_probe".equals(op))
            {
                opensagetv.vibe.miniclient.MiniClient client=MiniclientApplication.get().getClient();
                opensagetv.vibe.miniclient.MiniPlayerPlugin player=client==null || client.getCurrentConnection()==null
                        || client.getCurrentConnection().getMediaCmd()==null ? null
                        : client.getCurrentConnection().getMediaCmd().getPlaya();
                opensagetv.vibe.miniclient.android.video.GpuVideoOutputOwner owner=
                        opensagetv.vibe.miniclient.android.video.ClientDeinterlaceStatus.gpuOwner(player);
                boolean accepted=owner!=null && opensagetv.vibe.miniclient.android.video.GpuDecodedFieldProbe.start(owner.gpuVideoOutput());
                ok("op=gpu_field_probe;accepted="+accepted+";maxFrames=64;debugFixturePixels=true");
            }
            else if ("gpu_field_probe_arm".equals(op))
            {
                ok(opensagetv.vibe.miniclient.android.video.GpuDecodedFieldProbe.arm());
            }
            else if ("gpu_field_probe_status".equals(op))
            {
                ok(opensagetv.vibe.miniclient.android.video.GpuDecodedFieldProbe.status());
            }
            else if ("client_id_get".equals(op))
            {
                ok(DebugClientIdCommands.status(context));
            }
            else if ("client_id_set".equals(op))
            {
                ok(DebugClientIdCommands.configure(context, intent));
            }
            else if ("connect".equals(op))
            {
                ok(DebugSessionCommands.connectServer(context, intent));
            }
            else if ("exit".equals(op))
            {
                ok(DebugSessionCommands.exitSession(context));
            }
            else if ("command".equals(op))
            {
                ok(DebugSessionCommands.sendCommand(context, intent));
            }
            else if ("active_player_adjustments".equals(op))
            {
                ok(DebugSessionCommands.showActivePlayerAdjustments(context,intent));
            }
            else if ("test_current_video".equals(op))
            {
                ok(DebugSessionCommands.showCurrentVideoTest(context));
            }
            else if ("av_sync_test".equals(op))
            {
                ok(DebugSessionCommands.showAvSyncTest(context));
            }
            else if ("active_player_overlay".equals(op))
            {
                ok(DebugSessionCommands.setActivePlayerOverlay(context, intent));
            }
            else if ("diagnostics".equals(op))
            {
                DebugDiagnosticCommands.execute(context, intent, goAsync());
                return;
            }
            else if ("diagnostic_export_ui".equals(op))
            {
                ok(DebugSessionCommands.showDiagnosticExport(context));
            }
            else if ("refresh_video_output".equals(op))
            {
                ok(DebugSessionCommands.refreshVideoOutput(context));
            }
            else if ("display_refresh".equals(op))
            {
                ok(DebugSessionCommands.displayRefresh(context, intent));
            }
            else if ("gfx_read_fault".equals(op))
            {
                ok(DebugSessionCommands.forceGfxReadFault(context, intent));
            }
            else if ("gfx_context_recreated".equals(op))
            {
                ok(DebugSessionCommands.simulateGfxContextRecreation(context, intent));
            }
            else if ("input_text_native".equals(op))
            {
                ok(DebugSessionCommands.inputTextNative(context, intent));
            }
            else if ("dvd_arrow_hold".equals(op))
            {
                ok(DebugSessionCommands.dvdArrowHold(context, intent));
            }
            else if ("ime_hide".equals(op))
            {
                ok(DebugSessionCommands.hideImeDirect());
            }
            else if ("ime_suppress".equals(op))
            {
                ok(DebugSessionCommands.setImeSuppression(intent));
            }
            else if ("hardware_step_trial".equals(op))
            {
                boolean enabled = Boolean.parseBoolean(clean(intent.getStringExtra("enabled")));
                opensagetv.vibe.miniclient.video.NativeHardwareStepTrial.setEnabled(enabled);
                ok("op=hardware_step_trial;enabled=" + enabled + ";persisted=false");
            }
            else if ("push_cache_trial".equals(op))
            {
                boolean enabled = Boolean.parseBoolean(clean(intent.getStringExtra("enabled")));
                opensagetv.vibe.miniclient.video.PushBufferSeekPolicy.setDebugForwardCacheTrial(enabled);
                ok("op=push_cache_trial;enabled=" + enabled + ";persisted=false");
            }
            else if ("player_control".equals(op))
            {
                ok(DebugPlayerCommands.control(context, intent));
            }
            else if ("seek_time".equals(op) || "seek_absolute".equals(op))
            {
                ok(DebugPlayerCommands.seekTime(context, intent, op));
            }
            else if ("seek_relative".equals(op))
            {
                ok(DebugPlayerCommands.seekRelative(context, intent));
            }
            else if ("frame_step".equals(op))
            {
                ok(DebugPlayerCommands.frameStep(context, intent));
            }
            else if ("playback_rate".equals(op))
            {
                ok(DebugPlayerCommands.playbackRate(context, intent));
            }
            else if ("fast_switch_file".equals(op))
            {
                ok(DebugPlayerCommands.fastSwitchFile(context, intent));
            }
            else if ("comskip".equals(op))
            {
                ok(DebugPlayerCommands.comskip(context, intent));
            }
            else if ("subtitle_control".equals(op))
            {
                ok(DebugPlayerCommands.subtitle(context, intent));
            }
            else if ("audio_track_control".equals(op))
            {
                ok(DebugPlayerCommands.audioTrack(context, intent));
            }
            else if ("caption_mode".equals(op))
            {
                ok(DebugPlayerCommands.captionMode(context, intent));
            }
            else if ("audio_adjustment".equals(op))
            {
                ok(DebugPlayerCommands.audioAdjustment(context, intent));
            }
            else if ("audio_focus_request".equals(op))
            {
                ok(DebugAudioFocusCommands.request(context, intent));
            }
            else if ("audio_focus_abandon".equals(op))
            {
                ok(DebugAudioFocusCommands.abandon(context));
            }
            else if ("profile_list".equals(op) || "profile_save".equals(op)
                    || "profile_load".equals(op) || "profile_delete".equals(op))
            {
                DebugProfileCommands.run(this, context, intent);
            }
            else if ("profile_ui".equals(op))
            {
                ok(DebugProfileCommands.openUi(context));
            }
            else if ("main_settings_ui".equals(op))
            {
                Intent activity = new Intent(context,
                        opensagetv.vibe.miniclient.android.ui.settings.SettingsActivity.class);
                activity.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                context.startActivity(activity);
                ok("op=main_settings_ui;launched=true");
            }
            else if ("diagnostics_ui".equals(op))
            {
                Intent activity = new Intent(context, DiagnosticsSettingsActivity.class);
                activity.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
                context.startActivity(activity);
                ok("op=diagnostics_ui;launched=true");
            }
            else if ("skip_check".equals(op) || "comskip_check".equals(op) || "relative_seek_check".equals(op))
            {
                DebugAsyncPlayerChecks.run(this, context, intent, MAX_RECOVERY_WATCHDOG_MS);
            }
            else
            {
                fail("unsupported_op=" + safe(op));
            }
        }
        catch (Throwable t)
        {
            fail("exception=" + safe(t.getClass().getSimpleName()) + ";message=" + safe(t.getMessage()));
        }
    }

    private void ok(String data)
    {
        setResultCode(RESULT_OK);
        setResultData(DebugResponseFormatter.success(data));
    }

    private void fail(String data)
    {
        setResultCode(RESULT_ERROR);
        setResultData(DebugResponseFormatter.failure(data));
    }

}
