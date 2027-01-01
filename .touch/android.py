import re,subprocess,sys,time
def adb(*a):
    try: return subprocess.run(['adb',*a],capture_output=True,text=True,timeout=40,errors='replace').stdout
    except subprocess.TimeoutExpired: return ''
adb('install','-r',sys.argv[1]); adb('logcat','-c'); adb('logcat','-G','8M')
adb('shell','monkey','-p','com.bobscoloringbook.app','-c','android.intent.category.LAUNCHER','1')
end=time.time()+260; seen=''
while time.time()<end:
    adb('shell','uiautomator','dump','/sdcard/u.xml'); x=adb('shell','cat','/sdcard/u.xml')
    L=[(t or d,b) for t,d,b in re.findall(r'text="([^"]*)"[^>]*?content-desc="([^"]*)"[^>]*?bounds="([^"]*)"',x)]
    now=' | '.join(t[:30] for t,_ in L if t)[:260]
    if now!=seen: print('TOUCH| screen',now,flush=True); seen=now
    for t,b in L:
        if t in('Consent','Close','Close ad','Close Ad','Wait') or t.startswith('Interstitial close'):
            x1,y1,x2,y2=map(int,re.findall(r'\d+',b)); adb('shell','input','tap',str((x1+x2)//2),str((y1+y2)//2)); print('TOUCH| pressed',t,flush=True); break
    time.sleep(3)
for l in adb('logcat','-d').splitlines():
    if re.search(r'ADS |TypeError|Create CdvPurchase|shop:|FATAL|UserMessagingPlatform|Billing',l): print('LOG|',l[:380])
