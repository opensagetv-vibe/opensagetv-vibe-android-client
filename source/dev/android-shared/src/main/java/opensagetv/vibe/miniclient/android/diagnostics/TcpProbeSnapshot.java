package opensagetv.vibe.miniclient.android.diagnostics;

/** Numeric read-only native result; no endpoints or packet contents. */
public final class TcpProbeSnapshot
{
    private static final String[] FIELDS = {
        "errno", "state", "retransmits", "probes", "backoff", "rtoUs", "unacked",
        "sacked", "lost", "retrans", "lastDataSentMs", "lastDataReceivedMs", "lastAckReceivedMs",
        "rttUs", "rttVarianceUs", "sendCongestionWindow", "reordering", "receiveSpaceBytes",
        "totalRetransmissions", "bytesAcked", "bytesReceived", "segmentsOut", "segmentsIn",
        "notSentBytes", "minimumRttUs", "bytesSent", "bytesRetransmitted", "dsackDuplicates",
        "reorderingSeen", "receiveQueueBytes", "sendQueueBytes", "receiveBufferBytes",
        "sendBufferBytes", "tcpNoDelay", "tcpInfoLength"
    };
    private static final class Library
    {
        static final boolean AVAILABLE = load();
        private static boolean load()
        {
            try { System.loadLibrary("vibe_socket_probe"); return true; }
            catch (LinkageError | SecurityException unavailable) { return false; }
        }
    }
    static long[] read(int descriptor)
    { return Library.AVAILABLE ? nativeRead(descriptor) : null; }

    public static String json(long[] values)
    {
        if (values == null || values.length != FIELDS.length)
            return "{\"supported\":false,\"reason\":\"native_probe_unavailable\"}";
        StringBuilder out = new StringBuilder(900);
        out.append("{\"supported\":").append(values[0] == 0);
        for (int i = 0; i < FIELDS.length; i++)
            out.append(",\"").append(FIELDS[i]).append("\":").append(values[i]);
        return out.append('}').toString();
    }
    private static native long[] nativeRead(int descriptor);
    private TcpProbeSnapshot() {}
}
