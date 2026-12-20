package opensagetv.vibe.miniclient.android.video;

/** Only explicitly negotiated responsive HLS may shorten the start reserve;
 * only confirmed completed HLS may receive a near-full refill threshold.
 * Actual playlist/decoder readiness still gates playback. No live-edge,
 * timeline or user play/pause decision is synthesized here. */
public final class HlsPlaybackPolicy {
    private HlsPlaybackPolicy() { }

    /** MaskingMediaSource treats a placeholder's zero as its default position,
     * even after an explicit seek to zero. An owned producer is a requested
     * recording epoch, not a broadcast live edge. One millisecond disambiguates
     * that initial decoder position while retaining the first media segment;
     * it never changes the server/file anchor or a nonzero quality join.
     * Unowned HLS and continuous/progressive sources keep their normal policy.
     * See upstream MaskingMediaSource.onChildSourceInfoRefreshed. */
    public static long initialPositionMs(boolean ownedHls, long requestedMs) {
        return ownedHls && requestedMs == 0L ? 1L : requestedMs;
    }

    /** Positive negotiated burst is issued only for independently confirmed
     * non-recording sources. The stock timeshifted/Fixed hint is not a writer. */
    public static boolean confirmedCompleted(boolean responsive, long startupBurstSeconds) {
        return responsive && startupBurstSeconds > 0;
    }

    /** Exo clocks are relative to the sliding playlist window. Only a current
     * owned HLS source may map that observed position into its media period;
     * the Direct controller separately owns the recording/seek epoch. */
    public static long periodPositionMs(boolean ownedHls, long windowOffsetMs, long positionMs) {
        if (!ownedHls || windowOffsetMs <= 0 || positionMs < 0) return positionMs;
        return windowOffsetMs > Long.MAX_VALUE-positionMs ? positionMs : windowOffsetMs+positionMs;
    }

    public static int startBufferMs(int configuredMs, boolean responsive) {
        return responsive ? Math.max(0, Math.min(250, configuredMs)) : configuredMs;
    }

    /** Refill negotiated HLS near its existing ceiling rather than draining to
     * the ordinary Pull low-water mark. The legacy policy does not increase the
     * ceiling; unavailable live segments still cannot be fetched. */
    public static int refillBufferMs(int configuredMinMs, int configuredMaxMs,
            boolean responsive) {
        if (!responsive || configuredMaxMs <= 0) return configuredMinMs;
        int nearFullMs = (int) (configuredMaxMs * 4L / 5L);
        return Math.min(configuredMaxMs, Math.max(configuredMinMs, nearFullMs));
    }

    /** Fill close to the ceiling only when the completed-file producer has
     * explicitly confirmed the full 30-second reserve. A 20-second provider,
     * growing source, or larger user target retains the established policy. */
    public static int refillBufferMs(int configuredMinMs, int configuredMaxMs,
            boolean responsive, int confirmedReserveMs) {
        if (responsive && confirmedReserveMs >= configuredMaxMs
                && configuredMaxMs > 20000 && configuredMaxMs <= 30000)
            return Math.min(configuredMaxMs,
                    Math.max(configuredMinMs, configuredMaxMs - 1000));
        return refillBufferMs(configuredMinMs, configuredMaxMs, responsive);
    }
}
