/* Music and touch sounds, played by the phone itself from the notes below: no sound files, no internet.
   The three pieces were written for this app. A piece = beats per minute, beats per bar, chords (one per bar) and a tune (note:beats, r = rest). */
const PIECES=[
 {bpm:84,bar:3,kind:'garden',penta:[7,9,11,14,16],form:'ABCB',
  A:['G3 B3 D4|E3 G3 D4|C3 G3 E4|D3 A3 F#4|G3 B3 D4|B2 F#3 D4|C3 G3 E4|D3 A3 F#4','B4:1.5 D5:.5 G5:1 F#5:1 E5:2 E5:1.5 D5:.5 C5:1 A4:3 B4:1.5 D5:.5 A5:1 F#5:1 D5:2 E5:1 G5:1 E5:1 D5:3'],
  B:['G3 B3 D4|E3 G3 D4|C3 G3 E4|D3 A3 F#4|G3 B3 D4|B2 F#3 D4|D3 A3 C4|G2 D3 B3','B4:1.5 D5:.5 G5:1 F#5:1 E5:2 E5:1.5 D5:.5 C5:1 A4:3 B4:1.5 D5:.5 A5:1 F#5:1 D5:2 A4:1.5 C5:.5 B4:1 G4:3'],
  C:['E3 B3 G4|B2 F#3 D4|C3 G3 E4|G2 D3 B3|A2 E3 C4|E3 B3 G4|C3 G3 E4|D3 A3 F#4','G5:2 F#5:1 D5:2 B4:1 C5:1 E5:1 G5:1 D5:3 E5:1.5 D5:.5 C5:1 B4:2 E5:1 G4:1 C5:1 E5:1 D5:2 A4:1']},
 {bpm:56,bar:4,kind:'sea',penta:[2,4,6,9,11],form:'AB',
  A:['D3 A3 C#4 F#4|=|G2 D3 B3 F#4|=|B2 F#3 A3 D4|=|A2 E3 A3 D4|A2 E3 A3 C#4','F#5:2 A5:2 E5:4 D5:1.5 F#5:.5 B4:2 r:4 D5:2 F#5:1 E5:1 B4:3 r:1 A4:1 D5:1 E5:2 C#5:4'],
  B:['E3 B3 D4 G4|=|G2 D3 B3 F#4|=|D3 A3 D4 F#4|=|A2 E3 G3 D4|=','G5:2 F#5:1 E5:1 B4:4 D5:1 B4:1 A5:2 F#5:4 A5:1.5 F#5:.5 E5:2 D5:4 E5:2 D5:1 B4:1 A4:3 r:1']},
 {bpm:63,bar:4,kind:'piano',penta:[5,7,9,12,14],form:'ABC',
  A:['D3 A3 D4 F4|Bb2 F3 Bb3 D4|F3 C4 G4 A4|E3 C4 G4 C5|D3 A3 D4 F4|Bb2 F3 Bb3 D4|G2 D3 Bb3 F4|C3 G3 Bb3 F4','A4:1 D5:1 E5:1.5 F5:.5 F5:1 D5:3 C5:1 F5:1 G5:1.5 A5:.5 G5:3 E5:1 F5:1.5 E5:.5 D5:2 D5:1 C5:1 Bb4:2 Bb4:1 D5:1 F5:1 D5:1 C5:4'],
  B:['D3 A3 D4 F4|Bb2 F3 Bb3 D4|F3 C4 G4 A4|E3 C4 G4 C5|D3 A3 D4 F4|Bb2 F3 Bb3 D4|G2 D3 Bb3 F4|C3 G3 Bb3 E4','A4:1 D5:1 E5:1.5 F5:.5 F5:1 D5:3 C5:1 F5:1 G5:1.5 A5:.5 G5:3 E5:1 F5:1.5 E5:.5 D5:2 D5:1 C5:1 Bb4:2 Bb4:1 A4:1 G4:1 Bb4:1 E5:2 C5:2'],
  C:['Bb2 F3 A3 D4|C3 G3 C4 E4|A2 E3 G3 C4|D3 A3 C4 F4|G2 D3 Bb3 F4|C3 G3 Bb3 E4|F2 C3 A3 C4|F2 C3 A3 C4','D5:2 A5:2 G5:1.5 E5:.5 C5:2 E5:2 G5:2 F5:1 E5:1 D5:2 Bb4:1 D5:1 F5:2 E5:1.5 D5:.5 C5:2 A4:2 C5:2 F5:4']}];
