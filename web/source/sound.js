/* Music and touch sounds, played by the phone itself from the notes below: no sound files, no internet.
   The three pieces were written for this app. ch = chords, one per bar, lowest note first ("=" repeats the last one); mel = tune (note:beats, r = rest);
   low = a slow second voice under the tune, one note per bar. form = the order of the parts, and who plays each time. */
const PIECES=[
 /* Morning in the garden: a slow waltz. Classical guitar, vibraphone, flute, a few strings. The bass walks down from G to D in the second half of the tune */
 {bpm:88,bar:3,kind:'garden',penta:[7,9,11,14,16],rub:.7,loud:1.25,
  form:[{s:'I'},{s:'A',lead:'vibes'},{s:'A',lead:'guitar',low:1,pad:.8},{s:'B',lead:'flute',pad:1},{s:'A',lead:'vibes',low:1,pad:.6},{s:'C',lead:'vibes'}],
  I:{ch:'G2 D3 F#3 B3|G2 D3 E3 B3|G2 Eb3 A3 C4|D3 G3 A3 C4'},
  A:{ch:'G2 D3 F#3 B3|G2 D3 E3 B3|B2 F#3 A3 D4|E2 D3 G#3 B3|A2 E3 G3 C4|C3 G3 A3 Eb4|B2 G3 B3 D4|D3 G3 A3 C4|G2 D3 F#3 B3|F2 D3 G3 B3|E2 C3 G3 C4|Eb2 C3 G3 A3|D2 D3 G3 B3|C#3 E3 G3 A3|D3 A3 C4 E4|G2 D3 G3 B3',
     mel:'B4:2 D5:1 F#5:2 E5:1 D5:2 B4:1 G#4:1 B4:1 D5:1 C5:2 E5:1 Eb5:2 C5:1 D5:1.5 C5:.5 B4:1 A4:3 B4:2 D5:1 F5:2 D5:1 E5:1 G5:1.5 E5:.5 Eb5:2 C5:1 B4:1 D5:1 G5:1 G5:1 E5:1 C#5:1 C5:1.5 B4:.5 A4:1 G4:3',
     low:'F#3 G3 A3 B3 G3 A3 B3 C4 D4 B3 G3 A3 B3 C#4 A3 B3'},
  B:{ch:'E2 B2 G3 B3|D3 G3 B3 E4|C3 G3 B3 E4|C3 E3 G3 B3|A2 E3 G3 C4|B2 F#3 A3 D#4|E3 G3 B3 E4|G#2 E3 B3 D4|A2 G3 C4 E4|D3 F#3 C4 D4|G2 D3 F#3 B3|C3 E3 G3 B3|F#2 E3 A3 C4|B2 D#3 A3 B3|E2 B2 G3 B3|D3 G3 A3 C4',
     mel:'G5:2 F#5:1 E5:2 B4:1 C5:1 D5:1 E5:1 B4:3 C5:1 E5:1 A5:1 A5:1.5 G5:.5 F#5:1 G5:2 E5:1 D5:2 B4:1 C5:1 E5:1 A5:1 A5:1.5 F#5:.5 D5:1 F#5:1 G5:1 B5:1 B5:1 G5:1 E5:1 E5:1 C5:1 A4:1 D#5:2 F#5:1 E5:3 D5:1 C5:1 A4:1'},
  C:{ch:'G2 D3 F#3 B3|=|G2 Eb3 A3 C4|=|G2 D3 F#3 B3|=|G2 Eb3 A3 C4|D3 G3 A3 C4',
     mel:'D5:3 F#5:2 G5:1 Eb5:3 C5:3 B4:1 D5:1 F#5:1 A5:2 G5:1 G5:1.5 Eb5:.5 C5:1 D5:3'}},
 /* Calm sea: a boat song, six to the bar like rowing. Harp, flute, cello, glass, and waves on a shore */
 {bpm:144,bar:6,kind:'sea',penta:[2,4,6,9,11],rub:.35,loud:1.2,
  form:[{s:'I'},{s:'A',lead:'flute'},{s:'B',lead:'cello',pad:1},{s:'A',lead:'flute',low:1,pad:.8},{s:'C',lead:'glass',pad:.7}],
  I:{ch:'D2 A2 F#3 A3 E4|=|D2 B2 G3 B3 F#4|D2 A2 F#3 A3 E4'},
  A:{ch:'D2 A2 F#3 A3 E4|=|D2 B2 G3 B3 F#4|D2 D3 G3 B3 D4|B2 F#3 A3 C#4 D4|F#2 C#3 A3 C#4 E4|G2 D3 F#3 A3 B3|A2 E3 G3 B3 D4|D2 A2 F#3 A3 E4|A2 E3 G3 C4 E4|G2 D3 F#3 B3 D4|G2 D3 E3 Bb3 D4|F#2 D3 A3 D4 F#4|B2 F#3 A3 D4 F#4|E2 B2 G3 D4 F#4|A2 E3 G3 A3 E4',
     mel:'A4:3 D5:2 E5:1 F#5:6 G5:2 F#5:1 D5:3 B4:6 D5:3 F#5:2 A5:1 A5:3 E5:3 F#5:2 D5:1 B4:3 E5:6 A4:3 D5:2 E5:1 G5:3 E5:3 F#5:2 G5:1 D5:3 Bb4:3 D5:3 A4:2 D5:1 F#5:3 F#5:3 D5:2 B4:1 G5:2 F#5:1 E5:3 D5:3 C#5:3',
     low:'F#3 E3 F#3 G3 A3 C#4 B3 D4 F#4 E4 D4 E4 F#4 D4 D4 E4'},
  B:{ch:'B2 F#3 A3 D4 F#4|A2 F#3 B3 D4 F#4|G2 D3 F#3 B3 D4|F#2 D3 A3 D4 E4|E2 B2 G3 D4 E4|B2 F#3 A3 D4 F#4|C3 G3 B3 E4 F#4|A2 E3 G3 D4 E4|B2 F#3 A3 D4 F#4|F#2 C#3 A3 C#4 E4|G2 D3 F#3 B3 D4|A2 D3 F#3 A3 D4|E2 B2 G3 D4 F#4|G2 D3 E3 Bb3 D4|D2 A2 F#3 A3 E4|=',
     mel:'F#4:3 B4:3 A4:4 F#4:2 G4:3 B4:3 A4:6 G4:2 A4:1 B4:3 D5:3 C#5:1 B4:2 B4:3 G4:3 A4:6 F#4:3 B4:2 C#5:1 E5:3 C#5:3 D5:2 B4:1 G4:3 F#4:3 A4:3 B4:2 G4:1 F#4:3 Bb4:3 G4:3 A4:6 r:6'},
  C:{ch:'D2 A2 F#3 A3 E4|D2 C3 G3 C4 E4|D2 B2 G3 B3 D4|D2 Bb2 G3 Bb3 D4|D2 A2 F#3 A3 E4|D2 C3 G3 C4 E4|D2 B2 G3 B3 D4|D2 Bb2 G3 Bb3 D4',
     mel:'A5:3 F#5:3 G5:6 B5:3 D5:3 Bb5:3 G5:3 A5:6 E5:3 G5:3 F#5:2 G5:1 D5:3 D5:6'}},
 /* Evening piano: a small nocturne for a piano with felt on its hammers. The middle part steps into a far key and finds its way back */
 {bpm:60,bar:4,kind:'piano',penta:[3,5,7,10,12],rub:1.4,loud:1.25,
  form:[{s:'A',lead:'felt'},{s:'A',lead:'felt',low:1,pad:.5},{s:'B',lead:'felt',pad:.8},{s:'A',lead:'felt',low:1,pad:.7,high:1},{s:'C',lead:'felt'}],
  A:{ch:'Eb2 Bb2 G3 D4|D2 Bb2 F3 Bb3|C2 G2 Eb3 Bb3|Bb1 G2 Eb3 D4|Ab2 Eb3 G3 C4|A2 Eb3 G3 C4|Bb2 Eb3 G3 Bb3|Bb2 F3 Ab3 Eb4|Eb2 Bb2 G3 D4|D2 B2 F3 Ab3|C2 G2 Eb3 Bb3|A2 Eb3 G3 C4|F2 C3 Ab3 Eb4|Bb2 F3 Ab3 D4|Eb2 Bb2 F3 G3|Eb2 Bb2 G3 Bb3',
     mel:'r:1 G4:1 Bb4:1 D5:1 F5:3 D5:1 Eb5:1.5 D5:.5 Bb4:2 G4:3 r:1 r:1 C5:1 Eb5:1 G5:1 G5:2 Eb5:1 C5:1 Bb4:2.5 C5:.5 Bb4:1 Ab4:3 F4:1 r:1 G4:1 Bb4:1 D5:1 F5:1.5 Ab5:.5 G5:1 D5:1 Eb5:3 D5:1 C5:1 G5:2 F5:1 Eb5:1 C5:1 Ab4:1 G4:1 F4:1 C5:1 D5:1 F5:1 Eb5:1.5 F5:.5 Bb4:2 G4:4',
     low:'Eb4 D4 C4 Bb3 Ab3 A3 G3 Ab3 Bb3 Ab3 G3 A3 C4 D4 F4 Eb4'},
  B:{ch:'Gb2 Db3 F3 Bb3|F2 Db3 Ab3 Db4|Eb2 Bb2 Gb3 Db4|B1 Gb2 Eb3 Bb3|Bb1 Gb2 Db3 Bb3|Ab2 Eb3 Gb3 B3|Bb2 F3 Ab3 Eb4|Bb2 F3 Ab3 D4',
     mel:'Bb4:1 Db5:1 F5:2 F5:1 Ab5:2 F5:1 Gb5:1.5 F5:.5 Db5:2 Eb5:1 Bb4:3 Db5:1 Gb5:1 Bb5:2 Bb5:1 Gb5:1 Eb5:2 Ab5:1 F5:1 Eb5:2 D5:3 r:1'},
  C:{ch:'Ab2 Eb3 G3 C4|G2 D3 F3 Bb3|F2 C3 Ab3 Eb4|Eb2 Bb2 G3 D4|Ab2 Eb3 G3 C4|G2 D3 F3 Bb3|F2 C3 Ab3 Eb4|Bb2 F3 Ab3 D4',
     mel:'r:2 G5:1 Eb5:1 D5:3 Bb4:1 G4:1 Ab4:1 C5:1 Eb5:1 D5:4 r:1 C5:1 Eb5:1 G5:1 F5:1.5 D5:.5 Bb4:2 C5:1 Ab4:1 G4:1 C5:1 Bb4:2 r:2'}}];
