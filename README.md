LEMON v2.4 — site de fiches de révision (tout en HTML)
=====================================================

CE QUE C’EST
------------
Un seul fichier : index.html. Pas de Python, pas d’installation, pas de serveur.
Tu l’ouvres dans un navigateur (double-clic) et le site fonctionne, même sans Internet.

COMMENT S’EN SERVIR : LES TROIS ÉTAPES
--------------------------------------
Le panneau de gauche te guide pas à pas ; l’étape en cours est surlignée en citron,
les étapes faites se replient avec une coche.
1. Copier le prompt. Choisis « Fiche de révision » (et sa profondeur : Express,
   Standard ou Approfondi) ou « Mémo · une page », puis « Copier le prompt ».
   Colle ce prompt dans l’IA, avec ta leçon (PDF, scan ou texte).
2. Coller la réponse. L’IA répond par un bloc JSON : colle-le dans la zone, puis
   « Lire ce JSON » (ou « Ouvrir un fichier » pour un .json enregistré).
3. Ajuster la fiche. Exemples, parties à réviser, et sous « Plus d’options » :
   schémas, plan du chapitre, pièges, auto-test, mention hors périmètre. La fiche se
   refait à chaque changement.
En haut : le menu « Exemples » pour voir ce que donne chaque type de fiche, « Mes
leçons » (dès que tu en as enregistré une), « Télécharger » (un fichier HTML autonome,
à envoyer à quelqu’un) et « Imprimer / PDF » (choisis « Enregistrer au format PDF »).

LE PROMPT DE FICHE (UN SEUL POUR LES TROIS NIVEAUX)
---------------------------------------------------
prompts/fiche.txt contient un seul prompt :
  - un tronc commun, identique au mot près pour Express, Standard et Approfondi :
    rôle, personnalisation, tri, rigueur, rubriques et schémas, format JSON,
    formules, vérification ;
  - à la fin, trois « fiches d’identité de niveau », entre les lignes
    « @@@ NIVEAU 1 @@@ », « @@@ NIVEAU 2 @@@ », « @@@ NIVEAU 3 @@@ » et « @@@ FIN @@@ ».
    Chacune fixe pour son niveau : longueur visée, rubriques autorisées, valeurs du
    champ "niveau", volume, style et longueurs, exemple à écrire et à ne pas écrire,
    vérifications en plus.
Au moment où tu cliques sur « Copier le prompt », le site prend le tronc, y insère la
fiche d’identité du niveau choisi (section 3), et remplace le nom et la profondeur.
Résultat : une règle commune ne se modifie qu’à un seul endroit, et les trois niveaux
ne peuvent plus diverger. Les lignes qui commencent par ## sont des notes pour toi :
elles ne partent pas dans l’IA.

Le tri (section 4 du prompt) : avant d’écrire, l’IA pose cinq questions à chaque
élément (trivial ? répétitif ? double emploi ? jamais utilisé ? remplissage ?) et le
retire dès qu’une réponse est oui. Il ne retire jamais une hypothèse, une condition
d’application, un cas particulier qui change le résultat, ni un piège ; en Approfondi
il épargne en plus les démonstrations, contre-exemples, cas limites et exercices.

Le prompt fait écrire "profondeur": 1, 2 ou 3 dans le JSON : le site se règle tout
seul sur ce niveau quand tu charges la leçon.

LES RUBRIQUES
-------------
Rubriques de texte : définition, propriété, méthode, remarque, exemple,
démonstration, exercice, ajout.
Rubriques de forme, nouvelles en v2 :
  formule_cle   la formule centrale, encadrée au milieu de la fiche (1 à 3 au plus)
  tableau       comparaison ou récapitulatif ; un coin vide fait de la 1re colonne
                des intitulés
  variations    tableau de variations construit par le site à partir des valeurs
                remarquables et des signes ; valeur interdite avec « || »
  vocabulaire   mot, sens, exemple en contexte (langues, lexique technique)
  confondre     deux notions voisines en vis-à-vis
  erreur        une erreur de copie typique, et la version juste
  mnemo         un moyen mnémotechnique, rare
  vraifaux      auto-test éclair ; la réponse est floutée et décolorée à l’écran (les
                pastilles sont grises et de même largeur, rien ne se devine), lisible
                au survol, et imprimée en clair avec ses couleurs
Rubriques ajoutées en v2.2, surtout pour la chimie :
  equation      une équation chimique encadrée et centrée (notation chimique, sans [[ ]])
  reperes       les ordres de grandeur à citer de mémoire, une valeur par case
  seuils        un critère chiffré en bande graduée : r/R, Δχ… une zone de plus que
                de bornes
  carte_type    les mêmes champs répétés pour 2 à 4 cas, en cartes côte à côte
  notation      la légende des signes du chapitre (⊕, lacune, AXnEm, σ*)
  limite        ce qu’un modèle rend et ce qu’il n’explique pas, en vis-à-vis
  code          un programme : "python", "pseudo" (pseudo-code français) ou "console"
                (session >>>). Le site colore seul ; "lignes" numérote, "sortie"
                montre un appel et son résultat
