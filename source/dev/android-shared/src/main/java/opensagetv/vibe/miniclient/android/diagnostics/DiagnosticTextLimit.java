package opensagetv.vibe.miniclient.android.diagnostics;
import java.util.Arrays;

/** Cap the final redacted UTF-8 bytes, not the smaller unredacted input tail. */
public final class DiagnosticTextLimit {
    private DiagnosticTextLimit(){}
    public static byte[] tail(byte[] value,int maximum) {
        if(maximum<0)throw new IllegalArgumentException("Negative text bound");
        if(value.length<=maximum)return value;
        int start=value.length-maximum;
        // The input is encoded from a Java String, so only its new beginning
        // can split a UTF-8 code point. Drop continuation bytes, never add data.
        while(start<value.length && (value[start]&0xc0)==0x80)start++;
        return Arrays.copyOfRange(value,start,value.length);
    }
}
