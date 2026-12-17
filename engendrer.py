# -*- coding: utf-8 -*-
"""Engendre les fichiers de donnees du site depuis base/.

C'EST ICI QUE LE SITE EST BRANCHE SUR LA BASE.

Jusqu'au 16 decembre 2026, ressources.js etait la source : on y tapait
les traites, les livres et les videos a la main. La base n'etait qu'un
miroir, ecrit par convertir-en-base.py, que personne ne lisait.

Le sens est desormais inverse. base/ est la source. Ce programme en
tire les blocs de donnees et les reecrit dans les fichiers que le
navigateur charge deja.

POURQUOI LE NAVIGATEUR NE LIT PAS base/ DIRECTEMENT.

Ce serait possible : fetch() sait lire un JSON. Trois raisons de ne
pas le faire.

1. Le nombre de requetes. Une fiche par enseignement, c'est une
   requete par enseignement. Avec trois, personne ne le sent. Avec
   deux cents, la page Enseignements ferait deux cents allers-retours
   avant d'afficher quoi que ce soit, sur une connexion d'Abidjan.
2. Le pre-rendu. prerendu.py ecrit le contenu DANS la page pour que
   le visiteur voie quelque chose meme sans JavaScript. Il lui faut
   donc les donnees au moment de la construction, pas au moment de la
   visite.
3. Le saut de mise en page. Des donnees chargees apres coup font
   apparaitre le texte en retard, et la page bouge sous les yeux.

La base est donc la source, et ces fichiers sont la LIVRAISON : une
forme compacte, en un seul fichier, fabriquee une fois pour toutes.

CE QU'IL ECRIT, ET OU.

  ressources.js       VIDS, SUJETS, LIVRES, TRAITES
  commun.js           ASSEMBLEES, PRED
  textes-valides.js   DATA_VALIDES

Il ne touche QUE ces blocs, encadres par des marqueurs. Tout le reste
de ces fichiers est du code, ecrit a la main, et il n'y touche pas.

CE QU'IL NE REECRIT PAS, ET POURQUOI.

PAGES, MOIS et PIED_COLONNES restent ecrits a la main dans commun.js.
Ce ne sont pas des donnees du ministere : c'est la structure du site,
le menu et les noms des mois. Les mettre dans la base reviendrait a
dire que le ministere depose des pages comme il depose un traite.

A LANCER APRES TOUTE MODIFICATION DE base/ :

    python engendrer.py
    python batir.py

batir.py l'appelle lui-meme, pour qu'on ne puisse pas l'oublier.
"""

import io
import json
import os
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(RACINE, 'base')


# ------------------------------------------------------------------ #
#  ECRIRE DU JAVASCRIPT LISIBLE
# ------------------------------------------------------------------ #

def js(x):
    """Une valeur JavaScript, en guillemets doubles, echappee.

    json.dumps fait exactement le travail : le JSON est un
    sous-ensemble du JavaScript pour les chaines, les nombres et les
    listes. ensure_ascii=False garde les accents lisibles dans le
    fichier au lieu de les transformer en \\u00e9.
    """
    return json.dumps(x, ensure_ascii=False)


def champs(paires):
    """Assemble « a:1,b:"deux" » en sautant les valeurs absentes.

    C'est ce qui fait qu'un livre sans PDF n'ecrit pas pdf:null : le
    champ disparait, exactement comme quand la liste etait tapee a la
    main. Le code du navigateur teste « if (l.pdf) », il ne verrait
    pas la difference, mais le fichier resterait lisible.
    """
    return ','.join('%s:%s' % (c, js(v)) for c, v in paires if v not in (None, ''))


# ------------------------------------------------------------------ #
#  LIRE LA BASE
# ------------------------------------------------------------------ #

def lire(nom):
    with io.open(os.path.join(BASE, nom), encoding='utf-8') as f:
        return json.load(f)


def fiches():
    """Les enseignements, dans l'ordre genre puis numero."""
    d = os.path.join(BASE, 'enseignements')
    out = []
    for n in sorted(os.listdir(d)):
        if n.endswith('.json'):
            with io.open(os.path.join(d, n), encoding='utf-8') as f:
                out.append(json.load(f))
    return sorted(out, key=lambda e: (e['genre'], e['numero']))


def media(e, role):
    for m in e.get('medias') or []:
        if m.get('role') == role:
            return m
    return None


# ------------------------------------------------------------------ #
#  LES BLOCS
# ------------------------------------------------------------------ #

