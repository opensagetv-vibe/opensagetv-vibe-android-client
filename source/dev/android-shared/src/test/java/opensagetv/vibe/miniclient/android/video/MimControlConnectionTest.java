package opensagetv.vibe.miniclient.android.video;
import org.junit.Test;
import static org.junit.Assert.*;
import java.net.ServerSocket;
import java.net.Socket;
import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.concurrent.FutureTask;
import java.util.concurrent.TimeUnit;

public class MimControlConnectionTest {
    @Test public void getAndPostConsumeTheBoundedControlReply() throws Exception {
        for(String method : new String[]{"GET", "POST"}) {
            try(ServerSocket server = new ServerSocket(0)) {
                FutureTask<String> task = new FutureTask<>(() -> {
                    try(Socket socket=server.accept()) {
                        socket.setSoTimeout(2000);
                        BufferedReader reader = new BufferedReader(new InputStreamReader(socket.getInputStream(), StandardCharsets.US_ASCII));
                        StringBuilder headers = new StringBuilder(); String line;
                        while((line=reader.readLine())!=null&&!line.isEmpty())headers.append(line).append('\n');
                        socket.getOutputStream().write("HTTP/1.1 200 OK\r\nContent-Length: 2\r\nConnection: close\r\n\r\n{}".getBytes(StandardCharsets.US_ASCII));
                        socket.getOutputStream().flush();
                        return headers.toString().toLowerCase(java.util.Locale.US);
                    }
                });
                Thread thread=new Thread(task,"mim-control-test");thread.setDaemon(true);thread.start();
                MimDirectSessionClient.Response response=MimDirectSessionClient.request(method,"http://127.0.0.1:"+server.getLocalPort(),"/probe",1000,2000);
                assertEquals(200,response.status);assertEquals("{}",response.body);
                String headers=task.get(3,TimeUnit.SECONDS);
                assertTrue(headers.contains("accept: application/json"));
                if("POST".equals(method))assertTrue(headers.contains("content-length: 0"));
            }
        }
    }
}
