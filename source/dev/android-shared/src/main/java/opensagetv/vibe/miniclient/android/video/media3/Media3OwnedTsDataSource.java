package opensagetv.vibe.miniclient.android.video.media3;

import android.net.Uri;
import androidx.media3.datasource.DataSource;
import androidx.media3.datasource.DataSpec;
import androidx.media3.datasource.TransferListener;
import opensagetv.vibe.miniclient.android.video.OwnedTsInputStream;
import java.io.IOException;
import java.util.*;

/** Route only the explicitly negotiated native URI; ordinary HLS/HTTP and the
 * surrounding caption/network counters retain their original datasource. */
final class Media3OwnedTsDataSource implements DataSource {
    private final DataSource delegate;
    private final java.util.function.Consumer<String> observer;
    private final List<TransferListener> listeners=new ArrayList<>();
    private volatile OwnedTsInputStream owned;
    private DataSpec spec;private boolean started;private long remaining;
    Media3OwnedTsDataSource(DataSource delegate,java.util.function.Consumer<String> observer){this.delegate=delegate;this.observer=observer;}
    public long open(DataSpec spec)throws IOException{
        if(!OwnedTsInputStream.applies(spec.uri.toString()))return delegate.open(spec);
        this.spec=spec;remaining=spec.length;
        for(TransferListener l:listeners)l.onTransferInitializing(this,spec,true);
        owned=new OwnedTsInputStream(spec.uri.toString(),spec.position);owned.observeTransport(observer);owned.open();started=true;
        for(TransferListener l:listeners)l.onTransferStart(this,spec,true);
        return spec.length;
    }
    public int read(byte[] bytes,int offset,int length)throws IOException{
        OwnedTsInputStream input=owned;if(input==null)return delegate.read(bytes,offset,length);
        if(length==0)return 0;if(remaining==0)return -1;
        int n=input.read(bytes,offset,remaining<0?length:(int)Math.min(length,remaining));
        if(n>0){if(remaining>=0)remaining-=n;for(TransferListener l:listeners)l.onBytesTransferred(this,spec,true,n);}
        return n;
    }
    public Uri getUri(){return spec==null?delegate.getUri():spec.uri;}
    public Map<String,List<String>> getResponseHeaders(){return spec==null?delegate.getResponseHeaders():Collections.emptyMap();}
    public void addTransferListener(TransferListener l){listeners.add(l);delegate.addTransferListener(l);}
    public void close()throws IOException{
        OwnedTsInputStream input=owned;owned=null;if(input!=null)input.close();
        try{if(started)for(TransferListener l:listeners)l.onTransferEnd(this,spec,true);}
        finally{started=false;spec=null;remaining=-1;delegate.close();}
    }
}
