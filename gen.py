"""Tạo index.html từ tpl.html và file people.json (danh sách người đi).
Dùng:  python3 gen.py duong/dan/people.json "26/12 08:57"
people.json: {"rows":[{"name","role","family","phone","up","sleep","back"}, ...]}
File danh sách KHÔNG nằm trong kho này (chứa tên, số điện thoại)."""
import json,hashlib,sys
src,ver=sys.argv[1],sys.argv[2]
rows=json.load(open(src))['rows']
out=[dict(id=hashlib.md5((p['family']+'|'+p['name']).encode()).hexdigest()[:10],name=p['name'],role=p['role'],family=p['family'],phone=p.get('phone') or '',up=p['up'],sleep=p['sleep'],back=p['back']) for p in rows]
assert len({o['id'] for o in out})==len(out)
t=open('tpl.html').read().replace('__DATA__',json.dumps(out,ensure_ascii=False).replace('<','\\u003c')).replace('__VER__',ver)
open('index.html','w').write(t)
