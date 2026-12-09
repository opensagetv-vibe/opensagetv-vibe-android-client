package opensagetv.vibe.miniclient.android.video;

import org.junit.Test;
import static org.junit.Assert.*;

public class TranscodedStartupPolicyTest {
    @Test public void explicitActualContinuousPushOnly() {
        assertTrue(TranscodedStartupPolicy.applies("transcoded_push", true, false));
        assertFalse(TranscodedStartupPolicy.applies("transcoded_push", false, false));
        assertFalse(TranscodedStartupPolicy.applies("transcoded_push", true, true));
    }
    @Test public void preserveOtherTransports() {
        for (String mode : new String[]{"dynamic", "fixed", "pull", "smb", "", null})
            assertFalse(TranscodedStartupPolicy.applies(mode, true, false));
    }
    @Test public void boundedResponsiveReserve() {
        assertEquals(250, TranscodedStartupPolicy.playbackMs());
        assertEquals(1000, TranscodedStartupPolicy.rebufferMs());
    }
    @Test public void loadControlStartsEarlierAndPreservesCeiling() {
        com.google.android.exoplayer2.DefaultLoadControl original =
                new com.google.android.exoplayer2.DefaultLoadControl.Builder().build();
        com.google.android.exoplayer2.DefaultLoadControl candidate =
                new com.google.android.exoplayer2.DefaultLoadControl.Builder()
                .setBufferDurationsMs(50000, 50000, playback(), rebuffer()).build();
        assertFalse(original.shouldStartPlayback(500000, 1f, false,
                com.google.android.exoplayer2.C.TIME_UNSET));
        assertTrue(candidate.shouldStartPlayback(500000, 1f, false,
                com.google.android.exoplayer2.C.TIME_UNSET));
        assertFalse(original.shouldStartPlayback(1500000, 1f, true,
                com.google.android.exoplayer2.C.TIME_UNSET));
        assertTrue(candidate.shouldStartPlayback(1500000, 1f, true,
                com.google.android.exoplayer2.C.TIME_UNSET));
        assertFalse(candidate.shouldContinueLoading(0, 50000000, 1f));
        assertTrue(candidate.shouldContinueLoading(0, 49000000, 1f));
    }
    private static int playback() { return TranscodedStartupPolicy.playbackMs(); }
    private static int rebuffer() { return TranscodedStartupPolicy.rebufferMs(); }
}
