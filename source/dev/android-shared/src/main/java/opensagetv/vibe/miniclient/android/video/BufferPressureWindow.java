package opensagetv.vibe.miniclient.android.video;

/** Callback-owned pressure, not a bandwidth estimate or a sampling timer.
 * A short underrun survives until the next eligible report exactly once.
 * Ongoing buffering remains pressure; pause/start/seek discard old events. */
final class BufferPressureWindow {
    private boolean buffering, pending;
    synchronized void observe(boolean value, boolean eligible) {
        if (!eligible) { reset(); return; }
        if (value && !buffering) pending = true;
        buffering = value;
    }
    synchronized boolean report(boolean eligible) {
        if (!eligible) { reset(); return false; }
        boolean pressure = buffering || pending;
        pending = false;
        return pressure;
    }
    synchronized void reset() { buffering = pending = false; }
}
