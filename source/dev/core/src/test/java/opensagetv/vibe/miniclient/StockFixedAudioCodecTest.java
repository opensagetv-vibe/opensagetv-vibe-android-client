package opensagetv.vibe.miniclient;

import org.junit.Test;
import static org.junit.Assert.assertEquals;
import static org.junit.Assert.assertNull;

public class StockFixedAudioCodecTest
{
    @Test public void aacUsesTheStockNonExperimentalEncoder()
    {
        assertEquals("libfaac", StockFixedAudioCodec.encoder("aac"));
        assertEquals("libfaac", StockFixedAudioCodec.encoder("AAC"));
    }

    @Test public void otherChoicesAreNotRewritten()
    {
        for (String value : new String[] {"ac3", "mp2", "COPY", "source", "", "libfaac"})
            assertEquals(value, StockFixedAudioCodec.encoder(value));
        assertNull(StockFixedAudioCodec.encoder(null));
    }
}
