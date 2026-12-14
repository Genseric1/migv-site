# Ce qu'il me faut de vous

Tout ce que je pouvais corriger seul est corrigé et en ligne. Reste
trois choses, qui ne dépendent pas de moi.

Il n'y est pas question d'adresses, de contacts ni de noms de
personnes : vous avez tranché, je ne les demanderai plus.

---

## 1. Relire les quatorze descriptions

Elles sont dans **`pages.json`**, un fichier fait pour être ouvert sans
rien connaître au code. Il ne contient que des titres et des phrases.

**Le 14 décembre, après votre remarque, je les ai toutes refaites.**
Vous aviez relevé que les enseignements ne sont pas classés par thème :
j'ai alors vérifié les quatorze pages une à une, et **cinq de mes
descriptions décrivaient une version du site qui n'existe plus**. Le
détail est dans `AUDIT-2026-12-14.md`, section CORRECTIONS DU
14 DÉCEMBRE.

Celles qui y sont maintenant collent à ce que chaque page contient
aujourd'hui, et tiennent toutes entre 120 et 160 caractères. Elles
restent **mes propositions** : vous connaissez le ministère, pas moi.
Remplacez-les par vos mots si elles ne vous vont pas.

Quand vous changez quelque chose, dites-le-moi : je lance `batir.py`
et je pousse.

## 2. Une décision : les robots d'intelligence artificielle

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

## 3. Le jour de la vraie mise en ligne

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
