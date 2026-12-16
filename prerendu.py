# -*- coding: utf-8 -*-
"""Ecrit dans les pages ce que le JavaScript y mettait seul.

POURQUOI CE FICHIER EXISTE.

Plusieurs pages du site partaient du serveur presque vides : le
fichier HTML ne contenait qu'un conteneur vide, et c'est le navigateur
du visiteur qui fabriquait la liste. Mesure du 14 decembre 2026, avant
ce travail : livres.html servait 87 caracteres de texte,
collections.html 97, dimanche.html 106, videos.html 204.

Trois consequences, de la plus grave a la moins grave :

1. Si le JavaScript ne s'execute pas, pour n'importe quelle raison,
   le visiteur voit une page vide. Pas degradee : vide.
2. Un moteur de recherche doit executer le JavaScript pour voir le
   contenu. Il sait le faire, mais plus tard et moins bien.
3. Le texte apparait apres coup, ce qui fait sauter la mise en page.

D'OU VIENNENT LES DONNEES, ET POURQUOI PAS DE SECOND ANALYSEUR.

extraire-donnees.js charge ressources.js, commun.js et
textes-valides.js dans un vrai moteur JavaScript et rend leur contenu en JSON. Python lit donc EXACTEMENT ce
que lit le navigateur. C'est delibere : reecrire le rendu en Python
ferait deux programmes a maintenir et un risque permanent d'ecart.
Ici, la source est unique.

CE QUE LE JAVASCRIPT DEVIENT.

Il n'est pas supprime : il continue de remplir les memes conteneurs,
avec la recherche, les filtres et la pagination. Comme il ecrit avec
innerHTML, qui REMPLACE au lieu d'ajouter, rien n'est double. Le
pre-rendu est ce que voit celui qui n'execute pas le JavaScript, et ce
que voit un moteur de recherche en arrivant.
"""

import io
import json
import os
import re
import subprocess

RACINE = os.path.dirname(os.path.abspath(__file__))


def donnees():
    """Rend les donnees du site, lues par Node dans les vrais fichiers."""
    sortie = subprocess.run(
        ['node', os.path.join(RACINE, 'extraire-donnees.js')],
        cwd=RACINE, capture_output=True, timeout=60)
    if sortie.returncode != 0:
        raise RuntimeError('extraire-donnees.js a echoue : '
                           + sortie.stderr.decode('utf-8', 'replace')[:400])
    return json.loads(sortie.stdout.decode('utf-8'))


