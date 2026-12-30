# Bob's Coloring Book / Ζωγραφική με τον Bob

- `web/source/`: οι 542 εικόνες, τα κείμενα στις 8 γλώσσες και η εφαρμογή. `python3 build.py` φτιάχνει τη δοκιμαστική σελίδα για browser (`web/index.html`), `python3 build.py store` την έκδοση των καταστημάτων (`web/store.html`). Δοκιμές στο `web/source/tests/`.
- `app/`: η εφαρμογή για κινητά (Capacitor). `npm ci`, μετά `npm run sync:android` ή `npm run sync`. Το `native/native.js` συνδέει αρχεία, αγορές, διαφημίσεις και κουμπί «πίσω». Το `plugins/photos` είναι δικό μας και μόνο προσθέτει μια ζωγραφιά στις φωτογραφίες του κινητού. Δοκιμή με ψεύτικο κινητό: `node tests/native.js`. Οι εκδόσεις των πακέτων είναι κλειδωμένες επίτηδες.
- `app/tools/`: εικονίδιο, γραφικά και στιγμιότυπα καταστημάτων.
- `docs/`: βήματα για τα καταστήματα, κείμενα, πολιτική απορρήτου.
- `.github/workflows/`: χτίσιμο για Android και iPhone.

Τα γράμματα Nunito και Commissioner είναι με άδεια SIL Open Font License 1.1.
