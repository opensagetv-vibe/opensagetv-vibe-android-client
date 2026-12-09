package opensagetv.vibe.miniclient.android.video;

import org.junit.Test;
import static org.junit.Assert.*;

public class PlaybackBufferPolicyTest {
    @Test public void targetDefaultsAndBounds() {
        for(String value:new String[]{null,"","bad","0","29","601","2147483648"})
            assertEquals(30000,PlaybackBufferPolicy.targetMs(value));
        for(int seconds:new int[]{30,50,60,90,180,300,600})
            assertEquals(seconds*1000,PlaybackBufferPolicy.targetMs(""+seconds));
    }
    @Test public void startupIsNotTheReserve() {
        assertEquals(250,PlaybackBufferPolicy.startMs(500,true,"balanced",0));
        assertEquals(3000,PlaybackBufferPolicy.startMs(1500,true,"resilient",0));
        for(int count=1;count<=10;count++)assertEquals(count*1000,PlaybackBufferPolicy.startMs(500,true,"balanced",count));
        assertEquals(500,PlaybackBufferPolicy.startMs(500,false,"resilient",10));
        for(String value:new String[]{null,"bad","-1","11"})assertEquals(0,PlaybackBufferPolicy.startupSegments(value));
    }
    @Test public void shortTargetsKeepLoadControlBoundsValid() {
        assertEquals(30000,PlaybackBufferPolicy.minMs(50000,30000));
        assertEquals(5000,PlaybackBufferPolicy.minMs(5000,30000));
        assertEquals(0,PlaybackBufferPolicy.minMs(-1,30000));
    }
}