Le plan du chapitre (les sections en pastilles en haut de la fiche) est construit par
le site ; il se retire dans « Plus d’options ».
Ce que chaque niveau a le droit d’employer est écrit dans sa fiche d’identité :
Express s’en tient à définition, propriété, méthode, formule clé, équation, code,
repères, seuils, tableau, carte d’identité, variations et vocabulaire ; Standard y ajoute les
autres (dont notation et limite) sauf démonstration et exercice ; Approfondi a tout.

LE CODE DANS UNE PHRASE
-----------------------
Un nom de fonction ou un bout d’expression se met entre accents graves : la fonction
`len(L)`, le test `t[milieu] < e`. Le site l’affiche en chasse fixe, et surtout il
cesse de le lire comme une formule mal écrite. Les [[ ]] sont pour les mathématiques,
les accents graves pour le code.

LA BIBLIOTHÈQUE
---------------
Le bouton « Bibliothèque », dans l’en-tête et sur l’écran d’accueil, ouvre les fiches
déjà faites, rangées par matière : mathématiques, physique, chimie, informatique.
Seule l’informatique est garnie pour l’instant (les cinq chapitres du cours) ; les
autres matières attendent leurs premières fiches.
Chaque carte annonce ce qu’elle contient — sections, programmes, schémas — et ces
comptes sont calculés par le site, pas écrits à la main. Une recherche filtre sur le
titre et le chapitre, des puces filtrent par matière.

Ces fiches sont écrites dans index.html, donc elles suivent le fichier : contrairement
à « Mes leçons », elles ne dépendent pas du navigateur et se retrouvent sur n’importe
quel appareil.

POUR AJOUTER UNE FICHE À LA BIBLIOTHÈQUE
----------------------------------------
Un seul bloc à coller dans index.html, à côté des autres :

    <script id="ficheInfo6" type="application/json" class="fiche-biblio"
            data-numero="6" data-chapitre="Chapitre 6">
    { … le JSON de la fiche … }
    </script>

C’est tout : pas de bouton à brancher, pas de liste à tenir à jour. La matière vient
de "meta.matiere" (maths, physique, chimie, informatique), le titre de "meta.titre",
et les comptes sont relus à chaque ouverture. "data-numero" et "data-chapitre" sont
facultatifs : sans eux, la carte se contente du titre.

Trois endroits différents, à ne pas confondre :
  Bibliothèque  les fiches déjà faites, écrites dans index.html, partout avec toi
  Mes leçons    celles que tu enregistres toi-même, gardées dans ce navigateur
  Exemples      les démonstrations de ce que le site sait faire

LES FORMULES CHIMIQUES
----------------------
Une formule chimique s’écrit ch(...) à l’intérieur des [[ ]] :
  [[ch(H2SO4)]]  [[ch(SO4^2-)]]  [[ch(Ca(OH)2)]]  [[ch(Na+)]]  [[ch(H2O(l))]]
  [[ch(2H2 + O2 -> 2H2O)]]   [[ch(A <=> B)]]   [[ch(A <-> B)]]
Les indices se collent (H2O) ou se soulignent (M_aX_b), la charge se colle au symbole
(Na+, Ca2+, SO4^2-), les états vont entre parenthèses : (s), (l), (g), (aq).
Les symboles d’éléments restent droits. C-F est lu comme une liaison, Cl- comme une
charge. Le champ "eq" d’une équation est déjà en notation chimique : ni [[ ]], ni ch.

LE MÉMO
-------
Le mémo n’est pas un niveau de fiche : c’est un autre objet, avec son prompt
(prompts/memo.txt) et sa structure JSON ("format": "memo", des « blocs » au lieu des
« sections »). Trois sortes d’entrées seulement :
  formule  un nom de 1 à 4 mots et la formule seule, encadrée ;
  loi      un énoncé à réciter par cœur, encadré, 25 mots au plus ;
  def      une définition, à titre d’exception, 12 mots au plus.
Pas d’explication, pas d’exemple, pas de schéma. Deux colonnes, une page A4 visée :
15 à 26 entrées, 30 au plus. En mémo, la profondeur, les exemples et les options
disparaissent du panneau ; seul le choix des blocs reste. C’est la leçon qui décide de
son rendu : un JSON de mémo s’affiche toujours en mémo, une fiche toujours en fiche.

Les fichiers de prompts/ sont la version qui fait foi. Si tu en modifies un, lance :
    python integrer_prompts.py
pour les recopier dans index.html (c’est de là que le bouton les copie). Le script
vérifie au passage que les marques @@@ de fiche.txt sont toutes là.

LES SCHÉMAS
-----------
Trois moyens, du meilleur au dernier recours.

1. La bibliothèque : des SVG écrits à la main, rangés sous un identifiant dans
   index.html (section « 4.1 Bibliothèque de schémas »), appelés par le champ "figure".

