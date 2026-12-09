package opensagetv.vibe.miniclient.android.video.ijkplayer;

import java.util.ArrayList;
import java.util.List;
import tv.danmaku.ijk.media.player.misc.ITrackInfo;

/** Explicit-menu snapshot. Native indices include video; public IDs are audio
 * ordinals, matching IJKMediaPlayerImpl.setAudioTrack, never raw stream indices. */
final class IjkAudioInventory {
    static final class Snapshot {
        final int[] ids; final String[] labels; final int selected;
        Snapshot(int[] ids,String[] labels,int selected){this.ids=ids;this.labels=labels;this.selected=selected;}
    }
    static Snapshot empty(){return new Snapshot(new int[0],new String[0],-1);}
    static Snapshot read(ITrackInfo[] tracks,int nativeSelected){
        if(tracks==null||tracks.length>256)return empty();
        List<String> labels=new ArrayList<>();int selected=-1;
        for(int i=0;i<tracks.length;i++){
            ITrackInfo track=tracks[i];
            if(track==null||track.getTrackType()!=ITrackInfo.MEDIA_TRACK_TYPE_AUDIO)continue;
            if(labels.size()==32)return empty();
            int ordinal=labels.size();if(i==nativeSelected)selected=ordinal;
            String language=bounded(track.getLanguage()),description=bounded(track.getInfoInline());
            labels.add("Track "+(ordinal+1)+(language.isEmpty()?"":" · "+language)
                    +(description.isEmpty()?"":" · "+description));
        }
        int[] ids=new int[labels.size()];for(int i=0;i<ids.length;i++)ids[i]=i;
        return new Snapshot(ids,labels.toArray(new String[0]),selected);
    }
    private static String bounded(String value){
        if(value==null)return "";
        return value.substring(0,Math.min(value.length(),64)).replaceAll("[\\p{Cntrl}]"," ").trim();
    }
}
