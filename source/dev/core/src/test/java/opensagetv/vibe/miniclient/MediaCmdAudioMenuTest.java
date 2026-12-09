package opensagetv.vibe.miniclient;

import org.junit.Test;
import static org.junit.Assert.*;
import static org.mockito.Mockito.*;

public class MediaCmdAudioMenuTest {
    @Test public void menuRequestUsesStockCommandAndDoesNotLocallySelectOrSeek() throws Exception {
        MiniClient client=mock(MiniClient.class);
        MiniClientConnection connection=mock(MiniClientConnection.class);
        when(client.getCurrentConnection()).thenReturn(connection);
        MiniPlayerPlugin player=mock(MiniPlayerPlugin.class);
        MediaCmd cmd=new MediaCmd(client);
        field(cmd,"playa",player);field(cmd,"pushMode",true);
        field(cmd,"lastOpenUrl","push:[bf=aud;tag=101;][bf=aud;tag=102;]");
        field(cmd,"dvdLastAudioStreamPosition",0x10100);
        assertTrue(cmd.requestServerAudioTrack(player,1,2));
        verify(connection).postSageCommandEvent(SageCommand.DVD_AUDIO_CHANGE.getEventCode());
        verifyNoInteractions(player);
        assertFalse(cmd.requestServerAudioTrack(player,0,2)); // outstanding
        byte[] audio=new byte[8];MediaCmd.writeInt(0,audio,0);MediaCmd.writeInt(0x10200,audio,4);
        cmd.ExecuteMediaCommand(MediaCmd.MEDIACMD_DVD_STREAMS,8,audio,new byte[16]);
        verify(player).setServerAudioTrack(1);
        assertTrue(cmd.requestServerAudioTrack(player,1,2)); // acknowledged no-op
        verify(connection,times(1)).postSageCommandEvent(SageCommand.DVD_AUDIO_CHANGE.getEventCode());
    }
    @Test public void staleUnknownAndDvdRequestsDoNotSendCommands() throws Exception {
        MiniClient client=mock(MiniClient.class);
        MiniClientConnection connection=mock(MiniClientConnection.class);
        when(client.getCurrentConnection()).thenReturn(connection);
        MiniPlayerPlugin player=mock(MiniPlayerPlugin.class);
        MediaCmd cmd=new MediaCmd(client);field(cmd,"playa",player);field(cmd,"pushMode",true);
        assertFalse(cmd.requestServerAudioTrack(player,1,2));
        field(cmd,"dvdLastAudioStreamPosition",0);field(cmd,"dvdSessionPending",true);
        assertFalse(cmd.requestServerAudioTrack(player,1,2));
        field(cmd,"dvdSessionPending",false);
        assertFalse(cmd.requestServerAudioTrack(mock(MiniPlayerPlugin.class),1,2));
        when(client.getCurrentConnection()).thenReturn(mock(MiniClientConnection.class));
        assertFalse(cmd.requestServerAudioTrack(player,1,2));
        verifyNoInteractions(connection);
    }
    @Test public void pullWithoutInitialSelectorStartsOneAcknowledgedStockCycle()throws Exception {
        MiniClient client=mock(MiniClient.class);MiniClientConnection connection=mock(MiniClientConnection.class);
        when(client.getCurrentConnection()).thenReturn(connection);
        MiniPlayerPlugin player=mock(MiniPlayerPlugin.class);MediaCmd cmd=new MediaCmd(client);
        field(cmd,"playa",player);field(cmd,"pushMode",false);
        assertTrue(cmd.requestServerAudioTrack(player,1,2));
        verify(connection,times(1)).postSageCommandEvent(SageCommand.DVD_AUDIO_CHANGE.getEventCode());
        verifyNoInteractions(player);
        byte[] audio=new byte[8];MediaCmd.writeInt(0,audio,0);MediaCmd.writeInt(1,audio,4);
        cmd.ExecuteMediaCommand(MediaCmd.MEDIACMD_DVD_STREAMS,8,audio,new byte[16]);
        verify(player).setServerAudioTrack(1);
        verify(connection,times(1)).postSageCommandEvent(SageCommand.DVD_AUDIO_CHANGE.getEventCode());
    }
    private static void field(Object object,String name,Object value)throws Exception {
        java.lang.reflect.Field f=MediaCmd.class.getDeclaredField(name);f.setAccessible(true);f.set(object,value);
    }
}
