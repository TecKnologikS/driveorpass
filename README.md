# driveorpass

Site de **Drive or Pass** (App Store ID 1604373407, bundle `com.tecknologiks.drive-or-pass`) : présentation, politique de confidentialité, support et mentions légales, en anglais (racine) puis `fr/`, `de/`, `it/`, `es/`. Pas de page de conditions (ni achat ni abonnement).

Site statique publié avec GitHub Pages sur `driveorpass.tecknologiks.com` (workflow `.github/workflows/pages.yml`, à chaque push sur `main`). Réglage à faire une fois sur GitHub : Settings → Pages → Source : « GitHub Actions ». Le domaine est donné par `CNAME`.

Les pages sont générées par `build.py` (textes et gabarit communs, 5 langues) : modifier `build.py`, lancer `python3 build.py .` puis committer les HTML. Chaque page a un sélecteur de langue vers la même page dans les 4 autres langues et les balises `hreflang`. Tutoiement partout, comme l'app.

| Page | EN (racine) | FR | DE | IT | ES | URL à déclarer dans App Store Connect |
| --- | --- | --- | --- | --- | --- | --- |
| Présentation (lien App Store, gratuit avec pubs, 3 captures) | `index.html` | `fr/index.html` | `de/index.html` | `it/index.html` | `es/index.html` | *Marketing URL* : `https://driveorpass.tecknologiks.com/` |
| Politique de confidentialité | `privacy.html` | `fr/confidentialite.html` | `de/datenschutz.html` | `it/privacy.html` | `es/privacidad.html` | *Privacy Policy URL* : `https://driveorpass.tecknologiks.com/privacy.html` (une URL par langue de la fiche si on veut : `…/fr/confidentialite.html`, etc.) |
| Support (contact + FAQ) | `support.html` | `fr/support.html` | `de/support.html` | `it/supporto.html` | `es/soporte.html` | *Support URL* : `https://driveorpass.tecknologiks.com/support.html` |
| Mentions légales | `legal.html` | `fr/mentions-legales.html` | `de/impressum.html` | `it/note-legali.html` | `es/aviso-legal.html` | — |

Identité visuelle de l'app (direction « Signal ») : fond graphite (`#E8E9EC` / `#1C1D20`), vert `#2E7D32` (sous la limite), rouge `#C62828` (PASS), titres en Bangers (auto-hébergée dans `assets/fonts`, licence OFL incluse), texte en police système, modes clair et sombre. Captures réduites (480 px, JPEG) dans `assets/shots`, tirées de `branding/app-store/screenshots/<langue>/iphone/` du dépôt de l'app. Le site ne charge aucune ressource externe, n'exécute aucun script et ne dépose aucun cookie, ce que dit la politique de confidentialité.

## À garder à jour

La politique de confidentialité décrit le fonctionnement réel de l'app 2.0 (vérifié dans le code le 26/11/2026) et suit la section « Confidentialité (App Privacy) » de `branding/app-store/listing.md` : AdMob (bannière) avec consentement UMP puis ATT, position approximative « pendant l'utilisation » envoyée seulement au géocodage d'Apple et jamais stockée, domicile et proche sur l'appareil, notifications locales, sans compte, sans analytics, sans achat, sans iCloud. Toute évolution qui touche aux données doit être reportée ici **dans les 5 langues avant** sa mise en ligne, ainsi que dans App Privacy. La FAQ cite des libellés de l'app (« Modifier domicile et proche », « Refais un test vers… ») : à mettre à jour s'ils changent. Les captures sont à refaire si l'interface change.

Ces textes sont une base rédigée à partir du code et de la fiche ; ils ne remplacent pas un avis juridique.
