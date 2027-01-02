"""Serve the same rolling HLS window to all viewers without per-viewer encoding."""
import json, math, time, subprocess, os
from pathlib import Path

channels=json.loads(Path('network.json').read_text())
origin=os.getenv('NIGHTX_PUBLIC_ORIGIN','https://nightx.up.railway.app').rstrip('/')
root=Path(os.getenv('LIVE_DIR','/tmp/live'))
def playlist(rows):
    lines=['#EXTM3U']
    for number,(name,title,path) in enumerate(rows,101):
        link=f'{origin}/tv/{number}/stream.m3u8' if path else f'{origin}/stream.m3u8'
        lines.extend([f'#EXTINF:-1 tvg-id="nightx.{number}" tvg-chno="{number}" tvg-logo="{origin}/logo.png" group-title="NIGHTX TV",NIGHTX {name}',link])
    publish(root/"playlist.m3u",'\n'.join(lines)+'\n')

def prepare(cache,number,src):
    folder=cache/'tv'/str(number)
    folder.mkdir(parents=True,exist_ok=True)
    manifest=folder/'source.tmp'
    subprocess.run(['ffmpeg','-nostdin','-y','-loglevel','error','-i',str(Path(src).absolute()),'-map','0:v:0','-map','0:a:0','-c','copy','-f','hls','-hls_time','4','-hls_list_size','0','-hls_segment_filename','part%d.ts',manifest.name],cwd=folder,check=True)
    lines=manifest.read_text().splitlines()
    manifest.unlink()
    parts=[(float(v.split(':')[1].rstrip(',')),lines[i+1]) for i,v in enumerate(lines) if v.startswith('#EXTINF:')]
    assert parts and all(0<d<4.49 and (folder/f).is_file() for d,f in parts)
    return [(d,folder/f) for d,f in parts]

import shutil, tempfile, re
from collections import deque
settings=Path(os.getenv('DATA_DIR','/data'))/'network-settings.json'

def publish(path,text):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(text)
    tmp.replace(path)

def config():
    return json.loads(settings.read_text()) if settings.exists() else {}

def uploaded(key):
    if not re.fullmatch('[0-9a-f]{24}',key):raise ValueError()
    folder=settings.parent/key
    lines=(folder/'index.m3u8').read_text().splitlines()
    clips=[(float(v[8:].rstrip(',')),folder/lines[i+1]) for i,v in enumerate(lines) if v.startswith('#EXTINF:')]
    if not clips or not all(f.parent==folder and f.suffix=='.ts' and 0<d<=4.49 for d,f in clips):raise ValueError()
    return clips

class Feed:
    def __init__(self,n,clips):
        self.folder=root/'tv'/str(n)
        self.folder.mkdir(parents=True,exist_ok=True)
        self.default=self.clips=clips
        self.seq=int(time.time())
        self.cut=self.pos=0
        self.window=deque()
        self.due=time.monotonic()
        self.key=''
    def tick(self,key):
        if key!=self.key:
            self.clips=uploaded(key) if key else self.default
            self.key=key
            self.pos=0
        while len(self.window)<6 or time.monotonic()>=self.due:
            duration,src=self.clips[self.pos]
            dest=self.folder/f'p{self.seq}.ts'
            shutil.copyfile(src,dest)
            self.window.append((self.pos==0,duration,dest.name))
            self.pos=(self.pos+1)%len(self.clips)
            if len(self.window)>6:self.cut+=int(self.window.popleft()[0])
            if len(self.window)==6:self.due=max(self.due,time.monotonic()-1)+duration
            (self.folder/f'p{self.seq-14}.ts').unlink(missing_ok=True)
            self.seq+=1
            out=['#EXTM3U','#EXT-X-VERSION:3','#EXT-X-TARGETDURATION:4',f'#EXT-X-MEDIA-SEQUENCE:{self.seq-len(self.window)}',f'#EXT-X-DISCONTINUITY-SEQUENCE:{self.cut}']
            for cut,d,name in self.window:
                if cut:out.append('#EXT-X-DISCONTINUITY')
                out.extend([f'#EXTINF:{d:.5f},',name])
            publish(self.folder/'stream.m3u8','\n'.join(out)+'\n')

def run(cache):
    feeds={str(n):Feed(n,prepare(cache,n,path)) for n,(_,_,path) in enumerate(channels,101) if path}
    previous=None
    while True:
        cfg=config()
        if previous!=cfg:
            rows=[]
            for n,(name,title,path) in enumerate(channels,101):
                row=cfg.get(str(n),{})
                rows.append([row.get('name',name),row.get('title',title),path])
            playlist(rows)
            publish(root/'network.json',json.dumps([r[:2] for r in rows]))
            previous=cfg
        for key,feed in feeds.items():
            try:feed.tick(cfg.get(key,{}).get('source',''))
            except (OSError,ValueError):feed.tick('')
        time.sleep(.35)

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as cache:run(Path(cache))
