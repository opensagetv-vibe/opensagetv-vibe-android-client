package opensagetv.vibe.miniclient.video;

import org.junit.Test;
import static org.junit.Assert.*;

public class ServerAudioMenuRequestTest {
    @Test public void twoTracksUseOneAcknowledgedStockCommand() {
        ServerAudioMenuRequest r = new ServerAudioMenuRequest();
        assertEquals(1, r.begin(0, 1, 2, 100));
        assertFalse(r.observed(1, 110));
        assertEquals(1, r.begin(1, 0, 2, 120));
        assertFalse(r.observed(0, 130));
    }
    @Test public void moreTracksAreAcknowledgedNotBurstQueued() {
        ServerAudioMenuRequest r = new ServerAudioMenuRequest();
        assertEquals(1, r.begin(3, 2, 4, 0));
        assertTrue(r.observed(0, 1));
        assertTrue(r.observed(1, 2));
        assertFalse(r.observed(2, 3));
        assertFalse(r.observed(3, 4));
    }
    @Test public void unknownBusyIntervenedAndExpiredRequestsDoNotGuess() {
        ServerAudioMenuRequest r = new ServerAudioMenuRequest();
        assertEquals(-1, r.begin(-2, 1, 2, 0));
        assertEquals(-1, r.begin(0, 32, 33, 0));
        assertEquals(0, r.begin(1, 1, 2, 0));
        assertEquals(1, r.begin(0, 2, 3, 0));
        assertEquals(-1, r.begin(0, 1, 3, 1));
        assertFalse(r.observed(0, 2));
        assertEquals(1, r.begin(0, 2, 3, 3));
        assertFalse(r.observed(1, 10004));
        assertEquals(1, r.begin(0, 2, 3, 10005));
        r.clear(); assertFalse(r.observed(1, 10006));
    }
    @Test public void missingPullInitialSelectorLearnsFromServerNotDecoder() {
        ServerAudioMenuRequest r=new ServerAudioMenuRequest();
        assertEquals(1,r.begin(-1,1,2,0));
        assertFalse(r.observed(1,1)); // first real reply is already the target
        assertEquals(1,r.begin(-1,0,2,2));
        assertTrue(r.observed(1,3)); // advance once only after acknowledgement
        assertFalse(r.observed(0,4));
        assertEquals(0,r.begin(-1,0,1,5));
        assertEquals(1,r.begin(-1,1,2,6));
        assertFalse(r.observed(32,7));
    }
}