2. La description : l’IA remplit le champ "schema", le site trace. Seize types :
   Maths
     courbe       repère, courbes, tangente, aire, asymptotes (nommées), points avec
                  leurs pointillés, suites
     trigo        cercle trigonométrique, angles, projections
     axe          droite réelle, intervalles
   Physique
     panneaux     repères empilés sur un même axe des temps
     forces       bilan des forces, système, projections, contrôle de l’équilibre
     trajectoire  trajectoire, vitesse et accélération calculées par le site, Frenet
     ressort      masse et ressort, horizontal ou vertical, 1 à 3 états, allongement
                  coté par le site, forces, axe du mouvement
     circuit      circuit électrique (voir ci-dessous)
   Informatique
     bits         mot binaire découpé en zones (octet, complément à deux, IEEE 754)
     cellules     tableau indexé : indices, indices négatifs, tranche, pointeurs, et
                  surtout les étapes successives d’une dichotomie
   Chimie
     lewis        atome central, voisins, doublets, charges formelles, lacune
     mesomerie    2 ou 3 formes reliées par ↔, flèches de transfert
     vsepr        donne AXnEm, le site fait la géométrie en représentation de Cram
     cases        cases quantiques, règle de Hund appliquée par le site
     maille       CS, CC, CFC en perspective, sites T/O/C, cristaux ioniques, tangence
     orbitales    diagramme d’OM : le site remplit, calcule l’indice de liaison et
                  conclut diamagnétique ou paramagnétique
     empilement   couches compactes ABAB ou ABCABC
     phase        diagramme de phases, trois domaines, point triple et point critique
   Les étiquettes de tous les schémas sont écartées automatiquement quand elles se
   chevauchent.

3. Le SVG de l’IA, champ "svg" : filtré avant affichage, avec la mention
   « à vérifier ».
Si rien ne convient, l’IA décrit le schéma voulu dans "figures_suggerees".

Les circuits en v2. L’IA décrit la STRUCTURE du circuit, le site le place :
  "source"      le générateur, à gauche, borne + en haut ;
  "circuit"     un composant, ou {"serie":[…]}, ou {"parallele":[…]}, emboîtés ;
  "valeur"      affichée sous le nom (« 100 Ω ») ;
  "bornes"      les noms des deux nœuds d’un bloc parallèle ; "courants" ses courants ;
  "mesures"     voltmètre en dérivation, ampèremètre en série, branchés par le site ;
  "conventions" flèche toutes les tensions (générateur pour la source, récepteur
                pour les autres).
Les points de jonction se posent d’office. Le placement sur grille, case par case,
reste possible pour un circuit qui n’est ni série ni parallèle (pont de Wheatstone).
Le site vérifie toujours le circuit : nœud en l’air, schéma en morceaux, pas de maille
fermée sont signalés sous le dessin. Symboles : fil, résistance, pile, source de
tension, source de courant, générateur, condensateur (et polarisé), bobine,
interrupteur, lampe, diode, DEL, fusible, moteur, ampèremètre, voltmètre.

CE QUI EST ENREGISTRÉ
---------------------
« Enregistrer dans mes leçons » garde la leçon dans le navigateur, sur cet appareil
seulement (rien n’est envoyé sur Internet). Vider les données du navigateur les
efface. Pour garder une leçon pour de bon, conserve son fichier .json quelque part.

METTRE LE SITE EN LIGNE (gratuit, pour tes camarades)
-----------------------------------------------------
GitHub Pages héberge gratuitement un site de ce genre :
1. Dépose index.html dans ton dépôt GitHub.
2. Dans le dépôt : Settings > Pages > Source : « Deploy from a branch », branche main,
   dossier / (root).
3. Au bout d’une minute, le site est à l’adresse
   https://TON-NOM.github.io/NOM-DU-DEPOT/
Le dépôt doit être public pour Pages en offre gratuite. Ne mets donc dans ce dépôt
aucune donnée personnelle : ici il n’y en a aucune, le site ne demande pas de compte.

CE QUE CE SITE NE FAIT PAS
--------------------------
Pas de comptes ni de base de données partagée : chacun a ses leçons sur son appareil.

LES FICHIERS
------------
index.html            le site (c’est le seul fichier nécessaire pour s’en servir)
prompts/fiche.txt     le prompt unique des fiches : tronc commun + trois niveaux
prompts/memo.txt      le prompt du mémo
integrer_prompts.py   recopie les prompts dans index.html après modification
VERSIONS.txt          ce qui a changé, version par version
LISEZMOI.txt          ce fichier

ORGANISATION DE index.html
--------------------------
1. Style de l’interface (palette citron, parcours en trois étapes)
2. Style de la fiche (design « Zeste », rubriques, mémo)
3. Données embarquées : exemples de leçons + les deux prompts
4. Programme : schémas et circuits, formules [[ ]] → MathML, vérification du JSON,
   rubriques, filtrage selon les réglages, construction de la fiche, interface
