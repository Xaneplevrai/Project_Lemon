LEMON v3.0 — site de fiches de révision (tout en HTML)
======================================================

CE QUE C’EST
------------
Un seul fichier : index.html. Pas de Python, pas d’installation, pas de serveur.
Tu l’ouvres dans un navigateur (double-clic) et le site fonctionne, même sans Internet.

COMMENT S’EN SERVIR
-------------------
La barre de gauche montre une étape à la fois. Clique sur les points pour passer de l’une
à l’autre. Le bouton jaune fait toujours la prochaine chose utile.
1. Prompt. Choisis « Fiche de révision » ou « Mémo · une page », la matière et ton IA,
   puis « Copier le prompt ». Colle-le dans l’IA, avec ta leçon (PDF, scan ou texte).
2. Réponse. Colle le bloc JSON de l’IA, puis « Lire la réponse ». Le bouton jaune propose
   ensuite la suite : 2e prompt, 3e prompt, réparation d’un passage.
3. Réglages. Exemples, parties à réviser, et sous « Plus d’options » : schémas, plan,
   pièges, auto-test, mention hors périmètre. Puis « Imprimer / PDF ».
La poignée au milieu replie la barre. Au-dessus de la fiche : « Modifier » et
« Télécharger » (un fichier HTML autonome). Sur téléphone, ces boutons flottent en bas.
« Mes leçons » est dans la barre, avec l’avancement de chaque fiche.

UNE FICHE, TROIS VERSIONS
-------------------------
Il n’y a plus de niveau à choisir : chaque prompt complète la fiche.
1. Express          le cours : définitions, propriétés, démonstrations expliquées, formules
                    clés, méthodes, tableaux, remarques. Elle se suffit à elle-même.
2. Quasi-complète   exemples, erreurs fréquentes, vrai ou faux, exercices, pièges,
                    auto-test. Le site donne à l’IA la liste des notions, et range chaque
                    réponse derrière la bonne.
3. Complète         les schémas réclamés par les deux premières réponses.
Tu peux rester en Express ou en Quasi-complète, et reprendre plus tard.
L’IA doit répondre dans un bloc de code : prends son bouton « Copier ». Si elle affiche
un dessin au lieu de son code, le dessin se perd à la copie, et le site le signale.
Recoller une réponse corrigée remplace l’ancienne sans rien doubler, et garde le reste.
Les fiches faites avant la v3.0 s’ouvrent toujours.

CE QUE L’IA DOIT RESPECTER
--------------------------
  - Aucun plafond : tout ce que la leçon a d’important est dans la fiche. Dans le doute,
    l’IA garde.
  - Une démonstration est expliquée le plus simplement possible, jamais recopiée : l’idée
    en une phrase, puis une action par étape avec sa raison.
  - Une démonstration absente de la leçon n’est ajoutée que dans un cas extrême, avec la
    mention « Démonstration ajoutée ».
  - Des schémas quand ils sont nécessaires, d’abord pour les notions importantes.

LE PREMIER PROMPT (ASSEMBLÉ EN TROIS MORCEAUX)
----------------------------------------------
Le site recolle ces morceaux au moment où tu cliques sur « Copier le prompt » :

    tronc-complet.txt  ou  tronc-leger.txt     les règles générales
  + matiere-maths / -physique / -chimie / -info.txt   ce qui est propre à la matière
  + le bloc « @@@ EXPRESS @@@ » du tronc       ce que contient la fiche Express

Dans le tronc, {{MATIERE}} marque l’endroit où le module de la matière s’insère
(section 6 bis), {{IDENTITE}} reçoit le bloc EXPRESS (section 3) et {{NOM_MATIERE}} le nom
de la matière. Chaque module contient deux blocs, « @@@ COMPLET @@@ » et « @@@ LEGER @@@ »,
fermés chacun par « @@@ FIN @@@ ».

LES SCHÉMAS, EN DERNIER
-----------------------
Les deux premiers prompts ne parlent pas de dessin. L’IA signale seulement où un
schéma aiderait :
    "schema_voulu": {"type": "courbe", "montre": "x² sur [−3 ; 3], tangente en 1"}
Le site lit ces demandes et fabrique le dernier prompt avec les éléments concernés et
le mode d’emploi des seuls types réclamés (prompts/schemas.txt, un bloc par type). La
réponse ne contient que les schémas, chacun avec l’identifiant de son élément.
Chaque schéma est tracé avant d’être accepté. S’il est refusé, il reste demandé, et la
raison du refus part dans le prompt suivant. En attendant, sa place est marquée à
l’écran, jamais à l’impression.
Une fiche qui contient déjà ses schémas (champ "schema") se lit comme avant.

