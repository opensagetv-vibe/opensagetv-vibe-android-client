package opensagetv.vibe.miniclient.android.diagnostics;
import org.junit.Test;
import java.nio.charset.StandardCharsets;
import java.util.Arrays;
import static org.junit.Assert.*;

public class DiagnosticTextLimitTest {
    @Test public void redactionExpansionStillFitsTheServerEntryLimit() {
        StringBuilder raw=new StringBuilder();while(raw.length()<512*1024)raw.append("192.168.10.175 test log\n");
        String expanded=DiagnosticRedactor.redact(raw.toString());
        assertTrue(expanded.getBytes(StandardCharsets.UTF_8).length>512*1024);
        byte[] result=DiagnosticTextLimit.tail(expanded.getBytes(StandardCharsets.UTF_8),512*1024);
        assertTrue(result.length<=512*1024);assertFalse(new String(result,StandardCharsets.UTF_8).contains("192.168.10.175"));
    }
    @Test public void unicodeTailDoesNotCreateReplacementCharacters() {
        byte[] text="abcdefé東京😀fin".getBytes(StandardCharsets.UTF_8);
        for(int size=0;size<text.length;size++) {
            byte[] result=DiagnosticTextLimit.tail(text,size);assertTrue(result.length<=size);
            assertFalse(new String(result,StandardCharsets.UTF_8).contains("\ufffd"));
        }
    }
    @Test public void smallEntriesAndZeroBoundAreSafe() {
        byte[] text={1,2,3};assertSame(text,DiagnosticTextLimit.tail(text,512*1024));
        assertEquals(0,DiagnosticTextLimit.tail(text,0).length);
    }
}
