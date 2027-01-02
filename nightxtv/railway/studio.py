import network
import youtube
import remote
from concurrent.futures import ThreadPoolExecutor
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
schedule=data/'youtube.json'
videos=json.loads(schedule.read_text()) if schedule.exists() else []
base=dict(id='base',name='NIGHTX TV • Jenerik',ad=False)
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
def inspect(src,protocol):
    raw=subprocess.check_output(['ffprobe','-v','error','-protocol_whitelist',protocol,'-f','mov','-show_entries','stream=codec_type,width,height,duration','-of','json',str(src)],timeout=30)
    streams=json.loads(raw)['streams']
    v=next(x for x in streams if x['codec_type']=='video')
    seconds=float(v.get('duration',0))
    if v['width']*v['height']>4096*2160 or not 0<seconds<=21600:raise ValueError()
    return dict(seconds=seconds,audio=any(x['codec_type']=='audio' for x in streams))

def convert(src,dst,default=False,media=None,offset=0):
    args=['ffmpeg','-nostdin','-v','error','-protocol_whitelist','file','-f','mov','-i',str(src)]
    if not default and shutil.disk_usage(dst).free < 64*1024**2:raise ValueError()
    if not default: args[1:1]=["-threads","1"]
    if default: args+=['-c','copy']
    else:
        if media:
            args[args.index('file')]='http,tcp'
            idx=args.index('-i')
            args[idx:idx]=['-ss',str(offset)]
            info=media
        else:
            info=inspect(src,'file')
            if info['seconds']>3600 or shutil.disk_usage(dst).free < info['seconds']*250000+32*1024**2:raise ValueError()
        args+=['-i','logo.png']
        audio='0:a:0'
        if not info['audio']:
            args+=['-f','lavfi','-i','anullsrc=r=48000:cl=mono']
            audio='2:a'
        args+=['-filter_complex_threads','1','-filter_complex','[0:v:0]fps=25,scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1[v];[1:v]scale=220:34[l];[v][l]overlay=42:30[out]',
               '-map','[out]','-map',audio,'-af','apad','-shortest','-c:v','libx264','-threads','1','-preset','veryfast','-pix_fmt','yuv420p','-g','100','-sc_threshold','0','-crf','24','-maxrate','1600k','-bufsize','3200k','-c:a','aac','-ac','1','-ar','48000','-b:a','80k']
    if media:
        args[args.index('veryfast')]='ultrafast'
        args+=['-t',str(min(16,media['seconds']-offset))]
    subprocess.run(args+['-f','hls','-hls_time','4','-hls_list_size','0',str(dst/'index.m3u8')],check=True,timeout=60 if media else 7200)
    pieces=parts(dst)
    if not pieces or any(d<0 or d>4.49 for d,p in pieces):raise ValueError()
    return sum(d for d,p in pieces)
def find(key):
    return next((x for x in [base]+items if x['id']==key),None)
bands={'Haber':(8,10),'Bilim':(10,14),'Oyun':(14,18),'Tarih':(18,20)}
cooldown={}
def band():
    hour=time.gmtime(time.time()+10800).tm_hour
    return next((k for k,(a,b) in bands.items() if a<=hour<b),'')
catalog={
    'haber':('Haber','Arşiv • 2 Ocak 2027'),
    'bilim':('Bilim','Apollo 11'),
    'oyun':('Oyun','Gök Adaları 01'),
    'tarih':('Tarih','Çanakkale Cephesi'),
}
library={}
def prepare_catalog():
    marker=data/'nightx-catalog-v1.imported'
    first=not marker.exists()
    for slug,(category,title) in catalog.items():
        key='builtin-'+slug
        if not first and not find(key):continue
        folder=Path(tempfile.mkdtemp())
        seconds=convert(Path('catalog')/(slug+'.mp4'),folder,True)
        library[key]=folder
        if not find(key):
            items.append(dict(id=key,name=title,ad=False,band=category,title=title,seconds=round(seconds)))
    if first:
        try:
            save()
            marker.touch()
        except OSError:print('Katalog geçici olarak yüklendi.')
def lineup():
    ready=[x for x in items if not x['ad'] and cooldown.get(x['id'],0)<time.monotonic()]
    active=band()
    selected=[x['id'] for x in ready if x.get('band','')==active]
    normal=[x['id'] for x in ready if not x.get('band')]
    # Prefer the general list outside the scheduled blocks.
    return selected or normal or [x['id'] for x in ready if x['id'] in library and x['id']!='builtin-haber'] or ['base']
def following(key):
    ids=lineup()
    return ids[(ids.index(key)+1)%len(ids)] if key in ids else ids[0]
