LEMON — site de fiches de révision (tout en HTML)
=================================================

CE QUE C’EST
------------
Un seul fichier : index.html. Pas de Python, pas d’installation, pas de serveur.
Tu l’ouvres dans un navigateur (double-clic) et le site fonctionne, même sans Internet.

COMMENT S’EN SERVIR
-------------------
1. Ouvre index.html.
2. Clique sur « Charger l’exemple » pour voir ce que ça donne.
3. Pour ta propre leçon :
   - choisis d’abord le niveau dans « 2 · Profondeur » : il y a un prompt par niveau ;
   - clique sur « Copier le prompt » (le bouton indique le niveau choisi) ;
   - colle ce prompt dans l’IA, avec ta leçon (PDF, scan ou texte) ;
   - l’IA répond par un bloc JSON : copie-le, colle-le dans « Coller la réponse de
     l’IA », puis clique sur « Lire ce JSON ».
4. Ajuste les exemples, les parties à réviser et les options : la fiche se refait
   toute seule à chaque changement.
5. « Imprimer / PDF » pour l’avoir sur papier (dans la fenêtre d’impression, choisis
   « Enregistrer au format PDF »). « Télécharger la fiche » enregistre un fichier HTML
   autonome, que tu peux envoyer à quelqu’un.

LES TROIS PROMPTS
-----------------
Un prompt par niveau, dans le dossier prompts/ :
  1-express.txt     style télégraphique, l’indispensable et les pièges, 1 à 2 pages ;
  2-standard.txt    phrases courtes, un exemple détaillé par notion, 3 à 5 pages ;
  3-approfondi.txt  rédaction suivie, démonstrations et exercices, 6 à 10 pages.
Ce qui change d’un niveau à l’autre, c’est surtout la façon de rédiger : chaque
prompt impose ses longueurs, son ton et ses interdits, avec un exemple de ce qu’il
faut écrire et de ce qu’il ne faut pas écrire.

Chaque prompt fait écrire "profondeur": 1, 2 ou 3 dans le JSON, et le site se règle
tout seul sur ce niveau quand tu charges la leçon.

Ces fichiers sont la version qui fait foi. Si tu en modifies un, lance ensuite :
    python integrer_prompts.py
pour recopier les prompts dans index.html (c’est de là que le bouton les copie).

CE QUI EST ENREGISTRÉ
---------------------
« Enregistrer dans mes leçons » garde la leçon dans le navigateur, sur cet appareil
seulement (rien n’est envoyé sur Internet). Vider les données du navigateur les efface.
Pour garder une leçon pour de bon, conserve son fichier .json quelque part.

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

AJOUTER DES SCHÉMAS
-------------------
Dans index.html, section « 4.1 Bibliothèque de schémas » : chaque schéma est un SVG
rangé sous un identifiant. L’IA met cet identifiant dans le champ "figure" du JSON.
Pense à ajouter le nouvel identifiant à la liste des figures des trois prompts
(dans prompts/, paragraphe « Figures »), puis à relancer integrer_prompts.py.

CE QUE CE SITE NE FAIT PAS
--------------------------
Pas de comptes ni de base de données partagée : chacun a ses leçons sur son appareil.
Si tu veux un vrai partage entre plusieurs personnes (comptes, leçons communes),
c’est la version Streamlit + SQLite qui le fait, mais elle demande ton PC allumé.

LES FICHIERS
------------
index.html            le site (c’est le seul fichier nécessaire pour s’en servir)
prompts/*.txt         les trois prompts, en version lisible et modifiable
integrer_prompts.py   recopie les prompts dans index.html après modification
LISEZMOI.txt          ce fichier

ORGANISATION DE index.html
--------------------------
1. Style de l’interface (palette citron)
2. Style de la fiche (code couleur des rubriques)
3. Données embarquées : exemple de leçon + les trois prompts
4. Programme : schémas, formules [[ ]] → MathML, vérification du JSON,
   filtrage selon les réglages, construction de la fiche, interface
