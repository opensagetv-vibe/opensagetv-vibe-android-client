package opensagetv.vibe.miniclient.android.video;

/** Recover only this app's unclaimed legacy caption lease after process death.
 * No scan, foreign cancellation, larger slot pool or server modification. */
public final class PendingCaptionReservationRecovery {
    public interface Store { String read(); void write(String value); }
    public interface Cancel { int request(String base, String token) throws Exception; }
    private final Store store;
    private final Cancel cancel;
    public PendingCaptionReservationRecovery(Store store, Cancel cancel) {
        this.store=store;this.cancel=cancel;
    }
    private static boolean valid(String base,String token) {
        if(base==null||token==null||!token.matches("[0-9a-fA-F]{24,128}"))return false;
        try {
            java.net.URI uri=new java.net.URI(base);
            return ("http".equals(uri.getScheme())||"https".equals(uri.getScheme()))
                && uri.getHost()!=null&&uri.getRawUserInfo()==null
                && (uri.getPath()==null||uri.getPath().isEmpty())
                && uri.getRawQuery()==null&&uri.getRawFragment()==null;
        }catch(Exception invalid){return false;}
    }
    public synchronized void remember(String base,String token) {
        if(valid(base,token))store.write(base+"\n"+token);
    }
    public synchronized void forget(String base,String token) {
        if((base+"\n"+token).equals(store.read()))store.write("");
    }
    public synchronized String recover(String base) {
        String saved=store.read();
        if(saved==null||saved.isEmpty())return "none";
        String[] pair=saved.split("\n",-1);
        if(pair.length!=2||!valid(pair[0],pair[1]))return "invalid_record";
        if(!pair[0].equals(base))return "different_server";
        try {
            int status=cancel.request(pair[0],pair[1]);
            if(status==200||status==404){forget(pair[0],pair[1]);return "recovered";}
            return "unconfirmed";
        }catch(Exception unavailable){return "unconfirmed";}
    }
}
