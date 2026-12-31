"""Public, read-only scheduled observations. No secret credentials or arbitrary URLs."""
import json, time, pathlib, urllib.request, datetime, math
from concurrent.futures import ThreadPoolExecutor
ROOT=pathlib.Path(__file__).resolve().parents[1]
SITES=['Atlas','ASCENSION','ORACLE-VISION-MOBILE','-sentience-ai']
GAMES=[730,1172470]
def now(): return datetime.datetime.now(datetime.timezone.utc).isoformat()
def get(url):
    req=urllib.request.Request(url,headers={'User-Agent':'OMNIS-public-monitor/1.0','Accept':'application/json'})
    with urllib.request.urlopen(req,timeout=12) as r: return json.load(r)
def game(id):
    r=get(f'https://api.steampowered.com/ISteamUserStats/GetNumberOfCurrentPlayers/v1/?appid={id}')['response']; v=r['player_count']
    if r.get('result')!=1 or not isinstance(v,int) or v<0: raise ValueError('Unavailable Steam count')
    return {'id':f'Steam {id}','value':v,'unit':'players','source':'Steam Web API','at':now()}
def site(name):
    t=time.monotonic(); code=None
    try:
        req=urllib.request.Request('https://nate858242.github.io/'+name+'/',headers={'User-Agent':'OMNIS-public-monitor/1.0'})
        with urllib.request.urlopen(req,timeout=12) as r: code=r.status; r.read(512)
        status=f'HTTP {code}'
    except urllib.error.HTTPError as e: code=e.code; status=f'HTTP {code}'
    except Exception: status='Network error'
    ms=round((time.monotonic()-t)*1000)
    return {'name':name,'status':status,'ms':ms,'at':now()}, ({'id':'HTTP '+name,'value':code,'unit':'HTTP','source':'GitHub Pages GET','at':now()} if code is not None else None)
def collect():
    metrics=[]; checks=[]; errors=[]
    with ThreadPoolExecutor(max_workers=4) as pool:
        jobs=[('Steam '+str(i),pool.submit(game,i)) for i in GAMES]+[(n,pool.submit(site,n)) for n in SITES]
        for name,f in jobs:
            try:
                r=f.result();
                if isinstance(r,tuple):
                    checks.append(r[0]);
                    if r[1]: metrics.append(r[1]);
                else: metrics.append(r)
            except Exception as e: errors.append({'source':name,'error':type(e).__name__})
    return {'at':now(),'metrics':metrics,'checks':checks,'errors':errors}
if __name__=='__main__':
    p=ROOT/'data'/'snapshot.json'; p.parent.mkdir(exist_ok=True); tmp=p.with_suffix('.tmp')
    result=collect(); history={}
    try: old=json.loads(p.read_text()).get('history',[])
    except (OSError,ValueError): old=[]
    for x in old+result['metrics']:
        history.setdefault(x['id'],{})[x['at']]=x
    result['history']=[x for group in history.values() for x in sorted(group.values(),key=lambda x:x['at'])[-720:]]
    tmp.write_text(json.dumps(result,separators=(',',':')));tmp.replace(p)
