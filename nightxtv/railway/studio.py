import os, json, time, secrets, shutil, subprocess, threading, tempfile
from collections import deque
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit,parse_qs

data=Path(os.getenv('DATA_DIR','/data'))
live=Path(os.getenv('LIVE_DIR','/tmp/live'))
for folder in (live,data): folder.mkdir(parents=True,exist_ok=True)
password=os.environ.pop('NIGHTX_ADMIN_PASSWORD','').encode()
db=data/'nightx.json'
items=json.loads(db.read_text()) if db.exists() else []
base=dict(id='base',name='Zihin Molası • 6 bölüm',ad=False)
lock=threading.RLock()
wake=threading.Event()
now='base'
target=None
resume=None
busy=''
notice=''
failures=deque()
def save():
    tmp=db.with_suffix('.new')
    tmp.write_text(json.dumps(items))
    tmp.replace(db)
def parts(folder):
    lines=(folder/'index.m3u8').read_text().splitlines()
    return [(float(line[8:].rstrip(',')),folder/lines[i+1]) for i,line in enumerate(lines) if line.startswith('#EXTINF:')]
def convert(src,dst,default=False):
    args=['ffmpeg','-nostdin','-v','error','-protocol_whitelist','file','-f','mov','-i',str(src)]
    if not default and shutil.disk_usage(dst).free < 64*1024**2:raise ValueError()
    if not default: args[1:1]=["-threads","1"]
    if default: args+=['-c','copy']
    else:
        probe=subprocess.check_output(['ffprobe','-v','error','-protocol_whitelist','file','-f','mov','-show_streams','-of','json',str(src)],timeout=20)
        streams=json.loads(probe)['streams']
        v=next(x for x in streams if x['codec_type']=='video')
        duration=float(v.get("duration",0))
        if v["width"]*v["height"]>4096*2160 or not 0<duration<=3600:raise ValueError()
        if shutil.disk_usage(dst).free < duration*250000+32*1024**2:raise ValueError()
        args+=['-i','logo.png']
        audio='0:a:0'
        if not any(x['codec_type']=='audio' for x in streams):
            args+=['-f','lavfi','-i','anullsrc=r=48000:cl=mono']
            audio='2:a'
        args+=['-filter_complex_threads','1','-filter_complex','[0:v:0]fps=25,scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1[v];[1:v]scale=220:34[l];[v][l]overlay=42:30[out]',
               '-map','[out]','-map',audio,'-af','apad','-shortest','-c:v','libx264','-threads','1','-preset','veryfast','-pix_fmt','yuv420p','-g','100','-sc_threshold','0','-crf','24','-maxrate','1600k','-bufsize','3200k','-c:a','aac','-ac','1','-ar','48000','-b:a','80k']
    subprocess.run(args+['-f','hls','-hls_time','4','-hls_list_size','0',str(dst/'index.m3u8')],check=True,timeout=7200)
    pieces=parts(dst)
    if not pieces or any(d<0 or d>4.49 for d,p in pieces):raise ValueError()
    return sum(d for d,p in pieces)
def find(key):
    return next((x for x in [base]+items if x['id']==key),None)
def following(key):
    ids=['base']+[x['id'] for x in items if not x['ad']]
    return ids[(ids.index(key)+1)%len(ids)] if key in ids else 'base'
def broadcast():
    global now,target,resume
    fallback=Path(tempfile.mkdtemp())
    convert('channel.mp4',fallback,True)
    window=deque()
    seq=int(time.time())
    disc=0
    pos=0
    while True:
        with lock:
            if target=="resume":
                (now,pos),resume=resume,None
                clips=parts(fallback if now=="base" else data/now)
                target=None
            elif target:
                if find(target)['ad']:
                    if not resume:resume=(now,pos)
                else:resume=None
                now,pos=target,0
                target=None
            if pos==0:clips=parts(fallback if now=='base' else data/now)
            if pos>=len(clips):
                wake.set()
                if resume: (now,pos),resume=resume,None
                else:now,pos=following(now),0
                clips=parts(fallback if now=='base' else data/now)
                if pos>=len(clips):now,pos=following(now),0;continue
            duration,src=clips[pos]
            filename=f'tv{seq}.ts'
            shutil.copyfile(src,live/filename)
            window.append((seq,filename,duration,pos==0 or wake.is_set()))
            wake.clear()
            if len(window)>12:(live/window.popleft()[1]).unlink(missing_ok=True)
            active=list(window)[-6:]
            text=f'#EXTM3U\n#EXT-X-VERSION:3\n#EXT-X-TARGETDURATION:4\n#EXT-X-MEDIA-SEQUENCE:{active[0][0]}\n#EXT-X-DISCONTINUITY-SEQUENCE:{disc}\n'
            for _,file,d,cut in active:
                if cut:text+='#EXT-X-DISCONTINUITY\n'
                text+=f'#EXTINF:{d:.4f},\n{file}\n'
            if len(active)==6 and active[0][3]:disc+=1
            tmp=live/'index.tmp'
            tmp.write_text(text)
            tmp.replace(live/'stream.m3u8')
            seq+=1
            pos+=1
        wake.wait(duration)

