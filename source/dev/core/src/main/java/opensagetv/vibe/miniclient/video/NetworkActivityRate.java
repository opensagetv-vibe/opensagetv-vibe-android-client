package opensagetv.vibe.miniclient.video;

/** Recent wire-byte rate for visible statistics, never a playback controller. */
public final class NetworkActivityRate {
    private Object owner;
    private long at = -1, bytes, peak;
    private final java.util.ArrayDeque<long[]> samples = new java.util.ArrayDeque<>();
    private long average = -1;

    private void clear() { samples.clear(); average = -1; peak = 0; }

    public long sample(Object identity, long nowMs, long receivedBytes) {
        if (identity == null || nowMs < 0 || receivedBytes < 0) {
            owner = null; at = -1; clear();
            return -1;
        }
        long elapsed = nowMs - at;
        if (owner != identity || at < 0 || elapsed <= 0 || elapsed > 6000
                || receivedBytes < bytes) {
            owner = identity; at = nowMs; bytes = receivedBytes; clear();
            return -1;
        }
        // Double avoids overflow for malformed/reset counters; never emit a
        // signed drain rate here (only Buffer Rate is signed).
        long rate = (long) ((receivedBytes - bytes) * 8.0 / elapsed);
        samples.addLast(new long[]{at, nowMs, receivedBytes - bytes});
        long cutoff = nowMs - 10000;
        while (!samples.isEmpty() && samples.peekFirst()[1] <= cutoff) samples.removeFirst();
        // Bound memory even if a caller samples faster than the visible UI.
        while (samples.size() > 64) samples.removeFirst();
        double recentBytes = 0;
        long coveredMs = 0;
        for (long[] sample : samples) {
            long covered = sample[1] - Math.max(cutoff, sample[0]);
            recentBytes += sample[2] * (covered / (double) (sample[1] - sample[0]));
            coveredMs += covered;
        }
        average = coveredMs > 0 ? (long) (recentBytes * 8.0 / coveredMs) : -1;
        at = nowMs; bytes = receivedBytes; peak = Math.max(peak, rate);
        return rate;
    }

    public long peakKbps() { return peak; }
    public long averageKbps() { return average; }
}
