package opensagetv.vibe.miniclient.android.video.ijkplayer;

import org.junit.Test;
import java.lang.reflect.Proxy;
import tv.danmaku.ijk.media.player.misc.ITrackInfo;
import static org.junit.Assert.*;

public class IjkAudioInventoryTest {
    private ITrackInfo track(int type,String language,String info){
        return (ITrackInfo)Proxy.newProxyInstance(getClass().getClassLoader(),new Class[]{ITrackInfo.class},(p,m,a)->{
            switch(m.getName()){
                case "getTrackType":return type;
                case "getLanguage":return language;
                case "getInfoInline":return info;
                default:throw new AssertionError(m.getName());
            }
        });
    }
    @Test public void videoAndSubtitleIndicesNeverBecomeAudioOrdinals(){
        ITrackInfo[] tracks={track(1,"", "video"),track(2,"eng","AC3"),null,track(3,"eng","caption"),track(2,"spa","AC3")};
        IjkAudioInventory.Snapshot inventory=IjkAudioInventory.read(tracks,4);
        assertArrayEquals(new int[]{0,1},inventory.ids);assertEquals(1,inventory.selected);
        assertEquals("Track 2 · spa · AC3",inventory.labels[1]);
        assertEquals(-1,IjkAudioInventory.read(tracks,3).selected);
    }
    @Test public void absentOversizedAndUntrustedLabelsStayBounded(){
        assertEquals(0,IjkAudioInventory.read(null,0).ids.length);
        assertEquals(0,IjkAudioInventory.read(new ITrackInfo[257],0).ids.length);
        ITrackInfo[] excess=new ITrackInfo[33];java.util.Arrays.fill(excess,track(2,null,null));
        assertEquals(0,IjkAudioInventory.read(excess,0).ids.length);
        String label=IjkAudioInventory.read(new ITrackInfo[]{track(2,"en\n",new String(new char[100]).replace('\0','a'))},0).labels[0];
        assertFalse(label.contains("\n"));assertTrue(label.length()<90);
    }
}