def upload(handler,name,ad,size):
    global busy,notice
    key=secrets.token_hex(12)
    with tempfile.TemporaryDirectory(dir=data) as t:
        folder=Path(t)
        src=folder/'source.mp4'
        with src.open('wb') as f:
            while size:
                chunk=handler.rfile.read(min(size,262144))
                if not chunk:raise ValueError()
                f.write(chunk)
                size-=len(chunk)
        busy='Hazırlanıyor • '+name
        seconds=convert(src,folder)
        src.unlink()
        folder.rename(data/key)
        with lock:
            items.append(dict(id=key,name=name,ad=ad,seconds=round(seconds)))
            save()
            notice='Eklendi • '+name

class API(BaseHTTPRequestHandler):
    def log_message(self,*a):pass
    def reply(self,status=200,**obj):
        body=json.dumps(obj).encode()
        self.send_response(status)
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)
    def do_POST(self):
        global busy,target,notice
        self.connection.settimeout(90)
        url=urlsplit(self.path)
        q=dict((k,v[0]) for k,v in parse_qs(url.query).items())
        op=url.path.split('/')[-1]
        key=q.get('id')
        with lock:
            if len(password.decode())<16:return self.reply(503,error='Railway’de NIGHTX_ADMIN_PASSWORD ayarla. En az 16 karakter kullan.')
            while failures and failures[0]<time.time()-60:failures.popleft()
            if len(failures)>=12:return self.reply(429,error='Bir dakika bekle.')
            if not secrets.compare_digest(self.headers.get('Authorization','').encode(),b'Bearer '+password.hex().encode()):
                failures.append(time.time())
                return self.reply(401,error='Şifre yanlış.')
            if op=='state':return self.reply(items=[base]+items,now=now,busy=busy,notice=notice,volume=os.getenv('RAILWAY_VOLUME_MOUNT_PATH')==str(data),free=shutil.disk_usage(data).free//1048576)
            x=find(key)
            if op=='upload':
                if busy:return self.reply(409,error='Diğer yükleme devam ediyor.')
                size=int(self.headers.get('Content-Length') or 0)
                if not 0<size<=256*1024**2 or shutil.disk_usage(data).free<size+64*1024**2:return self.reply(400,error='Dosya sınırı veya boş alan yetersiz.')
                name=q.get('name','Video')[:95]
                busy='Yükleniyor • '+name
                notice=''
            elif op=='stop' and resume:
                target="resume"
                wake.set()
            elif op=='play' and x:
                target=key
                wake.set()
            elif op=='next':
                target=following(resume[0] if resume else now)
                wake.set()
            elif x and x!=base and op in ('up','down','delete'):
                if op=='delete':
                    if key in (now,target,resume and resume[0]):return self.reply(409,error='Önce başka programa geç.')
                    items.remove(x)
                    save()
                    shutil.rmtree(data/key,ignore_errors=True)
                else:
                    group=[z for z in items if z['ad']==x['ad']]
                    i=group.index(x)+(1 if op=='down' else -1)
                    if 0<=i<len(group):
                        a,b=items.index(x),items.index(group[i])
                        items[a],items[b]=items[b],items[a]
                        save()
            else:return self.reply(400,error='İşlem artık geçerli değil.')
        if op=='upload':
            try:upload(self,name,q.get('ad')=='1',size)
            except Exception:
                notice='Yükleme başarısız. MP4 dosyasını ve boş alanı kontrol et.'
                return self.reply(400,error=notice)
            finally:busy=''
        self.reply()
if __name__=='__main__':
    server=ThreadingHTTPServer(('127.0.0.1',9090),API)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    broadcast()
