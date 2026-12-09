package opensagetv.vibe.miniclient.android.video;

/** Map file intent into the currently buffered HLS window. No guessed byte or
 * timestamp anchor: callers supply the owned source origin and actual window. */
public final class HlsBufferedSeekPolicy {
    private HlsBufferedSeekPolicy() { }
    public static long localForwardTarget(long fileTarget, long origin, long windowOffset,
            long current, long buffered) {
        if (fileTarget < 0 || origin < 0 || windowOffset < 0 || current < 0
                || buffered < 250 || fileTarget < origin) return -1;
        long period = fileTarget - origin;
        if (period < windowOffset) return -1;
        long local = period - windowOffset;
        return local > current && local <= buffered - 250 ? local : -1;
    }
}
