v2.1 — 16 décembre 2026
-----------------------
- Le site est toujours clair : il ne suit plus le mode sombre de l'ordinateur, qui
  rendait la page brune et terne.
- Palette plus fraîche et plus moderne : fond presque blanc avec un léger halo
  citron, bordures plus discrètes, boutons arrondis, bouton principal jaune plein.
- Nouveau logo : une tranche de citron à huit quartiers, reprise dans l'icône de
  l'onglet et sur l'écran d'accueil.
Fichier modifié : index.html.


v2.0 — 16 décembre 2026
=======================
Refonte : design des fiches, nouvelles rubriques, page Lemon, prompt unique, circuits.

DESIGN DES FICHES (« Zeste »)
- Plus d'air : cartes arrondies, étiquettes en pastille, titres en casse normale à
  côté de la pastille (les formules dans les titres restent lisibles), sections
  numérotées dans une pastille, « L'essentiel » en encadré citron.
- La légende des couleurs disparaît : chaque élément porte déjà sa pastille.
- Plan du chapitre en tête de fiche, construit par le site, cliquable.
- Mémo harmonisé (mêmes arrondis).

NOUVELLES RUBRIQUES
- formule_cle, tableau, variations, vocabulaire, confondre, erreur, mnemo, vraifaux.
- Le tableau de variations est construit par le site : valeurs placées en haut ou en
  bas selon les flèches, double barre et deux limites pour une valeur interdite.
- Chaque rubrique est vérifiée (cases manquantes, signes en nombre faux, formule clé
  écrite entre [[ ]], vrai/faux sans réponse booléenne…).

PAGE LEMON (« parcours guidé »)
- Le panneau devient trois étapes : copier le prompt, coller la réponse, ajuster.
  L'étape en cours est mise en avant, les étapes faites se replient avec une coche
  et un résumé (niveau choisi, leçon chargée).
- Choix en contrôles segmentés ; réglages fins sous « Plus d'options ».
- Les exemples passent dans un menu « Exemples », « Mes leçons » dans la barre.
- Page plus aérée, barre translucide, fonctionne sur téléphone.

UN SEUL PROMPT POUR LES FICHES
- prompts/fiche.txt remplace 1-express.txt, 2-standard.txt et 3-approfondi.txt :
  un tronc commun identique au mot près, et trois fiches d'identité de niveau que
  le site insère au moment de copier. Les trois niveaux ne peuvent plus diverger.
- Le tri passe à cinq questions (ajout : « est-ce du remplissage ? »).
- Le prompt documente les nouvelles rubriques et les circuits par structure.
- 4-memo.txt devient memo.txt.

CIRCUITS
- Nouveau : l'IA décrit la structure (série / parallèle emboîtés) et le site place
  le circuit. Valeurs sous les noms, appareils de mesure branchés par le site,
  conventions récepteur et générateur fléchées automatiquement, noms des nœuds et
  courants de branche d'un bloc parallèle.
