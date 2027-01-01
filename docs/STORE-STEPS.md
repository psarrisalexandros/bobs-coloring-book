# Από εδώ στα καταστήματα

Ταυτότητα εφαρμογής και στα δύο: `com.bobscoloringbook.app`. **Δεν αλλάζει ποτέ μετά το πρώτο ανέβασμα.** Κείμενα: `STORE-LISTING.md`. Γραφικά: `store-assets/`.

## Μέρος 1: λογαριασμοί (μόνο ο Alexandros)
**Apple**
1. developer.apple.com > Identifiers > + > App ID `com.bobscoloringbook.app` (In-App Purchase είναι ήδη ανοιχτό).
2. Profiles > + > App Store Connect > αυτό το App ID > το ίδιο Apple Distribution certificate με το Bob's House Defense > όνομα `Bobs Coloring Book App Store`.
3. App Store Connect > Apps > New App: iOS, όνομα από το `STORE-LISTING.md`, το bundle ID, SKU `bobscoloring1`.

**Google**
1. Play Console > Create app: Bob's Coloring Book, English, App, Free.
2. Κλειδί υπογραφής: νέο upload key μόνο για αυτή την εφαρμογή, αποθηκευμένο έξω από το GitHub.

**AdMob**
1. Add app, μία Android και μία iOS. Σε καθεμία ένα **Interstitial**.
2. Privacy & messaging > European regulations: πρόσθεσε και τις δύο εφαρμογές στο μήνυμα, με το δικό τους privacy URL.

## Μέρος 2: μυστικά στο GitHub (τα βάζει ο Alexandros, ποτέ σε συνομιλία)
Settings > Secrets and variables > Actions. Android: `ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD`. iPhone: `APPLE_TEAM_ID`, `ASC_KEY_ID`, `ASC_ISSUER_ID`, `ASC_KEY_P8`, `IOS_DIST_P12_BASE64`, `IOS_DIST_P12_PASSWORD` (ίδια με του Bob's House Defense) και `IOS_PROFILE_BASE64` (το νέο profile).

## Μέρος 3: πραγματικά ad IDs
| Τι | Πού μπαίνει |
|---|---|
| Android App ID (`~`) | `app/android/app/src/main/res/values/strings.xml`, `admob_app_id` |
| iOS App ID (`~`) | `app/ios/App/App/Info.plist`, `GADApplicationIdentifier` |
| Τα δύο Interstitial (`/`) | `app/native/config.js`, και `testing: false` |

Ως τότε όλα τα builds δείχνουν «Test Ad» και δεν αποφέρουν έσοδα. Μην πατάς ποτέ τις δικές σου πραγματικές διαφημίσεις.

## Μέρος 4: αγορές
| Google Play | App Store | Τύπος | Τιμή |
|---|---|---|---|
| `no_ads` | `coloring_no_ads` | μία φορά (non-consumable) | 1 € |
| `pack_1` ως `pack_5` | `coloring_pack_1` ως `coloring_pack_5` | μία φορά (non-consumable) | 1 € το καθένα |

Η Apple δεν δέχεται ID που έχει ήδη άλλη εφαρμογή του ίδιου λογαριασμού, και το `no_ads` το έχει το Bob's House Defense. Τα IDs είναι στο `app/native/config.js`.

Η εφαρμογή δείχνει την τιμή που ορίζει το κατάστημα, στο νόμισμα του χρήστη.

## Μέρος 5: ερωτηματολόγια
- Κοινό: 18 και άνω. Κατηγορία: App Store Entertainment, Google Play Art & Design (πρόταση).
- Διαφημίσεις: ναι. Αγορές: ναι. Σύνδεση χρήστη: όχι. Περιεχόμενο από χρήστες: όχι.
- Βία, τρόμος, τυχερά παιχνίδια, αλκοόλ: απάντησε αφού ελεγχθούν οι εικόνες (υπάρχουν γεύσεις και ποτά).
- Data safety / App Privacy: η ίδια η εφαρμογή δεν συλλέγει τίποτα. Το Google Mobile Ads SDK συλλέγει αναγνωριστικά συσκευής, κατά προσέγγιση τοποθεσία από IP, αλληλεπιδράσεις και διαγνωστικά. Συμπλήρωσε από τον επίσημο πίνακα της Google.
- Χώρες: εκτός μένουν Κίνα, Βιετνάμ, Ρωσία, Λευκορωσία, Βραζιλία, Ταϊβάν, Ινδονησία, Ιαπωνία, Σαουδική Αραβία, ΗΑΕ, όπως στο Bob's House Defense.
- Privacy URL: το `privacy.html` πρέπει να ανέβει σε δημόσια σελίδα.

## Μέρος 6: δοκιμή σε πραγματικά κινητά πριν την υποβολή
Τίποτα από αυτά δεν έχει γίνει ακόμα σε πραγματική συσκευή:
- αγορά, ακύρωση, επαναφορά, απεγκατάσταση και νέα εγκατάσταση
- λειτουργία αεροπλάνου: άνοιγμα, ζωγραφική, κλείσιμο, ξανά άνοιγμα, και τα αγορασμένα πακέτα ανοιχτά
- διαφήμιση μετά την 5η εικόνα, και η ερώτηση για τις διαφημίσεις πριν από αυτήν
- κουμπιά έξω από την εγκοπή και την μπάρα του κινητού, κουμπί «πίσω» στο Android
- παλιό κινητό: πόσο γρήγορα ανοίγει
