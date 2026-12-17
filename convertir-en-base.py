# -*- coding: utf-8 -*-
"""Ecrit la base du site a partir des fichiers de donnees actuels.

A QUOI SERT CE PROGRAMME.

Les donnees du site vivent aujourd'hui dans du JavaScript : ressources.js
porte les traites, les livres et les videos, commun.js porte les
dimanches et les assemblees, textes-valides.js porte le texte integral
du seul traite publie. Ce programme les lit et les ecrit une bonne fois
dans le dossier base/, en JSON.

POURQUOI UNE CONVERSION ET NON UNE RECOPIE A LA MAIN.

Recopier 87 titres a la main, c'est 87 occasions de se tromper, et
personne ne s'en apercevrait. Ce programme ne tape rien : il lit les
fichiers avec un VRAI moteur JavaScript, par extraire-donnees.js, donc
exactement ce que lit le navigateur du visiteur. Ce qui sort est ce qui
est deja en ligne, sans interpretation.

CE QU'IL NE FAIT PAS.

Il ne touche a aucune page et ne change rien a ce que voit le visiteur.
Il ecrit un dossier a cote, c'est tout. Brancher le site sur cette base
est une seconde etape, separee volontairement : tant qu'elle n'est pas
faite, ce programme peut etre relance autant de fois qu'on veut sans
aucun risque.

ON LE RELANCE AUTANT DE FOIS QU'ON VEUT.

Il efface les fichiers QU'IL ECRIT, puis les reecrit. Il est donc
« idempotent » : deux executions de suite donnent exactement le meme
resultat. Il ne touche pas a LISEZ-MOI.md, qui est redige a la main. Tant que le site n'est pas branche dessus, la source de
verite reste ressources.js, et ce programme n'est qu'un miroir.

APRES LUI, LANCER verifier-base.py : c'est lui qui controle que les
cles sont uniques, que les liens menent quelque part et que les
fichiers annonces existent sur le disque.
"""

import io
import json
import os
import re
import shutil
import subprocess
import sys
import unicodedata

RACINE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(RACINE, 'base')


# ------------------------------------------------------------------ #
#  OUTILS
# ------------------------------------------------------------------ #

def donnees():
    """Les donnees du site, lues par Node dans les vrais fichiers.

    Meme technique que prerendu.py, et pour la meme raison : ecrire un
    second analyseur en Python ferait deux programmes a maintenir et un
    ecart garanti le jour ou l'un des deux prend du retard.
    """
    sortie = subprocess.run(
        ['node', os.path.join(RACINE, 'extraire-donnees.js')],
        cwd=RACINE, capture_output=True, timeout=60)
    if sortie.returncode != 0:
        raise RuntimeError('extraire-donnees.js a echoue : '
                           + sortie.stderr.decode('utf-8', 'replace')[:500])
    return json.loads(sortie.stdout.decode('utf-8'))


def etiquette(titre):
    """Fabrique l'etiquette d'une fiche a partir de son titre.

    L'ETIQUETTE EST LA CLE PRIMAIRE. Elle doit etre lisible dans une
    adresse, stable dans le temps, et calculee TOUJOURS de la meme
    facon : c'est ce calcul unique qui empeche les etiquettes fausses.

    Exemple de ce qu'on repare ici. Le seul texte publie portait
    l'etiquette « la-pri-re-par-le-silence » : le mot « jeune » avait
    disparu et le « e » accent grave de « priere » avait ete mange.
    Personne ne l'avait voulu, elle avait ete tapee a la main une fois
    et plus jamais relue.

    COMMENT ON ENLEVE LES ACCENTS. unicodedata.normalize('NFD', ...)
    separe une lettre accentuee en deux morceaux : la lettre nue et
    l'accent. On jette ensuite tous les morceaux de categorie « Mn »
    (mark, nonspacing), c'est-a-dire les accents. « e » devient donc
    « e », et non un caractere perdu.
    """
    t = unicodedata.normalize('NFD', str(titre))
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    t = t.replace('Œ', 'OE').replace('œ', 'oe')
    t = t.replace('Æ', 'AE').replace('æ', 'ae')
    t = t.lower()
    t = re.sub(r"[^a-z0-9]+", '-', t)
    return t.strip('-')


