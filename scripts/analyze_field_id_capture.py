"""Fixed-region original-field IDs from the commissioned Non-Pro fixture.

No adaptive crop, scaling, interpolation or frame-rate conversion. HDMI owner,
native60fps control and runtime cadence require independent verification.
"""
import argparse
import hashlib
import json
from pathlib import Path
import statistics
import subprocess

ROOT=Path(__file__).resolve().parents[1]
WORKSPACE=ROOT.parents[1] if ROOT.parent.name=='projects' else ROOT.parent
PRESETS={'720':(1010,40,135,40,[135,24,1010,672]),
         '1080':(1514,60,202,60,[202,35,1515,1008]),
         # Authored720x576 square-pixel PAL fixture: narrower than720x480.
         # Measured HDMI boundaries, never fitted to the expected ID result.
         '720-pal':(842,40,219,40,[219,24,842,672])}


def field_id_metrics(raw,width,height):
    size=width*height
    if width<32 or height<36 or not raw or len(raw)%size:
        raise ValueError('Complete authored grayscale ID-band frames required')
    ids=[];levels=[];contrasts=[]
    for offset in range(0,len(raw),size):
        frame=raw[offset:offset+size];number=0;column=[]
        for bit in range(8):
            sample_x=int((bit+.5)*width/8)
            value=statistics.median(frame[y*width+sample_x+dx]
                for y in range(8,32,3) for dx in (-2,0,2))
            if value>128:number|=1<<bit
            column.append(value)
            if bit==0:
                samples=[frame[y*width+sample_x] for y in range(6,34)]
                q=statistics.quantiles(samples,n=4);contrasts.append(q[2]-q[0])
        ids.append(number);levels.append(column)
    steps=[(b-a)%256 for a,b in zip(ids[3:-3],ids[4:-2])]
    return dict(frames=len(ids),uniqueIds=len(set(ids)),evenIds=sum(v%2==0 for v in ids),
        oddIds=sum(v%2==1 for v in ids),medianBitZeroVerticalIqr=statistics.median(contrasts),
        transitionHistogram={str(v):steps.count(v) for v in sorted(set(steps))},
        changedFraction=sum(v!=0 for v in steps)/len(steps) if steps else None,
        successiveFieldFraction=steps.count(1)/len(steps) if steps else None,
        fieldIds=ids,firstFrameLevels=levels[0])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('capture',type=Path)
    parser.add_argument('--resolution',choices=tuple(PRESETS),default='720',
        help='Explicit observed Non-Pro fixture preset, not an automatic TV crop')
    parser.add_argument('--ffmpeg',type=Path,default=ROOT.parent/'../workspace/opensagetv-vibe-ffmpeg-mim/output/windows-x64/ffmpeg.real.exe')
    parser.add_argument('--output',type=Path,help='Explicit unique active-evidence report for a different fixed preset')
    args=parser.parse_args();capture=args.capture.resolve();active=(WORKSPACE/'workspace/opensagetv-vibe-android-client/tmp/active').resolve()
    if not capture.is_relative_to(active) or not capture.is_file():parser.error('Owning project active capture required')
    ff=args.ffmpeg.resolve()
    if not ff.is_file():parser.error('Explicit existing FFmpeg engine required')
    width,height,x,y,tv=PRESETS[args.resolution]
    decoded=subprocess.run([str(ff),'-v','error','-i',str(capture),'-map','0:v:0','-vf',
        f'crop={width}:{height}:{x}:{y},format=gray','-fps_mode','passthrough','-f','rawvideo','pipe:1'],
        capture_output=True,check=True,timeout=30)
    result=field_id_metrics(decoded.stdout,width,height)
    if result['frames']<30:raise RuntimeError('Insufficient actual capture frames')
    result.update(capture=str(capture.relative_to(WORKSPACE)),captureSha256=hashlib.sha256(capture.read_bytes()).hexdigest(),
        fixedTvRectangle=tv,fixedIdRegion=[x,y,width,height],
        interpretation='Sampled original-field IDs only. Require matching native60fps control, scoped HDMI receipt and runtime cadence. Frame mode intentionally selects one parity; Field mode needs both original fields. No acoustic-sync/first-photon proof.')
    output=args.output.resolve() if args.output else capture.with_suffix('.ids.json')
    if not output.is_relative_to(active):parser.error('Owning project active report required')
    if args.output and output.exists():parser.error('Explicit output must be unique')
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('fieldIds','firstFrameLevels')},indent=2))
    return 0


if __name__=='__main__':raise SystemExit(main())
