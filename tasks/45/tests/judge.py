"""Standard library only. Keep the grader and answer keys on the reviewer side."""
from pathlib import Path
import json, math, re, sys

def invalid(*_):
    raise ValueError("invalid JSON")
def object_of(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        invalid()
    return obj
def load(path):
    p = Path(path)
    if p.is_symlink() or not p.is_file():
        invalid()
    return json.loads(p.read_text(encoding="utf-8-sig"), parse_constant=invalid, object_pairs_hook=object_of)
def same(x,y):
    if type(x) is not type(y):
        return False
    if type(y) is list:
        return len(x)==len(y) and all(same(a,b) for a,b in zip(x,y))
    if type(y) is dict:
        return x.keys()==y.keys() and all(same(x[k],y[k]) for k in y)
    return x==y
def angle(a,b,cycle=360):
    return abs((a-b+cycle/2)%cycle-cycle/2)
def minutes(s):
    if type(s) is not str or not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]",s):
        invalid()
    return 60*int(s[:2])+int(s[3:])
def check(q,x,y):
    if type(x) is not dict or x.keys()!=y.keys():
        return False
    if q in ('29','30'):
        for k in x.keys()-{'local_time'}:
            if type(x[k]) not in (int,float) or not math.isfinite(x[k]):
                return False
        az=x['azimuth_deg']
        if not 0<=az<360:
            return False
        gap=angle(az,y['azimuth_deg'])
        if q=='29':
            return gap<=1 and math.hypot(x['x_m']-y['x_m'],x['y_m']-y['y_m'])<=.10
        if abs(x['lat_deg'])>90 or abs(x['lon_deg'])>180 or gap>15:
            return False
        if angle(minutes(x['local_time']),minutes(y['local_time']),1440)>60:
            return False
        a,b=map(math.radians,[x['lat_deg'],y['lat_deg']])
        dl=math.radians(x['lon_deg']-y['lon_deg'])
        h=math.sin((a-b)/2)**2+math.cos(a)*math.cos(b)*math.sin(dl/2)**2
        return 12742*math.asin(math.sqrt(min(h,1)))<=1
    if q=='03':
        return type(x["text"]) is str and x["text"].strip().lower()==y["text"].strip().lower()
    if q in ('20','22','33','37'):
        key={'20':'walls','22':'zones','33':'files','37':'clips'}[q]
        values=x[key]
        return type(values) is list and all(type(v) is str for v in values) and sorted(values)==sorted(y[key])
    if q in ('31','32'):
        return all(same(x[k],y[k]) or same(x[k],y[k][::-1]) for k in y)
    if q=='50':
        groups=x['groups']
        if type(groups) is not list or any(type(g) is not list or any(type(s) is not str for s in g) for g in groups):
            return False
        return sorted(sorted(g) for g in groups)==sorted(sorted(g) for g in y['groups'])
    return same(x,y)
def score(q,submission,expected):
    target=load(expected)
    try:
        return int(check(q,load(submission),target))
    except (ValueError, TypeError, OverflowError, OSError, RecursionError, KeyError):
        return 0
if __name__=='__main__':
    print(score(sys.argv[1],sys.argv[2],Path(__file__).with_name('answer.json')))
