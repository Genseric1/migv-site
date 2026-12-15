# La base du site MIGV

Écrit le 15 décembre 2026.

## Ce que c'est, en une phrase

Un classeur en fichiers texte. Chaque chose que le site publie y a une
fiche, et une seule.

Ce n'est **pas** une base de données au sens d'un serveur. Le site est
hébergé sur GitHub Pages, qui ne sait que servir des fichiers : aucun
programme n'y tourne, donc aucun PostgreSQL ni MySQL n'est possible. Ce
qu'on a ici en a pourtant toutes les propriétés utiles : des tables, des
clés primaires, des clés étrangères, une table de liaison et une
vérification automatique. La différence est que la requête se fait une
seule fois, quand on construit le site, et non à chaque visite.

## État au 15 décembre 2026

| Tiroir | Fiches | Dont en ligne |
|---|---|---|
| Enseignements | 3 | 3 |
| Vidéos | 8 | 8 |
| Dimanches | 2 | 2 |
| Assemblées | 8 | 8 |
| Actualités | 0 | 0 |
| Collections | 0 | 0 |

**La base ne contient que ce que le ministère a réellement remis** : un
traité avec son texte, et deux livres en PDF.

Elle a d'abord compté 87 fiches, ce qui était une faute de ma part. Les
84 autres étaient la bibliographie de l'ancien site : des titres sans
aucun fichier, et précisément le nombre que la consigne demandait
d'oublier. Elles ont été retirées le 15 décembre 2026, de la base
**et** de `ressources.js`.

Un titre entrera ici le jour où son fichier arrivera, et pas avant.

## Comment c'est rangé

```
base/
  LISEZ-MOI.md               ce document
  enseignements/             un fichier par enseignement
    traite-028-le-jeune-et-la-priere-par-le-silence.json
    livre-007-les-aspects-visibles-et-invisibles-de-dieu.json
    livre-009-le-temps-avant-les-temps-des-nations.json
  videos.json
  dimanches.json
  assemblees.json
  actualites.json            vide
  collections.json           vide
  collections-liens.json     vide
```

**Pourquoi un fichier par enseignement, et une liste pour le reste.**
Un enseignement arrive un par un : le ministère remet un traité, puis un
autre. Ajouter un traité doit donc être « déposer un fichier », jamais
« rouvrir un fichier que tout le site partage ». Une virgule mal placée
dans une grande liste abîme toutes les autres fiches ; un fichier abîmé
n'abîme que lui-même. Les vidéos, les dimanches et les assemblées
n'arrivent pas de cette façon, et tiennent très bien dans une liste.

---

## Les clés

### La clé primaire : `id`

C'est l'étiquette de la fiche. Un texte lisible, calculé **à partir du
titre**, toujours de la même façon : minuscules, accents enlevés, tout
le reste remplacé par des tirets.

> « Le jeûne et la prière par le silence »
> → `le-jeune-et-la-priere-par-le-silence`

Elle ne change jamais et ne resservira jamais pour une autre fiche, même
si celle-ci disparaît.

**Pourquoi calculée et non tapée.** L'ancienne étiquette de ce même
traité était `la-pri-re-par-le-silence` : le mot « jeûne » avait disparu
et le « è » de « prière » avait été mangé. Elle fonctionnait, mais plus
personne ne pouvait deviner à quoi elle correspondait. Elle avait été
tapée une fois à la main, et jamais relue. `verifier-base.py` refuse
désormais toute étiquette qui ne correspond pas à son titre.

### La clé étrangère

Une mention portée par une fiche, qui dit à quelle autre fiche elle
appartient. Dans cette base, elle apparaît dans `collections-liens.json`
sous la forme des champs `enseignement_id`, `video_id` et
`collection_id`.

**Où sont passées les autres.** Le texte d'un traité, son image, son
PDF et son audio sont écrits **dans** sa fiche, et non dans une table à
part reliée par une clé. Ce n'est pas une entorse : quand un enfant
appartient à exactement un parent et à lui seul, le ranger dans le
fichier du parent dit la même chose qu'une clé étrangère, et rend
l'orphelin impossible. La clé étrangère reste nécessaire là où l'enfant
peut être partagé, c'est-à-dire entre un enseignement et une collection.

### La table de liaison : `collections-liens.json`

Elle ne contient rien d'autre que des couples : « cet enseignement
appartient à cette collection ». Elle existe parce qu'un enseignement
peut relever de plusieurs collections, et une collection rassembler
plusieurs enseignements. Sans elle, il faudrait écrire la liste des
collections dans chaque enseignement **et** la liste des enseignements
dans chaque collection, c'est-à-dire la même information deux fois.

**Elle est vide, et c'est une décision.** Le 14 décembre 2026, Gens Eric
a répondu « je ne les valides pas » au sujet des six noms de collections
qui traînaient dans le code, et le 15 : « je ne sais pas encore
étiqueter les collections, ce chantier prendra volontairement du
temps ». Tant que le ministère n'aura pas dit comment il veut ranger,
cette table reste blanche et les pages Collections restent en chantier.

---

## Les tiroirs, un par un

### `enseignements/`

Un traité ou un livre. C'est la définition du ministère, donnée le
14 décembre 2026 : « un enseignement est un ensemble qui peut être soit
un traité ou un livre ».

| Champ | Ce que c'est |
|---|---|
| `id` | l'étiquette, calculée sur le titre |
| `genre` | `traite` ou `livre` |
| `titre` | le titre, tel que le ministère l'écrit |
| `numero` | le numéro du **recueil du ministère** |
| `parution` | le rang de mise en ligne, ou `null` |
| `texte` | `{mots, paras}`, ou `null` |
| `medias` | la liste des fichiers rattachés |

