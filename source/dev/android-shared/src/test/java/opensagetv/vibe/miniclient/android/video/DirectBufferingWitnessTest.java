package opensagetv.vibe.miniclient.android.video;
import org.junit.Test;
import static org.junit.Assert.*;
public class DirectBufferingWitnessTest {
    @Test public void startupAndSeekBufferingAreNotAdaptivePressure(){
        DirectBufferingWitness w=new DirectBufferingWitness();
        w.observe(true,0);w.presented(2000);
        assertFalse(w.recent(2000));assertFalse(w.adaptationReady(11999));
        assertTrue(w.adaptationReady(12000));
        w.observe(true,13000);assertTrue(w.recent(13000));
        w.reset();assertFalse(w.adaptationReady(60000));
        w.presented(61000);assertFalse(w.recent(61000));assertFalse(w.adaptationReady(70000));
        assertTrue(w.adaptationReady(71000));
    }
    @Test public void wholeTransferRemembersStallEvenAfterReadyAndRecencyExpiry(){
        DirectBufferingWitness w=new DirectBufferingWitness();long opened=w.stamp();
        assertFalse(w.during(opened));w.observe(true,1000);assertTrue(w.recent(60000));
        w.observe(false,60001);assertFalse(w.buffering());assertTrue(w.recent(60002));
        assertFalse(w.recent(80000));assertTrue(w.during(opened));
    }
    @Test public void repeatedReadyDoesNotManufactureRecentBuffering(){
        DirectBufferingWitness w=new DirectBufferingWitness();w.observe(true,1000);w.observe(false,2000);
        long opened=w.stamp();w.observe(false,20000);assertEquals(opened,w.stamp());
        assertFalse(w.recent(20000));assertFalse(w.during(opened));
    }
    @Test public void openingDuringBufferingAndSourceResetHaveExplicitState(){
        DirectBufferingWitness w=new DirectBufferingWitness();w.observe(true,1000);long opened=w.stamp();
        w.observe(false,2000);assertTrue(w.during(opened));w.reset();
        assertFalse(w.buffering());assertFalse(w.recent(3000));assertEquals(0,w.stamp());
        // Caller independently rejects a retired source URI/session; a stamp
        // is a buffering witness, never a replacement source/lease identity.
    }
}
