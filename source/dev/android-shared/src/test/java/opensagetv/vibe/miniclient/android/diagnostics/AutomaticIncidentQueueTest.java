package opensagetv.vibe.miniclient.android.diagnostics;
import org.junit.Test;
import java.io.*;
import java.nio.file.*;
import java.util.*;
import static org.junit.Assert.*;

public class AutomaticIncidentQueueTest {
    @Test public void eventClassificationDoesNotTreatNormalActionsAsFailures() {
        assertEquals("push-stall",AutomaticIncidentQueue.reason("push-stall-incident"));
        assertEquals("playback-timeout",AutomaticIncidentQueue.reason("playback-seek_timeout"));
        assertEquals("playback-fatal",AutomaticIncidentQueue.reason("playback-fatal_error"));
        assertEquals("playback-error",AutomaticIncidentQueue.reason("playback-player_error_1"));
        assertEquals("test",AutomaticIncidentQueue.reason("diagnostic-automatic-test"));
        for(String normal:new String[]{"periodic","playback-stop","clean-exit","playback-first_video_frame","manual",
                "playback-server_push_stale_duration_timeout_relaxed",
                "playback-growing_pull_stale_duration_timeout_relaxed",null})
            assertEquals("",AutomaticIncidentQueue.reason(normal));
    }
    @Test public void actualTimeoutRemainsAnIncidentDespiteRelaxedStartupPolicy() {
        assertEquals("playback-timeout",AutomaticIncidentQueue.reason("playback-server_push_timeout"));
        assertEquals("playback-timeout",AutomaticIncidentQueue.reason("playback-growing_pull_timeout"));
    }
    private static void cleanup(Path root)throws Exception {
        try(java.util.stream.Stream<Path> paths=Files.walk(root)) {
            for(Path path:(Iterable<Path>)paths.sorted(Comparator.reverseOrder())::iterator)Files.delete(path);
        }
    }
    @Test public void durableDestinationBoundRecordKeepsBytesUntilReceipt()throws Exception {
        Path temp=Files.createTempDirectory("vibe-outbox-test-");
        try {
            File source=temp.resolve("bundle.zip").toFile();Files.write(source.toPath(),new byte[]{1,2,3});
            File directory=temp.resolve("outbox").toFile();AutomaticIncidentQueue queue=new AutomaticIncidentQueue(directory);
            AutomaticIncidentQueue.Record saved=queue.add("192.168.10.175",8272,"push-stall",source);
            AutomaticIncidentQueue.Record loaded=new AutomaticIncidentQueue(directory).records().get(0);
            assertEquals(saved.id,loaded.id);assertEquals("192.168.10.175",loaded.server);assertEquals(8272,loaded.port);
            assertEquals(saved.sha256,AutomaticIncidentQueue.sha256(loaded.file));assertTrue(source.isFile());
            queue.received(loaded);assertTrue(queue.records().isEmpty());assertTrue(source.isFile());
        }finally{cleanup(temp);}
    }
    @Test public void recordCountRetentionAndOrphanCleanupAreOwnedAndBounded()throws Exception {
        Path temp=Files.createTempDirectory("vibe-outbox-retention-");
        try {
            File source=temp.resolve("bundle.zip").toFile();Files.write(source.toPath(),new byte[]{1});
            File directory=temp.resolve("outbox").toFile();AutomaticIncidentQueue queue=new AutomaticIncidentQueue(directory);
            Files.write(new File(directory,"keep-user-work.txt").toPath(),new byte[]{2});
            Files.write(new File(directory,"auto-00000000000000000000000000000000.zip").toPath(),new byte[]{3});
            for(int i=0;i<12;i++)queue.add("192.168.10.175",8272,"test",source);
            assertEquals(8,queue.records().size());assertTrue(new File(directory,"keep-user-work.txt").isFile());
            assertFalse(new File(directory,"auto-00000000000000000000000000000000.zip").exists());
        }finally{cleanup(temp);}
    }
    @Test public void invalidMetadataAndOutsideSymlinksAreRejected()throws Exception {
        Path temp=Files.createTempDirectory("vibe-outbox-validation-");
        try {
            File source=temp.resolve("bundle.zip").toFile();Files.write(source.toPath(),new byte[]{1});
            AutomaticIncidentQueue queue=new AutomaticIncidentQueue(temp.resolve("outbox").toFile());
            try{queue.add("192.168.10.175",8272,"../bad",source);fail();}catch(IOException expected){}
            AutomaticIncidentQueue.Record saved=queue.add("192.168.10.175",8272,"test",source);
            Files.delete(saved.file.toPath());Files.createSymbolicLink(saved.file.toPath(),source.toPath());
            try{queue.records();fail();}catch(IOException expected){}
            Files.delete(saved.file.toPath());
        }finally{cleanup(temp);}
    }
    @Test public void byteRetentionDoesNotExceedThirtyTwoMiB()throws Exception {
        Path temp=Files.createTempDirectory("vibe-outbox-bytes-");
        try {
            File source=temp.resolve("bundle.zip").toFile();
            try(RandomAccessFile file=new RandomAccessFile(source,"rw")){file.setLength(AutomaticIncidentQueue.MAX_REPORT_BYTES);}
            AutomaticIncidentQueue queue=new AutomaticIncidentQueue(temp.resolve("outbox").toFile());
            for(int i=0;i<5;i++)queue.add("192.168.10.175",8272,"test",source);
            long bytes=0;for(AutomaticIncidentQueue.Record record:queue.records())bytes+=record.file.length();
            assertEquals(4,queue.records().size());assertTrue(bytes<=AutomaticIncidentQueue.MAX_BYTES);
        }finally{cleanup(temp);}
    }
}
