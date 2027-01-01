/* Bob's Coloring Book: the values that differ between a test build and the real release.
   The ad IDs below are Google's public TEST ones: they show "Test Ad" and earn nothing.
   Before the release put the real ones here, the two AdMob app IDs in Info.plist (GADApplicationIdentifier) and strings.xml (admob_app_id), and testing: false. */
window.BOB_CONFIG = {
  ads: {
    ios: 'ca-app-pub-3940256099942544/4411468910',
    android: 'ca-app-pub-3940256099942544/1033173712',
    testing: true
  },
  /* name in the app -> product ID in each store. All are bought once and kept (non-consumable).
     Apple wants IDs that no other app of the same developer uses (no_ads belongs to Bob's House Defense), so its IDs start with coloring_. */
  products: {
    android: { noads: 'no_ads', pack1: 'pack_1', pack2: 'pack_2', pack3: 'pack_3', pack4: 'pack_4', pack5: 'pack_5' },
    ios: { noads: 'coloring_no_ads', pack1: 'coloring_pack_1', pack2: 'coloring_pack_2', pack3: 'coloring_pack_3', pack4: 'coloring_pack_4', pack5: 'coloring_pack_5' }
  }
};
