# FIAN MATRICE

Application Capacitor (HTML dans `www/`). Le dossier `android/` est régénéré à chaque build par GitHub Actions.

## Clé de signature
Pour garder la même signature que les anciennes versions (mise à jour sans désinstaller) :

    base64 -w0 debug.keystore

Copier le résultat dans Settings → Secrets and variables → Actions → secret `DEBUG_KEYSTORE_BASE64`.
Ne jamais commiter le fichier `.keystore`.

## Récupérer l'APK
Onglet Actions → dernier run → Artifacts → `FIAN-MATRICE-apk`.
