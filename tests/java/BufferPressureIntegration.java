package opensagetv.vibe.miniclient.android.video;

import org.opensagetv.vibe.ffmpeg.BufferAdaptiveController;

/** Compiled against both repositories' real pure policies, never packaged. */
public final class BufferPressureIntegration {
    private static void eq(int expected,int actual){if(expected!=actual)throw new AssertionError(expected+" != "+actual);}
    private static boolean event(BufferPressureWindow window){window.observe(true,true);window.observe(false,true);return window.report(true);}
    public static void main(String[] args){
        BufferPressureWindow w=new BufferPressureWindow();
        BufferAdaptiveController p=new BufferAdaptiveController(250,4000,true);
        eq(0,p.observe(0,1,800,event(w),true,true,1000));
        eq(0,p.observe(3000,2,1300,w.report(true),true,true,1000));
        eq(0,p.observe(6000,3,900,event(w),true,true,1000));
        eq(0,p.observe(9000,4,1400,w.report(true),true,true,1000));
        eq(750,p.observe(12000,5,950,event(w),true,true,1000));
        eq(0,p.observe(15000,6,1500,w.report(true),true,true,750));
        // Startup/Pause/Seek clear an unreported edge; no stale event crosses
        // an owner epoch, and a repeated report cannot spend another action.
        w.observe(true,true);eq(0,p.observe(18000,7,0,w.report(false),false,true,750));
        if(w.report(true))throw new AssertionError("Ineligible pressure survived");
        eq(0,p.observe(18000,7,0,true,true,true,750));
        p.epoch();w.reset();
        for(int i=0;i<8;i++)eq(0,p.observe(21000+i*3000,8+i,12000,w.report(true),true,true,750));
        p=new BufferAdaptiveController(250,4000,true);w=new BufferPressureWindow();
        eq(0,p.observe(0,1,1000,event(w),true,true,1000));
        for(int i=1;i<8;i++)eq(0,p.observe(i*3000,i+1,1000,w.report(true),true,true,1000));
        System.out.println("PASS real Android report window + shared MIM policy: recurrent short events, once-only edges, healthy/quiet reset, duplicate and ineligible epochs");
    }
}