const midi=n=>{const m=/^([A-G])([#b]?)(\d)$/.exec(n);return 12*(+m[3]+1)+{C:0,D:2,E:4,F:5,G:7,A:9,B:11}[m[1]]+(m[2]==='#'?1:m[2]==='b'?-1:0)};
const bars=ch=>{let last;return ch.split('|').map(c=>c==='='?last:last=c.split(' ').map(midi))};
const line=s=>{let b=0;return s.split(' ').map(x=>{const[n,d]=x.split(':'),e={b,d:+d,n:n==='r'?null:midi(n)};b+=+d;return e})};
const memo={},line1=s=>memo[s]||=line(s);
/* every note of one time through: [seconds, voice, midi, seconds long, loudness, left-right], and when each bar begins with its chord.
   The beat breathes: it leans forward inside a phrase of eight bars and waits a little at its end. The tune swells towards the middle of a phrase and its high notes */
function score(P,again){const beat=60/P.bpm,L=[],B=[];let t=0;
  for(const F of P.form){if(again&&F.s==='I')continue;const S=P[F.s],ch=bars(S.ch),N=ch.length,T=[];
    for(let i=0;i<N;i++){const q=i%8,m=1+P.rub*((q===7?.1:q===6?.035:q===0?.02:-.015)+(i===N-1?.06:0));T.push([t,beat*m]);B.push([t,ch[i]]);t+=P.bar*beat*m}
    T.push([t,beat]);const at=b=>{const i=Math.min(N,Math.floor(b/P.bar+1e-6));return T[i][0]+(b-i*P.bar)*T[i][1]};
    const put=(b,v,n,d,g,p,late=0)=>{const a=at(b);L.push([Math.max(0,a+late),v,n,at(b+d)-a,g,p])},arch=b=>.82+.18*Math.sin(Math.PI*((b/P.bar)%8)/8);
    ch.forEach((c,i)=>{const b=i*P.bar,u=c.slice(1),s=arch(b),end=i%8===7;
      if(P.kind==='garden'){put(b,'guitar',c[0],3.2,.62*s,-.12);
        if(end&&F.s!=='C'){u.forEach((n,j)=>put(b+1,'guitar',n,2,.3*s,-.1,j*.028));put(b+2,'guitar',u[1],1,.2*s,-.1)}
        else(i%2?[[.5,1],[1,2],[1.5,1],[2,0],[2.5,1]]:[[.5,0],[1,1],[1.5,2],[2,1],[2.5,0]]).forEach(([q,j])=>put(b+q,'guitar',u[j],1.6,(q%1?.25:.33)*s,-.1))}
      else if(P.kind==='sea'){put(b,'harp',c[0],6,.55*s,-.25);
        (end?[[1,0],[2,1],[3,2],[4,3]]:i%2?[[1,1],[2,0],[3,2],[4,3],[5,1]]:[[1,0],[2,1],[3,2],[4,3],[5,2]]).forEach(([q,j])=>put(b+q,'harp',u[j],4,(q===3?.34:.25)*s,-.3+.15*j))}
      else{put(b,'felt',c[0],3.9,.44*s,-.25,-.012);if(F.s!=='C')put(b,'felt',c[0]+12<c[1]-4?c[0]+12:c[0]+7<c[1]?c[0]+7:c[0]+12,3.6,.14*s,-.2);
        (end?[[1,0],[1.5,1],[2,2]]:F.s==='C'?[[1,0],[2,1],[2,2]]:i%4===1?[[.5,0],[1.5,1],[2,2],[3,1]]:i%2?[[1,0],[1.5,1],[2.5,2],[3.5,1]]:[[.5,0],[1,1],[2,2],[2.5,1],[3.5,0]]).forEach(([q,j])=>put(b+q,'felt',u[j],2.6,(q%1?.19:.25)*s,-.15+j*.05))}
      if(F.pad){const same=i&&String(ch[i-1])===String(c);if(!same){const d=P.bar*(String(ch[i+1])===String(c)?2:1);u.slice(-3).forEach((n,j)=>put(b,'strings',n<55?n+12:n,d,.15*F.pad*s,(j-1)*.6))}}});
    if(F.low&&S.low)S.low.split(' ').forEach((n,i)=>put(i*P.bar,'cello',midi(n),P.bar,.2*arch(i*P.bar),.35));
    /* struck notes ring on, but not into a neighbour that would rub */
    if(S.mel&&F.lead)for(const[j,e]of line1(S.mel).entries()){if(e.n===null)continue;const nx=line1(S.mel)[j+1]?.n;const up=F.high&&e.b<8*P.bar?12:0,g=(.5+(e.n-72)*.009)*arch(e.b)*(e.b%P.bar===0?1.06:e.b%1?.84:.96)*(F.lead==='guitar'?2.3:F.lead==='felt'?1.3:1),hold=F.lead==='felt'||F.lead==='guitar'||F.lead==='vibes'||F.lead==='glass'?(nx&&nx!==e.n&&Math.abs(nx-e.n)<3?e.d+.15:Math.max(e.d,2)):e.d;
      put(e.b,F.lead,e.n+up,hold,g*(up?.78:1),.15,.008);
      if(up)put(e.b,F.lead,e.n,hold,g*.5,.05,.02);
      if(F.s==='A'&&F.lead==='guitar'&&e.d>=2)put(e.b,'vibes',e.n+12,e.d,g*.22,.4,.02)}}
  return{L:L.sort((a,b)=>a[0]-b[0]),B,end:t}}
/* instruments. Plucked and struck ones are worked out once as a recording of every third note, and then only played back, which is light for the phone */
const RATE=32000,hz=n=>440*2**((n-69)/12);
const noise=s=>()=>{s=s*16807%2147483647;return s/1073741823.5-1};
/* a string: a short burst runs round a loop that softens it a little each time. at = where it is plucked, soft = how dark the burst is, ring = seconds, dull = how fast the high part dies */
function pluck(n,{at,soft,ring,dull:D,body}){const f=hz(n),dull=D/(1+(f/300)**1.5),N=Math.round(RATE/f-dull),T=ring*2**((55-n)/30),len=Math.ceil(RATE*Math.min(5,T*.95)),g=10**(-3/(f*T)),rnd=noise(n*7919+3),d=new Float32Array(N),y=new Float32Array(len);
  let a=0,b=0,m=0;for(let i=0;i<N;i++){a+=(rnd()-a)*soft;b+=(a-b)*soft;d[i]=b}for(let i=0;i<N;i++)m+=d[i]/N;
  const k=Math.max(1,Math.round(N*at)),e=d.map((v,i)=>v-m-(d[(i-k+N)%N]-m));let p=0,top=0;for(const v of e)p=Math.max(p,Math.abs(v));for(let i=0;i<N;i++)e[i]/=p;
  let j=0,prev=0;for(let i=0;i<len;i++){const v=e[j];y[i]=v;e[j]=g*((1-dull)*v+dull*prev);prev=v;j=j+1===N?0:j+1}
  if(body)for(const[F,q,mix]of body){const r=Math.exp(-Math.PI*F/q/RATE),c=2*r*Math.cos(2*Math.PI*F/RATE);let u=0,w=0;const G=(1-r)*mix;const o=new Float32Array(len);for(let i=0;i<len;i++){const v=y[i]*G*2+c*u-r*r*w;w=u;u=v;o[i]=v}for(let i=0;i<len;i++)y[i]+=o[i]}
  for(let i=0;i<len;i++)top=Math.max(top,Math.abs(y[i]));const fade=RATE*.25;for(let i=0;i<len;i++)y[i]*=Math.min(1,i/40)*Math.min(1,(len-i)/fade)/top;
  return{y,f:RATE/(N+dull)}}
/* bells, bars and piano strings: a sum of tones that die away, each [times the note, loudness, seconds to fade] */
function ring(n,parts,{secs,attack,thump=0,R:RATE=32000}){const f=hz(n),len=Math.ceil(RATE*secs),y=new Float32Array(len);
  for(const[r,a,T,ph=0]of parts){const w=2*Math.PI*f*r/RATE;if(w>2.6||a<1e-4)continue;const k=Math.exp(-1/(T*RATE)),c=2*k*Math.cos(w),k2=k*k;let u=a*Math.sin(ph),v=a*Math.sin(ph-w)/k;for(let i=0;i<len;i++){y[i]+=u;const x=c*u-k2*v;v=u;u=x}}
  if(thump){const rnd=noise(n*31+7);let a=0,b=0;for(let i=0;i<RATE*.12;i++){a+=(rnd()-a)*.07;b+=(a-b)*.07;y[i]+=b*thump*Math.exp(-i/(RATE*.022))}}
  let top=0;const A=attack*RATE,fade=RATE*.4;for(let i=0;i<len;i++){if(i<A)y[i]*=.5-.5*Math.cos(Math.PI*i/A);if(len-i<fade)y[i]*=(len-i)/fade;top=Math.max(top,Math.abs(y[i]))}for(let i=0;i<len;i++)y[i]/=top;
  return{y,f,R:RATE}}
const piano=n=>{const f=hz(n),B=.00022*2**((n-50)/14),T=3.4*2**((48-n)/17),P=[];for(let k=1;k<=12;k++){const a=k**-1.15*Math.abs(Math.sin(Math.PI*k*.123))/.38*Math.exp(-k*f/1050),s=k*Math.sqrt(1+B*k*k),D=T/(1+.32*(k-1));P.push([s,a*.62,D*.2],[s*1.00022,a*.24,D],[s*.99981,a*.2,D*.85,.4])}return ring(n,P,{secs:Math.min(5.5,T*1.7),attack:.007,thump:2.4,R:16000})};
const MADE={
  guitar:n=>pluck(n,{at:.17,soft:.4,ring:3.6,dull:.42,body:[[104,7,.45],[208,9,.6],[410,11,.4]]}),
  harp:n=>pluck(n,{at:.38,soft:.36,ring:4.6,dull:.3,body:[[180,5,.4]]}),
  felt:piano,
  vibes:n=>ring(n,[[1,1,1.5*2**((72-n)/24)],[1.0015,.25,1.9],[3.98,.16,.34],[9.8,.035,.07]],{secs:4,attack:.004,thump:.5}),
  glass:n=>ring(n,[[1,1,1.7],[1.003,.5,1.5],[2.01,.12,1],[2.76,.1,.5],[5.4,.03,.2]],{secs:5,attack:.03}),
  drop:n=>ring(n,[[1,1,.36],[2.02,.1,.2],[3.98,.1,.1]],{secs:1.6,attack:.003,thump:.35})};
/* level, how much goes to the room, how bright */
const MIX={guitar:[.5,.28,4600],harp:[.44,.5,5000],felt:[.8,.34,3200],vibes:[.42,.5,5000],glass:[.52,.8,6000],drop:[.62,.45,9000],flute:[.34,.55,2600],cello:[.5,.45,1500],strings:[.4,.7,1300]};
const WAVES={flute:[1,.3,.11,.035,.012],cello:[1,.62,.5,.3,.24,.15,.11,.07,.05,.035,.02],strings:[1,.5,.36,.24,.17,.12,.09,.06,.045,.03]};
function player(ac){
  const out=ac.createDynamicsCompressor();out.threshold.value=-12;out.knee.value=12;out.ratio.value=4;out.attack.value=.01;out.release.value=.3;out.connect(ac.destination);
  /* the room: a few early echoes, then a long soft tail whose high part dies first */
  const room=ac.createConvolver();room.connect(out);
  {const R=ac.sampleRate,n=Math.floor(R*2.9),B=ac.createBuffer(2,n,R);for(let c=0;c<2;c++){const d=B.getChannelData(c),rnd=noise(c*977+11),p=Math.floor(R*.021);let y=0,a=.5,e=1;const ka=Math.exp(-1.6/R),ke=Math.exp(-2.7/R),up=R*.03;
      for(let i=p;i<n;i++){y+=(rnd()-y)*(a>.06?a:.06);a*=ka;e*=ke;d[i]=i-p<up?y*e*(i-p)/up:y*e}
      for(const[ms,g]of c?[[13,.5],[29,.35],[41,.24]]:[[17,.5],[23,.38],[47,.22]])d[Math.floor(R*ms/1000)]+=g}room.buffer=B}
  const waves={};for(const k in WAVES)waves[k]=ac.createPeriodicWave(new Float32Array(WAVES[k].length+1),new Float32Array([0,...WAVES[k]]));
  const hiss=(()=>{const B=ac.createBuffer(1,RATE*2,RATE),d=B.getChannelData(0),rnd=noise(5);for(let i=0;i<d.length;i++)d[i]=rnd();return B})();
  const shelf={},root=n=>Math.round(n/3)*3;
  const take=(k,n)=>{const id=k+root(n);if(!shelf[id]){const m=MADE[k](root(n)),b=ac.createBuffer(1,m.y.length,m.R||RATE);b.copyToChannel(m.y,0);shelf[id]={b,f:m.f}}return shelf[id]};
  const has=(k,n)=>!MADE[k]||!!shelf[k+root(n)];
  /* one place in the mix for a piece, or for the touch sounds: each voice gets its own level and its own share of the room */
  const bus=v=>{const dry=ac.createGain(),wet=ac.createGain();dry.gain.value=wet.gain.value=v;dry.connect(out);wet.connect(room);const ways={};
    return{dry,wet,way(k){if(!ways[k]){const g=ac.createGain(),w=ac.createGain();g.gain.value=MIX[k][0];w.gain.value=MIX[k][1];g.connect(dry);g.connect(w);w.connect(wet);ways[k]=g}return ways[k]},
      fade(s){const t=ac.currentTime;for(const g of[dry.gain,wet.gain]){g.cancelScheduledValues(t);g.setValueAtTime(g.value,t);g.linearRampToValueAtTime(0,t+s)}},cut(){dry.disconnect();wet.disconnect()}}};
  function note(to,t,k,n,d,g,p){const e=ac.createGain(),F=ac.createBiquadFilter(),q=ac.createStereoPanner?ac.createStereoPanner():null,G=e.gain,f=hz(n);F.type='lowpass';F.Q.value=.4;F.connect(e);if(q){q.pan.value=p;e.connect(q);q.connect(to.way(k))}else e.connect(to.way(k));
    const bye=s=>{s.onended=()=>{e.disconnect();q?.disconnect()}};
    if(MADE[k]){const m=take(k,n),s=ac.createBufferSource();s.buffer=m.b;s.hz=f;s.voice=k;s.playbackRate.value=f/m.f;F.frequency.value=Math.min(ac.sampleRate*.45,MIX[k][2]*(.45+1.3*g)+f);s.connect(F);
      const off=t+d+(k==='felt'?.12:.3);G.setValueAtTime(g,t);G.setValueAtTime(g,off);G.setTargetAtTime(0,off,k==='felt'?.16:.3);bye(s);s.start(t);s.stop(off+1.8);return}
    const S=k==='strings',C=k==='cello',a=S?Math.min(1.1,d*.4):C?.14:.075,r=S?1.1:C?.3:.13,end=t+d+r*5;F.frequency.value=MIX[k][2]+f*(S?.5:1);
    G.setValueAtTime(0,t);G.linearRampToValueAtTime(g*(S?1:.8),t+a);if(!S){G.linearRampToValueAtTime(g,t+Math.max(a+.02,d*.55));G.linearRampToValueAtTime(g*.82,t+Math.max(a+.04,d))}else G.setValueAtTime(g,t+Math.max(a,d));G.setTargetAtTime(0,t+Math.max(a+.05,d),r);
    const v=ac.createOscillator(),vg=ac.createGain();v.frequency.value=S?4.3+Math.random()*.6:5.1+Math.random()*.4;vg.gain.setValueAtTime(0,t);vg.gain.linearRampToValueAtTime(0,t+.22);vg.gain.linearRampToValueAtTime(S?4:C?11:9,t+.75);v.connect(vg);v.start(t);v.stop(end);
    (S?[-8,7]:C?[-3,4]:[0]).forEach((cent,i)=>{const o=ac.createOscillator();o.setPeriodicWave(waves[k]);o.frequency.value=f;o.detune.value=cent;o.hz=f;o.voice=k;vg.connect(o.detune);const x=ac.createGain();x.gain.value=S||C?.55:1;o.connect(x);x.connect(F);if(!i)bye(o);o.start(t);o.stop(end)});
    if(k==='flute'){const s=ac.createBufferSource(),b=ac.createBiquadFilter(),h=ac.createGain();s.buffer=hiss;s.loop=true;b.type='bandpass';b.frequency.value=f*2;b.Q.value=1.2;h.gain.setValueAtTime(.11,t);h.gain.linearRampToValueAtTime(.035,t+.16);s.connect(b);b.connect(h);h.connect(e);s.start(t,Math.random());s.stop(end)}}
  /* waves on a shore: soft noise that swells and draws back, the two sides not quite together */
  function sea(b){const all=[];[[-.7,11,.085],[.7,13.7,.075]].forEach(([p,T,lv],i)=>{const s=ac.createBufferSource(),lo=ac.createBiquadFilter(),hi=ac.createBiquadFilter(),g=ac.createGain(),l=ac.createOscillator(),m=ac.createGain(),h=ac.createGain(),q=ac.createStereoPanner?ac.createStereoPanner():ac.createGain();
      s.buffer=hiss;s.loop=true;s.playbackRate.value=i?.83:1;lo.type='lowpass';lo.frequency.value=620;lo.Q.value=.2;hi.type='highpass';hi.frequency.value=110;g.gain.value=lv*.55;l.frequency.value=1/T;m.gain.value=lv*.45;h.gain.value=330;if(q.pan)q.pan.value=p;
      l.connect(m);m.connect(g.gain);l.connect(h);h.connect(lo.frequency);s.connect(hi);hi.connect(lo);lo.connect(g);g.connect(q);q.connect(b.dry);s.start();l.start();all.push(s,l)});return()=>all.forEach(x=>x.stop())}
  return{ac,note,bus,sea,take,has}}
/* what the app uses. music(0-3), touch(height 0-1, side 0-1), clear(), done(), rest(true) while an ad is on or the app is away */
const Sound=(()=>{let S=null,want=0,now=null,timer=0,away=false,tb=null,prev=-1,job=0;
  const LOUD=.5,stop=()=>{if(!now)return;const n=now;now=null;clearTimeout(job);n.b.fade(.7);setTimeout(()=>{n.b.cut();n.sea?.()},900)};
  const load=(k,pass)=>{const s=score(PIECES[k-1],pass);return{L:s.L,B:s.B,end:s.end,i:0}};
  const tick=()=>{if(!now||now.hold||S.ac.state!=='running')return;const t=S.ac.currentTime+1.3;for(;;){const x=now.L[now.i];if(!x){const e=now.end;now.was=[now.t0,now.B];Object.assign(now,load(now.k,++now.pass));now.t0+=e;continue}if(now.t0+x[0]>t)break;now.i++;const at=now.t0+x[0]+(Math.random()-.5)*.014;if(at>S.ac.currentTime-.05)S.note(now.b,Math.max(at,S.ac.currentTime),x[1],x[2],x[3],x[4]*(.93+Math.random()*.14),x[5])}};
  /* the instruments are made one note at a time, in the order the piece needs them, so the screen never waits; the music begins when the first two seconds are ready */
  const ready=n=>{const q=[],seen=new Set;let early=0;for(const x of n.L){const id=x[1]+Math.round(x[2]/3);if(S.has(x[1],x[2])||seen.has(id))continue;seen.add(id);q.push([x[1],x[2]]);if(x[0]<2)early=q.length}
    const step=()=>{if(now!==n)return;if(n.hold&&early--<1){n.hold=false;n.t0=S.ac.currentTime+.15;tick()}if(!q.length)return;S.take(...q.shift());job=setTimeout(step,n.hold?4:30)};step()};
  const play=()=>{if(!S||now?.k===want||!want&&!now)return;stop();if(!want)return;const b=S.bus(LOUD*PIECES[want-1].loud);now={k:want,b,pass:0,hold:true,t0:1e9,...load(want,0)};if(PIECES[want-1].kind==='sea')now.sea=S.sea(b);ready(now)};
  const on=()=>{if(away||document.hidden)return;if(!S){const A=window.AudioContext||window.webkitAudioContext;if(!A)return;try{if(navigator.audioSession)navigator.audioSession.type='ambient'}catch{} /* iPhone: quiet with the silent switch, and never stops the person's own music */
      try{S=player(new A)}catch{return}tb=S.bus(.5);timer=setInterval(tick,300)}
    if(S.ac.state!=='running')S.ac.resume().then(play,()=>{});play()};
  const sleep=()=>{if(S&&(away||document.hidden))S.ac.suspend().catch(()=>{});else if(S)on()};
  const ping=(n,g,p,late=0)=>{if(S?.ac.state==='running')S.note(tb,S.ac.currentTime+.005+late,'drop',n,1,g,p)};
  /* a touch note that would rub against the chord of this moment slides to the chord's own note beside it */
  const chord=()=>{if(!now)return[];const t=S.ac.currentTime,[z,B]=t<now.t0&&now.was?now.was:[now.t0,now.B];let c=[];for(const b of B)if(z+b[0]<=t+.05)c=b[1];else break;return c.map(n=>n%12)};
  const step=i=>{const P=PIECES[(want||1)-1].penta,n=60+P[i%5]+12*Math.floor(i/5),c=chord();return c.includes(n%12)?n:c.includes((n+11)%12)?n-1:c.includes((n+1)%12)?n+1:n};
  document.addEventListener('visibilitychange',sleep);
  return{on,music(k){want=k;if(S)play()},rest(v){away=v;sleep()},
    /* high in the picture = high note, left = left ear; the notes always fit the piece that is playing */
    touch(up,side){let i=Math.max(0,Math.min(10,Math.round(up*10)));if(i===prev)i=i>9?i-1:i+(Math.random()<.5&&i?-1:1);prev=i;ping(step(i),.5,(side-.5)*1.1)},
    clear(){ping(step(0)-12,.34,0)},
    done(){[0,2,4,5,7,10].forEach((i,j)=>ping(step(i),.42,(j-2.5)*.2,.12+j*.13))},
    state:()=>({on:S?.ac.state||'off',piece:now?.k||0,notes:now?.i||0,pass:now?.pass||0})}})();
