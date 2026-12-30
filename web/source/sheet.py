"""Contact sheet of finished pictures and their numbered outlines: python3 sheet.py out.png id id ..."""
import json,sys
from pack import unpack
from PIL import Image,ImageDraw,ImageFont
F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
A={a['id']:a for a in json.load(open('images.json'))}; ids=sys.argv[2:]
for i in ids: A[i]['regs']=unpack(A[i]['regs'])
k=.56
o=Image.new('RGB',(int(len(ids)*(1000*k+10)),int(2500*k+10)),'gray')
for n,i in enumerate(ids):
    for m in(0,1):
        im=Image.new('RGB',(1000,1250),'white'); d=ImageDraw.Draw(im)
        for c,x,y,r,P in sorted(A[i]['regs'],key=lambda r:-(max(r[4][0][::2])-min(r[4][0][::2]))*(max(r[4][0][1::2])-min(r[4][0][1::2]))):
            for q in sorted(P,key=len,reverse=True)[:1] if 0 else [max(P,key=lambda q:(max(q[::2])-min(q[::2]))*(max(q[1::2])-min(q[1::2])))]: d.polygon(list(zip(q[::2],q[1::2])),fill=A[i]['pal'][c] if m==0 else 'white',outline='#445')
        if m:
            for c,x,y,r,P in A[i]['regs']: d.text((x,y),str(c+1),fill='#223',font=ImageFont.truetype(F,int(min(r*1.05,30))),anchor='mm')
        o.paste(im.resize((int(1000*k),int(1250*k)),Image.LANCZOS),(int(n*(1000*k+10)),int(m*(1250*k+10))))
o.save(sys.argv[1])
