package opensagetv.vibe.miniclient.android.diagnostics;

import org.junit.Test;
import static org.junit.Assert.*;

public class TcpProbeSnapshotTest
{
    @Test public void missingOrMalformedNativeResultsAreExplicitlyUnavailable()
    {
        assertTrue(TcpProbeSnapshot.json(null).contains("\"supported\":false"));
        assertTrue(TcpProbeSnapshot.json(new long[3]).contains("native_probe_unavailable"));
    }
    @Test public void errorsAndUnavailableTailAreNotFabricatedZeroCounters()
    {
        long[] values = new long[35]; java.util.Arrays.fill(values,-1);
        values[0]=9;
        String json = TcpProbeSnapshot.json(values);
        assertTrue(json.contains("\"supported\":false"));
        assertTrue(json.contains("\"errno\":9"));
        assertTrue(json.contains("\"bytesReceived\":-1"));
    }
    @Test public void allFieldsKeepNativeOrderAndLongValues()
    {
        long[] values = new long[35];
        for(int i=1;i<values.length;i++) values[i]=i*1000000000L;
        String json=TcpProbeSnapshot.json(values);
        assertTrue(json.contains("\"supported\":true"));
        assertTrue(json.contains("\"totalRetransmissions\":18000000000"));
        assertTrue(json.contains("\"receiveQueueBytes\":29000000000"));
        assertTrue(json.contains("\"tcpInfoLength\":34000000000"));
    }
}
