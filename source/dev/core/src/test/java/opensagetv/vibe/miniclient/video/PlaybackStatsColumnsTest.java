package opensagetv.vibe.miniclient.video;

import org.junit.Test;
import static org.junit.Assert.*;

public class PlaybackStatsColumnsTest
{
    @Test public void encoderTargetAndCeilingUseOneAnchoredUnit()
    {
        assertEquals("3750/4000kbps", PlaybackStatsColumns.bitrateRange(3750,4000));
        assertEquals(" 750/4000kbps", PlaybackStatsColumns.bitrateRange(750,4000));
        assertEquals(" 6.0/12.0Mbps", PlaybackStatsColumns.bitrateRange(6000,12000));
        for (long[] pair : new long[][]{{3750,4000},{750,4000},{6000,12000},{0,4000}})
        {
            String range=PlaybackStatsColumns.bitrateRange(pair[0],pair[1]);
            assertEquals(13,range.length());assertEquals('/',range.charAt(4));
        }
    }
    @Test public void decimalBytesStartAtKBAndKeepTheUnitAnchored()
    {
        assertEquals(" 0.0KB", PlaybackStatsColumns.bytes(0));
        assertEquals(" 0.4KB", PlaybackStatsColumns.bytes(400));
        assertEquals(" 1.0KB", PlaybackStatsColumns.bytes(1000));
        assertEquals(" 9.9KB", PlaybackStatsColumns.bytes(9900));
        assertEquals("99.9KB", PlaybackStatsColumns.bytes(99900));
        assertEquals(" 100KB", PlaybackStatsColumns.bytes(100000));
        assertEquals(" 999KB", PlaybackStatsColumns.bytes(999499));
        assertEquals(" 1.0MB", PlaybackStatsColumns.bytes(999500));
        assertEquals(" 1.0MB", PlaybackStatsColumns.bytes(1000000));
        assertEquals("   —  ", PlaybackStatsColumns.bytes(-1));
        for (long bytes : new long[]{0, 400, 99900, 100000, 999500, 1000000000L, Long.MAX_VALUE})
        {
            String field = PlaybackStatsColumns.bytes(bytes);
            assertEquals(6, field.length());
            assertEquals('B', field.charAt(5));
            assertEquals(9, (field + " • Next:").indexOf("Next:"));
        }
    }

    @Test public void bufferTimesAnchorUnitsAndSwitchAfter99Point9Seconds()
    {
        assertEquals(" 0.0s", PlaybackStatsColumns.duration(0));
        assertEquals(" 9.9s", PlaybackStatsColumns.duration(9_900));
        assertEquals("50.1s", PlaybackStatsColumns.duration(50_100));
        assertEquals("99.9s", PlaybackStatsColumns.duration(99_900));
        assertEquals(" 1.7m", PlaybackStatsColumns.duration(99_901));
        assertEquals("10.0m", PlaybackStatsColumns.duration(600_000));
        assertEquals("   — ", PlaybackStatsColumns.duration(-1));
    }

    @Test public void percentagePaddingMatchesTheExactUserExample()
    {
        assertEquals(": 99.9%", ": " + PlaybackStatsColumns.value("99.9%", 1));
        assertEquals(":  9.9%", ": " + PlaybackStatsColumns.value("9.9%", 1));
        for (String value : new String[]{"0.0", "9.9", "10.0", "99.9", "100.0"})
        {
            String field = PlaybackStatsColumns.value(value + "%", 1);
            assertEquals(5, field.length());
            assertEquals('%', field.charAt(4));
        }
        assertEquals(" 100%", PlaybackStatsColumns.value("100.0%", 1));
    }

    @Test public void allMetricKindsAnchorTheirUnitsWithAdjacentNumericValues()
    {
        for (String[] row : new String[][]{{"17.2 Mbps", "Mbps", "4"},
                {"50.8 s", "s", "1"}, {"20.6 KiB", "KiB", "3"},
                {"65.8%", "%", "1"}, {"9.0%", "%", "1"}})
        {
            int width = Integer.parseInt(row[2]);
            String field = PlaybackStatsColumns.value(row[0], width);
            assertEquals(4 + width, field.length());
            assertEquals(row[1], field.substring(4).trim());
            assertFalse(Character.isWhitespace(field.charAt(3)));
        }
    }

    @Test public void unknownMeasurementsDoNotInventUnits()
    {
        assertEquals("   — ", PlaybackStatsColumns.value(null, 1));
        assertFalse(PlaybackStatsColumns.value("unavailable", 1).contains("%"));
        assertEquals(8, PlaybackStatsColumns.value("—", 4).length());
        assertEquals(7, PlaybackStatsColumns.value("unavailable", 3).length());
    }

    @Test public void largeValuesRescaleBeforeMovingTheUnits()
    {
        assertEquals(" 1.0Gbps", PlaybackStatsColumns.value("1000.0 Mbps", 4));
        assertEquals(" 1.0MiB", PlaybackStatsColumns.value("1023.9 KiB", 3));
        assertEquals("16.7m", PlaybackStatsColumns.value("1000.0 s", 1));
    }

    @Test public void followingLabelsCannotMoveAcrossDigitAndUnitChanges()
    {
        int peakColumn = -1;
        for (String rate : new String[]{"0 kbps", "9999 kbps", "10.0 Mbps", "1000.0 Mbps", "unavailable"})
        {
            String line = "Active: " + PlaybackStatsColumns.value(rate, 4) + " • Peak: ";
            if (peakColumn < 0) peakColumn = line.indexOf("Peak:");
            assertEquals(peakColumn, line.indexOf("Peak:"));
        }
        int nextColumn = -1;
        for (String bytes : new String[]{"0 B", "400 B", "20.6 KiB", "1023.9 KiB", "1.00 GiB"})
        {
            String line = PlaybackStatsColumns.value(bytes, 3) + " • Next:";
            if (nextColumn < 0) nextColumn = line.indexOf("Next:");
            assertEquals(nextColumn, line.indexOf("Next:"));
            assertEquals(7, PlaybackStatsColumns.value(bytes, 3).length());
        }
    }

    @Test public void durationUnitsAndFollowingFieldsStayAnchoredAcrossSecondsAndMinutes()
    {
        for (long millis : new long[]{0, 9_900, 50_100, 99_900, 99_901, 600_000, 6_000_000})
        {
            String field = PlaybackStatsColumns.duration(millis);
            assertEquals(5, field.length());
            assertFalse(Character.isWhitespace(field.charAt(3)));
            assertTrue("smh".indexOf(field.charAt(4)) >= 0);
            assertEquals(8, (field + " • Free:").indexOf("Free:"));
        }
    }
}