def bloc_vids():
    """VIDS garde sa forme d'origine, et ce n'est pas un oubli.

    Dans la base, la cle d'une video est une etiquette a nous, et son
    identifiant YouTube est range dans un media. Le navigateur, lui,
    attend encore v.id = l'identifiant YouTube : c'est avec lui qu'il
    fabrique l'adresse du lecteur et le nom du fichier de vignette,
    images/videos/<id>.jpg.

    On livre donc la forme qu'il attend. Le jour ou une video viendra
    de Facebook ou d'un fichier, c'est le navigateur qu'il faudra
    changer ; la base, elle, est deja prete, et c'est tout l'interet.
    """
    lignes = []
    for v in lire('videos.json'):
        m = (v.get('medias') or [{}])[0]
        lignes.append(' {%s}' % champs([
            ('src', m.get('role')),
            ('id', m.get('reference') or m.get('chemin')),
            ('t', v['titre']),
            ('d', v['duree']),
            ('deb', 1 if v.get('pour_debuter') else None),
        ]))
    return 'const VIDS=[\n%s\n];' % ',\n'.join(lignes)


def bloc_sujets():
    s = lire('collections.json')
    if not s:
        return 'const SUJETS=[];'
    return 'const SUJETS=[\n%s\n];' % ',\n'.join(
        ' {%s}' % champs([('n', c.get('nom')), ('ligne', c.get('ligne')),
                          ('image', c.get('image'))]) for c in s)


def bloc_enseignements(genre, nom_js):
    """LIVRES ou TRAITES, selon le genre demande.

    txt vaut l'etiquette de la fiche quand elle porte un texte. C'est
    la cle qui relie la carte a son contenu dans DATA_VALIDES, et elle
    ne sort jamais dans une adresse : verifie le 16 decembre 2026, elle
    ne sert que d'attribut data-id dans traites.html. On peut donc
    utiliser l'etiquette propre de la base sans casser aucun lien.
    """
    lignes = []
    for e in fiches():
        if e['genre'] != genre:
            continue
        img, pdf, audio = media(e, 'image'), media(e, 'pdf'), media(e, 'audio')
        lignes.append(' {%s}' % champs([
            ('n', e['numero']),
            ('p', e.get('parution')),
            ('t', e['titre']),
            ('txt', e['id'] if e.get('texte') else None),
            ('img', img['chemin'] if img else None),
            ('pdf', pdf['chemin'] if pdf else None),
            ('audio', audio['chemin'] if audio else None),
            ('coul', e.get('couleur')),
        ]))
    if not lignes:
        return 'const %s=[];' % nom_js
    return 'const %s=[\n%s\n];' % (nom_js, ',\n'.join(lignes))


def bloc_data_valides():
    """Le texte integral des enseignements qui en ont un.

    Une seule ligne par texte, comme avant : ce fichier n'est pas fait
    pour etre relu a l'oeil, il porte des centaines de paragraphes.
    """
    out = []
    for e in fiches():
        if not e.get('texte'):
            continue
        out.append({'id': e['id'], 'titre': e['titre'],
                    'mots': e['texte'].get('mots'),
                    'paras': e['texte']['paras']})
    return 'const DATA_VALIDES=%s;' % json.dumps(out, ensure_ascii=False)


def bloc_assemblees():
    lignes = []
    for a in lire('assemblees.json'):
        # siege est un booleen : champs() saute les valeurs absentes,
        # mais ecrirait siege:false pour le huit assemblees qui ne le
        # sont pas. On l'ajoute donc a la main, et DANS les accolades.
        # Premiere version : le morceau tombait APRES l'accolade
        # fermante, ce qui donnait « {...},siege:true, » et une
        # SyntaxError que node --check a immediatement vue.
        corps = champs([
            ('n', a['nom']), ('r', a['role']), ('a', a['adresse']),
            ('lat', a['lat']), ('lon', a['lon']),
            ('cote', a['carte']['cote']), ('ly', a['carte']['ly']),
        ])
        if a.get('siege'):
            corps += ',siege:true'
        lignes.append('  {%s}' % corps)
    return 'const ASSEMBLEES=[\n%s\n];' % ',\n'.join(lignes)


def bloc_pred():
    """PRED est un objet range par date, et non une liste.

    C'est ce que le navigateur attend : dimanche.html va chercher
    PRED[jour] directement. La base, elle, garde une liste triee, qui
    est la forme naturelle d'une suite de dimanches.
    """
    out = []
    for p in lire('dimanches.json'):
        img = ([m for m in p.get('medias') or [] if m.get('role') == 'image']
               or [None])[0]
        pts = ',\n'.join(
            '     {%s}' % champs([('t', x['titre']), ('x', x['texte']),
                                  ('r', x.get('reference'))])
            for x in p.get('points') or [])
        corps = [
            '   titre:%s' % js(p['titre']),
            '   orateur:%s' % js(p['orateur']),
            '   cit:%s' % js(p['citation']['texte']),
            '   ref:%s' % js(p['citation']['reference']),
        ]
        if img:
            corps.append('   img:%s' % js(img['chemin']))
        corps.append('   chapo:%s' % js(p['chapo']))
        if pts:
            corps.append('   points:[\n%s\n   ]' % pts)
        if p.get('minutes') is not None:
            corps.append('   min:%d' % p['minutes'])
        out.append(' %s:{\n%s\n }' % (js(p['jour']), ',\n'.join(corps)))
    return 'const PRED={\n%s\n};' % ',\n'.join(out)


