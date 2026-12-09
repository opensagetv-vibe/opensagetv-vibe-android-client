package opensagetv.vibe.miniclient.android.tv.debug;

import android.content.BroadcastReceiver;
import android.content.Context;
import opensagetv.vibe.miniclient.ConnectionLifecycleDiagnostics;
import opensagetv.vibe.miniclient.MediaTransportDiagnostics;
import opensagetv.vibe.miniclient.android.diagnostics.PushStallEnvironmentSnapshot;

/** One read-only on-demand smoke probe; no fake stall or playback command. */
final class DebugStallEvidenceProbe
{
    static void run(BroadcastReceiver receiver, Context context)
    {
        final BroadcastReceiver.PendingResult pending = receiver.goAsync();
        final Context application = context.getApplicationContext();
        final MediaTransportDiagnostics transport = ConnectionLifecycleDiagnostics.latestMediaTransport();
        final long connection = ConnectionLifecycleDiagnostics.latestGeneration();
        final long socket = transport == null ? -1 : transport.diagnosticSocketGeneration();
        DebugAsyncExecutor.execute(new Runnable()
        {
            @Override public void run()
            {
                try
                {
                    String evidence = PushStallEnvironmentSnapshot.capture(application, transport, connection, socket);
                    pending.setResultCode(1);
                    pending.setResultData(DebugResponseFormatter.success("op=push_stall_probe;evidence=" + evidence));
                }
                catch (Exception failure)
                {
                    pending.setResultCode(-1);
                    pending.setResultData(DebugResponseFormatter.failure("op=push_stall_probe;reason="
                            + failure.getClass().getSimpleName()));
                }
                finally { pending.finish(); }
            }
        });
    }
    private DebugStallEvidenceProbe() {}
}