def ecrire(chemin, donnee):
    """Ecrit un fichier JSON, lisible par un humain.

    indent=2 pour qu'on puisse l'ouvrir dans le Bloc-notes et le lire.
    ensure_ascii=False pour que les accents restent des accents et non
    des \\u00e9. sort_keys=False pour garder l'ordre dans lequel on a
    construit la fiche, qui est l'ordre naturel de lecture.

    Fin de ligne LF, comme les fichiers de donnees du site, pour que
    git ne signale pas une modification la ou rien n'a change.
    """
    os.makedirs(os.path.dirname(chemin), exist_ok=True)
    with io.open(chemin, 'w', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(donnee, ensure_ascii=False, indent=2) + '\n')


# ------------------------------------------------------------------ #
#  LES ENSEIGNEMENTS : traites et livres dans le meme tiroir
# ------------------------------------------------------------------ #

def enseignements(d):
    """Une fiche par enseignement, un fichier par fiche.

    POURQUOI UN FICHIER PAR ENSEIGNEMENT, et non une grande liste.
    Parce qu'un enseignement arrive un par un. Ajouter un traite doit
    etre « deposer un fichier », jamais « rouvrir un fichier que tout
    le site partage ». Une virgule mal placee dans une grande liste
    efface les 86 autres ; un fichier abime n'abime que lui-meme.

    POURQUOI TRAITES ET LIVRES ENSEMBLE. Parce que c'est la definition
    du ministere, donnee le 14 decembre 2026 : « un enseignement est un
    ensemble qui peut etre soit un traite ou un livre ». Un seul champ
    les distingue, genre, qui vaut « traite » ou « livre ».

    OU EST PASSEE LA CLE ETRANGERE DU TEXTE. Dans le schema dessine,
    le texte etait une table a part, reliee par enseignement_id. Ici
    le texte est ECRIT DANS la fiche. Ce n'est pas une entorse : quand
    un enfant appartient a exactement un parent et a lui seul, le
    ranger dans le fichier du parent dit la meme chose qu'une cle
    etrangere, et rend impossible l'orphelin. La cle etrangere reste
    necessaire la ou l'enfant peut etre partage, par exemple entre un
    enseignement et une collection.
    """
    textes = {t['id']: t for t in d['DATA_VALIDES']}
    fiches, vus = [], {}

    for genre, liste, dossier_media in (('traite', d['TRAITES'], 'images/traites'),
                                        ('livre', d['LIVRES'], None)):
        for e in liste:
            cle = etiquette(e['t'])
            if cle in vus:
                raise SystemExit(
                    'DEUX ENSEIGNEMENTS DONNERAIENT LA MEME ETIQUETTE : %r\n'
                    '  %s n %s : %s\n  %s n %s : %s\n'
                    'Une etiquette est une cle primaire : elle ne peut pas '
                    'servir deux fois. Il faut distinguer les deux titres.'
                    % (cle, vus[cle][0], vus[cle][1], vus[cle][2],
                       genre, e['n'], e['t']))
            vus[cle] = (genre, e['n'], e['t'])

            medias = []
            if e.get('img'):
                medias.append({'role': 'image', 'chemin': e['img']})
            if e.get('pdf'):
                medias.append({'role': 'pdf', 'chemin': e['pdf']})
            if e.get('audio'):
                medias.append({'role': 'audio', 'chemin': e['audio']})

            texte = None
            if e.get('txt'):
                src = textes.get(e['txt'])
                if src is None:
                    raise SystemExit(
                        'LE TRAITE n %s ANNONCE UN TEXTE QUI N EXISTE PAS : %r\n'
                        'Son champ txt pointe vers une entree absente de '
                        'DATA_VALIDES, dans textes-valides.js.' % (e['n'], e['txt']))
                texte = {'mots': src.get('mots'), 'paras': src['paras']}

            fiches.append({
                'id': cle,
                'genre': genre,
                'titre': e['t'],
                # numero : le numero du RECUEIL DU MINISTERE. Il sert a
                # Gens Eric et au ministere pour retrouver un document
                # dans leurs papiers. Il ne s'affiche nulle part et il
                # n'ordonne rien sur le site.
                'numero': e['n'],
                # parution : l'ordre de mise en ligne, ou null. C'est
                # LUI qui decide si le visiteur voit quelque chose. Un
                # enseignement sans parution n'existe pas pour le site.
                'parution': e.get('p'),
                'texte': texte,
                # couleur : le triplet RVB dominant de l'image, calcule
                # une fois par couvertures.py. Il vit dans la fiche et
                # non dans le media, parce qu'il decrit l'enseignement
                # tel qu'on l'affiche, pas le fichier image lui-meme :
                # changer l'image sans changer la couleur reste permis.
                'couleur': e.get('coul'),
                'medias': medias,
            })

    for f in fiches:
        nom = '%s-%03d-%s.json' % (f['genre'], f['numero'], f['id'])
        ecrire(os.path.join(BASE, 'enseignements', nom), f)
    return fiches


