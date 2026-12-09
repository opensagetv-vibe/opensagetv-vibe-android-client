package opensagetv.vibe.miniclient.android.video;

/** Client-side reserve policy. A reserve is not a startup wait, a byte-capacity
 * advertisement or permission to change the stock file clock. DVD retains its
 * interactive load control; native IJK does not expose this time-based policy. */
public final class PlaybackBufferPolicy {
    public static final int DEFAULT_TARGET_MS = 30000;
    private PlaybackBufferPolicy() { }
    public static int targetMs(String seconds) {
        int value = parse(seconds, 30);
        return value >= 30 && value <= 600 ? value * 1000 : DEFAULT_TARGET_MS;
    }
    public static int startupSegments(String value) {
        int count = parse(value, 0);
        return count >= 0 && count <= 10 ? count : 0;
    }
    /** Explicit segments only on the negotiated responsive HLS profile, whose
     * segment target is 1000ms. Other deliveries never guess segment duration. */
    public static int startMs(int existingMs, boolean responsiveHls,
            String profile, int segments) {
        if (!responsiveHls) return existingMs;
        int count = startupSegments(String.valueOf(segments));
        if (count > 0) return count * 1000;
        return "resilient".equals(profile) ? 3000 : Math.min(250, existingMs);
    }
    public static int minMs(int existingMs, int maxMs) {
        return Math.max(0, Math.min(existingMs, maxMs));
    }
    private static int parse(String value, int fallback) {
        try { return Integer.parseInt(value); }
        catch (RuntimeException invalid) { return fallback; }
    }
}
