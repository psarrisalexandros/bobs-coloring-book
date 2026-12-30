/* Bob's Coloring Book: the values that differ between a test build and the real release.
   The ad IDs below are Google's public TEST ones: they show "Test Ad" and earn nothing.
   Before the release put the real ones here, the two AdMob app IDs in Info.plist (GADApplicationIdentifier) and strings.xml (admob_app_id), and testing: false. */
window.BOB_CONFIG = {
  ads: {
    ios: 'ca-app-pub-3940256099942544/4411468910',
    android: 'ca-app-pub-3940256099942544/1033173712',
    testing: true
  },
  /* name in the app -> product ID in App Store Connect and in the Play Console. All are bought once and kept (non-consumable). */
  products: { noads: 'no_ads', pack1: 'pack_1', pack2: 'pack_2', pack3: 'pack_3', pack4: 'pack_4', pack5: 'pack_5' }
};
