package opensagetv.vibe.miniclient.video;

import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** Stock MiniPlayer Push selects a format tag, not a decoder group ordinal. */
public final class ServerAudioStreamMap {
    private static final Pattern AUDIO = Pattern.compile("\\[bf=aud;([^\\[\\]]*)\\]");
    private static final Pattern TAG = Pattern.compile("(?:^|;)tag=([0-9a-fA-F]{1,4})(?:;|$)");
    private ServerAudioStreamMap() {}

    /** Source inventory for stock Push, including backends without a decoder
     * inventory. These are source ordinals, never decoder group identifiers. */
    public static String[] labels(String format) {
        if(format==null||format.length()>65536)return new String[0];
        java.util.List<String> labels=new java.util.ArrayList<String>();
        Matcher audio=AUDIO.matcher(format);
        while(audio.find()) {
            if(labels.size()==32)return new String[0];
            StringBuilder label=new StringBuilder("Track ").append(labels.size()+1);
            for(String key:new String[]{"lang","f","ch"}) {
                Matcher field=Pattern.compile("(?:^|;)"+key+"=([^;]{1,64})(?:;|$)").matcher(audio.group(1));
                if(field.find())label.append(" · ").append(field.group(1).replaceAll("[\\p{Cntrl}]"," "))
                        .append("ch".equals(key)?"ch":"");
            }
            labels.add(label.toString());
        }
        return labels.toArray(new String[labels.size()]);
    }

    public static int ordinal(String format, int wireId) {
        if (format == null || format.length() > 65536 || wireId < 0) return -1;
        Matcher audio = AUDIO.matcher(format);
        int ordinal = 0, found = -1;
        while (audio.find()) {
            Matcher tag = TAG.matcher(audio.group(1));
            if (tag.find()) {
                String id = tag.group(1);
                int value = Integer.parseInt(id, 16);
                // Stock MiniPlayer preserves four-digit TS IDs; shorter PES
                // IDs are shifted into the upper byte (c0 -> c000).
                int encoded = id.length() == 4 ? value : value << 8;
                if (encoded == wireId) {
                    if (found >= 0) return -1; // ambiguous metadata, never guess
                    found = ordinal;
                }
            }
            ordinal++;
        }
        return found;
    }
}
