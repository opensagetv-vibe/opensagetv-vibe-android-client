package opensagetv.vibe.miniclient.android.video;

import opensagetv.vibe.miniclient.StreamingModePolicy;

/** Short start reserve only for the explicit continuous transcode route.
 * Retains the backend's ordinary forward-buffer ceiling and refill policy. */
public final class TranscodedStartupPolicy {
    private TranscodedStartupPolicy() { }
    public static boolean applies(String selectedMode, boolean actualPush, boolean dvd) {
        return actualPush && !dvd && StreamingModePolicy.isTranscodedPush(selectedMode);
    }
    public static int playbackMs() { return 250; }
    public static int rebufferMs() { return 1000; }
}
