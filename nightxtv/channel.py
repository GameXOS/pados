import datetime, getpass, json, re, subprocess, sys, time
from pathlib import Path
import urllib.parse
from urllib.request import urlopen

api='https://api.github.com/repos/GameXOS/pados/actions/workflows/nightxtv.yml/runs?branch=main&status=success&per_page=1'
def read(url,limit=1000000):
    with urlopen(url,timeout=20) as f:
        data=f.read(limit+1)
        if len(data)>limit: raise ValueError('Dosya çok büyük')
        return data

def validate(p):
    if p['logo'] is not True or not isinstance(p['daily'],dict): raise ValueError('plan')
    for key in p['daily']:
        datetime.time.fromisoformat(key)
        if not re.fullmatch(r'\d\d:\d\d',key): raise ValueError(key)
    for block in [p['default'],*p['daily'].values()]:
        if not isinstance(block,list): raise ValueError('liste')
        for name in block:
            if not re.fullmatch(r'(ready|programs|ads|media)/[\w -][\w .-]*\.mp4',name):
                raise ValueError(name)
    return p

def choose(p,now):
    keys=sorted(p['daily'])
    return p['daily'][max([k for k in keys if k<=now] or keys)] if keys else p['default']

if __name__=='__main__' and sys.argv[1:]==['check']:
    base=Path(__file__).resolve().parent
    p=validate(json.loads((base/'plan.json').read_text()))
    for block in [p['default'],*p['daily'].values()]:
        for name in block:
            if name.startswith('media/') and not (base/name).is_file(): raise ValueError(name)
    if not (base/'logo.png').read_bytes().startswith(b'\x89PNG'): raise ValueError('PNG')
    print('Plan OK',choose(p,'00:00'))
    sys.exit()

root=Path.home()/'storage/downloads/NightXTV'
cache=Path.home()/'.nightx-sync'
def prepare():
    rev=json.loads(read(api))['workflow_runs'][0]['head_sha']
    if not re.fullmatch('[0-9a-f]{40}',rev): raise ValueError('commit')
    folder=cache/rev
    folder.mkdir(parents=True,exist_ok=True)
    def fetch(name):
        path=folder/name
        if not path.exists():
            path.parent.mkdir(exist_ok=True)
            data=read('https://raw.githubusercontent.com/GameXOS/pados/'+rev+'/nightxtv/'+urllib.parse.quote(name),50000000)
            tmp=path.with_suffix('.tmp')
            tmp.write_bytes(data)
            tmp.replace(path)
        return path
    p=validate(json.loads(fetch('plan.json').read_text()))
    now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).strftime('%H:%M')
    block=choose(p,now)
    playlist=root/'playlist.txt'
    if block:
        paths=[fetch(n) if n.startswith('media/') else root/n for n in block]
        if not all(f.is_file() for f in paths): raise ValueError('MP4 eksik')
        playlist=folder/'active.txt'
        playlist.write_text(''.join("file '"+str(f)+"'\n" for f in paths))
    if not playlist.is_file(): raise ValueError('playlist.txt eksik')
    return playlist,fetch('logo.png')

OVERLAY=(
    '[1:v]format=rgba,split[ink][base];'
    '[base]lutrgb=r=7:g=16:b=32:a=148,pad=iw+100:ih+80:50:40:color=0x071020@0.58[bg];'
    '[bg][ink]overlay=50:40:format=auto[badge];'
    '[0:v]split[video][ref];[badge][ref]scale=w=trunc(rw*0.19/2)*2:h=-2[mark];'
    '[video][mark]overlay=x=W*0.025:y=H*0.04:repeatlast=1[tv]'
)

def run():
    cache.mkdir(exist_ok=True)
    local=Path(__file__).resolve().with_name('logo.png')
    if not local.exists():
        local=cache/'fallback.png'
        if not local.exists():
            data=read('https://raw.githubusercontent.com/GameXOS/pados/main/nightxtv/logo.png')
            if not data.startswith(b'\x89PNG'): sys.exit('Logo indirilemedi')
            local.write_bytes(data)
    current=(root/'playlist.txt',local)
    if json.loads(read('http://127.0.0.1:8080/api/status'))['online']:
        sys.exit('Yayın zaten açık. İkinci yayın başlatılmadı.')
    key=getpass.getpass('Yeni yayın anahtarı: ').strip()
    if not key or any(c.isspace() for c in key):sys.exit('Anahtar geçersiz')
    refresh=0
    while True:
        try:
            if time.monotonic() >= refresh:
                refresh=time.monotonic()+120
                current=prepare()
        except Exception as e: print('Son yerel plan kullanılıyor',type(e).__name__)
        playlist,logo=current
        if not playlist.is_file():sys.exit('Yerel liste bulunamadı')
        cmd=['ffmpeg','-nostdin','-loglevel','quiet','-stats','-re','-stream_loop','-1','-f','concat','-safe','0','-i',str(playlist)]
        cmd+=['-i',str(logo),'-filter_complex',OVERLAY,'-map','[tv]','-map','0:a:0?',
              '-c:v','libx264','-preset','ultrafast','-pix_fmt','yuv420p','-crf','22']
        cmd+=['-c:a','aac','-f','flv','rtmp://127.0.0.1:1935/live/'+key]
        def signature(pair):
            return pair[0].read_bytes(),pair[1]
        active=signature(current)
        proc=subprocess.Popen(cmd)
        try:
            while proc.poll() is None:
                try:
                    proc.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    if time.monotonic()<refresh: continue
                    refresh=time.monotonic()+120
                    try:
                        candidate=prepare()
                        if signature(candidate)!=active:
                            current=candidate
                            print('Plan değişti. Yeni listeye geçiliyor.')
                            break
                    except Exception as e:
                        print('Mevcut liste devam ediyor.',type(e).__name__)
            else:
                print('FFmpeg durdu. 15 sn sonra yeniden denenecek.')
                time.sleep(15)
        finally:
            if proc.poll() is None:
                proc.terminate()
                try: proc.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    proc.kill()
                    proc.wait()

if __name__=='__main__':
    try: run()
    except KeyboardInterrupt: print('Yayın durduruldu.')