const midi=n=>{const m=/^([A-G])([#b]?)(\d)$/.exec(n);return 12*(+m[3]+1)+{C:0,D:2,E:4,F:5,G:7,A:9,B:11}[m[1]]+(m[2]==='#'?1:m[2]==='b'?-1:0)};
/* every note of one time through: [seconds, voice, midi, seconds long, loudness, left-right] */
function score(P,quiet){const b=60/P.bpm,L=[];let t=0;
  [...P.form].forEach((s,k)=>{const[ch,tune]=P[s],T=t;let last;ch.split('|').forEach((c,i)=>{const same=c==='=',N=same?last:last=c.split(' ').map(midi),at=T+i*P.bar*b,put=(q,v,n,d,g,p)=>L.push([at+q*b,v,n,d*b,g,p]);
      if(P.kind==='garden'){put(0,'bass',N[0],2.6,.5,0);[1,1.5,2,2.5].forEach((q,j)=>put(q,'harp',N[[1,2,1,2][j]]+(j===3?12:0),1.5,.2-j*.02,j%2?.35:-.35))}
      else if(P.kind==='sea'){if(!same){const d=ch.split('|')[i+1]==='='?8:4;put(0,'bass',N[0],d,.42,0);N.slice(1).forEach((n,j)=>put(0,'pad',n,d,.16,(j-1)*.5))}else put(2,'harp',N[2]+12,3,.1,-.5)}
      else{put(0,'bass',N[0],3.6,.3,0);[0,.5,1,1.5,2,3].forEach((q,j)=>put(q,'felt',N[[0,1,2,3,2,1][j]],2.4,j?.2:.3,-.2+j*.07))}
      t=at+P.bar*b});
    if(!(quiet&&!k)){let q=T;for(const x of tune.split(' ')){const[n,d]=x.split(':'),s=d*b;if(n!=='r')L.push([q,P.kind==='garden'?'box':P.kind==='sea'?'glass':'felt',midi(n),Math.max(s,1)*1.25,.46,.1]);q+=s}}});
  return{L:L.sort((a,b)=>a[0]-b[0]),end:t+P.bar*b}}
const VOICE={bass:{w:[1,.22,.05],a:.03,d:1.6},harp:{w:[1,.3,.16,.06,.03],a:.006,d:.9},box:{w:[1,.05,.2,.02,.05],a:.004,d:1.1},felt:{w:[1,.42,.16,.09,.03,.02],a:.012,d:1.3},glass:{w:[1,.03,.1],a:.03,d:1.8},pad:{w:[1,.3,.18,.08],a:1.6,d:0},drop:{w:[1,.1,.02,.06],a:.003,d:.42}};
function player(ac){
  const out=ac.createDynamicsCompressor();out.threshold.value=-10;out.ratio.value=8;out.connect(ac.destination);
  const dry=ac.createGain(),wet=ac.createConvolver(),wg=ac.createGain();wg.gain.value=.5;dry.connect(out);wet.connect(wg);wg.connect(out);
  {const R=ac.sampleRate,n=Math.floor(R*2.2),B=ac.createBuffer(2,n,R);for(let c=0;c<2;c++){const d=B.getChannelData(c);let y=0;for(let i=0;i<n;i++){y+=((Math.random()*2-1)-y)*(.45-.35*i/n);d[i]=y*Math.exp(-4.6*i/n)}}wet.buffer=B}
  const waves={};for(const k in VOICE){const w=VOICE[k].w;waves[k]=ac.createPeriodicWave(new Float32Array(w.length+1),new Float32Array([0,...w]),{disableNormalization:true})}
  function note(bus,t,k,n,d,g,p){const V=VOICE[k],o=ac.createOscillator(),e=ac.createGain(),q=ac.createStereoPanner?ac.createStereoPanner():null;o.setPeriodicWave(waves[k]);o.frequency.value=440*2**((n-69)/12);o.detune.value=(Math.random()-.5)*5;
    const soft=g*(n>76?.72:1),G=e.gain;let end;G.setValueAtTime(0,t);
    if(V.d){G.linearRampToValueAtTime(soft,t+V.a);const fall=V.d*2**((60-n)/36);G.setTargetAtTime(0,t+V.a,fall*.6);const off=Math.max(d,fall);G.setTargetAtTime(0,t+off,.12);end=t+off+.9}
    else{G.linearRampToValueAtTime(soft,t+Math.min(V.a,d*.4));G.setValueAtTime(soft,t+d*.75);G.linearRampToValueAtTime(0,end=t+d+1.4)}
    o.connect(e);if(q){q.pan.value=p;e.connect(q);q.connect(bus)}else e.connect(bus);o.start(t);o.stop(end);o.onended=()=>{e.disconnect();q?.disconnect()}}
  const bus=v=>{const b=ac.createGain();b.gain.value=v;b.connect(dry);b.connect(wet);return b};
  /* waves on a shore: soft noise that swells and draws back */
  function sea(b){const n=ac.sampleRate*4,B=ac.createBuffer(1,n,ac.sampleRate),d=B.getChannelData(0);let y=0;for(let i=0;i<n;i++){y+=((Math.random()*2-1)-y)*.12;d[i]=y}for(let i=0;i<2000;i++)d[i]=d[i]*i/2000+d[n-2000+i]*(1-i/2000);
    const s=ac.createBufferSource(),f=ac.createBiquadFilter(),g=ac.createGain(),l=ac.createOscillator(),m=ac.createGain(),h=ac.createGain();s.buffer=B;s.loop=true;s.loopEnd=(n-2000)/ac.sampleRate;f.type='lowpass';f.frequency.value=650;g.gain.value=.11;l.frequency.value=1/11;m.gain.value=.08;h.gain.value=330;l.connect(m);m.connect(g.gain);l.connect(h);h.connect(f.frequency);s.connect(f);f.connect(g);g.connect(b);s.start();l.start();return()=>{s.stop();l.stop()}}
  return{ac,note,bus,sea}}
/* what the app uses. music(0-3), touch(height 0-1, side 0-1), clear(), done(), rest(true) while an ad is on or the app is away */
const Sound=(()=>{let S=null,want=0,now=null,timer=0,away=false,tb=null,prev=-1;
  const LOUD=.42,stop=()=>{if(!now)return;const n=now,t=S.ac.currentTime;now=null;n.b.gain.cancelScheduledValues(t);n.b.gain.setValueAtTime(n.b.gain.value,t);n.b.gain.linearRampToValueAtTime(0,t+.7);setTimeout(()=>{n.b.disconnect();n.sea?.()},900)};
  const tick=()=>{if(!now||S.ac.state!=='running')return;const t=S.ac.currentTime+1.3;for(;;){const x=now.L[now.i];if(!x){now.t0+=now.end;now.pass++;const s=score(PIECES[now.k-1],now.pass%2===1);now.L=s.L;now.i=0;continue}if(now.t0+x[0]>t)break;now.i++;const at=now.t0+x[0]+Math.random()*.012;if(at>S.ac.currentTime-.05)S.note(now.b,Math.max(at,S.ac.currentTime),...x.slice(1,4),x[4]*(.88+Math.random()*.2),x[5])}};
  const play=()=>{if(!S||now?.k===want||!want&&!now)return;stop();if(!want)return;const s=score(PIECES[want-1]),b=S.bus(LOUD);now={k:want,b,L:s.L,end:s.end,i:0,pass:0,t0:S.ac.currentTime+.35};if(PIECES[want-1].kind==='sea')now.sea=S.sea(b);tick()};
  const on=()=>{if(away||document.hidden)return;if(!S){const A=window.AudioContext||window.webkitAudioContext;if(!A)return;try{if(navigator.audioSession)navigator.audioSession.type='ambient'}catch{} /* iPhone: quiet with the silent switch, and never stops the person's own music */
      try{S=player(new A)}catch{return}tb=S.bus(.5);timer=setInterval(tick,300)}
    if(S.ac.state!=='running')S.ac.resume().then(play,()=>{});play()};
  const sleep=()=>{if(S&&(away||document.hidden))S.ac.suspend().catch(()=>{});else if(S)on()};
  const ping=(n,g,p,late=0)=>{if(S?.ac.state==='running')S.note(tb,S.ac.currentTime+.005+late,'drop',n,1,g,p)};
  const step=i=>{const P=PIECES[(want||1)-1].penta;return 60+P[i%5]+12*Math.floor(i/5)};
  document.addEventListener('visibilitychange',sleep);
  return{on,music(k){want=k;if(S)play()},rest(v){away=v;sleep()},
    /* high in the picture = high note, left = left ear; the notes always fit the piece that is playing */
    touch(up,side){let i=Math.max(0,Math.min(10,Math.round(up*10)));if(i===prev)i=i>9?i-1:i+(Math.random()<.5&&i?-1:1);prev=i;ping(step(i),.5,(side-.5)*1.1)},
    clear(){ping(step(0)-12,.34,0)},
    done(){[0,2,4,5,7,10].forEach((i,j)=>ping(step(i),.42,(j-2.5)*.2,.12+j*.13))},
    state:()=>({on:S?.ac.state||'off',piece:now?.k||0,notes:now?.i||0,pass:now?.pass||0})}})();
