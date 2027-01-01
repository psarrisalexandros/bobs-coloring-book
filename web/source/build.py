"""Joins app.html, sound.js, texts.py, names.txt and images.json into ../index.html. Run from this folder: python3 images.py && python3 build.py"""
import json
from texts import LANGS,OWN,table
h=open('app.html').read(); art=json.load(open('images.json'))
names={l.split('|')[0]:l.rstrip('\n').split('|')[1:] for l in open('names.txt') if l.strip() and l[0]!='#'}
for a in art:
    t=a.get('t') or names[a['id']]; assert len(t)==8 and all(t),a['id']; a['t']=t; a.pop('en',0); a.pop('el',0)
J=lambda o:json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
for k,v in(('/*ART*/',J(art)),('/*TXT*/',J({'langs':LANGS,'own':OWN,'t':table()}))): assert h.count(k)==1,k; h=h.replace(k,v)
import sys
assert h.count('/*SOUND*/')==1; h=h.replace('/*SOUND*/',open('sound.js').read())
assert h.count('/*FONTS*/')==1; h=h.replace('/*FONTS*/',open('fonts.css').read())
# light-dark() is unknown to iPhones before iOS 17.5 and to Android browser engines before 123, where the page would lose its colours: write each pair as two plain ones
import re
pairs=[]
def plain(m):
    if m.groups() not in pairs: pairs.append(m.groups())
    return 'var(--d%d)'%pairs.index(m.groups())
head,css,tail=re.match(r'(.*?<style>)(.*?)(</style>.*)',h,re.S).groups()
css=re.sub(r'light-dark\((#\w+|[\w-]+\([^()]*\)|\w+),(#\w+|[\w-]+\([^()]*\)|\w+)\)',plain,css); h=head+css+tail; assert pairs and 'light-dark(' not in h
L,D=(''.join('--d%d:%s;'%(i,p[k]) for i,p in enumerate(pairs)) for k in(0,1))
h=h.replace('<style>','<style>\n:root{%s}@media(prefers-color-scheme:dark){:root:not([data-theme=light]){%s}}:root[data-theme=dark]{%s}'%(L,D,D),1)
out='../index.html'
if 'store' in sys.argv: assert h.count('const TRIAL=true')==1; h=h.replace('const TRIAL=true','const TRIAL=false'); out='../store.html'
open(out,'w').write(h); print(len(art),'pictures',len(h.encode())//1024,'KB')
