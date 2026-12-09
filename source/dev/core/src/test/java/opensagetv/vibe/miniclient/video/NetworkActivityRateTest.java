package opensagetv.vibe.miniclient.video;

import org.junit.Test;
import static org.junit.Assert.*;

public class NetworkActivityRateTest {
    @Test public void recentSamplesSettleImmediatelyAfterStartupBurst() {
        NetworkActivityRate rate = new NetworkActivityRate(); Object owner = new Object();
        assertEquals(-1, rate.sample(owner, 0, 0));
        assertEquals(6000, rate.sample(owner, 1000, 750000));
        assertEquals(4200, rate.sample(owner, 2000, 1275000));
        assertEquals(0, rate.sample(owner, 3000, 1275000));
        assertEquals(6000, rate.peakKbps());
        assertEquals(3400, rate.averageKbps());
        for (int second = 4; second <= 13; second++)
            rate.sample(owner, second * 1000, 1275000);
        assertEquals(0, rate.averageKbps());
        assertEquals(6000, rate.peakKbps());
    }
    @Test public void ownerAndFlushCounterResetDoNotLeakOldRateOrPeak() {
        NetworkActivityRate rate = new NetworkActivityRate(); Object owner = new Object();
        rate.sample(owner, 0, 0); rate.sample(owner, 1000, 750000);
        assertEquals(-1, rate.sample(new Object(), 2000, 800000));
        assertEquals(0, rate.peakKbps());
        assertEquals(-1, rate.averageKbps());
        rate.sample(owner, 3000, 200); assertEquals(-1, rate.sample(owner, 4000, 100));
        assertEquals(8, rate.sample(owner, 5000, 1100));
    }
    @Test public void invalidOrStaleSamplesAreUnknownNotNegativeThroughput() {
        NetworkActivityRate rate = new NetworkActivityRate(); Object owner = new Object();
        rate.sample(owner, 0, 0);
        assertEquals(-1, rate.sample(owner, 7000, 1000));
        assertEquals(-1, rate.sample(owner, 7000, 1000));
        assertEquals(-1, rate.sample(owner, 8000, -1));
        assertEquals(0, rate.peakKbps());
    }
}
