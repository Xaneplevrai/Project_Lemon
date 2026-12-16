#!/usr/bin/env python3
"""Recopie les prompts de prompts/ dans index.html.

prompts/fiche.txt (le prompt unique des fiches : un tronc commun et trois fiches
d'identité de niveau) et prompts/memo.txt sont la version qui fait foi : tu les
modifies, tu lances ce script, et le site sert la nouvelle version. C'est le site
qui assemble le prompt de fiche au moment de le copier, selon le niveau choisi.

    python integrer_prompts.py
"""
import re
import sys
from pathlib import Path

ICI = Path(__file__).parent
PAGE = ICI / "index.html"
FICHIERS = [("Fiche", "fiche.txt"), ("Memo", "memo.txt")]
MARQUES = ["@@@ NIVEAU 1 @@@", "@@@ NIVEAU 2 @@@", "@@@ NIVEAU 3 @@@", "@@@ FIN @@@"]
DEBUT, FIN = "<!-- PROMPTS:DEBUT -->", "<!-- PROMPTS:FIN -->"


def main():
    blocs = []
    for cle, nom in FICHIERS:
        texte = (ICI / "prompts" / nom).read_text(encoding="utf-8").strip()
        if nom == "fiche.txt":
            manque = [m for m in MARQUES if m not in texte]
            if manque:
                sys.exit(f"fiche.txt : marque introuvable {manque[0]!r}, le site ne saurait pas assembler le prompt.")
        if "</script" in texte.lower():
            sys.exit(f"{nom} contient « </script » : impossible de l'insérer dans la page.")
        blocs.append(f'<script id="prompt{cle}" type="text/plain">\n{texte}\n</script>')
    region = DEBUT + "\n" + "\n".join(blocs) + "\n" + FIN

    page = PAGE.read_text(encoding="utf-8")
    if DEBUT in page:
        motif = re.escape(DEBUT) + r".*?" + re.escape(FIN)
    else:                                   # première fois : on remplace l'ancien bloc unique
        motif = r'<script id="promptIA" type="text/plain">.*?</script>'
    page, n = re.subn(motif, lambda m: region, page, count=1, flags=re.S)
    if not n:
        sys.exit("Emplacement des prompts introuvable dans index.html.")
    PAGE.write_text(page, encoding="utf-8")
    print(f"{len(blocs)} prompts intégrés dans {PAGE.name}.")


if __name__ == "__main__":
    main()