def ech(t):
    """Echappe comme le fait echapper() dans ressources.js."""
    return (str(t).replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def remplir(fichier, ident, contenu, note):
    """Remplit <... id="ident"> ... </...> avec contenu.

    On ne remplace que l'interieur de la balise, jamais la balise
    elle-meme : ses classes portent la mise en page, et son identifiant
    est ce que le JavaScript cherchera.
    """
    chemin = os.path.join(RACINE, fichier)
    s = io.open(chemin, encoding='utf-8', newline='').read()
    m = re.search(r'<(\w+)([^>]*\bid="%s"[^>]*)>' % re.escape(ident), s)
    if not m:
        return 0, '%s : conteneur %s introuvable' % (fichier, ident)
    balise, debut, i = m.group(1), m.group(0), m.end()

    # Trouver la fermeture correspondante, en comptant les imbrications.
    prof, j = 1, i
    for t in re.finditer(r'<(/?)%s\b[^>]*>' % balise, s[i:]):
        prof += -1 if t.group(1) else 1
        if prof == 0:
            j = i + t.start()
            break
    else:
        return 0, '%s : fermeture de %s introuvable' % (fichier, ident)

    # UN CONTENU SANS BALISE EST POSE SANS RIEN AUTOUR.
    # phare-t ne contient qu'un titre. Y glisser un commentaire et des
    # retours a la ligne laisse ces blancs dans textContent, que le
    # JavaScript lit ensuite. Le commentaire n'a de sens que la ou il
    # y a du balisage a expliquer.
    if '<' in contenu:
        neuf = '\n<!-- %s -->\n%s\n' % (note, contenu)
    else:
        neuf = contenu
    io.open(chemin, 'w', encoding='utf-8', newline='\n').write(
        s[:i] + neuf + s[j:])
    return 1, None


# ---------------------------------------------------------------- #
#  Une fonction par page. Chacune reproduit le balisage que son
#  JavaScript produit, a l'identique, pour qu'il n'y ait aucun saut
#  visuel au moment ou il reprend la main.
# ---------------------------------------------------------------- #

def collections(d):
    """La grille des collections.

    SUJETS est vide depuis le 15 decembre 2026 : les six noms n ont pas
    ete valides par le ministere. Cette fonction ne rend donc plus
    rien, et collections.html affiche son avis de chantier. Le code
    reste ici, intact : il reprendra tout seul le jour ou la liste se
    remplira. MOT_ATTENTE est declare dans collections.html.
    """
    mot = 'Bientôt'
    out = []
    for s in d['SUJETS']:
        out.append(
            '<a class="col" href="collection.html?t=%s">'
            '<span class="cadre">'
            '<img loading="lazy" decoding="async" src="images/%s.jpg" alt="" '
            'width="615" height="540">'
            '<span class="voile"></span>'
            '<span class="dedans">'
            '<h2>%s</h2>'
            '<span class="ligne">%s</span>'
            '<span class="cpt">%s</span>'
            '</span></span></a>'
            % (_url(s['n']), ech(s['img']), ech(s['n']), ech(s['ligne']), mot))
    return [('collections.html', 'grille', ''.join(out),
             'Aucune collection : SUJETS est vide tant que le ministere '
             'n a pas dit comment il veut ranger. Le JavaScript pose ici '
             'l avis de chantier.')]


def _url(t):
    """encodeURIComponent, pour que le lien soit celui du JavaScript.

    LE PIEGE, corrige le 15 decembre 2026. On parcourt les OCTETS de
    l'UTF-8 : chaque c est un entier de 0 a 255. chr(c) rend alors le
    caractere Unicode de ce numero, pas la lettre d'origine. Or
    chr(0xC3) vaut 'A' accent circonflexe, et Python repond True a son
    isalnum(). L'octet partait donc tel quel au lieu d'etre encode.

    Resultat : « Vie chretienne » sortait en Vie%20chrA%A9tienne, parce
    que le premier octet du « e » accent aigu (C3) passait en clair et
    le second (A9) etait encode. Trois des six adresses etaient fausses.

    La correction tient en isascii() : seuls les octets qui sont AUSSI
    des caracteres ASCII peuvent passer en clair. Tout octet au-dessus
    de 127 appartient forcement a un caractere accentue et doit etre
    encode. C'est exactement la regle de encodeURIComponent.
    """
    out = []
    for c in str(t).encode('utf-8'):
        ch = chr(c)
        if (ch.isascii() and ch.isalnum()) or ch in "-_.!~*'()":
            out.append(ch)
        else:
            out.append('%%%02X' % c)
    return ''.join(out)


def livres(d):
    """Les livres lisibles, puis l'annonce de ceux qui suivront."""
    parus, venir = d['LIVRES_PARUS'], d['LIVRES_A_VENIR']
    def carte(l):
        """Une carte de livre, teintee de la couleur de sa couverture.

        Doit rendre EXACTEMENT le meme HTML que livres.html, sinon la
        carte sauterait au moment ou le JavaScript reprend la main,
        c'est-a-dire le saut de mise en page que le pre-rendu existe
        pour supprimer. Les deux morceaux optionnels suivent donc la
        meme regle : absents si le livre n'a ni couleur ni image.
        """
        teinte = ' style="--liv:%s"' % ech(l['coul']) if l.get('coul') else ''
        fond = ('<span class="fondliv" aria-hidden="true" '
                'style="background-image:url(%s)"></span>' % ech(l['img'])
                ) if l.get('img') else ''
        return ('<a class="lv dispo"%s href="%s" target="_blank" rel="noopener">'
                '%s<div><span class="etq">Livre n° %s &middot; PDF</span>'
                '<h3>%s</h3></div>'
                '<span class="etat">Ouvrir le livre <span>&rarr;</span></span></a>'
                % (teinte, ech(l['pdf']), fond, l['p'], ech(l['t'])))

    grille = ''.join(carte(l) for l in parus[:12])
    nb = ('%d livres' % len(parus)) if len(parus) > 1 else '%d livre' % len(parus)

    # Les prochains : trois titres suffisent a dire qu'il en vient
    # d'autres. Aucun nombre n'est annonce, c'est la consigne.
    trois = venir[:3]
    bloc = ''
    if trois:
        cartes = ''.join(
            '<div class="lv flou" aria-hidden="true">'
            '<div><span class="etq">Livre n° %d</span><h3>%s</h3></div></div>'
            % (len(parus) + i + 1, ech(l['t'])) for i, l in enumerate(trois))
        bloc = ('<p class="tit">Les prochains mis en ligne</p>'
                '<div class="grille">%s</div>' % cartes)
    return [('livres.html', 'grille', grille,
             'Les livres lisibles, ecrits par prerendu.py.'),
            ('livres.html', 'nb', nb, 'Le compte, ecrit par prerendu.py.'),
            ('livres.html', 'venir', bloc,
             'Les prochains, ecrits par prerendu.py.')]


def videos(d):
    """Les huit videos, et la vedette."""
    # CINQ, comme VIDS.slice(0,5) dans videos.html. En pre-rendre huit
    # ferait disparaitre trois cartes au moment ou le JavaScript
    # reprend la main : exactement le saut de mise en page que le
    # pre-rendu est cense supprimer.
    V = (d['VIDS'] or [])[:5]
    if not V:
        return []
    cartes = ''.join(
        '<a class="vd" href="#" data-i="%d">'
        '<span class="cadre">'
        '<img loading="lazy" decoding="async" src="%s" alt="" '
        'width="480" height="360"></span>'
        '<span class="corps"><span class="etq">%s</span>'
        '<h3>%s</h3></span></a>'
        % (i, _vignette(v), ech(v['d']), ech(v['t']))
        for i, v in enumerate(V))
    p = V[0]  # la vedette est la premiere, comme VIDS[0]
    return [('videos.html', 'recentes', cartes,
             'Les videos, ecrites par prerendu.py. Le JavaScript les '
             'remplace par les memes, cliquables.'),
            ('videos.html', 'phare-t', ech(p['t']),
             'Le titre de la vedette, ecrit par prerendu.py.'),
            ('videos.html', 'phare-m', ech(p['d']),
             'La duree de la vedette. Le theme a disparu le 15 decembre '
             '2026 avec les six noms de collections, que le ministere '
             'n a pas valides.')]


def _vignette(v):
    """L'adresse de la vignette, comme vignette() dans ressources.js."""
    return 'images/videos/%s.jpg' % ech(v['id'])


def dimanche(d):
    """La predication du dernier dimanche publie."""
    PRED, MOIS = d.get('PRED') or {}, d['MOIS']
    if not PRED:
        return []
    cle = sorted(PRED)[-1]
    p = PRED[cle]
    an, mo, jo = cle.split('-')
    joli = 'Dimanche %d %s %s' % (int(jo), MOIS[int(mo) - 1].lower(), an)
    pts = ''.join(
        '<li class="pt"><span class="npt">%02d</span>'
        '<span><b>%s</b><span class="xpt">%s</span>'
        '<span class="rpt">%s</span></span></li>'
        % (i + 1, ech(x['t']), ech(x['x']), ech(x['r']))
        for i, x in enumerate(p.get('points') or []))
    bloc = (
        '<div><div class="affiche">'
        '<img src="%s" alt="Visuel de la prédication du %s" '
        'width="806" height="1140"></div></div>'
        '<div class="txt"><div class="date">%s</div><h2>%s</h2>'
        '<p class="chapo">%s</p>%s</div>'
        % (ech(p['img']), ech(joli), ech(joli), ech(p['titre']),
           ech(p.get('chapo', '')),
           ('<ol class="pts">%s</ol>' % pts) if pts else ''))
    return [('dimanche.html', 'contenu', bloc,
             'La derniere predication, ecrite par prerendu.py. Le '
             'JavaScript la remplace des qu\'on change de dimanche.')]


PAGES = [collections, livres, videos, dimanche]


def fabriquer():
    """Pre-rend les quatre pages. Rend (faits, alertes)."""
    d = donnees()
    faits, alertes = 0, []
    for f in PAGES:
        for fichier, ident, contenu, note in f(d):
            n, err = remplir(fichier, ident, contenu, note)
            faits += n
            if err:
                alertes.append(err)
    return faits, alertes


if __name__ == '__main__':
    n, a = fabriquer()
    print('%d conteneurs pre-rendus.' % n)
    for x in a:
        print('  A REGARDER : ' + x)