- Points de jonction posés d'office.
- Correction : un fil qui traverse un nœud y est maintenant relié (en v1 il laissait
  un « nœud en l'air » à tort) ; deux fils superposés n'en font qu'un.
- Correction : les symboles de source de tension et de source de courant étaient
  inversés. Le trait de la source de tension suit maintenant les fils, comme la
  norme le veut ; celui de la source de courant les coupe.
- La flèche de courant se pose sur un morceau de fil libre, jamais sur un composant.
- Symboles en plus : DEL, condensateur polarisé, fusible, moteur, générateur.

TOUS LES SCHÉMAS
- Les étiquettes qui se chevauchent sont écartées automatiquement.
- Traits un peu plus fins.

FORMULES
- f′ s'écrit après la lettre au lieu d'être mis en exposant (il ressemblait à un
  accent) ; f'' et f''' donnent ″ et ‴.

EXEMPLES
- Maths : tableau de variations, tableau des valeurs remarquables, erreur corrigée,
  moyen mnémotechnique, vrai ou faux.
- Électricité : diviseur de tension en circuit par structure avec ses tensions
  fléchées, tableau tension/courant, nœud et maille à ne pas confondre.
- Mécanique : masse et poids à ne pas confondre, formule clé de la projection.

206 contrôles automatiques (58 nouveaux pour la v2).
Fichiers modifiés : index.html, integrer_prompts.py, LISEZMOI.txt.
Fichiers ajoutés : prompts/fiche.txt ; prompts/memo.txt (ancien 4-memo.txt).
Fichiers retirés : prompts/1-express.txt, 2-standard.txt, 3-approfondi.txt,
4-memo.txt.


LEMON — HISTORIQUE DES VERSIONS
===============================
Le numéro de la version que tu utilises est écrit en bas du panneau de réglages,
dans le site. Compare-le avec le haut de cette liste pour savoir si tu es à jour.


v1.6 — 16 décembre 2026
-----------------------
- Nouveau format « Mémo · une page », séparé des fiches : son propre prompt
  (prompts/4-memo.txt), sa propre structure JSON ("format": "memo", des blocs
  d'entrées au lieu des sections d'éléments), son propre rendu.
- Trois sortes d'entrées seulement : « formule » (nom + formule encadrée),
  « loi » (énoncé à savoir par cœur, encadré), « def » (exception, 12 mots).
  Ni explication, ni exemple, ni méthode, ni schéma. Pièges : 3 au plus, sur
  une ligne en bas de page.
- Mise en page sur deux colonnes, pensée pour tenir sur une page A4. Le site
  signale un mémo de plus de 30 entrées, une définition ou une note trop longue,
  une formule écrite entre [[ ]] ou mal fermée.
- Dans le panneau, « 2 · Type de fiche » choisit entre fiche et mémo ; en mémo,
  profondeur, exemples et options disparaissent, seul le tri des blocs reste.
  Charger un JSON de mémo bascule tout seul en mémo, et inversement.
- Nouvel « Exemple · mémo » (dynamique du point, 20 entrées, une page).
- Formules : une lettre comme 𝒫 ou ℬ s'affiche désormais correctement, et « ; »
  laisse un vrai espace entre deux égalités posées côte à côte.
- 141 contrôles automatiques (29 nouveaux pour le mémo, dont « tient sur une page »).
Fichiers modifiés : index.html, integrer_prompts.py, LISEZMOI.txt.
Fichier ajouté : prompts/4-memo.txt.


v1.5 — 16 décembre 2026
-----------------------
- Quatre nouveaux types de schémas, décrits par l'IA et tracés par le site :
  « forces »      bilan des forces : sol, plan incliné, fil, ressort, ou rien ;
                  frontière du système, repère, projections sur les axes.
  « trajectoire » trajectoire paramétrée en t, vecteurs vitesse et accélération
                  CALCULÉS par le site, chronophotographie, repère de Frenet.
  « panneaux »    deux à quatre repères empilés sur un même axe des temps aligné,
                  pour lire ensemble x(t), v(t) et a(t).
  « circuit »     composants posés sur une grille entière, symboles normalisés,
                  fils tracés par le site ; nœuds, masses, flèches de courant et
                  de tension, sens de parcours de maille ; plusieurs circuits
                  côte à côte pour les équivalences.
- Deux vérifications que le site fait à la place de l'IA :
  · « equilibre »:true fait contrôler que la somme des forces se referme ; sinon
    le schéma porte une réserve visible ;
  · un circuit dont un nœud est en l'air, qui est en morceaux ou sans maille
    fermée est signalé sous le schéma.
- Les vecteurs vitesse et accélération ne sont jamais décrits par l'IA : ils sont
  dérivés de la trajectoire, donc toujours justes en direction.
- Formules : vec(F) place une flèche sur la lettre, pour écrire les lois
  vectorielles de la mécanique correctement.
- Les étiquettes de schéma acceptent les indices et exposants : R_1, U_(AB), a_t.
- Correction : une fonction pentue (2t², t³) n'est plus rognée en haut du repère ;
  le recadrage ne s'applique plus qu'aux vraies asymptotes.
- Correction : le nom d'une force ou d'un vecteur se place désormais à côté de la
  pointe, et non au-delà, pour ne plus tomber sur un support ou sortir du cadre.
- Nouvel exemple « Exemple · mécanique » (dynamique du point), et l'exemple
  d'électricité montre maintenant un circuit généré à la place d'une figure fixe.
- 112 contrôles automatiques (40 nouveaux pour ces schémas).
Fichiers modifiés : index.html, prompts/1-express.txt, prompts/2-standard.txt,
prompts/3-approfondi.txt, LISEZMOI.txt.


v1.4 — 16 décembre 2026
-----------------------
- Les trois prompts ont une section « LE TRI (À FAIRE AVANT D'ÉCRIRE) » : quatre questions
  posées à chaque notion avant de l'écrire (triviale ? répétitive ? conséquence immédiate ?
  jamais utilisée ?), et la notion est retirée dès qu'une réponse est oui.
- Les trois prompts ont une section « PAS DE REDITE » : l'explication ne reparaphrase pas
  l'énoncé, le titre ne se répète pas dans le texte, « essentiel » ne recopie plus les
  énoncés de la fiche, et deux éléments qui disent la même chose sont fusionnés.
- Ce tri ne touche jamais une hypothèse, une condition d'application, un cas particulier
  qui change le résultat, ni un piège — et, en approfondi, ni une démonstration,
  un contre-exemple, un cas limite ou un exercice.
- Express resserré : 10 à 16 éléments au lieu de 12 à 20 (18 au maximum), et ce nombre ne
  monte plus avec la longueur de la leçon. Les premiers tests donnaient des fiches express
  trop longues pour leur usage (une à deux pages).
- Chaque prompt a deux lignes de vérification de plus en section 7.
Fichiers modifiés : index.html, prompts/1-express.txt, prompts/2-standard.txt,
prompts/3-approfondi.txt, LISEZMOI.txt.


v1.3 — 15 décembre 2026
-----------------------
- Schémas de maths : l'IA décrit, le site trace. Trois types dans le champ "schema" :
  « courbe » (repère, courbes, tangente, aire, asymptotes, points, suites),
  « trigo » (cercle trigonométrique, angles et projections),
  « axe » (droite réelle, intervalles, variations).
- Évaluateur d'expressions écrit à la main (x^2, 1/x, sqrt, sin, pi, produit implicite),
  sans eval : rien d'exécutable ne peut passer par une leçon.
- Dernier recours : l'IA peut écrire un SVG dans le champ "svg". Il est filtré (ni script,
  ni attribut style, ni image extérieure), sa taille est calée sur son viewBox, et il
  s'affiche avec la mention « Schéma proposé par l'IA, à vérifier ».
- Un schéma peut désormais accompagner n'importe quel élément, pas seulement une
  définition ou une propriété.
- Les trois prompts ont une section SCHÉMAS qui explique les trois moyens, avec le dosage
  propre à chaque niveau.
- Formules : les parenthèses ne s'étirent plus sur la hauteur des fractions, π/6 s'écrit
  serré, et f'(x) à l'apostrophe donne f′(x).
- Deuxième exemple intégré, en maths, pour voir les schémas à l'œuvre.
Fichiers modifiés : index.html, prompts/*.txt, LISEZMOI.txt


v1.2 — 15 décembre 2026
-----------------------
- Numéro de version affiché en bas du panneau de réglages.
- Ce fichier VERSIONS.txt.
- GUIDE-GITHUB.txt : comment garder le projet sur GitHub.
Fichiers modifiés : index.html
Fichiers ajoutés : VERSIONS.txt, GUIDE-GITHUB.txt


v1.1 — 15 décembre 2026
-----------------------
- Trois prompts au lieu d'un : Express, Standard, Approfondi, dans prompts/.
  Ce qui les sépare est la façon de rédiger (longueurs, ton, interdits).
- Le bouton « Copier le prompt » donne celui du niveau choisi et affiche son nom.
- Le bouton est remonté au premier rang du panneau (il était replié).
- Une leçon qui porte "profondeur": 1, 2 ou 3 règle le site toute seule, et l'état
  affiche « Niveau Express appliqué ».
- Les pièges restent affichés même en Express.
- integrer_prompts.py : recopie les prompts de prompts/ dans index.html.
- Schémas : le N de la loi des nœuds et le U₂ de la maille ne touchent plus les traits.
Fichiers modifiés : index.html, LISEZMOI.txt
Fichiers ajoutés : prompts/1-express.txt, prompts/2-standard.txt,
                   prompts/3-approfondi.txt, integrer_prompts.py


v1.0 — 15 décembre 2026
-----------------------
- Première version du site Lemon, en un seul fichier HTML.
- Palette citron, fiche au design validé (fonds pleins pour Définition, Propriété
  et Méthode ; titre coloré souligné pour le reste).
- Chargement d'une leçon (exemple, fichier .json, copier-coller) et vérification
  du JSON avec les erreurs en clair.
- Réglages en direct : profondeur, exemples, parties, schémas, pièges, auto-test.
- Formules [[ ]] converties en MathML, schémas SVG.
- Impression A4 / PDF, téléchargement de la fiche en HTML autonome.
- « Mes leçons » : enregistrement dans le navigateur.
Fichiers : index.html, LISEZMOI.txt