# ------------------------------------------------------------------ #
#  LES VIDEOS
# ------------------------------------------------------------------ #

def videos(d):
    """Les videos, une liste, parce qu'elles n'arrivent pas une par une.

    L IDENTIFIANT YOUTUBE N EST PLUS LA CLE, ET C EST VOULU.

    Il l'etait dans ressources.js. Gens Eric a pose la bonne question
    le 15 decembre 2026 : « et si apres il y a d'autres types de
    videos qui ne sont pas forcement des liens youtube ? des shorts,
    des videos issues de facebook, ou juste des videos qui ne sont
    rattachees a aucun lien ». Une video que le ministere nous remet
    en fichier n'a aucun identifiant YouTube : elle n'aurait donc pas
    eu de cle du tout.

    La cle est maintenant une etiquette a nous, calculee sur le titre.
    La facon dont la video est PORTEE devient une petite fiche
    rattachee, exactement comme le PDF ou l'audio d'un enseignement :
    role « youtube », « facebook » ou « fichier ». Ajouter une
    plateforme, c'est ajouter une valeur a ce champ, rien d'autre.

    format : « long » ou « court ». Un Short n'est pas un nouveau
    tiroir, c'est une valeur. Tout est « long » aujourd'hui, le site
    n'ayant que des videos longues.
    """
    out, vus = [], set()
    for v in d['VIDS']:
        cle = etiquette(v['t'])
        if cle in vus:
            raise SystemExit('DEUX VIDEOS DONNERAIENT LA MEME ETIQUETTE : %r' % cle)
        vus.add(cle)
        out.append({
            'id': cle,
            'titre': v['t'],
            'duree': v['d'],
            'format': 'long',
            # pour_debuter : la video est proposee a qui arrive sans
            # savoir par ou commencer. Elle s'appelait « deb ».
            'pour_debuter': bool(v.get('deb')),
            'medias': [{'role': v['src'], 'reference': v['id']}],
        })
    ecrire(os.path.join(BASE, 'videos.json'), out)
    return out


# ------------------------------------------------------------------ #
#  LES DIMANCHES
# ------------------------------------------------------------------ #

def dimanches(d):
    """Une predication par date.

    LA DATE EST LA CLE PRIMAIRE, et c'est le seul endroit de la base ou
    la cle n'est pas une etiquette. C'est legitime : il y a un culte par
    dimanche, la date ne peut pas se repeter, et elle se lit.

    Les cinq points sont des enfants de la predication, ranges dans sa
    fiche pour la meme raison que le texte d'un traite : ils
    n'appartiennent qu'a elle.
    """
    out = []
    for jour in sorted(d['PRED']):
        p = d['PRED'][jour]
        out.append({
            'jour': jour,
            'titre': p['titre'],
            'orateur': p['orateur'],
            'chapo': p['chapo'],
            'minutes': p.get('min'),
            'citation': {'texte': p['cit'], 'reference': p['ref']},
            'points': [{'titre': pt['t'], 'texte': pt['x'],
                        'reference': pt.get('r')} for pt in p.get('points', [])],
            'medias': ([{'role': 'image', 'chemin': p['img']}] if p.get('img') else []),
        })
    ecrire(os.path.join(BASE, 'dimanches.json'), out)
    return out


