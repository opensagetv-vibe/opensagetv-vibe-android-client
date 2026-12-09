package opensagetv.vibe.miniclient.android.diagnostics;

import android.content.Context;
import android.net.ConnectivityManager;
import android.net.Network;
import android.net.NetworkCapabilities;
import android.net.TrafficStats;
import android.net.wifi.WifiInfo;
import android.net.wifi.WifiManager;
import android.os.Build;
import android.os.Debug;
import android.os.Looper;
import android.os.ParcelFileDescriptor;
import android.os.PowerManager;
import android.os.Process;
import android.os.SystemClock;
import java.net.Socket;
import org.json.JSONObject;
import opensagetv.vibe.miniclient.ConnectionLifecycleDiagnostics;
import opensagetv.vibe.miniclient.MediaTransportDiagnostics;

/** Off-main, read-only incident evidence. Never records addresses, SSIDs or payloads. */
public final class PushStallEnvironmentSnapshot
{
    public static String capture(Context context, MediaTransportDiagnostics transport,
            long connectionGeneration, long socketGeneration)
    {
        long started = SystemClock.elapsedRealtime();
        JSONObject out = new JSONObject();
        try
        {
            out.put("wallMs", System.currentTimeMillis());
            out.put("monotonicMs", started);
            out.put("connectionGeneration", connectionGeneration);
            out.put("socketGeneration", socketGeneration);
            out.put("sameConnection", ConnectionLifecycleDiagnostics.latestGeneration() == connectionGeneration);
            out.put("tcp", new JSONObject(socketSnapshot(transport, socketGeneration)));
            // These are app-wide traffic counters, NOT media-socket byte counts.
            out.put("appUidReceivedBytes", TrafficStats.getUidRxBytes(Process.myUid()));
            out.put("appUidSentBytes", TrafficStats.getUidTxBytes(Process.myUid()));
            Runtime runtime = Runtime.getRuntime();
            out.put("javaHeapUsedBytes", runtime.totalMemory() - runtime.freeMemory());
            out.put("javaHeapMaxBytes", runtime.maxMemory());
            out.put("nativeHeapAllocatedBytes", Debug.getNativeHeapAllocatedSize());
            PowerManager power = (PowerManager) context.getSystemService(Context.POWER_SERVICE);
            if (power != null)
            {
                out.put("interactive", power.isInteractive());
                out.put("powerSaveMode", power.isPowerSaveMode());
                out.put("deviceIdleMode", power.isDeviceIdleMode());
            }
            network(context, out);
            out.put("mainThread", stack(Looper.getMainLooper().getThread()));
            out.put("mediaThread", transport == null ? "unavailable" : transport.workerStack());
            out.put("captureElapsedMs", SystemClock.elapsedRealtime() - started);
            out.put("sameConnectionAtEnd", ConnectionLifecycleDiagnostics.latestGeneration() == connectionGeneration);
        }
        catch (Exception unavailable)
        {
            try { out.put("captureError", unavailable.getClass().getSimpleName()); }
            catch (Exception ignored) { /* diagnostics only */ }
        }
        return out.toString();
    }

    private static String socketSnapshot(MediaTransportDiagnostics transport, long generation)
    {
        // Before29 fromSocket aliases the owner's FileDescriptor rather than
        // duplicating it. Do not risk closing/invalidation of a live old-API socket.
        if (Build.VERSION.SDK_INT < 29) return unavailable("safe_socket_dup_requires_api29");
        if (transport == null) return unavailable("no_media_transport");
        Socket socket = transport.diagnosticSocket(generation);
        if (socket == null || socket.isClosed()) return unavailable("socket_epoch_unavailable");
        try (ParcelFileDescriptor duplicate = ParcelFileDescriptor.fromSocket(socket))
        {
            if (duplicate == null || transport.diagnosticSocket(generation) != socket)
                return unavailable("socket_epoch_changed");
            String snapshot = TcpProbeSnapshot.json(TcpProbeSnapshot.read(duplicate.getFd()));
            return transport.diagnosticSocket(generation) == socket && !socket.isClosed()
                    ? snapshot : unavailable("socket_epoch_changed");
        }
        catch (Exception | LinkageError unavailable)
        { return unavailable("socket_probe_failed_" + unavailable.getClass().getSimpleName()); }
    }

    private static void network(Context context, JSONObject out)
    {
        try
        {
            ConnectivityManager manager = (ConnectivityManager) context.getSystemService(Context.CONNECTIVITY_SERVICE);
            Network active = manager == null ? null : manager.getActiveNetwork();
            NetworkCapabilities capabilities = active == null ? null : manager.getNetworkCapabilities(active);
            out.put("networkCapabilitiesAvailable", capabilities != null);
            if (capabilities != null)
            {
                out.put("networkWifi", capabilities.hasTransport(NetworkCapabilities.TRANSPORT_WIFI));
                out.put("networkEthernet", capabilities.hasTransport(NetworkCapabilities.TRANSPORT_ETHERNET));
                out.put("networkCellular", capabilities.hasTransport(NetworkCapabilities.TRANSPORT_CELLULAR));
                out.put("networkVpn", capabilities.hasTransport(NetworkCapabilities.TRANSPORT_VPN));
                out.put("networkValidated", capabilities.hasCapability(NetworkCapabilities.NET_CAPABILITY_VALIDATED));
                out.put("networkMetered", !capabilities.hasCapability(NetworkCapabilities.NET_CAPABILITY_NOT_METERED));
            }
            WifiManager wifi = (WifiManager) context.getApplicationContext().getSystemService(Context.WIFI_SERVICE);
            WifiInfo info = wifi == null ? null : wifi.getConnectionInfo();
            if (info != null)
            {
                out.put("wifiRssiDbm", info.getRssi());
                out.put("wifiLinkSpeedMbps", info.getLinkSpeed());
                out.put("wifiFrequencyMhz", info.getFrequency());
                out.put("wifiSupplicantState", info.getSupplicantState().name());
            }
        }
        catch (Exception unavailable)
        {
            try { out.put("networkEvidenceError", unavailable.getClass().getSimpleName()); }
            catch (Exception ignored) { /* diagnostics only */ }
        }
    }

    private static String stack(Thread thread)
    {
        StringBuilder out = new StringBuilder(thread.getState().name());
        StackTraceElement[] frames = thread.getStackTrace();
        for (int i = 0; i < Math.min(16, frames.length); i++)
            out.append('\n').append(frames[i]);
        return out.toString();
    }

    private static String unavailable(String reason)
    { return "{\"supported\":false,\"reason\":\"" + reason + "\"}"; }
    private PushStallEnvironmentSnapshot() {}
}
