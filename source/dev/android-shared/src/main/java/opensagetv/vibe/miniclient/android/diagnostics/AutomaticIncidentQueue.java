package opensagetv.vibe.miniclient.android.diagnostics;

import java.io.*;
import java.security.MessageDigest;
import java.util.*;

/** Private bounded durable outbox. Never reads a player, changes settings or follows a server switch. */
public final class AutomaticIncidentQueue {
    static final int MAX_REPORTS=8;
    static final long MAX_BYTES=32L*1024*1024, MAX_REPORT_BYTES=8L*1024*1024;
    private final File directory;
    public static final class Record {
        public final String server,reason,id,sha256;
        public final int port;
        public final File file;
        final File metadata;
        Record(String server,int port,String reason,String id,String sha256,File file,File metadata) {
            this.server=server;this.port=port;this.reason=reason;this.id=id;
            this.sha256=sha256;this.file=file;this.metadata=metadata;
        }
    }
    public AutomaticIncidentQueue(File directory) throws IOException {
        if(!directory.isDirectory() && !directory.mkdirs())throw new IOException("Incident outbox unavailable");
        this.directory=directory.getCanonicalFile();
    }
    public static String reason(String event) {
        if(event==null)return "";
        if("diagnostic-automatic-test".equals(event))return "test";
        if("push-stall-incident".equals(event))return "push-stall";
        if(!event.startsWith("playback-"))return "";
        String lower=event.toLowerCase(Locale.ROOT);
        // These startup observations disable an inapplicable finite-duration
        // detector. They announce a policy, not an expired timeout.
        if("playback-server_push_stale_duration_timeout_relaxed".equals(lower)
                ||"playback-growing_pull_stale_duration_timeout_relaxed".equals(lower))return "";
        if(lower.contains("fatal"))return "playback-fatal";
        if(lower.contains("timeout"))return "playback-timeout";
        return lower.contains("error")?"playback-error":"";
    }
    public static boolean validReason(String reason) {
        return "test".equals(reason)||"push-stall".equals(reason)||"playback-error".equals(reason)
                ||"playback-timeout".equals(reason)||"playback-fatal".equals(reason);
    }
    private File child(String name) throws IOException {
        File result=new File(directory,name);
        if(!result.getCanonicalFile().getParentFile().equals(directory))throw new IOException("Incident path changed");
        return result;
    }
    public synchronized Record add(String server,int port,String reason,File bundle) throws Exception {
        if(server==null||server.isEmpty()||server.length()>253||server.contains("\n")||server.contains("\r")
                ||port<1024||port>65535||!validReason(reason)||bundle.length()<=0||bundle.length()>MAX_REPORT_BYTES)
            throw new IOException("Invalid incident outbox input");
        String id=UUID.randomUUID().toString().replace("-","");
        trim();
        File pending=child("auto-"+id+".tmp"),zip=child("auto-"+id+".zip"),meta=child("auto-"+id+".properties");
        try(InputStream in=new FileInputStream(bundle);FileOutputStream out=new FileOutputStream(pending)) {
            byte[] bytes=new byte[16384];int count;long total=0;
            while((count=in.read(bytes))!=-1){total+=count;if(total>MAX_REPORT_BYTES)throw new IOException("Incident too large");out.write(bytes,0,count);}
            out.getFD().sync();
        }
        if(!pending.renameTo(zip))throw new IOException("Incident ZIP commit failed");
        String sha=sha256(zip);
        Properties values=new Properties();values.setProperty("server",server);values.setProperty("port",Integer.toString(port));
        values.setProperty("reason",reason);values.setProperty("sha256",sha);
        try(FileOutputStream out=new FileOutputStream(pending)){values.store(out,"Private incident destination; never included in support ZIP");out.getFD().sync();}
        if(!pending.renameTo(meta))throw new IOException("Incident metadata commit failed");
        trim();return new Record(server,port,reason,id,sha,zip,meta);
    }
    public synchronized List<Record> records() throws IOException {
        File[] files=directory.listFiles();if(files==null)throw new IOException("Incident outbox unreadable");
        Arrays.sort(files,new Comparator<File>(){public int compare(File a,File b){return Long.compare(a.lastModified(),b.lastModified());}});
        List<Record> result=new ArrayList<>();
        for(File candidate:files) {
            String name=candidate.getName();if(!name.matches("auto-[0-9a-f]{32}\\.properties"))continue;
            File meta=child(name);if(meta.length()>4096)throw new IOException("Incident metadata oversized");
            Properties p=new Properties();try(InputStream in=new FileInputStream(meta)){p.load(in);}
            String id=name.substring(5,37),sha=p.getProperty("sha256","");File zip=child("auto-"+id+".zip");
            int port;try{port=Integer.parseInt(p.getProperty("port","0"));}catch(NumberFormatException bad){throw new IOException("Incident port invalid");}
            String server=p.getProperty("server",""),reason=p.getProperty("reason","");
            if(!validReason(reason)||server.isEmpty()||port<1024||port>65535||!sha.matches("[0-9a-f]{64}")
                    ||!zip.isFile()||zip.length()<=0||zip.length()>MAX_REPORT_BYTES)throw new IOException("Incident record invalid");
            result.add(new Record(server,port,reason,id,sha,zip,meta));
        }
        return result;
    }
    public synchronized void received(Record record) throws IOException {
        if(!child(record.file.getName()).equals(record.file)||!child(record.metadata.getName()).equals(record.metadata))
            throw new IOException("Incident ownership changed");
        if(record.metadata.exists()&&!record.metadata.delete())throw new IOException("Incident receipt cleanup failed");
        if(record.file.exists()&&!record.file.delete())throw new IOException("Incident ZIP cleanup failed");
    }
    private void trim() throws IOException {
        List<Record> records=records();long bytes=0;for(Record record:records)bytes+=record.file.length();
        while(records.size()>MAX_REPORTS||bytes>MAX_BYTES){Record oldest=records.remove(0);bytes-=oldest.file.length();received(oldest);}
        Set<String> live=new HashSet<>();for(Record record:records)live.add(record.file.getName());
        File[] files=directory.listFiles();if(files!=null)for(File file:files)
            if(file.getName().matches("auto-[0-9a-f]{32}\\.(?:zip|tmp)")&&!live.contains(file.getName())) {
                File owned=child(file.getName());if(!owned.delete())throw new IOException("Incident orphan cleanup failed");
            }
    }
    public static String sha256(File file) throws Exception {
        MessageDigest digest=MessageDigest.getInstance("SHA-256");
        try(InputStream in=new FileInputStream(file)){byte[] buffer=new byte[16384];int n;while((n=in.read(buffer))!=-1)digest.update(buffer,0,n);}
        StringBuilder out=new StringBuilder();for(byte b:digest.digest())out.append(String.format(Locale.ROOT,"%02x",b&255));return out.toString();
    }
}
