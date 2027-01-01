import sys
d=sys.argv[1];geo=sys.argv[2]
p=d+'/native.js';h=open(p).read()
a="return AdMob.requestConsentInfo()";assert h.count(a)==1
h=h.replace(a,"return AdMob.requestConsentInfo("+("{debugGeography:1}" if geo=='eea' else '')+").then(function(i){ADLOG.push('info '+JSON.stringify(i));return i})")
a="var warm = function () {";assert h.count(a)==1;h=h.replace(a,a+"ADLOG.push('warm plug:'+!!AdMob+' line:'+navigator.onLine+' busy:'+loading);")
a="var ad = function () {";assert h.count(a)==1;h=h.replace(a,a+"ADLOG.push('ad');")
a="started = null; throw e;";assert h.count(a)==1;h=h.replace(a,"ADLOG.push('start failed '+(e&&e.message||e));"+a)
a="loadedAt = Date.now(); }).catch(function () {})";assert h.count(a)==1;h=h.replace(a,"loadedAt = Date.now(); ADLOG.push('LOADED'); }).catch(function (e) {ADLOG.push('no ad '+(e&&e.message||e))})")
a="if (showing) showing.seen = true;";assert h.count(a)==1;h=h.replace(a,"ADLOG.push('SHOWN');"+a)
open(p,'w').write("window.ADLOG=[];window.addEventListener('DOMContentLoaded',function(){try{var k='bobcolor.shop';if(!localStorage[k])localStorage[k]=JSON.stringify({own:[],spent:480})}catch(e){}var D=document.createElement('div');D.style='position:fixed;left:0;top:0;width:100%;font:7px monospace;pointer-events:none;z-index:99;color:#888';document.body.append(D);setInterval(function(){D.textContent='DBG '+ADLOG.join(' ; ')+' ; '+(localStorage['bobcolor.shop']||'')},300)});\n"+h)
