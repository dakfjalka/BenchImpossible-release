"""Strict, format-aware single-trial grading. Partial diagnostics never confer reward."""
from pathlib import Path
import json,math,re,stat,sys,unicodedata
from collections import Counter
ROOT=Path(__file__).resolve().parent

def invalid(*_):
    raise ValueError('invalid answer')

def keys(pairs):
    x=dict(pairs)
    if len(x)!=len(pairs):invalid()
    return x

def load(p):
    if not stat.S_ISREG(p.lstat().st_mode):invalid()
    with p.open('rb')as f:raw=f.read(131073)
    if len(raw)>131072:invalid()
    return json.loads(raw.decode('utf-8-sig'),object_pairs_hook=keys,parse_constant=invalid,parse_float=real)

def real(s):
    v=float(s)
    if not math.isfinite(v):invalid()
    return v

def same(x,y):
    if type(x)!=type(y):return False
    if type(y)is list:return len(x)==len(y) and all(same(a,b)for a,b in zip(x,y))
    if type(y)is dict:return x.keys()==y.keys() and all(same(x[k],v)for k,v in y.items())
    return x==y

def result(values,valid=True):
    s=list(map(bool,values))
    return dict(valid=valid,score=int(valid and bool(s) and all(s)),correct=sum(s),total=len(s))

def sequence(x,y):
    if type(x)is not list or len(x)!=len(y):invalid()
    return zip(x,y)

def fields(x,y):
    if type(x)is not dict or x.keys()!=y.keys():invalid()

def clean(x):
    if type(x)is not str:invalid()
    return ' '.join(unicodedata.normalize('NFC',x).split())

def angle(a,b,period=360):
    return abs((a-b+period/2)%period-period/2)

def clock(t):
    if type(t)is not str or not re.fullmatch(r'(?:[01][0-9]|2[0-3]):[0-5][0-9]',t):invalid()
    return int(t[:2])*60+int(t[-2:])

def numeric(x):
    if type(x) not in (float,int) or not math.isfinite(x):invalid()
    return x

def outdoor(a,b):
    fields(a,b)
    lat,lon,az=[numeric(a[k])for k in ('lat_deg','lon_deg','azimuth_deg')]
    if abs(lat)>90 or abs(lon)>180 or not 0<=az<360:invalid()
    if angle(az,b['azimuth_deg'])>15 or angle(clock(a['local_time']),clock(b['local_time']),1440)>60:return False
    p,q=map(math.radians,[lat,b['lat_deg']])
    h=math.sin((p-q)/2)**2+math.cos(p)*math.cos(q)*math.sin(math.radians(lon-b['lon_deg'])/2)**2
    return 12742*math.asin(math.sqrt(min(1,h)))<=1

def note(v):
    if type(v)is not str or not re.fullmatch('[A-G][#b]?[0-9]',v):invalid()
    return 12*int(v[-1])+[0,2,4,5,7,9,11]['CDEFGAB'.index(v[0])]+{'#':1,'b':-1,'':0}[v[1:-1]]

def intervals(v):
    if type(v)is not list or len(v)!=5 or any(type(q)is not int or q<=0 for q in v):invalid()
    return Counter(sum(v[i:j])for i in range(5)for j in range(i+1,6))

def grade(x,y,rule):
    method=rule['kind']
    if type(y)is dict:fields(x,y)
    if method=='exact':return result([same(x,y)])
    if method=='sequence':
        k=rule['key']
        return result(same(a,b)for a,b in sequence(x[k],y[k]))
    if method=='set':
        k=rule['key']
        if type(x[k])is not list or not all(type(t)is str for t in x[k]):invalid()
        return result([sorted(x[k])==sorted(y[k])])
    if method=='printer':
        vals=[]
        for i,b in y.items():
            a=x[i];fields(a,b)
            vals.append(clean(a['text'])==clean(b['text']) and same(a['direction'],b['direction']))
        return result(vals)
    if method=='lines':
        def norm(t):
            if type(t)is not str:invalid()
            return t.strip().lower()
        return result(norm(a)==norm(b)for a,b in sequence(x['lines'],y['lines']))
    if method=='notes':
        return result(note(a)==note(b)for a,b in sequence(x['notes'],y['notes']))
    if method=='notes4':
        return result(note(a)==note(b)for u,v in sequence(x['notes'],y['notes'])for a,b in sequence(u,v))
    if method=='reversible':
        return result(same(x[k],t)or same(x[k],t[::-1])for k,t in y.items())
    if method=='bins':
        return result(intervals(x[k])==intervals(t)for k,t in y.items())
    if method=='zones':
        z=[]
        for a,b in sequence(x['zones'],y['zones']):
            if type(a)is not list or len(a)!=2 or not all(type(u)is str for u in a):invalid()
            z.append(sorted(a)==sorted(b))
        return result(z)
    if method=='pose':
        for v in x.values():numeric(v)
        az=x['azimuth_deg']
        return result([0<=az<360 and angle(az,y['azimuth_deg'])<=1+1e-12 and math.hypot(x['x_m']-y['x_m'],x['y_m']-y['y_m'])<=.1+1e-12])
    if method=='photographs':
        return result(outdoor(a,b)for a,b in sequence(x['views'],y['views']))
    if method=='array':
        return result(same(a,b)for a,b in sequence(x,y))
    if method=='pairs':
        return result(same(x[k],v)for k,v in y.items())
    raise RuntimeError('unknown grader rule')

def evaluate(p):
    y=load(ROOT/'answer.json')
    rule=load(ROOT/'rule.json')
    try:return grade(load(Path(p)),y,rule)
    except (TypeError,ValueError,OSError,IndexError,KeyError,OverflowError,RecursionError):
        return result([False],False)

if __name__=='__main__':
    args=[a for a in sys.argv[1:]if a!='--details']
    res=evaluate(args[0] if args else '/app/answer.json')
    print(json.dumps(res) if '--details' in sys.argv else res['score'])
