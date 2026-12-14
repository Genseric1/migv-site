# Ce qu'il me faut de vous

Tout ce que je pouvais corriger seul est corrigé et en ligne. Reste
quatre choses, qui ne dépendent pas de moi. Elles sont classées par
ordre d'importance.

---

## 1. Les sept adresses, et les téléphones

**C'est de loin le plus important de cette liste.** Plus important que
tout ce que j'ai fait aujourd'hui.

Dans `commun.js`, les huit assemblées portent chacune leur latitude et
leur longitude exactes. Mais sept sur huit disent « Adresse à
préciser », et aucune n'a de numéro.

Quelqu'un qui cherche « église évangélique Bouaké » ne trouvera jamais
le MIGV tant que l'adresse de Bouaké n'est écrite nulle part. J'ai
posé les données structurées qui attendent ces informations : dès que
vous me les donnez, elles entrent dans le site sans autre travail.

Il me faut, pour chacune :

| Assemblée | Ce qu'il me faut |
|---|---|
| Abidjan | A déjà « 21 BP 374 Abidjan 21 ». Une adresse physique serait mieux qu'une boîte postale, plus un téléphone |
| Yamoussoukro | Adresse, téléphone |
| Bouaké | Adresse, téléphone |
| Vavoua | Adresse, téléphone |
| Bazra-Nattis | Adresse, téléphone |
| Senoufla | Adresse, téléphone |
| Danané | Adresse, téléphone |
| Zouan-Hounien | Adresse, téléphone |

Le nom du pasteur de chaque assemblée est aussi prévu dans le code, et
vide partout. Si vous l'avez, je le pose.

**Format libre.** Écrivez-les-moi comme vous voulez, même en vrac, je
les range.

---

## 2. Relire les quatorze descriptions

Elles sont dans **`pages.json`**, un fichier fait pour être ouvert sans
rien connaître au code. Il ne contient que des titres et des phrases.

Celles qui y sont aujourd'hui sont **mes propositions**. Vous
connaissez le ministère, pas moi. Remplacez-les par vos mots.

C'est la phrase que Google affichera sous le titre, et celle qui
apparaîtra quand quelqu'un collera un lien du site dans WhatsApp.

Visez entre 120 et 160 caractères. Dix des quatorze sont un peu
courtes aujourd'hui : `batir.py` vous le dit quand vous le lancez.

Quand vous avez fini, dites-le-moi : je lance `batir.py` et je pousse.

---

## 3. Une décision : les robots d'intelligence artificielle

Voulez-vous que les enseignements du ministère :

**a)** servent à entraîner des modèles d'IA ?
**b)** puissent être cités dans les réponses de ChatGPT, de Claude ou
de Google quand quelqu'un pose une question de foi ?

Ce sont **deux questions séparées**, et `robots.txt` permet de
répondre différemment à chacune. Les robots d'entraînement et les
robots de recherche portent des noms différents.

Mon avis, puisque vous me le demanderez : **non à (a), oui à (b)**.
Le ministère garde la maîtrise de ses textes, mais reste trouvable par
quelqu'un qui cherche une réponse. Vous tranchez, j'écris.

---

## 4. Le jour de la vraie mise en ligne

Le site est encore fermé aux moteurs : `robots.txt` dit
`Disallow: /`, et les pages portent `noindex`.

Le jour venu, **une seule ligne à changer** : dans `pages.json`,
`"indexable": false` devient `"indexable": true`. Je lance `batir.py`,
les quatorze `noindex` partent d'un coup, et je modifie `robots.txt`.

Dites-moi seulement quand.

---

# Deux choses que je n'ai pas touchées, exprès

**Le PDF de 8,9 Mo.** `le-temps-avant-les-temps-des-nations.pdf` est
lourd, et il est publié. Je ne l'ai pas compressé : c'est un document
du ministère, et une mauvaise compression abîmerait sa mise en page.
Si le ministère peut en fournir un export plus léger, je le remplace.
Sinon on le laisse.

**Le contenu des traités et des livres.** Vous me l'avez dit : il
arrive fourni et validé par le ministère. Je n'y touche pas et je ne
vous en reparle pas.
