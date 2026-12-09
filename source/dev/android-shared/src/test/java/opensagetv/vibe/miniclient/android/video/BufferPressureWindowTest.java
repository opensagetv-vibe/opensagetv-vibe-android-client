package opensagetv.vibe.miniclient.android.video;

import org.junit.Test;
import static org.junit.Assert.*;

public class BufferPressureWindowTest {
    @Test public void shortUnderrunIsReportedOnceAfterReady() {
        BufferPressureWindow w = new BufferPressureWindow();
        w.observe(true, true); w.observe(false, true);
        assertTrue(w.report(true)); assertFalse(w.report(true));
    }
    @Test public void ongoingUnderrunAndNewUnderrunRemainObservable() {
        BufferPressureWindow w = new BufferPressureWindow();
        w.observe(true, true);
        assertTrue(w.report(true)); assertTrue(w.report(true));
        w.observe(false, true); assertFalse(w.report(true));
        w.observe(true, true); w.observe(false, true);
        assertTrue(w.report(true)); assertFalse(w.report(true));
    }
    @Test public void repeatedReadyDoesNotInventPressure() {
        BufferPressureWindow w = new BufferPressureWindow();
        w.observe(false, true); w.observe(false, true);
        assertFalse(w.report(true));
    }
    @Test public void startupPauseSeekAndRetiredSourceDoNotLeakPressure() {
        BufferPressureWindow w = new BufferPressureWindow();
        w.observe(true, false); w.observe(false, true);
        assertFalse(w.report(true));
        w.observe(true, true); assertFalse(w.report(false));
        assertFalse(w.report(true));
        w.observe(true, true); w.reset(); assertFalse(w.report(true));
    }
    @Test public void busyReportDoesNotConsumeLaterEvents() {
        BufferPressureWindow w = new BufferPressureWindow();
        assertFalse(w.report(true));
        // A callback occurs while the previous report is in flight. No second
        // report is accepted yet; keep its edge for the following window.
        w.observe(true, true); w.observe(false, true);
        assertTrue(w.report(true)); assertFalse(w.report(true));
    }
}
