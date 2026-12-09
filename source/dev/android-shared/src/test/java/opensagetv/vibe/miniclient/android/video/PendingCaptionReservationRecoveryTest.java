package opensagetv.vibe.miniclient.android.video;
import org.junit.Test;
import static org.junit.Assert.*;

public class PendingCaptionReservationRecoveryTest {
    static final String BASE="http://fixture:31910",TOKEN="aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa";
    static final class Memory implements PendingCaptionReservationRecovery.Store {
        String value="";public String read(){return value;}public void write(String next){value=next;}
    }
    @Test public void processRestartRecoversOnlySavedUnclaimedToken() {
        Memory memory=new Memory();int[] calls={0};
        new PendingCaptionReservationRecovery(memory,(base,token)->500).remember(BASE,TOKEN);
        PendingCaptionReservationRecovery next=new PendingCaptionReservationRecovery(memory,(base,token)->{
            assertEquals(BASE,base);assertEquals(TOKEN,token);calls[0]++;return 200;
        });
        assertEquals("different_server",next.recover("http://other:31910"));assertEquals(0,calls[0]);
        assertEquals("recovered",next.recover(BASE));assertEquals(1,calls[0]);
        assertEquals("none",next.recover(BASE));assertEquals(1,calls[0]);
    }
    @Test public void claimedOrNewerLeaseIsNeverRetiredByOldCompletion() {
        Memory memory=new Memory();PendingCaptionReservationRecovery owner=new PendingCaptionReservationRecovery(memory,(b,t)->{fail();return 200;});
        owner.remember(BASE,TOKEN);owner.forget(BASE,TOKEN);assertEquals("none",owner.recover(BASE));
        owner.remember(BASE,TOKEN);String newer="bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb";owner.remember(BASE,newer);
        owner.forget(BASE,TOKEN);assertTrue(memory.value.endsWith(newer));
    }
    @Test public void malformedForeignOrUncertainRepliesDoNotClearOwnership() {
        Memory memory=new Memory();PendingCaptionReservationRecovery owner=new PendingCaptionReservationRecovery(memory,(b,t)->{throw new java.io.IOException();});
        owner.remember("http://user:password@fixture",TOKEN);assertEquals("",memory.value);
        owner.remember(BASE,"../other");assertEquals("",memory.value);
        owner.remember(BASE,TOKEN);assertEquals("unconfirmed",owner.recover(BASE));assertFalse(memory.value.isEmpty());
        memory.value="invalid\nrecord\nextra";assertEquals("invalid_record",owner.recover(BASE));
    }
}
