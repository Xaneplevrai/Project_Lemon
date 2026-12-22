#!/usr/bin/env python3
"""Recopie les prompts de prompts/ dans index.html.

Depuis la v2.6, le prompt de fiche n'est plus un fichier unique : il est assemblé
par le site à partir de trois morceaux.

    tronc-complet.txt   les règles générales, pour une IA puissante
    tronc-leger.txt     les mêmes, réécrites court, pour une IA plus faible
    matiere-*.txt       ce qui est propre à chaque matière, en deux versions

Ce premier prompt écrit le cours. Deux autres sont fabriqués après lecture de la réponse :

    entrainement.txt    exemples, démonstrations, exercices, pièges, auto-test
    schemas.txt         un bloc par type de schéma ; seuls les types réclamés partent
    reparation.txt      ce qu'on demande à l'IA quand un passage est faux

Les règles que tous partagent (bloc de code, JSON, formules, gras) sont dans un seul fichier :

    regles-communes.txt   {{COMMUN GRAS}} dans un prompt reçoit le bloc GRAS de ce fichier

Le tronc contient {{MATIERE}} (où le module de la matière vient s'insérer),
{{IDENTITE}} (le bloc du niveau), {{NIVEAU}}, {{PROFONDEUR}} et {{NOM_MATIERE}}.
Ces fichiers sont la version qui fait foi : tu les modifies, tu lances ce script,
et le site sert la nouvelle version.

    python integrer_prompts.py
"""
import re
import sys
from pathlib import Path

ICI = Path(__file__).parent
PAGE = ICI / "index.html"

TRONCS = [("TroncComplet", "tronc-complet.txt"), ("TroncLeger", "tronc-leger.txt")]
MATIERES = [("Maths", "matiere-maths.txt"), ("Physique", "matiere-physique.txt"),
            ("Chimie", "matiere-chimie.txt"), ("Info", "matiere-info.txt")]
COMMUN = ("Commun", "regles-communes.txt")
REPARATION = ("Reparation", "reparation.txt")
SCHEMAS = ("Schemas", "schemas.txt")
ENTRAINEMENT = ("Entrainement", "entrainement.txt")
FICHIERS = [COMMUN] + TRONCS + MATIERES + [("Memo", "memo.txt"), ENTRAINEMENT, SCHEMAS, REPARATION]

DEBUT, FIN = "<!-- PROMPTS:DEBUT -->", "<!-- PROMPTS:FIN -->"


def blocs_fermes(texte, nom):
    """Chaque @@@ MARQUE @@@ doit avoir son @@@ FIN @@@ : sinon le site
       assemblerait plusieurs blocs d'un coup sans rien signaler."""
    utile = "\n".join(l for l in texte.split("\n") if not l.startswith("##"))
    ouverts = re.findall(r"@@@ (?!FIN )([A-ZÉ0-9 ]+) @@@", utile)
    fins = utile.count("@@@ FIN @@@")
    if len(ouverts) != fins:
        sys.exit(f"{nom} : {len(ouverts)} bloc(s) ouvert(s) pour {fins} « @@@ FIN @@@ ». "
                 "Ferme chaque bloc par le sien.")
    return ouverts


def main():
    blocs, communs = [], []
    for cle, nom in FICHIERS:
        chemin = ICI / "prompts" / nom
        if not chemin.exists():
            sys.exit(f"prompts/{nom} est introuvable.")
        texte = chemin.read_text(encoding="utf-8").strip()
        if "</script" in texte.lower():
            sys.exit(f"{nom} contient « </script » : impossible de l'insérer dans la page.")

        marques = blocs_fermes(texte, nom)
        utile = "\n".join(l for l in texte.split("\n") if not l.startswith("##"))
        if (cle, nom) == COMMUN:
            communs = marques
        for m in re.findall(r"\{\{COMMUN ([^}]*)\}\}", utile):
            if m not in communs:
                sys.exit(f"{nom} : {{{{COMMUN {m}}}}} ne correspond à aucun bloc de {COMMUN[1]}.")
        if (cle, nom) in TRONCS:
            attendus = ["NIVEAU 1", "NIVEAU 2", "NIVEAU 3"]
            manque = [m for m in attendus if m not in marques]
            if manque:
                sys.exit(f"{nom} : bloc « @@@ {manque[0]} @@@ » introuvable.")
            for gabarit in ("{{IDENTITE}}", "{{MATIERE}}", "{{NIVEAU}}", "{{PROFONDEUR}}"):
                if gabarit not in utile:
                    sys.exit(f"{nom} : {gabarit} manque, le site ne saurait pas quoi y mettre.")
        if (cle, nom) in MATIERES:
            manque = [m for m in ("COMPLET", "LEGER") if m not in marques]
            if manque:
                sys.exit(f"{nom} : bloc « @@@ {manque[0]} @@@ » introuvable.")

        if (cle, nom) == ENTRAINEMENT:
            for bloc in ("TRONC", "NIVEAU 2", "NIVEAU 3", "MATHS", "PHYSIQUE", "CHIMIE", "INFO"):
                if bloc not in marques:
                    sys.exit(f"{nom} : bloc « @@@ {bloc} @@@ » introuvable.")
            for gabarit in ("{{COURS}}", "{{NIVEAU_BLOC}}", "{{TITRE}}"):
                if gabarit not in utile:
                    sys.exit(f"{nom} : {gabarit} manque, le site ne saurait pas quoi y mettre.")
        if (cle, nom) == SCHEMAS:
            for bloc in ("TRONC", "ORDINATEUR", "LIBRE"):
                if bloc not in marques:
                    sys.exit(f"{nom} : bloc « @@@ {bloc} @@@ » introuvable.")
            for gabarit in ("{{DOCS}}", "{{DEMANDES}}", "{{TITRE}}"):
                if gabarit not in utile:
                    sys.exit(f"{nom} : {gabarit} manque, le site ne saurait pas quoi y mettre.")

        if (cle, nom) == REPARATION:
            for bloc in ("CIBLE", "ENTIER", "ILLISIBLE"):
                if bloc not in marques:
                    sys.exit(f"{nom} : bloc « @@@ {bloc} @@@ » introuvable.")

        blocs.append(f'<script id="prompt{cle}" type="text/plain">\n{texte}\n</script>')

    region = DEBUT + "\n" + "\n".join(blocs) + "\n" + FIN
    page = PAGE.read_text(encoding="utf-8")
    if DEBUT not in page:
        sys.exit("Emplacement des prompts introuvable dans index.html.")
    motif = re.escape(DEBUT) + r".*?" + re.escape(FIN)
    page, n = re.subn(motif, lambda m: region, page, count=1, flags=re.S)
    if not n:
        sys.exit("Emplacement des prompts introuvable dans index.html.")
    PAGE.write_text(page, encoding="utf-8")
    print(f"{len(blocs)} prompts intégrés dans {PAGE.name} "
          f"({sum(len(b) for b in blocs):,} caractères).".replace(",", " "))


if __name__ == "__main__":
    main()