LA VERSION LÉGÈRE
-----------------
« Ton IA », à l’étape 1, choisit entre les deux troncs. La version légère est faite pour
une IA gratuite ou locale : moins de rubriques, des consignes courtes, et une petite leçon
suivie du JSON exact qu’elle doit donner. Un modèle faible copie une forme bien mieux
qu’il n’interprète une règle.
Relis ses démonstrations et ses exercices : c’est là qu’une IA faible se trompe le plus.
Le site vérifie la forme, pas les calculs.

Les lignes qui commencent par ## sont des notes pour toi : elles ne partent pas
dans l’IA.

SI L’IA SE TROMPE QUAND MÊME
-----------------------------
Le site redresse tout seul ce qu’il peut sans rien inventer : identifiants
manquants, niveau absent déduit du type, LaTeX traduit, clôtures ``` retirées
d’un code, renvois dans le vide, lignes de tableau incomplètes. Un rapport
dépliable dit exactement ce qui a été corrigé, chaque formule traduite comprise.
Ce qu’aucun programme ne peut deviner reste signalé, avec le nom du passage : « e5 »,
« piège 2 », « question 3 ». Le bouton « Copier un prompt de réparation » n’envoie à
l’IA que ces passages. Elle ne renvoie qu’eux, et le site les remet à leur place :
  - un passage qui n’était pas à corriger ne peut pas être modifié ;
  - une correction qui ne règle rien, ou qui abîme autre chose, est refusée ;
  - les schémas et l’entraînement déjà en place sont gardés.
Si c’est la structure du JSON qui est fausse, le site redemande la réponse entière. Si
le JSON est illisible, un bouton copie la demande à envoyer à l’IA.

CORRIGER LA FICHE SOI-MÊME
--------------------------
Clique sur « Modifier », à côté de « Télécharger » : un crayon apparaît au bord
de chaque bloc. « Terminer » les cache. Le formulaire s’ouvre sous le bloc choisi, et le bloc montre le résultat pendant que tu
écris. Titres, tableaux, étapes, formules, code, pièges : tout se modifie.
  - « Gras » et « Formule » entourent le texte sélectionné ;
  - « Monter », « Descendre » et « Supprimer » agissent sur le bloc entier ;
  - Ctrl+Entrée enregistre, Échap annule ;
  - « Annuler la dernière », dans la barre, ou Ctrl+Z, revient en arrière tant que la
    page reste ouverte.
La leçon ouverte est gardée dans le navigateur. Si elle est dans « Mes leçons », elle y
est mise à jour à chaque modification.
Si tu recolles une réponse de l’IA pour la même leçon, tes modifications sont remises à
leur place. Un bloc que l’IA a trop changé est signalé. « Oublier mes modifications »
repart de la réponse de l’IA.
Dans le JSON, "modifie", "modifs", "retires" et "ordre" servent à cela : n’y touche pas.

LES RÈGLES COMMUNES
-------------------
Le bloc de code, le JSON, la notation des formules et le gras sont écrits une seule fois,
dans prompts/regles-communes.txt. Dans un prompt, {{COMMUN GRAS}} reçoit le bloc GRAS.
Pour changer une de ces règles partout, corrige ce fichier, puis lance
integrer_prompts.py.

UNE LEÇON TRÈS LONGUE
---------------------
L’IA n’abrège pas : elle écrit les premières parties en entier et annonce celles qui
restent (champ "reste"). Le bouton jaune devient « Copier la suite », et le site assemble
les morceaux. C’est pareil pour l’entraînement.
Tu peux aussi choisir les parties toi-même dans la section 2 du prompt. Une réponse qui
porte le même titre et d’autres parties s’ajoute toute seule à la leçon ouverte. Si elle
refait une partie déjà là, le site demande s’il faut mettre à jour cette partie ou
remplacer toute la leçon.

LES RUBRIQUES
-------------
Rubriques de texte : définition, propriété, méthode, remarque, exemple,
démonstration, exercice, ajout.
Rubriques de forme, nouvelles en v2 :
  formule_cle   une formule importante, encadrée ; toutes celles de la leçon en ont une
  tableau       comparaison ou récapitulatif ; un coin vide fait de la 1re colonne
                des intitulés
  variations    tableau de variations construit par le site à partir des valeurs
                remarquables et des signes ; valeur interdite avec « || »
  vocabulaire   mot, sens, exemple en contexte (langues, lexique technique)
  confondre     deux notions voisines en vis-à-vis
  erreur        une erreur de copie typique, et la version juste
  mnemo         un moyen mnémotechnique, jamais inventé
  vraifaux      auto-test éclair ; la réponse est floutée et décolorée à l’écran (les
                pastilles sont grises et de même largeur, rien ne se devine), lisible
                au survol, et imprimée en clair avec ses couleurs
Rubriques ajoutées en v2.2, surtout pour la chimie :
  equation      une équation chimique encadrée et centrée (notation chimique, sans [[ ]])
  reperes       les ordres de grandeur à citer de mémoire, une valeur par case
  seuils        un critère chiffré en bande graduée : r/R, Δχ… une zone de plus que
                de bornes
  carte_type    les mêmes champs répétés pour plusieurs cas, en cartes côte à côte
  notation      la légende des signes du chapitre (⊕, lacune, AXnEm, σ*)
  limite        ce qu’un modèle rend et ce qu’il n’explique pas, en vis-à-vis
  code          un programme : "python", "pseudo" (pseudo-code français) ou "console"
                (session >>>). Le site colore seul ; "lignes" numérote, "sortie"
                montre un appel et son résultat
Le plan du chapitre (les sections en pastilles en haut de la fiche) est construit par
le site ; il se retire dans « Plus d’options ».

LE GRAS
-------
Dans un texte, ** ** met en gras ce qu’il faut retenir : **la borne de droite est
exclue**. C’est du gras ordinaire, plus appuyé et plus foncé que le texte autour.
Le gras peut envelopper une formule ou du code : **la borne `j` est exclue**. En
revanche il ne se déclenche jamais à l’intérieur d’un code, donc `2 ** 3 ** 2` reste
une puissance Python.
Les prompts l’exigent, sans nombre maximum : ils demandent seulement de viser les mots
qui décident, pas la phrase entière. Le site ne signale qu’un ** non refermé.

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
Les mathématiques (huit leçons) et l’informatique (cinq chapitres) sont garnies ; la
physique et la chimie attendent leurs premières fiches.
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
Le mémo n’est pas une version de la fiche : c’est un autre objet, avec son prompt
(prompts/memo.txt) et sa structure JSON ("format": "memo", des « blocs » au lieu des
« sections »). Trois sortes d’entrées seulement :
  formule  un nom de 1 à 4 mots et la formule seule, encadrée ;
  loi      un énoncé à réciter par cœur, encadré, 25 mots au plus ;
  def      une définition, à titre d’exception, 12 mots au plus.
Pas d’explication, pas d’exemple, pas de schéma. Deux colonnes, une page A4 visée :
15 à 26 entrées, 30 au plus. En mémo, les exemples et les options
disparaissent de la barre ; seul le choix des blocs reste. C’est la leçon qui décide de
son rendu : un JSON de mémo s’affiche toujours en mémo, une fiche toujours en fiche.

Les fichiers de prompts/ sont la version qui fait foi. Si tu en modifies un, lance :
    python integrer_prompts.py
pour les recopier dans index.html (c’est de là que le bouton les copie). Le script
vérifie au passage que chaque bloc @@@ est bien fermé par son « @@@ FIN @@@ » et
qu’aucun gabarit {{…}} ne manque : il refuse d’écrire plutôt que de livrer un
prompt amputé.

LES SCHÉMAS
-----------
Trois moyens, du meilleur au dernier recours.

1. La bibliothèque : des SVG écrits à la main, rangés sous un identifiant dans
   index.html (section « 4.1 Bibliothèque de schémas »), appelés par le champ "figure".

2. La description : l’IA remplit le champ "schema", le site trace. Dix-huit types :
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
« Enregistrer la leçon » garde la leçon dans le navigateur, sur cet appareil
seulement (rien n’est envoyé sur Internet). Vider les données du navigateur les
efface. Pour garder une leçon pour de bon, clique sur
« Télécharger le JSON » : le fichier contient la fiche et ses schémas.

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
README.md             la présentation affichée sur GitHub
integrer_prompts.py   recopie les prompts dans index.html après modification

prompts/              ce que le site donne à l’IA
  tronc-complet.txt   les règles générales, pour une IA puissante
  tronc-leger.txt     les mêmes, réécrites court, pour une IA plus faible
  matiere-*.txt       ce qui est propre à chaque matière, en deux versions
  entrainement.txt    le deuxième prompt : exemples, erreurs, exercices, pièges
  schemas.txt         le dernier prompt : un bloc par type de schéma
  reparation.txt      les demandes de correction, et la demande de suite
  regles-communes.txt les règles partagées par tous les prompts
  memo.txt            le prompt du mémo
  fiche.txt           l’ancien prompt unique, gardé pour mémoire (v2.5)

fiches/               les fiches en PDF
  maths/              les huit leçons de maths
  informatique/       les cinq chapitres d’informatique
  exemples/           les fiches du menu « Exemples »

docs/                 LISEZMOI, VERSIONS (ce qui a changé), GUIDE-GITHUB
archives/             l’ancien site (lemon-v2.12.1/) et les anciennes maquettes

ORGANISATION DE index.html
--------------------------
1. Style de l’interface (palette citron, parcours en trois étapes)
2. Style de la fiche (design « Zeste », rubriques, mémo), puis style v3.0 pour l’écran
3. Données embarquées : exemples de leçons + les prompts
4. Programme : schémas et circuits, formules [[ ]] → MathML, vérification du JSON,
   rubriques, filtrage selon les réglages, construction de la fiche, interface
