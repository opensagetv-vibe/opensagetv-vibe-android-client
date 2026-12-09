package opensagetv.vibe.miniclient.video;

import org.junit.Test;
import static org.junit.Assert.*;

public class ServerAudioStreamMapTest {
    @Test public void sourceMenuUsesMetadataRatherThanDecoderInventory() {
        String f="push:[bf=aud;f=AC3;lang=eng;ch=6;tag=101;][bf=aud;f=AC3;lang=spa;ch=2;tag=102;]";
        String[] labels=ServerAudioStreamMap.labels(f);
        assertEquals(2,labels.length);assertTrue(labels[0].contains("eng"));
        assertTrue(labels[1].contains("spa"));assertTrue(labels[1].contains("2ch"));
        assertEquals(1,ServerAudioStreamMap.ordinal(f,0x10200));
        assertEquals(0,ServerAudioStreamMap.labels(null).length);
    }
    @Test public void mapsTsPidInsteadOfTreatingItAsGroupIndex() {
        String f="push:f=MPEG2-TS;[bf=vid;tag=0100;][bf=aud;f=AC3;tag=0101;][bf=aud;f=AC3;tag=0102;]";
        assertEquals(0,ServerAudioStreamMap.ordinal(f,257));
        assertEquals(1,ServerAudioStreamMap.ordinal(f,258));
        assertEquals(-1,ServerAudioStreamMap.ordinal(f,1));
    }
    @Test public void mapsPackedPesWithoutAssumingConsecutiveIds() {
        String f="push:[bf=aud;tag=c0;][bf=aud;tag=c3;]";
        assertEquals(1,ServerAudioStreamMap.ordinal(f,0xc300));
        assertEquals(-1,ServerAudioStreamMap.ordinal(f,0xc100));
    }
    @Test public void unknownOrDuplicateIdsAreNotFirstTrack() {
        assertEquals(-1,ServerAudioStreamMap.ordinal(null,257));
        assertEquals(-1,ServerAudioStreamMap.ordinal("push:[bf=aud;tag=0101;][bf=aud;tag=0101;]",257));
        assertEquals(-1,ServerAudioStreamMap.ordinal("push:[bf=aud;tag=xyz;]",257));
    }
}
