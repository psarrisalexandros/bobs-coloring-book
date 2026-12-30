"""Coloured contact sheet: python3 look.py out.png id id ..."""
import json,sys
from pack import unpack
from PIL import Image,ImageDraw
A={a['id']:a for a in json.load(open('images.json'))}; ids=sys.argv[2:]
for i in ids: A[i]['regs']=unpack(A[i]['regs'])
k=.62; n=min(3,len(ids)); w,h=int(1000*k),int(1250*k)
o=Image.new('RGB',(n*(w+8),((len(ids)+n-1)//n)*(h+8)),'gray')
ar=lambda q:(max(q[::2])-min(q[::2]))*(max(q[1::2])-min(q[1::2]))
for j,i in enumerate(ids):
    im=Image.new('RGB',(1000,1250),'white'); d=ImageDraw.Draw(im)
    for c,x,y,r,P in sorted(A[i]['regs'],key=lambda r:-max(map(ar,r[4]))): d.polygon(list(zip(*[iter(max(P,key=ar))]*2)),fill=A[i]['pal'][c],outline='#445')
    o.paste(im.resize((w,h),Image.LANCZOS),(j%n*(w+8),j//n*(h+8)))
o.save(sys.argv[1])
