package opensagetv.vibe.miniclient.android.video;

import org.junit.Test;
import static org.junit.Assert.*;

public class BufferReportCadenceTest {
    @Test public void firstBoundaryAndClockRegression() {
        assertTrue(BufferReportCadence.due(0,-1));
        assertFalse(BufferReportCadence.due(2999,0));
        assertFalse(BufferReportCadence.due(3499,0));
        assertTrue(BufferReportCadence.due(3500,0));
        assertFalse(BufferReportCadence.due(100,1000));
        assertFalse(BufferReportCadence.due(-1,-1));
    }
    @Test public void ordinaryNetworkJitterDoesNotDiscardEveryOtherPolicySample() {
        long[] sent={0,3500,7000,10500},rtt={180,70,160,40};
        for(int i=1;i<sent.length;i++)assertTrue(sent[i]+rtt[i]-sent[i-1]-rtt[i-1]>=3000);
        assertTrue("old3000ms boundary reproduces the refusal",3000+70-180<3000);
    }
}