**`numero` ne sert qu'au ministère.** Il permet de retrouver un document
dans ses papiers. Il ne s'affiche nulle part sur le site et n'ordonne
rien.

**`parution` décide de tout.** Un enseignement sans `parution` n'existe
pas pour le visiteur : il n'apparaît sur aucune page. C'est le seul
interrupteur entre « le document est dans la base » et « c'est en
ligne ». Aujourd'hui les trois fiches ont une `parution`, puisque la
base ne contient que du publié.

**`medias`** porte des entrées `{role, chemin}`, où `role` vaut `image`,
`pdf` ou `audio`. Un format de plus un jour, un ePub par exemple, c'est
**un mot de plus** dans la liste `ROLES_ENSEIGNEMENT` de
`verifier-base.py`. Aucune table ne bouge, aucune page n'est réécrite.

**`texte.paras`** est la liste des paragraphes. Une entrée qui commence
par `#` est un intertitre, à rendre comme tel et non comme un
paragraphe.

### `videos.json`

| Champ | Ce que c'est |
|---|---|
| `id` | l'étiquette, calculée sur le titre |
| `titre`, `duree` | |
| `format` | `long` ou `court` |
| `pour_debuter` | proposée à qui arrive sans savoir par où commencer |
| `medias` | `{role, reference}` ou `{role, chemin}` |

**L'identifiant YouTube n'est plus la clé.** Il l'était dans
`ressources.js`. Gens Eric a posé la bonne question le 15 décembre
2026 : et si une vidéo vient de Facebook, ou si c'est un Short, ou si
c'est un simple fichier sans aucun lien ? Elle n'aurait alors pas eu de
clé du tout.

La clé est donc une étiquette à nous, et **la façon dont la vidéo est
portée devient un média rattaché**, exactement comme le PDF d'un traité :
`role` vaut `youtube`, `facebook` ou `fichier`. Ajouter une plateforme,
c'est ajouter une valeur à cette liste.

Et un Short n'est pas un nouveau tiroir : c'est `format: "court"`.

### `dimanches.json`

La prédication du dimanche. **La date est la clé primaire**, seule
exception à la règle de l'étiquette : il y a un culte par dimanche, la
date ne peut pas se répéter, et elle se lit.

Les cinq points de la prédication sont rangés dans sa fiche, pour la
même raison que le texte d'un traité : ils n'appartiennent qu'à elle.

### `assemblees.json`

Les huit assemblées, celles que la carte de la page Contact montre.

Le bloc `carte` (`cote`, `ly`) n'est **pas** une donnée : ce sont des
réglages de dessin, qui disent de quel côté de son point poser
l'étiquette et à quelle hauteur. Ils sont rangés à part pour qu'on voie
d'un coup d'œil ce qui décrit l'assemblée et ce qui décrit son
affichage.

### `actualites.json`

Vide, et c'est voulu : le ministère n'a transmis aucune actualité à ce
jour. Les champs prévus, repris de `actualites.html` : date, titre,
genre, lieu, compte rendu, photo facultative, et un drapeau de mise en
avant.

Le **genre** d'une actualité fabrique son propre filtre : on écrit
« Séminaire », le bouton « Séminaire » apparaît tout seul. Rien à
décider d'avance, contrairement aux collections.

---

## Les deux programmes

### `convertir-en-base.py`

Lit `ressources.js`, `commun.js` et `textes-valides.js`, et écrit ce
dossier. Il **efface et réécrit** les fichiers de données, donc deux exécutions
de suite donnent exactement le même résultat.

Il ne recopie rien à la main : il lit les fichiers avec un vrai moteur
JavaScript, par `extraire-donnees.js`, c'est-à-dire exactement ce que lit
le navigateur du visiteur.

Il n'efface que les fichiers qu'il écrit. Sa première version faisait
table rase du dossier, et a supprimé ce document ; un programme qui
régénère des données n'a aucune raison de détruire la documentation
posée à côté.

### `verifier-base.py`

Le gendarme. Il refuse :

- deux fiches qui porteraient la même étiquette ;
- une étiquette qui ne correspond pas à son titre ;
- deux documents avec le même numéro de recueil ;
- deux enseignements au même rang de parution ;
- un fichier annoncé mais absent du disque ;
- un enseignement publié qui n'offre ni texte, ni PDF, ni audio ;
- un rôle de média inconnu ;
- une assemblée dont les coordonnées tombent hors de la Côte d'Ivoire ;
- un lien de collection qui ne mène nulle part.

Les huit premières règles ont été éprouvées le 15 décembre 2026 en
injectant volontairement chaque faute : les huit ont été refusées.

---

## Ce qui n'est pas encore fait

**Le site ne lit pas encore cette base.** Il lit toujours
`ressources.js`. Cette étape-ci est volontairement séparée : tant
qu'elle n'est pas franchie, `base/` est un miroir qu'on peut écraser et
reconstruire sans aucun risque pour ce qui est en ligne.

Le jour où le site lira la base, `ressources.js` cessera d'être la
source : il sera engendré depuis `base/`, ou il disparaîtra.

Viennent ensuite, dans cet ordre, parce que chacun a besoin du
précédent : la **construction automatique sur GitHub**, pour que le site
se fabrique seul à chaque dépôt, puis le **portail**, où le pasteur
dépose un traité sans jamais voir un fichier JSON.
