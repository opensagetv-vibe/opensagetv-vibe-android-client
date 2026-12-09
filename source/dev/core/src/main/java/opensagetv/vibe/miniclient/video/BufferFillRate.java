package opensagetv.vibe.miniclient.video;

/** User-visible statistics only: signed reserve change per wall second. */
public final class BufferFillRate {
    private Object owner;
    private long at=-1,position,edge;
    private double last=Double.NaN;
    public double sample(Object identity,long now,long positionMs,long aheadMs,
                         boolean discontinuity,float playbackRate) {
        if(identity==null||now<0||positionMs<0||aheadMs<0||discontinuity) {
            owner=null;at=-1;last=Double.NaN;return last;
        }
        long nextEdge=positionMs+aheadMs;
        long elapsed=now-at,delta=positionMs-position;
        if(owner!=identity||at<0||elapsed<=0||elapsed>6000||delta< -250||
                delta>elapsed*Math.max(1.0,Math.abs(playbackRate))*2+1000||nextEdge<edge) {
            owner=identity;at=now;position=positionMs;edge=nextEdge;last=Double.NaN;return last;
        }
        if(elapsed<2000)return last;
        double rate=(nextEdge-edge-(positionMs-position))/(double)elapsed;
        at=now;position=positionMs;edge=nextEdge;
        last=rate;return last;
    }
}
