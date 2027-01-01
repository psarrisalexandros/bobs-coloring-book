import sys
d=sys.argv[1];geo=sys.argv[2]
p=d+'/native.js';h=open(p).read()
a="AdMob.requestConsentInfo()";assert h.count(a)==1
h=h.replace(a,"AdMob.requestConsentInfo("+("{debugGeography:1}" if geo=='eea' else '')+").then(function(i){ADLOG.push('info '+JSON.stringify(i));return i})")
a="var warm = function () {";assert h.count(a)==1;h=h.replace(a,a+"ADLOG.push('warm plug:'+!!AdMob+' line:'+navigator.onLine+' busy:'+loading);")
a="var ad = function () {";assert h.count(a)==1;h=h.replace(a,a+"ADLOG.push('ad');")
a="started = null; throw e;";assert h.count(a)==1;h=h.replace(a,"ADLOG.push('start failed '+(e&&e.message||e));"+a)
a="loadedAt = Date.now(); }).catch(function () {})";assert h.count(a)==1;h=h.replace(a,"loadedAt = Date.now(); ADLOG.push('LOADED'); }).catch(function (e) {ADLOG.push('no ad '+(e&&e.message||e))})")
a="if (showing) showing.seen = true;";assert h.count(a)==1;h=h.replace(a,"ADLOG.push('SHOWN');"+a)
drive="""
localStorage['bobcolor.shop']=JSON.stringify({own:[],spent:480});
window.ADLOG={push:function(t){console.log('ADS '+Math.round(performance.now()/1000)+'s '+t)}};
window.addEventListener('load',function(){var n=0,go=function(){
  document.querySelectorAll('dialog[open]').forEach(function(d){d.close()});
  var b=document.querySelector('[data-id='+['cat','dog'][n%2]+']');n++;ADLOG.push('round '+n+' '+!!b+' '+localStorage['bobcolor.shop']);if(b)b.click();
  setTimeout(function(){document.querySelector('#back').click()},1500)};
  setTimeout(go,8000);setInterval(go,35000)});
"""
open(p,'w').write(drive+h)