# ------------------------------------------------------------------ #
#  POSER LE BLOC DANS LE FICHIER
# ------------------------------------------------------------------ #

OUVRE = '/* >>> ENGENDRE DEPUIS base/ PAR engendrer.py : %s'
FERME = '/* <<< fin de %s */'

ENTETE = """   Ne pas modifier a la main : la prochaine construction effacerait
   la modification. Pour changer ces donnees, changer les fichiers de
   base/, puis lancer python engendrer.py (ou simplement batir.py). */"""


def poser(texte, nom, corps):
    """Remplace le bloc nomme, qu'il soit deja marque ou non.

    PREMIERE EXECUTION : les marqueurs n'existent pas encore. On
    repere alors « const NOM= » et on remonte jusqu'au terminateur en
    debut de ligne, « \\n]; » ou « \\n}; ». Le bloc est remplace par sa
    version encadree de marqueurs.

    EXECUTIONS SUIVANTES : les marqueurs sont la, et on remplace
    simplement entre eux. C'est plus sur, parce qu'un marqueur ne peut
    pas apparaitre par accident dans du code, alors que « const NOM= »
    pourrait un jour se retrouver dans un commentaire ou une chaine.
    """
    ouvre, ferme = OUVRE % nom, FERME % nom
    neuf = '%s\n%s\n%s\n%s' % (ouvre, ENTETE, corps, ferme)

    if ouvre in texte:
        d = texte.index(ouvre)
        f = texte.index(ferme, d) + len(ferme)
        return texte[:d] + neuf + texte[f:]

    decl = 'const %s=' % nom
    assert decl in texte, 'ni marqueur ni « %s » dans le fichier' % decl
    d = texte.index(decl)

    # LE CAS D'UNE SEULE LIGNE D'ABORD, et c'est un piege paye le
    # 16 decembre 2026. const SUJETS=[]; et const DATA_VALIDES=[{...}];
    # tiennent chacun sur UNE ligne : ils ne contiennent donc aucun
    # « \n]; ». Chercher ce terminateur en premier trouvait soit celui
    # d'un bloc situe plus loin dans le fichier, soit rien du tout, et
    # l'assertion partait avant qu'on ait regarde le cas simple.
    ligne = texte.find('\n', d)
    if ligne == -1:
        ligne = len(texte)
    if texte[d:ligne].rstrip().endswith((']);', '];', '};')):
        return texte[:d] + neuf + texte[ligne:]

    # LE PLUS PROCHE DES DEUX TERMINATEURS, ET NON LE PREMIER ESSAYE.
    #
    # Erreur commise puis corrigee le 16 decembre 2026. La version
    # precedente essayait « \n]; » d'abord et rendait la main des
    # qu'elle en trouvait un. Or PRED se termine par « \n}; », et le
    # « \n]; » le plus proche appartenait a PIED_COLONNES, cent
    # lignes plus bas : tout ce qui separait les deux a ete efface,
    # PIED_COLONNES compris. Le pied de page s'est casse sur les
    # treize pages, avec un ReferenceError en console.
    #
    # On prend donc le minimum des positions trouvees, pas la premiere
    # qui se presente.
    cands = [(texte.find(fin, d), fin) for fin in ('\n];', '\n};')]
    cands = [(i, fin) for i, fin in cands if i != -1]
    if not cands:
        raise AssertionError('le bloc %s ne se termine pas par ]; ou };' % nom)
    i, fin = min(cands)
    return texte[:d] + neuf + texte[i + len(fin):]


def ecrire(fichier, blocs):
    chemin = os.path.join(RACINE, fichier)
    b = io.open(chemin, encoding='utf-8', newline='').read()
    crlf = '\r\n' in b
    s = b.replace('\r\n', '\n')
    for nom, corps in blocs:
        s = poser(s, nom, corps)
    io.open(chemin, 'w', encoding='utf-8', newline='').write(
        s.replace('\n', '\r\n') if crlf else s)
    print('  %-20s %s' % (fichier, ', '.join(n for n, _ in blocs)))


def main():
    if not os.path.isdir(BASE):
        raise SystemExit('base/ n existe pas. Lancer convertir-en-base.py.')

    print('Engendre depuis base/ :')
    ecrire('ressources.js', [
        ('VIDS', bloc_vids()),
        ('SUJETS', bloc_sujets()),
        ('LIVRES', bloc_enseignements('livre', 'LIVRES')),
        ('TRAITES', bloc_enseignements('traite', 'TRAITES')),
    ])
    ecrire('commun.js', [
        ('ASSEMBLEES', bloc_assemblees()),
        ('PRED', bloc_pred()),
    ])
    ecrire('textes-valides.js', [
        ('DATA_VALIDES', bloc_data_valides()),
    ])
    return 0


if __name__ == '__main__':
    sys.exit(main())
