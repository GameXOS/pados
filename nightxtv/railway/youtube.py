import json,re
from urllib.parse import urlsplit,parse_qs

def parse(text):
    ids=[]
    for line in text.splitlines():
        if not line.strip():continue
        u=urlsplit(line.strip())
        host=u.hostname
        if u.scheme!='https' or u.username or u.port:raise ValueError()
        path=u.path.strip('/').split('/')
        if host=='youtu.be' and len(path)==1:
            key=path[0]
        elif host in ('youtube.com','www.youtube.com','m.youtube.com','music.youtube.com'):
            if path==['watch']:key=parse_qs(u.query).get('v',[''])[0]
            elif len(path)==2 and path[0] in ('embed','shorts','live'):key=path[1]
            else:raise ValueError()
        else:raise ValueError()
        if not re.fullmatch('[a-zA-Z0-9_-]{11}',key):raise ValueError()
        if key not in ids:ids.append(key)
    if len(ids)>100:raise ValueError()
    return ids

def publish(folder,ids):
    tmp=folder/'youtube.tmp'
    tmp.write_text(json.dumps(ids))
    tmp.replace(folder/'youtube.json')
