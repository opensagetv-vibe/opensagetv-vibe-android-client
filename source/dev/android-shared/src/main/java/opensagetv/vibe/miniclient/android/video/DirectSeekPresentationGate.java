package opensagetv.vibe.miniclient.android.video;

/** A producer replacement or retained buffered HLS seek waits for a new frame;
 * DISCONTINUITY_REASON_SEEK is not its completion witness. Arm only as the
 * current replacement/seek is attached; its identity-fenced first-frame callback
 * may finish that seek. Old/duplicate callbacks and a new load cannot do so.
 * The STV clock holds the server's pending seek target, NOT the old source
 * position. This is seek intent, not evidence that a frame was presented. */
final class DirectSeekPresentationGate {
    private long pending=-1;
    private long heldPosition=-1;
    synchronized void holdRequestedPosition(long requested){heldPosition=Math.max(0,requested);}
    synchronized void acceptedPosition(long accepted){if(heldPosition>=0)heldPosition=Math.max(0,accepted);}
    synchronized long heldPosition(){return heldPosition;}
    synchronized void arm(long generation){pending=generation;}
    synchronized void cancel(){pending=-1;heldPosition=-1;}
    synchronized boolean presented(long generation){
        if(pending<0||pending!=generation)return false;
        pending=-1;heldPosition=-1;return true;
    }
}
