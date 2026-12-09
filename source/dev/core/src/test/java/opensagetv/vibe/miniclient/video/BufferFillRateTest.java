package opensagetv.vibe.miniclient.video;
import org.junit.Test;
import static org.junit.Assert.*;
public class BufferFillRateTest {
    @Test public void healthPairUsesOneFixedWidthSharedUnit() {
        assertEquals(" 9.9/50.0s",PlaybackStatsColumns.durationPair(9900,50000));
        assertEquals("99.9/99.9s",PlaybackStatsColumns.durationPair(99900,99900));
        assertEquals(" 1.0/ 2.0m",PlaybackStatsColumns.durationPair(60000,120000));
    }
    @Test public void measuresSignedReserveGrowthAndResetsOnSeeks() {
        BufferFillRate fill=new BufferFillRate();Object player=new Object();
        assertTrue(Double.isNaN(fill.sample(player,0,10000,5000,false,1)));
        assertEquals(.5,fill.sample(player,2000,12000,6000,false,1),.001);
        assertEquals(-1,fill.sample(player,4000,14000,4000,false,1),.001);
        assertEquals(0,fill.sample(player,6000,16000,4000,false,1),.001);
        assertTrue(Double.isNaN(fill.sample(player,8000,120000,4000,false,1)));
        assertEquals(1,fill.sample(player,10000,122000,6000,false,1),.001);
        assertTrue(Double.isNaN(fill.sample(player,11000,122000,0,true,1)));
        assertTrue(Double.isNaN(fill.sample(player,12000,0,1000,false,1)));
        assertEquals(2,fill.sample(player,14000,0,5000,false,0),.001);
        assertTrue(Double.isNaN(fill.sample(new Object(),16000,0,5000,false,1)));
        assertTrue(Double.isNaN(fill.sample(player,17000,-1,-1,false,1)));
    }
}