# ------------------------------------------------------------------ #
#  LES ASSEMBLEES
# ------------------------------------------------------------------ #

def assemblees(d):
    """Les huit assemblees, celles que la carte montre.

    cote et ly ne sont PAS des donnees : ce sont des reglages de
    dessin, qui disent de quel cote de son point poser l'etiquette sur
    la carte et a quelle hauteur. Ils sont ranges a part, sous
    « carte », pour qu'on voie d'un coup d'oeil ce qui decrit
    l'assemblee et ce qui decrit son affichage.
    """
    out, vus = [], set()
    for a in d['ASSEMBLEES']:
        cle = etiquette(a['n'])
        if cle in vus:
            raise SystemExit('DEUX ASSEMBLEES DONNERAIENT LA MEME ETIQUETTE : %r\n'
                             'Deux assemblees portent le meme nom de ville.' % cle)
        vus.add(cle)
        out.append({
            'id': cle,
            'nom': a['n'],
            'role': a['r'],
            'adresse': a['a'],
            'lat': a['lat'],
            'lon': a['lon'],
            'siege': bool(a.get('siege')),
            'carte': {'cote': a['cote'], 'ly': a['ly']},
        })
    ecrire(os.path.join(BASE, 'assemblees.json'), out)
    return out


# ------------------------------------------------------------------ #
#  LES TIROIRS ENCORE VIDES
# ------------------------------------------------------------------ #

def vides():
    """Trois fichiers vides, et ce n'est pas un oubli.

    Un tiroir vide qui existe dit « rien ici pour l'instant ». Un
    tiroir absent laisse croire qu'on n'y a pas pense. Le LISEZ-MOI
    decrit les champs de chacun, pour que le jour ou le ministere
    fournit quelque chose, la forme soit deja decidee.
    """
    ecrire(os.path.join(BASE, 'actualites.json'), [])
    ecrire(os.path.join(BASE, 'collections.json'), [])
    ecrire(os.path.join(BASE, 'collections-liens.json'), [])


# ------------------------------------------------------------------ #

def main():
    d = donnees()
    # ON N EFFACE QUE CE QU ON ECRIT. La premiere version faisait
    # shutil.rmtree(BASE), ce qui a supprime LISEZ-MOI.md, redige a la
    # main. Un programme qui regenere des donnees n'a aucune raison de
    # detruire la documentation posee a cote.
    if os.path.isdir(os.path.join(BASE, 'enseignements')):
        shutil.rmtree(os.path.join(BASE, 'enseignements'))
    for nom in ('videos.json', 'dimanches.json', 'assemblees.json',
                'actualites.json', 'collections.json',
                'collections-liens.json'):
        chemin = os.path.join(BASE, nom)
        if os.path.isfile(chemin):
            os.remove(chemin)

    ens = enseignements(d)
    vid = videos(d)
    dim = dimanches(d)
    ass = assemblees(d)
    vides()

    publies = [e for e in ens if e['parution']]
    print('base/ ecrite.')
    print('  enseignements : %d fiches, dont %d en ligne'
          % (len(ens), len(publies)))
    print('                  (%d traites, %d livres)'
          % (sum(1 for e in ens if e['genre'] == 'traite'),
             sum(1 for e in ens if e['genre'] == 'livre')))
    print('  videos        : %d' % len(vid))
    print('  dimanches     : %d' % len(dim))
    print('  assemblees    : %d' % len(ass))
    print('  actualites    : 0, collections : 0, liens : 0')
    print()
    print('Lancer maintenant : python verifier-base.py')
    return 0


if __name__ == '__main__':
    sys.exit(main())
