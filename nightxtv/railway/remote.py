"""Read HTTPS media via a private, single-resource range gateway."""
import http.client, ipaddress, re, secrets, socket, ssl, threading, time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, urljoin, parse_qs, urlencode
from contextlib import contextmanager

def normalize(url):
    u=urlsplit(url)
    if u.scheme!='https' or not u.hostname or u.username is not None or u.port not in (443,None):
        raise ValueError()
    if u.hostname=='drive.google.com':
        q=parse_qs(u.query)
        match=re.match(r'/file/d/([\w-]+)',u.path)
        key=match[1] if match else q.get('id',[''])[0]
        if not re.fullmatch('[a-zA-Z0-9_-]{10,150}',key):raise ValueError()
        args=dict(id=key,export='download')
        if 'resourcekey' in q:args['resourcekey']=q['resourcekey'][0]
        return 'https://drive.usercontent.google.com/download?'+urlencode(args)
    return url

class PublicHTTPS(http.client.HTTPSConnection):
    def connect(self):
        addresses=socket.getaddrinfo(self.host,443,type=socket.SOCK_STREAM)
        for _,_,_,_,addr in addresses:
            ip=ipaddress.ip_address(addr[0])
            if not ip.is_global or ip.is_multicast or ip.is_reserved or '%' in addr[0]:
                raise ValueError()
            if ip.version==6 and (ip.ipv4_mapped or ip.sixtofour or ip.teredo or ip in ipaddress.ip_network('64:ff9b::/96')):
                raise ValueError()
        addresses.sort(key=lambda x:x[0]!=socket.AF_INET)
        for family,kind,proto,_,addr in addresses:
            sock=socket.socket(family,kind,proto)
            sock.settimeout(8)
            try:
                sock.connect(addr)
                self.sock=self._context.wrap_socket(sock,server_hostname=self.host)
                return
            except OSError:sock.close()
        raise OSError()

def fetch(url,byte_range):
    for _ in range(5):
        u=urlsplit(normalize(url))
        conn=PublicHTTPS(u.hostname,443,timeout=8,context=ssl.create_default_context())
        try:
            conn.request('GET',(u.path or '/')+('?'+u.query if u.query else ''),headers={'Range':byte_range})
            r=conn.getresponse()
            if r.status in (301,302,303,307,308):
                url=urljoin(url,r.getheader('Location'))
                r.close()
                continue
            if r.status!=206 or not r.getheader('Content-Range') or 'html' in r.getheader('Content-Type',''):
                r.close()
                raise ValueError()
            return r
        finally:conn.close()
    raise ValueError()

@contextmanager
def gateway(url):
    token='/'+secrets.token_hex(24)+'.mp4'
    class Reader(BaseHTTPRequestHandler):
        def log_message(self,*args):pass
        def do_GET(self):
            rng=self.headers.get('Range','bytes=0-')
            if self.path!=token or not re.fullmatch('bytes=[0-9]+-[0-9]*',rng):
                return self.send_error(403)
            try:source=fetch(url,rng)
            except Exception:return self.send_error(502)
            with source:
                self.send_response(206)
                self.send_header('Content-Type','video/mp4')
                self.send_header('Accept-Ranges','bytes')
                self.send_header('Content-Range',source.getheader('Content-Range'))
                if source.length is not None:self.send_header('Content-Length',str(source.length))
                self.end_headers()
                try:
                    while chunk:=source.read(65536):self.wfile.write(chunk)
                except OSError:pass
    with ThreadingHTTPServer(('127.0.0.1',0),Reader) as server:
        threading.Thread(target=server.serve_forever,args=(0.1,),daemon=True).start()
        try:yield 'http://127.0.0.1:'+str(server.server_port)+token
        finally:server.shutdown()
