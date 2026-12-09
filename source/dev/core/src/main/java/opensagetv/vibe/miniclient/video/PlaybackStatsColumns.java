package opensagetv.vibe.miniclient.video;

import java.util.Locale;

/** Right-aligned four-character numbers with anchored unit/following columns. */
public final class PlaybackStatsColumns
{
    private PlaybackStatsColumns() { }

    /** Buffer time uses a compact 99.9s ceiling, then minutes, never milliseconds. */
    public static String duration(long millis)
    {
        if (millis < 0) return field("—", "", 1);
        boolean minutes = millis > 99_900L;
        return field(String.format(Locale.US, "%.1f",
                millis / (minutes ? 60_000.0 : 1_000.0)), minutes ? "m" : "s", 1);
    }

    /** A health pair has one anchored shared unit: 12.3/50.0s. */
    public static String durationPair(long bufferedMs,long targetMs)
    {
        boolean minutes=Math.max(bufferedMs,targetMs)>99_900L;
        double divisor=minutes?60_000.0:1_000.0;
        return String.format(Locale.US,"%4s/%4s%s",
                bufferedMs<0?"—":String.format(Locale.US,"%.1f",bufferedMs/divisor),
                targetMs<0?"—":String.format(Locale.US,"%.1f",targetMs/divisor),minutes?"m":"s");
    }

    public static String value(String formatted, int unitColumns)
    {
        String value = formatted == null ? "—" : formatted.trim();
        String unit = "";
        int split = value.lastIndexOf(' ');
        if (split >= 0)
        {
            unit = value.substring(split + 1);
            value = value.substring(0, split).trim();
        }
        else if (value.endsWith("%"))
        {
            unit = "%";
            value = value.substring(0, value.length() - 1);
        }
        return field(value, unit, unitColumns);
    }

    /** Decimal bytes, starting at KB; never relabel binary KiB as KB. */
    public static String bytes(long bytes)
    {
        if (bytes < 0) return unknown(2);
        double amount = bytes / 1000.0;
        String[] units = {"KB", "MB", "GB", "TB", "PB", "EB"};
        int index = 0;
        while (amount >= 999.5 && index < units.length - 1)
        {
            amount /= 1000.0;
            index++;
        }
        return field(String.format(Locale.US, amount < 99.95 ? "%.1f" : "%.0f", amount), units[index], 2);
    }

    /** Current accepted encoder target / accepted maximum, one shared unit. */
    public static String bitrateRange(long activeKbps, long ceilingKbps)
    {
        if (activeKbps <= 0 || ceilingKbps <= 0) return "   —/   —    ";
        double active = activeKbps, ceiling = ceilingKbps;
        String unit = "kbps";
        while (Math.max(active, ceiling) >= 9999.5 && !"Tbps".equals(unit))
        {
            active /= 1000.0; ceiling /= 1000.0; unit = nextUnit(unit);
        }
        String format = "kbps".equals(unit) ? "%.0f" : Math.max(active, ceiling) < 99.95 ? "%.1f" : "%.0f";
        return String.format(Locale.US, "%4s/%4s%s", String.format(Locale.US, format, active),
                String.format(Locale.US, format, ceiling), unit);
    }

    private static String field(String value, String unit, int unitColumns)
    {
        double numeric;
        try { numeric = Double.parseDouble(value); }
        catch (NumberFormatException ignored) { return unknown(unitColumns); }
        if (Double.isNaN(numeric) || Double.isInfinite(numeric)) return unknown(unitColumns);
        while (value.length() > 4 && !unit.isEmpty())
        {
            String next = nextUnit(unit);
            if (next.isEmpty()) break;
            double divisor = "s".equals(unit) || "m".equals(unit) || "min".equals(unit) ? 60.0
                    : unit.endsWith("bps") || "ms".equals(unit) ? 1000.0 : 1024.0;
            numeric /= divisor;
            value = String.format(Locale.US, "%.1f", numeric);
            unit = next;
        }
        // E.g.100.0% cannot change the column width: display truthful100%.
        if (value.length() > 4) value = String.format(Locale.US, "%.0f", numeric);
        if (value.length() > 4 || unit.length() > unitColumns) return unknown(unitColumns);
        return String.format(Locale.US, "%4s%-" + Math.max(1, unitColumns) + "s", value, unit);
    }

    private static String unknown(int unitColumns)
    {
        return String.format(Locale.US, "%4s%-" + Math.max(1, unitColumns) + "s", "—", "");
    }

    private static String nextUnit(String unit)
    {
        if ("kbps".equals(unit)) return "Mbps";
        if ("Mbps".equals(unit)) return "Gbps";
        if ("Gbps".equals(unit)) return "Tbps";
        if ("ms".equals(unit)) return "s";
        if ("s".equals(unit)) return "m";
        if ("m".equals(unit)) return "h";
        if ("min".equals(unit)) return "h";
        if ("B".equals(unit)) return "KiB";
        if ("KiB".equals(unit)) return "MiB";
        if ("MiB".equals(unit)) return "GiB";
        if ("GiB".equals(unit)) return "TiB";
        return "";
    }
}
