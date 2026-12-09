/* Read-only incident diagnostics. No socket reads/writes, option changes or close.
 * Linux TCP_INFO fields are append-only; absent tail fields stay unavailable.
 */
#include <sys/socket.h>
#include <sys/ioctl.h>
#include <netinet/in.h>
#include <netinet/tcp.h>
#include <linux/sockios.h>
#include <stdint.h>
#include <stddef.h>
#include <string.h>
#include <errno.h>
#ifndef VIBE_SOCKET_PROBE_TEST
#include <jni.h>
#endif

#define PROBE_FIELDS 35
static int64_t field(const unsigned char *data, size_t length, size_t offset, size_t size) {
    uint64_t value=0;
    if(offset>length || size>length-offset)return -1;
    memcpy(&value,data+offset,size);
    return (int64_t)value;
}
#ifdef VIBE_SOCKET_PROBE_TEST
int64_t vibe_socket_probe_test_field(const unsigned char *data, size_t length, size_t offset, size_t size) {
    return field(data,length,offset,size);
}
#endif

void vibe_socket_probe_read(int fd, int64_t out[PROBE_FIELDS]) {
    unsigned char info[256]={0};socklen_t length=sizeof(info);
    for(size_t i=0;i<PROBE_FIELDS;i++)out[i]=-1;
    out[0]=0;
    if(getsockopt(fd,IPPROTO_TCP,TCP_INFO,info,&length)!=0)out[0]=errno;
    else {
        const size_t offsets[]={0,2,3,4,8,24,28,32,36,44,52,56,68,72,80,88,96,100,
                                120,128,136,140,144,148,200,208,216,220};
        const size_t sizes[]={1,1,1,1,4,4,4,4,4,4,4,4,4,4,4,4,4,4,
                              8,8,4,4,4,4,8,8,4,4};
        for(size_t i=0;i<28;i++)out[i+1]=field(info,length,offsets[i],sizes[i]);
        out[34]=length;
    }
    int value=0;
    if(ioctl(fd,FIONREAD,&value)==0)out[29]=value;
    if(ioctl(fd,SIOCOUTQ,&value)==0)out[30]=value;
    socklen_t size=sizeof(value);
    if(getsockopt(fd,SOL_SOCKET,SO_RCVBUF,&value,&size)==0)out[31]=value;
    size=sizeof(value);
    if(getsockopt(fd,SOL_SOCKET,SO_SNDBUF,&value,&size)==0)out[32]=value;
    size=sizeof(value);
    if(getsockopt(fd,IPPROTO_TCP,TCP_NODELAY,&value,&size)==0)out[33]=value;
}

#ifndef VIBE_SOCKET_PROBE_TEST
JNIEXPORT jlongArray JNICALL
Java_opensagetv_vibe_miniclient_android_diagnostics_TcpProbeSnapshot_nativeRead(
        JNIEnv *env,jclass type,jint fd) {
    (void)type;int64_t values[PROBE_FIELDS];jlong converted[PROBE_FIELDS];
    vibe_socket_probe_read(fd,values);
    for(size_t i=0;i<PROBE_FIELDS;i++)converted[i]=(jlong)values[i];
    jlongArray result=(*env)->NewLongArray(env,PROBE_FIELDS);
    if(result)(*env)->SetLongArrayRegion(env,result,0,PROBE_FIELDS,converted);
    return result;
}
#endif
