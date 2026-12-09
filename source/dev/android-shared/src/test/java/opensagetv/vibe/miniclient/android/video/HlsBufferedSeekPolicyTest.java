package opensagetv.vibe.miniclient.android.video;
import org.junit.Test;
import static org.junit.Assert.*;

public class HlsBufferedSeekPolicyTest {
    @Test public void forwardBufferedTargetRetainsRealWindowCoordinates() {
        assertEquals(15000, HlsBufferedSeekPolicy.localForwardTarget(135000,120000,0,5000,20000));
        assertEquals(15000, HlsBufferedSeekPolicy.localForwardTarget(155000,120000,20000,5000,20000));
    }
    @Test public void leaveBackwardAndUnavailableTargetsToProducer() {
        assertEquals(-1, HlsBufferedSeekPolicy.localForwardTarget(125000,120000,0,6000,20000));
        assertEquals(-1, HlsBufferedSeekPolicy.localForwardTarget(140000,120000,0,6000,20000));
        assertEquals(-1, HlsBufferedSeekPolicy.localForwardTarget(135000,120000,20000,6000,20000));
    }
    @Test public void keepTailMarginAndRejectUnknowns() {
        assertEquals(19750, HlsBufferedSeekPolicy.localForwardTarget(139750,120000,0,5000,20000));
        assertEquals(-1, HlsBufferedSeekPolicy.localForwardTarget(139751,120000,0,5000,20000));
        assertEquals(-1, HlsBufferedSeekPolicy.localForwardTarget(135000,-1,0,5000,20000));
        assertEquals(-1, HlsBufferedSeekPolicy.localForwardTarget(135000,120000,-1,5000,20000));
        assertEquals(-1, HlsBufferedSeekPolicy.localForwardTarget(Long.MAX_VALUE,0,0,5000,20000));
    }
}
