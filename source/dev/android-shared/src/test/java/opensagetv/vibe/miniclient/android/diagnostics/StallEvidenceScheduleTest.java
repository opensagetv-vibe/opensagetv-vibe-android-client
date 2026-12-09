package opensagetv.vibe.miniclient.android.diagnostics;

import org.junit.Test;
import static org.junit.Assert.*;

public class StallEvidenceScheduleTest
{
    @Test public void boundedMilestonesAndOneRecoveryOnly()
    {
        StallEvidenceSchedule plan = new StallEvidenceSchedule();
        assertTrue(plan.take(0,false)); assertFalse(plan.take(250,false));
        assertTrue(plan.take(1500,false)); assertFalse(plan.take(1750,false));
        assertTrue(plan.take(4000,false)); assertTrue(plan.take(8000,false));
        assertTrue(plan.take(16000,false)); assertFalse(plan.take(20000,false));
        assertTrue(plan.take(22000,true)); assertFalse(plan.take(23000,true));
        assertFalse(plan.take(24000,false));
    }
    @Test public void delayedMainThreadDoesNotBurstMissedSamples()
    {
        StallEvidenceSchedule plan = new StallEvidenceSchedule();
        assertTrue(plan.take(17000,false));
        assertFalse(plan.take(17001,false)); assertFalse(plan.take(17002,false));
        assertTrue(plan.take(18000,true)); assertFalse(plan.take(19000,true));
    }
    @Test public void recoveryBeforeSecondMilestoneStopsStallSampling()
    {
        StallEvidenceSchedule plan = new StallEvidenceSchedule();
        assertTrue(plan.take(0,false)); assertTrue(plan.take(1000,true));
        assertFalse(plan.take(1500,false)); assertFalse(plan.take(2000,true));
    }
}
