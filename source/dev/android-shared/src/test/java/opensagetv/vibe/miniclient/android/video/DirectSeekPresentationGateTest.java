package opensagetv.vibe.miniclient.android.video;
import org.junit.Test;
import static org.junit.Assert.*;
public class DirectSeekPresentationGateTest {
    @Test public void replacementKeepsRequestedMarkerUntilCurrentFrame(){
        DirectSeekPresentationGate gate=new DirectSeekPresentationGate();
        gate.holdRequestedPosition(123456);assertEquals(123456,gate.heldPosition());
        gate.arm(4);assertFalse(gate.presented(3));assertEquals(123456,gate.heldPosition());
        assertTrue(gate.presented(4));assertEquals(-1,gate.heldPosition());
    }
    @Test public void sourceChangeNeverRetainsPreviousClockAndZeroIsValid(){
        DirectSeekPresentationGate gate=new DirectSeekPresentationGate();
        gate.holdRequestedPosition(0);assertEquals(0,gate.heldPosition());gate.cancel();
        assertEquals(-1,gate.heldPosition());
    }
    @Test public void onlyCurrentAttachedReplacementFrameFinishesSeek(){
        DirectSeekPresentationGate gate=new DirectSeekPresentationGate();
        assertFalse(gate.presented(0));gate.arm(1);
        assertFalse(gate.presented(0));assertTrue(gate.presented(1));assertFalse(gate.presented(1));
    }
    @Test public void sourceChangeAndSupersedingSeekRejectOldCompletion(){
        DirectSeekPresentationGate gate=new DirectSeekPresentationGate();gate.arm(1);gate.cancel();
        assertFalse(gate.presented(1));gate.arm(2);assertFalse(gate.presented(1));assertTrue(gate.presented(2));
    }
    @Test public void backwardMarkerDoesNotRevertToTheOldForwardPosition(){
        DirectSeekPresentationGate gate=new DirectSeekPresentationGate();
        gate.holdRequestedPosition(1345380);gate.arm(1);
        gate.holdRequestedPosition(909010);gate.arm(2);
        assertFalse(gate.presented(1));assertEquals(909010,gate.heldPosition());
        gate.acceptedPosition(908000);assertEquals(908000,gate.heldPosition());
        assertTrue(gate.presented(2));assertEquals(-1,gate.heldPosition());
    }
    @Test public void rejectedRequestCancelsIntentWithoutInventingPresentedOutput(){
        DirectSeekPresentationGate gate=new DirectSeekPresentationGate();
        gate.holdRequestedPosition(909010);gate.cancel();
        gate.acceptedPosition(909010);assertEquals(-1,gate.heldPosition());
        assertFalse(gate.presented(2));
    }
}
