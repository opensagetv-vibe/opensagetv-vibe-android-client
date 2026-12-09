package opensagetv.vibe.miniclient.android.video;
import org.junit.Test;
import static org.junit.Assert.*;
import java.util.concurrent.atomic.AtomicLong;

public class HttpStartupTimingTest {
    @Test public void separatesHeadersFirstByteAndBody() {
        AtomicLong clock = new AtomicLong(1000000);
        HttpStartupTiming.Probe probe = new HttpStartupTiming(clock::get).begin("playlist");
        clock.set(11000000); probe.opened();
        clock.set(81000000); probe.read(30);
        clock.set(101000000); probe.read(20);
        assertEquals("kind=playlist;openMs=10;firstByteMs=80;totalMs=100;bytes=50;outcome=closed", probe.finish("closed"));
        assertNull(probe.finish("closed"));
    }
    @Test public void boundedAndClosedVocabulary() {
        HttpStartupTiming timing = new HttpStartupTiming(() -> 1000000);
        for (int i = 0; i < 8; i++) assertNotNull(timing.begin("segment"));
        assertNull(timing.begin("segment"));
        String result = new HttpStartupTiming(() -> 1000000).begin("secret URL").finish("secret exception");
        assertFalse(result.contains("secret"));
        assertTrue(result.contains("firstByteMs=-1"));
    }
}
