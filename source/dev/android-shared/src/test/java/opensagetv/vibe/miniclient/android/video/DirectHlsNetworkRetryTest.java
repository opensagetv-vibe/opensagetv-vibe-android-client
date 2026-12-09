package opensagetv.vibe.miniclient.android.video;

import org.junit.Test;
import static org.junit.Assert.*;

public class DirectHlsNetworkRetryTest {
    @Test public void temporaryStatusHasPacedFiniteWindow() {
        for (int code : new int[]{408,429,500,502,503,504}) {
            assertEquals(1000, DirectHlsNetworkRetry.delayMs(1,code,false,false,true));
            assertEquals(8000, DirectHlsNetworkRetry.delayMs(18,code,false,false,true));
            assertEquals(-1, DirectHlsNetworkRetry.delayMs(19,code,false,false,true));
        }
    }
    @Test public void permissionMissingRetiredAndParserDoNotGainRetries() {
        for (int code : new int[]{0,200,400,401,403,404,410,501})
            assertEquals(-1, DirectHlsNetworkRetry.delayMs(4,code,false,false,true));
        assertEquals(-1, DirectHlsNetworkRetry.delayMs(1,503,true,false,true));
        assertEquals(-1, DirectHlsNetworkRetry.delayMs(1,503,false,false,false));
        assertEquals(-1, DirectHlsNetworkRetry.delayMs(0,503,false,false,true));
    }
    @Test public void wrappedTransportFailureRetriesButNotGenericIoOrDecoder() {
        assertTrue(DirectHlsNetworkRetry.transportFailure(new java.io.IOException(new java.net.SocketTimeoutException())));
        assertTrue(DirectHlsNetworkRetry.transportFailure(new java.net.UnknownHostException()));
        assertFalse(DirectHlsNetworkRetry.transportFailure(new java.io.IOException("parser")));
        assertFalse(DirectHlsNetworkRetry.transportFailure(new RuntimeException("decoder")));
        assertEquals(4000, DirectHlsNetworkRetry.delayMs(4,0,false,true,true));
        assertEquals(-1, DirectHlsNetworkRetry.delayMs(4,403,false,true,true));
    }
}
