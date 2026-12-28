"""Codes d'accès des établissements scolaires.

Un seul code par établissement. Il ouvre uniquement les ateliers achetés.
Le code n'est jamais publié en clair : seule son empreinte (SHA-256 du code
en majuscules, sans espaces) part dans la page.

Pour ajouter un établissement : ajouter une ligne à ETABLISSEMENTS avec
l'empreinte du code (python3 -c "import codes_etablissements as c; print(c.empreinte('LE-CODE'))")
et non le code lui-même, puis relancer build.py. Les identifiants d'ateliers possibles sont dans
page_espace.ATELIERS ("koh-lantia", "spatial").
"""
import hashlib

def empreinte(code):
    return hashlib.sha256(code.replace(" ", "").upper().encode()).hexdigest()

# (empreinte du code, nom affiché, ateliers achetés)
ETABLISSEMENTS = [
    # Accès complet de l'équipe CharabIA
    ("e92db2640b0eb85e30b713ca8a4e7cf285dadc44698dc08e9b16d289e73b12c6", "Équipe CharabIA", ["koh-lantia", "spatial"]),
    # Codes de démonstration, à supprimer quand les vrais établissements seront ajoutés
    (empreinte("DEMO-KOHLANTIA"), "Collège de démonstration", ["koh-lantia"]),
    (empreinte("DEMO-SPATIAL"), "Collège de démonstration", ["spatial"]),
    (empreinte("DEMO-COMPLET"), "Collège de démonstration", ["koh-lantia", "spatial"]),
]

def table():
    return {h: {"nom": nom, "ateliers": at} for h, nom, at in ETABLISSEMENTS}