def public_title(item):
    if item['ad']:return 'Reklam'
    label=item.get('band','')
    title=item.get('title','')
    if label:return 'NightX '+label+(' • '+title if title else '')
    return title or ('NIGHTX TV' if item==base else 'NightX • Program')
def chunk(item,start):
    tmp=tempfile.TemporaryDirectory()
    with remote.gateway(item['url']) as url:
        convert(url,Path(tmp.name),media=item,offset=start)
    return tmp,parts(Path(tmp.name))

pool=ThreadPoolExecutor(max_workers=1)
def broadcast():
    global now,target,resume,notice
    fallback=Path(tempfile.mkdtemp())
    convert('channel.mp4',fallback,True)
    window=deque()
    seq=int(time.time())
    disc=0
    pos=0
    now=lineup()[0]
    period=band()
    titles={}
    cached=None
    pending=None
    cut=True
    while True:
        with lock:
            if period!=band():
                period=band()
                if not target and not resume and now not in lineup():
                    target=lineup()[0]
            if target=="resume":
                (now,pos),resume=resume,None
                target=None
                cut=True
            elif target:
                if find(target)['ad']:
                    if not resume:resume=(now,pos)
                else:resume=None
                now,pos=target,0
                target=None
                cut=True
            wake.clear()
            item=find(now)
            external='url' in item
            if external and pos*4>=item['seconds']:
                now,pos=following(now),0
                cut=True
                continue
            if external:
                start=pos//4*16
                ident=(now,start)
                if cached is None or cached[0]!=ident:
                    if pending is None or pending[0]!=ident:
                        if pending:pending[1].cancel()
                        pending=(ident,pool.submit(chunk,item,start))
                    future=pending[1]
                else:future=None
            else:
                if pending:pending[1].cancel()
                cached=pending=future=None
                clips=parts(fallback if now=='base' else library.get(now,data/now))
        if future:
            try:
                deadline=time.monotonic()+18
                while not future.done() and not wake.wait(.15):
                    if time.monotonic()>deadline:raise TimeoutError()
                if wake.is_set():continue
                cached=(ident,*future.result())
                pending=None
                cut=True
            except Exception:
                with lock:
                    notice='Kaynak okunamadı, yedek yayına geçildi • '+item['name']
                    cooldown[item['id']]=time.monotonic()+120
                    now,pos,resume='base',0,None
                    cut=True
                continue
        with lock:
            if wake.is_set():continue
            if external:
                clips=cached[2]
                if start+16<item['seconds'] and not pending:
                    pending=((now,start+16),pool.submit(chunk,item,start+16))
            idx=pos%4 if external else pos
            if idx>=len(clips):
                if resume:(now,pos),resume=resume,None
                else:now,pos=following(now),0
                cut=True
                continue
            duration,src=clips[idx]
            filename=f'tv{seq}.ts'
            shutil.copyfile(src,live/filename)
            window.append((seq,filename,duration,cut))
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
            titles[filename]=public_title(item)
            if len(titles)>15:titles.pop(next(iter(titles)))
            tmp=live/'names.tmp'
            tmp.write_text(json.dumps(titles))
            tmp.replace(live/'names.json')
            seq+=1
            pos+=1
            cut=False
            if external and idx+1==len(clips) and start+16<item['seconds']:
                pos=(start//16+1)*4
            elif idx+1==len(clips):
                # Apply the transition only after the last segment has played.
                cut=True
        if not wake.wait(duration) and cut:
            with lock:
                if not target:
                    if resume:(now,pos),resume=resume,None
                    else:now,pos=following(now),0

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
        if op=='youtube':
            try:
                size=int(self.headers.get('Content-Length','0'))
                if not 0<size<=65536:raise ValueError()
                payload=self.rfile.read(size).decode()
            except ValueError:return self.reply(400,error='Liste boyutu geçersiz.')
        with lock:
            if len(password.decode())<16:return self.reply(503,error='Railway’de NIGHTX_ADMIN_PASSWORD ayarla. En az 16 karakter kullan.')
            while failures and failures[0]<time.time()-60:failures.popleft()
            if not secrets.compare_digest(self.headers.get('Authorization','').encode(),b'Bearer '+password.hex().encode()):
                if len(failures)>=12:return self.reply(429,error='Bir dakika bekle.')
                failures.append(time.time())
                return self.reply(401,error='Şifre yanlış.')
            if op=='youtube':
                try:
                    ids=youtube.parse(payload)
                except ValueError:
                    return self.reply(400,error='Her satıra bir YouTube video bağlantısı yaz. En fazla 200 video ekleyebilirsin.')
                try:
                    youtube.publish(data,ids)
                    youtube.publish(live,ids)
                except OSError:return self.reply(500,error='Liste yazılamadı. Disk alanını kontrol et.')
                videos[:]=ids
                return self.reply(count=len(ids))
            if op=='station':
                if key not in {str(i) for i in range(102,101+len(network.channels))}:return self.reply(400,error='Kanal bulunamadı')
                config=network.config()
                source=q.get('source','')
                name=' '.join(q.get('name','').split())
                title=' '.join(q.get('title','').split())
                if q.get('reset')=='1':config.pop(key,None)
                else:
                    if not 0<len(name)<=28 or not 0<len(title)<=54:return self.reply(400,error='Ad ve başlık gerekli')
                    if source:
                        item=find(source)
                        if not item or item['ad'] or 'url' in item:return self.reply(400,error='Yerel program seç')
                        try:network.uploaded(source)
                        except (OSError,ValueError):return self.reply(400,error='Video hazır değil')
                    config[key]=dict(name=name,title=title,source=source)
                try:network.publish(network.settings,json.dumps(config))
                except OSError:return self.reply(500,error='Ayarlar kaydedilemedi')
                return self.reply()
            if op=='state':return self.reply(channels=[x[:2] for x in network.channels],stations=network.config(),youtube=videos,items=[dict(id=y["id"],name=y["name"],band=y.get("band",""),title=y.get("title",""),ad=y["ad"],remote="url" in y) for y in [base]+items],now=now,busy=busy,notice=notice,volume=os.getenv('RAILWAY_VOLUME_MOUNT_PATH')==str(data),free=shutil.disk_usage(data).free//1048576)
            x=find(key)
            if op=='label' and x and x!=base and not x['ad']:
                choice=q.get('band','')
                if choice and choice not in bands:return self.reply(400,error='Geçersiz kuşak')
                x.update(band=choice,title=q.get('title','').strip()[:54])
                save()
                return self.reply()
            if op=='link':
                if shutil.disk_usage(data).free<1024**2:return self.reply(400,error='Diskte yer aç.')
                if busy:return self.reply(409,error='Diğer işlem devam ediyor.')
                size=int(self.headers.get('Content-Length') or 0)
                if not 0<size<=8192:return self.reply(400,error='Bağlantı geçersiz.')
                busy='Bağlantı kontrol ediliyor…'
            elif op=='upload':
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
                    for number,station in network.config().items():
                        if station.get('source')==key:return self.reply(409,error=f'Önce {number} kanalının kaynağını değiştir.')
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
        if op=='link':
            try:
                payload=json.loads(self.rfile.read(size))
                address=remote.normalize(payload['url'].strip())
                title=str(payload['name']).strip()[:95] or 'Harici video'
                with remote.gateway(address) as source:meta=inspect(source,'http,tcp')
                with lock:
                    items.append(dict(id=secrets.token_hex(12),name=title,ad=payload.get('ad') is True,url=address,**meta))
                    try:save()
                    except Exception:
                        items.pop()
                        raise
                    notice='Eklendi • '+title
            except Exception:
                return self.reply(400,error='MP4 okunamadı. Herkese açık HTTPS bağlantısı ve kısmi indirme desteği gerekli. Drive izin veya kota uyarısı veriyorsa başka kaynak kullan.')
            finally:busy=''
        if op=='upload':
            try:upload(self,name,q.get('ad')=='1',size)
            except Exception:
                notice='Yükleme başarısız. MP4 dosyasını ve boş alanı kontrol et.'
                return self.reply(400,error=notice)
            finally:busy=''
        self.reply()
if __name__=='__main__':
    # One-time import. Never replace a populated or subsequently cleared queue.
    marker=data/'algomii-100.imported'
    if not marker.exists():
        try:
            if not videos:
                initial=youtube.parse(Path(__file__).with_name('algomii-100.txt').read_text())
                youtube.publish(data,initial)
                videos[:]=initial
            marker.touch()
        except (OSError,ValueError):
            print('Algomii listesi kaydedilemedi.')
    mix_marker=data/'nightx-116.imported'
    if not mix_marker.exists():
        try:
            if videos==youtube.parse(Path(__file__).with_name('algomii-100.txt').read_text()):
                mixed=youtube.parse(Path(__file__).with_name('nightx-116.txt').read_text())
                youtube.publish(data,mixed)
                videos[:]=mixed
            mix_marker.touch()
        except (OSError,ValueError):
            print('Karma liste kaydedilemedi.')
    youtube.publish(live,videos)
    prepare_catalog()
    server=ThreadingHTTPServer(('127.0.0.1',9090),API)
    threading.Thread(target=server.serve_forever,daemon=True).start()
    broadcast()
