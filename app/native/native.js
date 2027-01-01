/* Bob's Coloring Book: the native layer of the store build. Loaded before the app, and only inside the phone app. It gives the app
     window.BobSave   a copy of all colours in a file on the phone (the app works without internet, and browser storage may be cleared by the phone)
     window.BobPhoto  a finished picture into the phone's photos, or to someone through the phone's share menu
     window.BobStore  real purchases, and a full-screen ad between pictures
   and connects Android's back button and the colour of the status bar. */
(function () {
  'use strict';
  var Cap = window.Capacitor;
  if (!Cap || !Cap.isNativePlatform || !Cap.isNativePlatform()) return;
  var CFG = window.BOB_CONFIG, PLATFORM = Cap.getPlatform();
  var plug = function (name) { try { return Cap.isPluginAvailable(name) ? Cap.registerPlugin(name) : null; } catch (e) { return null; } };
  var wait = function (ms, v) { return new Promise(function (ok) { setTimeout(ok, ms, v); }); };

  /* ---------------- the file ----------------
     Two files, written in turn, so that a phone that switches off in the middle of a save still has the previous one whole. */
  var FS = plug('Filesystem'), FILES = ['bob-colors-a.json', 'bob-colors-b.json'], turn = 0, chain = Promise.resolve();
  if (FS) {
    var at = function (i, more) { return Object.assign({ path: FILES[i], directory: 'LIBRARY', encoding: 'utf8' }, more); };
    window.BobSave = {
      put: function (text) {
        chain = chain.then(function () {
          return FS.writeFile(at(turn, { data: text })).then(function () { turn = 1 - turn; });
        }).catch(function () {});
        return chain;
      },
      get: function () {
        return Promise.all([0, 1].map(function (i) {
          return FS.readFile(at(i)).then(function (r) { var o = JSON.parse(r.data); return { i: i, t: +o.t || 0, text: r.data }; }).catch(function () { return null; });
        })).then(function (l) {
          var best = l.filter(Boolean).sort(function (a, b) { return b.t - a.t; })[0];
          if (!best) return null;
          turn = 1 - best.i;                      /* never write over the newest good copy */
          return best.text;
        });
      }
    };
  }

  /* ---------------- save or send a picture ----------------
     save: into the phone's photos. send: the phone's own share menu. */
  var Photos = plug('Photos'), Share = plug('Share');
  if (FS && Share) {
    var send = function (url, file, title) {
      return FS.writeFile({ path: file, directory: 'CACHE', data: url.split(',')[1] }).then(function (r) {
        return Share.share({ title: title, dialogTitle: title, files: [r.uri] });
      }).then(function () { return 'sent'; });
    };
    window.BobPhoto = {
      send: send,
      save: function (url, file, title) {
        if (!Photos) return send(url, file, title);
        return Photos.save({ data: url.split(',')[1], name: file }).then(function () { return true; }, function (e) {
          if (e && e.message === 'old') return send(url, file, title);      /* before Android 10 */
          throw e;
        });
      }
    };
  }

  /* ---------------- ads ----------------
     Nobody ever waits for an ad: it is shown only if it is already here, otherwise the app simply goes on. */
  var AdMob = plug('AdMob'), UNIT = CFG.ads[PLATFORM], TESTING = !!CFG.ads.testing;
  var started = null, loadedAt = 0, loading = false, showing = null, asks = false;
  /* an answer that never comes must not stop the ads for good: after this long it counts as a no, and the next time asks again */
  var within = function (ms, job) { return Promise.race([job, wait(ms).then(function () { throw new Error('no answer'); })]); };
  var consent = function () {
    /* Google's certified form where the law asks for it, then on iPhone Apple's own question */
    return within(20000, AdMob.requestConsentInfo()).then(function (info) {
      if (info.isConsentFormAvailable && info.status === 'REQUIRED') return AdMob.showConsentForm();
      return info;
    }).then(function (info) {
      asks = !!info && info.privacyOptionsRequirementStatus === 'REQUIRED';
      if (!info || !info.canRequestAds) throw new Error('no consent, no ads');
      if (PLATFORM !== 'ios') return;
      return AdMob.trackingAuthorizationStatus().then(function (r) {
        if (r && r.status === 'notDetermined') return AdMob.requestTrackingAuthorization();
      }).catch(function () {});
    });
  };
  var start = function () {
    if (!started) started = consent().then(function () { return AdMob.initialize({ initializeForTesting: TESTING, maxAdContentRating: 'General' }); })
      .catch(function (e) { started = null; throw e; });
    return started;
  };
  var fresh = function () { return loadedAt && Date.now() - loadedAt < 55 * 60000; };   /* an ad is good for one hour */
  var warm = function () {
    if (!AdMob || !UNIT || loading || fresh() || !navigator.onLine) return;
    loading = true; loadedAt = 0;
    start().then(function () { return within(30000, AdMob.prepareInterstitial({ adId: UNIT, isTesting: TESTING })); })
      .then(function () { loadedAt = Date.now(); }).catch(function () {}).then(function () { loading = false; });
  };
  var over = function (was) { var f = showing; showing = null; if (f) f(was); };
  if (AdMob) {
    AdMob.addListener('interstitialAdShowed', function () { if (showing) showing.seen = true; });
    AdMob.addListener('interstitialAdDismissed', function () { over(true); });
    AdMob.addListener('interstitialAdFailedToShow', function () { over(false); });
  }
  var ad = function () {
    if (showing || !fresh() || !navigator.onLine) { warm(); return Promise.resolve(false); }
    loadedAt = 0;
    return new Promise(function (ok) {
      showing = ok; var me = ok;
      AdMob.showInterstitial().catch(function () { if (showing === me) over(false); });
      wait(6000).then(function () { if (showing === me && !me.seen) over(false); });
    });
  };

  /* ---------------- purchases ---------------- */
  var PROD = CFG.products[PLATFORM === 'ios' ? 'ios' : 'android'], KEYS = Object.keys(PROD), store = null, storeReady = false, pending = {}, tell = null;
  var keyOf = function (id) { return KEYS.filter(function (k) { return PROD[k] === id; })[0]; };
  var owned = function () { return store ? KEYS.filter(function (k) { return store.owned(PROD[k]); }) : []; };
  var prices = function () {
    var o = {};
    KEYS.forEach(function (k) { try { var p = store.get(PROD[k]); if (p && p.pricing && p.pricing.price) o[k] = p.pricing.price; } catch (e) {} });
    return o;
  };
  var news = function () { if (tell && store) tell(owned(), prices()); };
  var answer = function (k, v) { var f = pending[k]; delete pending[k]; if (f) f(v); };
  var startStore = function () {
    var C = window.CdvPurchase;
    store = C.store;
    var platform = PLATFORM === 'ios' ? C.Platform.APPLE_APPSTORE : C.Platform.GOOGLE_PLAY;
    store.register(KEYS.map(function (k) { return { id: PROD[k], platform: platform, type: C.ProductType.NON_CONSUMABLE }; }));
    var each = function (t, f) { (t.products || []).forEach(function (p) { var k = keyOf(p.id); if (k) f(k); }); };
    store.when()
      .pending(function (t) { each(t, function (k) { answer(k, 'pending'); }); })          /* a parent's approval, or cash at a shop */
      .approved(function (t) { t.verify(); })
      .verified(function (r) { r.finish(); })
      .finished(function (t) { each(t, function (k) { answer(k, true); }); news(); })
      .productUpdated(news)
      .receiptUpdated(news);
    var go = function () { return store.initialize([platform]).then(function () { storeReady = true; news(); }, function () {}); };
    go();
    /* opened without internet: ask the store again when the connection is back */
    window.addEventListener('online', function () { if (!Object.keys(prices()).length) store.update().then(news, function () {}); });
  };
  window.BobStore = {
    warm: warm, ad: ad,
    /* whether this person must be able to change their answer about ads later */
    asks: function () { return asks; },
    consent: function () { return start().catch(function () {}).then(function () { return AdMob.showPrivacyOptionsForm(); }); },
    listen: function (f) { tell = f; news(); },
    buy: function (k) {
      var p = store && storeReady && store.get(PROD[k]), offer = p && p.getOffer();
      if (!offer || pending[k]) return Promise.resolve(false);
      return Promise.race([new Promise(function (ok) {
        pending[k] = ok;
        /* no error: the answer arrives through pending() or finished() above */
        store.order(offer).then(function (err) { if (err) answer(k, false); }, function () { answer(k, false); });
      }), wait(180000, 'pending').then(function (v) { delete pending[k]; return v; })]);
    },
    restore: function () {
      if (!store) return Promise.reject(new Error('no store'));
      return store.restorePurchases().then(function (err) { if (err) throw err; return owned(); });
    }
  };

  /* The phone first puts an empty CdvPurchase here and fills it a moment after this file has run, so wait for the whole of it. Trouble in the shop must never stop the rest. */
  (function look(left) {
    var C = window.CdvPurchase;
    if (C && C.Platform && C.ProductType && C.store) { try { startStore(); } catch (e) { console.error('shop: ' + (e && e.message)); } }
    else if (left) setTimeout(look, 100, left - 1);
  })(600);

  /* ---------------- back button and status bar ---------------- */
  var App = plug('App'), Bars = plug('SystemBars');
  if (App && PLATFORM === 'android') App.addListener('backButton', function () { if (!(window.BobBack && window.BobBack())) App.minimizeApp(); });
  if (Bars) document.addEventListener('DOMContentLoaded', function () {
    var play = document.getElementById('play'), dark = matchMedia('(prefers-color-scheme: dark)');
    /* white signs on the blue and red headers, dark signs on the white bar above an open picture */
    var set = function () { Bars.setStyle({ style: play.hidden || dark.matches ? 'DARK' : 'LIGHT' }).catch(function () {}); };
    new MutationObserver(set).observe(play, { attributes: true, attributeFilter: ['hidden'] });
    dark.addEventListener('change', set); set();
  });
})();
