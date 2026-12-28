# Maintenance du site CharabIA

Ce document explique où se trouve chaque partie du site et comment la modifier.
Il permet de reprendre le site avec n'importe quel outil : Claude, Claude Code, un autre assistant ou un développeur.

## Où vit le site

- **Le code** : dépôt GitHub `asffz27/charabia-site`, branche `main`. C'est la seule source de vérité.
- **L'hébergement** : Vercel, projet `charabia-site`, adresse https://charabia-site.vercel.app.
  Chaque envoi sur la branche `main` met le site en ligne automatiquement, en une minute environ.
- **Les résultats des parcours** (attestation et formation des bénévoles) : un Google Sheet et un script Google Apps Script
  sur le compte contact.charabia@gmail.com. La clé d'administration de l'espace résultats n'est pas dans le dépôt :
  la garder dans un gestionnaire de mots de passe.

Rien de tout cela ne dépend d'un abonnement Claude.

## Organisation des fichiers

| Dossier | Contenu |
|---|---|
| `src/` | Les pages principales du site, une par fichier : `page_index.py` (accueil), `page_colleges.py`, `page_entreprises.py`, `page_connexion.py`, `page_espace.py` (espace établissements)… `common.py` contient le menu, le pied de page et le gabarit commun. |
| `sources/parcours/` | Le parcours d'attestation (`/parcours`). Les questions et les notions sont dans `data2.json`, la mise en page dans `template.html`. |
| `sources/benevoles/` | La formation des bénévoles (`/benevoles`). Les leçons et les quiz sont dans `app.js`. |
| `dist/` | Le site prêt à être publié. Ne pas modifier à la main : ce dossier est reconstruit par `rebuild.sh`. |
| `dist/assets/` | Les images, logos et documents. |
| `outils/` | Le script Google Apps Script et la banque de questions exportée. |

## Modifier le site

1. Modifier le fichier concerné (voir le tableau ci-dessus).
2. Reconstruire le site : `./rebuild.sh` (il faut Python 3).
3. Envoyer les changements sur GitHub : `git add -A && git commit -m "Ce qui a changé" && git push`.
4. Vercel met le site à jour tout seul.

## Tâches courantes

**Ajouter un établissement scolaire.** Ouvrir `src/codes_etablissements.py` et ajouter une ligne à `ETABLISSEMENTS` :
l'empreinte du code, le nom affiché et la liste des ateliers achetés (`"koh-lantia"`, `"spatial"`).
L'empreinte se calcule avec :
`cd src && python3 -c "import codes_etablissements as c; print(c.empreinte('LE-CODE'))"`.
Ne jamais écrire le code lui-même dans le fichier.

**Ajouter une vidéo ou un guide à un atelier.** Dans `src/page_espace.py`, liste `ATELIERS` :
remplir `"video"` avec le lien YouTube non répertorié ou Vimeo. Pour un guide, placer le PDF dans le dossier
`dist/assets/guides/` existant et ajouter une entrée à `"guides"` (titre du bouton, chemin du PDF, nom du fichier téléchargé).
Au téléchargement, le site ajoute sur chaque page le nom de l'établissement en filigrane et une mention en bas de page.

**Changer le code des bénévoles.** Dans `src/page_connexion.py`, remplacer `EMPREINTE` par l'empreinte du nouveau code
(même calcul que ci-dessus).

**Modifier une question de l'attestation.** `sources/parcours/data2.json`.

**Modifier une leçon ou un quiz de la formation des bénévoles.** `sources/benevoles/app.js`.

## Limites connues

Les codes d'accès (bénévoles et établissements) sont vérifiés dans le navigateur.
Ils tiennent à l'écart les visiteurs ordinaires mais pas une personne qui inspecte le code du site.
Une vérification par serveur (Google Apps Script) est envisagée pour protéger les guides et limiter le partage de codes.
