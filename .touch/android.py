import base64,io,re,subprocess,sys,time
from PIL import Image
def shot(name):
    b=subprocess.run(['adb','exec-out','screencap','-p'],capture_output=True,timeout=40).stdout
    im=Image.open(io.BytesIO(b)).convert('RGB');im.thumbnail((700,700));o=io.BytesIO();im.save(o,'JPEG',quality=55)
    print('SHOT|'+name+'|'+base64.b64encode(o.getvalue()).decode(),flush=True)
def adb(*a):
    try: return subprocess.run(['adb',*a],capture_output=True,text=True,timeout=40,errors='replace').stdout
    except subprocess.TimeoutExpired: return ''
adb('install','-r',sys.argv[1]); adb('logcat','-c'); adb('logcat','-G','8M')
adb('shell','monkey','-p','com.bobscoloringbook.app','-c','android.intent.category.LAUNCHER','1')
end=time.time()+300; seen=''; n=0
while time.time()<end:
    adb('shell','uiautomator','dump','/sdcard/u.xml'); x=adb('shell','cat','/sdcard/u.xml')
    L=[(t or d,b) for t,d,b in re.findall(r'text="([^"]*)"[^>]*?content-desc="([^"]*)"[^>]*?bounds="([^"]*)"',x)]
    now=' | '.join(t[:30] for t,_ in L if t)[:260]
    if now!=seen: print('TOUCH| screen',now,flush=True); seen=now
    if 'asks for yo' in now:   # the button's own text has no width in the dump, so press where it is drawn
        n+=1
        if n<4: shot('before%d'%n)
        adb('shell','input','tap','540',str(int(2400*483/700))); print('TOUCH| pressed the consent button',flush=True); time.sleep(2)
        if n<4: shot('after%d'%n)
        continue
    for t,b in L:
        if t in('Consent','Close','Close ad','Close Ad','Wait') or t.startswith('Interstitial close'):
            x1,y1,x2,y2=map(int,re.findall(r'\d+',b))
            if x2-x1<20 or y2-y1<20: continue
            n+=1
            if n<7: shot('before%d'%n)
            adb('shell','input','tap',str((x1+x2)//2),str((y1+y2)//2)); print('TOUCH| pressed',t,b,flush=True)
            if n<3: time.sleep(1); shot('after%d'%n)
            break
    time.sleep(3)
shot('end')
for l in adb('logcat','-d').splitlines():
    if re.search(r'ADS |shop:|FATAL|Receive consent action|Force finishing|ANR in|Starting BridgeActivity|App (started|stopped|paused|destroyed|resumed)|Displayed com.bobs|Interstitial',l): print('LOG|',l[:380])
