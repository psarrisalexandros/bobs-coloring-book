"""Compact text form of a picture's areas. Coordinates are kept to half a unit, as steps from the previous point."""
AL=''.join(chr(i) for i in range(35,127) if chr(i) not in '<\\`')[:88]
def _v(n,o):
    n=2*n if n>=0 else -2*n-1
    while n>=60: o.append(AL[60+(n-60)%28]); n=(n-60)//28
    o.append(AL[n])
def pack(regs):
    o=[]; q=lambda v:int(v*2+.5)
    for c,x,y,r,P in regs:
        x,y=q(x),q(y)
        for n in(c,x,y,int(r*2),len(P)): _v(n,o)
        for p in P:
            _v(len(p)//2,o); u,v=x,y
            for i in range(0,len(p),2): a,b=q(p[i]),q(p[i+1]); _v(a-u,o); _v(b-v,o); u,v=a,b
    return ''.join(o)
def unpack(s):
    D={c:i for i,c in enumerate(AL)}; k=0; R=[]
    def nx():
        nonlocal k
        m,t=1,0
        while True:
            d=D[s[k]]; k+=1
            if d<60: t+=d*m; break
            t+=d*m; m*=28
        return t//2 if t%2==0 else -(t+1)//2
    while k<len(s):
        c,x,y,r,n=[nx() for _ in range(5)]; P=[]
        for _ in range(n):
            u,v=x,y; p=[]
            for _ in range(nx()): u+=nx(); v+=nx(); p+=[u/2,v/2]
            P.append(p)
        R.append([c,x/2,y/2,r/2,P])
    return R
if __name__=='__main__':
    import random
    R=[[random.randrange(30),random.randrange(2000)/2,random.randrange(2500)/2,random.randrange(400)/2,[[random.randrange(2500)/2 for _ in range(2*random.randrange(3,40))] for _ in range(2)]] for _ in range(200)]
    assert unpack(pack(R))==R; print('ok')
