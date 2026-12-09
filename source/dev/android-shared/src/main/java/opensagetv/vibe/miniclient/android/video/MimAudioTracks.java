package opensagetv.vibe.miniclient.android.video;

import org.json.JSONArray;
import org.json.JSONObject;

/** Bounded source inventory; these IDs must never enter a decoder track selector. */
public final class MimAudioTracks {
    public final int[] ids;
    public final String[] labels;
    public final int selected;
    private MimAudioTracks(int[] ids,String[] labels,int selected){this.ids=ids;this.labels=labels;this.selected=selected;}
    static MimAudioTracks parse(String json){
        try{
            JSONObject selection=new JSONObject(json).getJSONObject("audioSelection");
            if(selection.getInt("revision")!=1)return null;
            JSONArray rows=selection.getJSONArray("tracks");
            if(rows.length()>128)return null;
            int[] ids=new int[rows.length()];String[] labels=new String[ids.length];
            int selected=selection.getInt("selectedStreamIndex");boolean found=selected==-1&&ids.length==0;
            for(int i=0;i<ids.length;i++){
                JSONObject row=rows.getJSONObject(i);int id=row.getInt("streamIndex");
                if(id<0||id>8191)return null;
                for(int j=0;j<i;j++)if(ids[j]==id)return null;
                ids[i]=id;found|=id==selected;
                String language=row.optString("language","");String codec=row.optString("codec","");String title=row.optString("title","");
                String label=(id==selected?"Selected · ":"")+"Track "+(i+1)+(language.isEmpty()?"":" · "+language)
                    +(codec.isEmpty()?"":" · "+codec)+(title.isEmpty()?"":" · "+title);
                labels[i]=label.length()>180?label.substring(0,180):label;
            }
            return found?new MimAudioTracks(ids,labels,selected):null;
        }catch(Exception unavailable){return null;}
    }
}
