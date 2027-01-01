import sys, subprocess as sp, tempfile, base64, threading, getpass, json, time
from pathlib import Path
from urllib.request import urlopen
from collections import deque
test=sys.argv[1:2]==['--test']
root=Path(sys.argv[2]) if test else Path.home()/'storage/downloads/NightXTV'
files=[root/'programs'/f for f in ('NightX-Acilis-22.mp4','NightX-Haber-Yayin.mp4','Gok-Adalari-01.mp4','NightX-ID.mp4')]
pending=deque()
lock=threading.Lock()
preferred='25 Dakika En Sevilen Karışık Reklamlar Kesintisiz.mp4'
def ads():
    return sorted((p for p in (root/'ads').glob('*') if p.is_file() and not p.is_symlink() and p.suffix.lower()=='.mp4' and not p.name.startswith('.') and p.stat().st_size),key=lambda p:p.name.casefold())
def command(line):
    words=line.lower().split()
    if not words:return
    if words==['iptal']:
        pending.clear()
        print('Bekleyen reklamlar iptal edildi.')
        return
    items=ads()
    if words==['liste']:
        for i,f in enumerate(items,1):print(i,f.name)
        if not items:print('ads klasöründe MP4 yok.')
        return
    if words[0]!='reklam':
        print('liste | reklam | reklam 2 | reklam hepsi | iptal | Ctrl+C')
        return
    if not items:
        print('ads klasöründe MP4 yok.')
        return
    if words==['reklam','hepsi']: selected=items
    elif len(words)==1:
        selected=[f for f in items if f.name==preferred]
        if not selected:
            print('Belirlenen reklam bulunamadı. liste yaz.')
            return
    elif len(words)==2 and words[1].isdigit() and 1<=int(words[1])<=len(items):
        selected=[items[int(words[1])-1]]
    else:
        print('Numaralar için liste yaz.')
        return
    pending.extend(selected)
    print('Sonraki araya eklendi:',', '.join(f.name for f in selected),flush=True)
def listen():
    for line in sys.stdin:
        with lock:command(line)

def play(path,mark,logo,sink):
    print('▶',path.name,flush=True)
    info=sp.run(['ffprobe','-v','error','-show_entries','stream=codec_type','-of','csv=p=0',str(path)],capture_output=True,text=True)
    if 'video' not in info.stdout:
        print('Okunamadı, atlanıyor.')
        return False
    duration=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=duration','-of','csv=p=0',str(path)],text=True).strip()
    if not duration.replace('.','',1).isdigit():return False
    args=['ffmpeg','-nostdin','-loglevel','error','-i',str(path)]
    sound='0:a:0'
    if 'audio' not in info.stdout:
        args+=['-f','lavfi','-i','anullsrc=r=48000:cl=stereo']
        sound='1:a'
    vf='[0:v]scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=25,setpts=PTS-STARTPTS'
    if mark:
        idx=1 if sound=='0:a:0' else 2
        args+=['-i',str(logo)]
        vf+=f',drawbox=x=32:y=28:w=272:h=58:color=black@0.55:t=fill[bg];[{idx}:v]scale=246:38[l];[bg][l]overlay=45:38:repeatlast=1'
    args+=['-filter_complex',vf+'[v]','-map','[v]','-map',sound,'-af','aresample=48000:async=1:first_pts=0,apad,atrim=duration='+duration,'-t',duration,'-c:v','libx264','-preset','ultrafast','-tune','zerolatency','-pix_fmt','yuv420p','-g','50','-crf','22','-c:a','aac','-ac','2','-ar','48000','-muxdelay','0','-f','mpegts','pipe:1']
    rc=sp.call(args,stdout=sink.stdin)
    if sink.poll()!=None:raise SystemExit('RTMP bağlantısı kapandı. Owncast ve yayın anahtarını kontrol et.')
    return rc==0

def main(logo):
    for f in files:
        if not f.is_file():sys.exit('Eksik dosya → '+str(f))
    if test:
        dest=['-y',str(root/'test.flv')]
        command('reklam')
    else:
        for _ in range(20):
            try:
                with urlopen('http://127.0.0.1:8080/api/status',timeout=4) as response:
                    if not json.load(response)['online']:break
            except OSError:sys.exit('Owncast 8080 yanıt vermedi.')
            print('Önceki yayın kapanıyor…')
            time.sleep(2)
        else:sys.exit('Yayın zaten açık.')
        key=getpass.getpass('Owncast yayın anahtarı (gizli) → ').strip()
        if not key or any(c.isspace() for c in key):sys.exit('Geçersiz giriş')
        dest=['rtmp://127.0.0.1:1935/live/'+key]
        threading.Thread(target=listen,daemon=True).start()
    print('liste | reklam | reklam 2 | reklam hepsi | iptal | Ctrl+C')
    cmd=['ffmpeg','-nostdin','-loglevel','error' if test else 'quiet','-dts_delta_threshold','0.5','-analyzeduration','500000','-probesize','300000']
    if not test:cmd+=['-re']
    sink=sp.Popen(cmd+['-f','mpegts','-i','pipe:0','-c','copy','-bsf:a','aac_adtstoasc','-f','flv']+dest,stdin=sp.PIPE)
    try:
        play(files[0],False,logo,sink)
        while True:
            good=0
            for i in (1,2,3):
                good+=play(files[i],i!=3,logo,sink)
                if i==3:continue
                with lock:
                    block=list(pending)
                    pending.clear()
                for f in block:
                    if f in ads():play(f,True,logo,sink)
            if not good:sys.exit('Programlar okunamadı.')
            if test:break
    finally:
        sink.stdin.close()
        try:sink.wait(timeout=6)
        except sp.TimeoutExpired:sink.kill();sink.wait()
    if sink.returncode:sys.exit('Yayın bağlantısı kesildi.')
with tempfile.TemporaryDirectory() as tmp:
    logo=Path(tmp)/'logo.png'
    logo.write_bytes(base64.b64decode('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'))
    try:main(logo)
    except KeyboardInterrupt:print('Yayın durduruldu.')
