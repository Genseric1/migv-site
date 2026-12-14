# -*- coding: utf-8 -*-
"""
Fabrique une page par enseignement.

LE PROBLEME QUE CELA REGLE
--------------------------
Les vingt-quatre enseignements du ministere, 18 371 mots au total,
vivaient tous a une seule adresse : textes.html. On passait de l'un a
l'autre par le diese (textes.html#abraham-mo-se-j-sus).

Un diese n'est pas une adresse distincte pour un moteur de recherche.
Les vingt-quatre textes partageaient donc une seule page, un seul
titre, une seule description. La richesse principale du ministere
etait rangee dans un seul tiroir, et elle n'etait meme pas dans le
HTML envoye par le serveur : textes.html n'expedie que 318 caracteres
de texte, tout le reste etant fabrique par le navigateur.

Ce fichier ecrit vingt-quatre vraies pages, texte compris, a l'adresse
enseignement-<titre>.html. Chacune a son titre, sa description, son
adresse a partager, et ses donnees structurees.

POURQUOI A LA RACINE ET PAS DANS UN SOUS-DOSSIER
------------------------------------------------
enseignements/abraham-moise-jesus.html serait plus joli. Mais toutes
les adresses du site sont relatives : depuis un sous-dossier,
"traites.html" pointerait vers enseignements/traites.html, et le menu
entier serait casse. On garde donc la racine, avec un prefixe clair.

LE DOUBLE RENDU, ET COMMENT ON S'EN PROTEGE
-------------------------------------------
Le site rend deja ces paragraphes, en JavaScript, dans la fonction
rendrePara de ressources.js. Ce fichier refait le meme travail en
Python. Deux programmes qui rendent la meme chose, c'est exactement le
genre de duplication qui finit par diverger.

D'ou verifier_rendu.py, qui compare les deux rendus pour les
vingt-quatre textes, paragraphe par paragraphe. A lancer apres toute
modification de rendrePara, des deux cotes.
"""

import io, json, re, os, unicodedata

RACINE = os.path.dirname(os.path.abspath(__file__))
PREFIXE = 'enseignement-'


# --- lire donnees.js ------------------------------------------------
def _tableau(s, nom):
    """Decoupe un litteral JSON dans un fichier JavaScript.

    On ne peut pas simplement chercher le prochain crochet fermant :
    le texte des enseignements en contient. On compte donc les niveaux
    d'imbrication, en ignorant ce qui se trouve entre guillemets."""
    i = s.find('const ' + nom + '=')
    if i < 0: raise ValueError(nom + ' introuvable dans donnees.js')
    deb = s.index('=', i) + 1
    prof, dans, ech = 0, False, False
    for k in range(deb, len(s)):
        c = s[k]
        if dans:
            if ech: ech = False
            elif c == '\\': ech = True
            elif c == '"': dans = False
            continue
        if c == '"': dans = True
        elif c in '[{': prof += 1
        elif c in ']}':
            prof -= 1
            if prof == 0:
                return json.loads(s[deb:k + 1])
    raise ValueError(nom + ' : litteral non ferme')


def donnees():
    s = io.open(os.path.join(RACINE, 'donnees.js'), encoding='utf-8').read()
    return _tableau(s, 'DATA_ENSEIGNEMENTS'), _tableau(s, 'DATA_VERSETS')


# --- l'adresse d'un texte -------------------------------------------
def glisse(titre):
    """Le titre devient une adresse lisible.

    Les identifiants de donnees.js sont illisibles : une vieille
    extraction a retire les accents en laissant des trous
    (abraham-mo-se-j-sus). On repart donc du titre.

    La meme fonction existe en JavaScript, dans ressources.js, parce
    que textes.html doit pouvoir fabriquer le meme lien. Les deux
    doivent rendre exactement la meme chose : verifier_rendu.py le
    controle."""
    t = unicodedata.normalize('NFD', titre)
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    t = t.lower().replace("'", ' ').replace('’', ' ')
    t = re.sub(r'[^a-z0-9]+', '-', t).strip('-')
    return t[:70].rstrip('-')


# --- le rendu d'un paragraphe (copie de rendrePara) -----------------
REF = re.compile(
    r"((?:[1-3]\s?)?(?:Thessaloniciens|Ecclésiastes|Lamentations|Corinthiens|"
    r"Deutéronome|Philippiens|Apocalypse|Colossiens|Ephésiens|Lévitique|"
    r"Proverbes|Cantique|Ezéchiel|Malachie|Matthieu|Philémon|Sophonie|"
    r"Timothée|Zacharie|Galates|Habacuc|Habaquq|Hébreux|Jacques|Jérémie|"
    r"Mathieu|Nombres|Néhémie|Psaumes|Romains|Abdias|Daniel|Esdras|Esther|"
    r"Genèse|Michée|Pierre|Actes|Aggée|Esaïe|Exode|Jonas|Josué|Juges|Nahum|"
    r"Amos|Jean|Joël|Jude|Marc|Matt|Osée|Phlp|Rois|Ruth|Tite|Act|Apo|Col|"
    r"Cor|Dan|Ecc|Eph|Esd|Est|Gal|Héb|Jcq|Jon|Jos|Luc|Mch|Nbr|Phm|Php|Rom|"
    r"Sam|Ths|Tim|Tit|Zch|Ab|Ac|Ag|Ap|Ch|Ct|Dn|Dt|Es|Ex|Ez|Gn|Ha|Hb|Jb|Jg|"
    r"Jl|Jn|Jq|Jr|Lm|Lv|Mc|Mi|Ml|Mt|Na|Nb|Ne|Pi|Pr|Ps|Rt|So|Za)"
    r"\.?\s?\d{1,3}\s?[:.]\s?\d{1,3}(?:\s?-\s?\d{1,3})?)")


def ech(s):
    return (str(s).replace('&', '&amp;').replace('<', '&lt;')
            .replace('"', '&quot;'))


def _versets(t):
    return REF.sub(r'<span class="vr" data-r="\1">\1</span>', ech(t))


def capitales(t):
    nu = unicodedata.normalize('NFD', t)
    nu = ''.join(c for c in nu if unicodedata.category(c) != 'Mn')
    lettres = re.sub(r'[^A-Za-z]', '', nu)
    return len(lettres) > 0 and lettres == lettres.upper()


def rendre_para(p):
    if p.startswith('# '):
        t = p[2:]
        m = re.match(r'^([IVX]{1,4}|\d{1,2})\s*-\s*([\s\S]+)$', t)
        if m:
            return ('<h3 class="st"><span class="no">' + m.group(1)
                    + '</span><span>' + ech(m.group(2)) + '</span></h3>')
        fin = ' st-fin' if re.match(r'^(CONCLUSION|INTRODUCTION)', t) else ''
        return '<h3 class="st st-seul' + fin + '">' + ech(t) + '</h3>'
    if re.match(r'^[«"“]', p.strip()):
        return '<p class="cit">' + _versets(p) + '</p>'
    if capitales(p):
        return '<p class="note">' + _versets(p) + '</p>'
    return '<p>' + _versets(p) + '</p>'


def minutes(mots):
    return max(1, round(mots / 200))


# --- la description d'une page --------------------------------------
def resume(d):
    """La phrase que Google affichera sous le titre.

    On prend les premiers vrais paragraphes du texte, ni intertitres
    ni citations, et on s'arrete entre 120 et 158 caracteres : en
    dessous Google trouve cela maigre, au-dessus il coupe la phrase.
    On coupe a la fin d'une phrase quand c'est possible, jamais au
    milieu d'un mot."""
    morceaux = []
    for p in d['paras']:
        if p.startswith('# ') or re.match(r'^[«"“]', p.strip()): continue
        if capitales(p): continue
        t = re.sub(r'\s+', ' ', p).strip()
        if len(t) < 40: continue
        morceaux.append(t)
        joint = ' '.join(morceaux)
        if len(joint) >= 120:
            if len(joint) <= 158: return joint
            coupe = joint[:158]
            point = coupe.rfind('. ')
            if point > 110: return coupe[:point + 1]
            return coupe[:coupe.rfind(' ')] + '…'
    if morceaux: return ' '.join(morceaux)[:158]
    return ('Un enseignement du Docteur Théodore Nettaud GUEU, sur le thème : '
            + d['theme'] + '.')


# --- la page ---------------------------------------------------------
GABARIT = """<!doctype html>
<html lang="fr">
<head>
{tete}
<link rel="stylesheet" href="style.css?v=28">
<!-- mobile.css porte, entre autres, l'entete reduite a 68 px sous
     820 px. Sans elle, ces pages gardaient une entete de 110 px sur
     telephone, qui recouvrait le fil d'Ariane. -->
<link rel="stylesheet" href="mobile.css?v=9">
<link rel="stylesheet" href="lecture.css?v=1">
<style>
/* Cette page est FABRIQUEE par batir_enseignements.py.
   Toute modification faite ici sera effacee au prochain batir.py.
   Pour changer la mise en page des vingt-quatre, modifier le gabarit
   dans batir_enseignements.py. */
body{{background:var(--craie2)}}
/* L'entete du site est en position fixed : sans cette reserve, le fil
   d'Ariane passerait dessous. 110 px au bureau, 68 au telephone, qui
   sont les deux hauteurs reelles de l'entete, mesurees. */
.haut{{background:var(--encre);height:110px}}
@media(max-width:820px){{.haut{{height:68px}}}}
/* « ariane » et non « fil » : la classe fil appartient deja au site,
   elle porte le panneau de menu mobile, en position fixed et
   display:none. Le fil d'Ariane heritait de ses regles et
   disparaissait entierement sur telephone. */
.ariane{{position:static;display:block;inset:auto;background:none;
  border:0;flex-direction:row;
  max-width:68ch;margin:0 auto;padding:26px clamp(20px,4vw,48px) 0;
  font-size:.83rem;color:var(--plomb)}}
/* Les quatre premieres proprietes annulent la regle nav{{...}} de
   style.css, qui transforme TOUTE balise nav en panneau de menu
   mobile sous 1000 px : position fixed, display none. Notre fil
   d'Ariane est une balise nav, pour les lecteurs d'ecran, et il
   disparaissait donc entierement sur telephone. */
.ariane a{{color:var(--vert);border-bottom:1px solid transparent;
  transition:border-color .2s}}
.ariane a:hover{{border-color:var(--vert)}}
.ariane span{{margin:0 7px;opacity:.5}}
.art h1{{margin:0;font-size:clamp(1.6rem,3.4vw,2.2rem);color:var(--encre);
  letter-spacing:-.02em;line-height:1.2}}
/* Le pied du texte : ou aller ensuite. Sans cela, la page est une
   impasse, pour le lecteur comme pour un moteur de recherche. */
.suite{{max-width:68ch;margin:0 auto;padding:0 clamp(20px,4vw,48px)
  clamp(60px,7vw,96px)}}
.suite h2{{font-size:.78rem;letter-spacing:.14em;text-transform:uppercase;
  color:var(--terre);margin:0 0 16px;font-weight:500}}
.suite ul{{list-style:none;margin:0;padding:0;display:grid;gap:10px}}
.suite a{{display:block;padding:15px 18px;border:1px solid var(--gris-chaud);
  border-radius:11px;background:var(--craie);transition:border-color .25s}}
.suite a:hover{{border-color:var(--vert)}}
.suite .t{{display:block;font-weight:600;color:var(--encre);
  margin-bottom:3px}}
.suite .s{{display:block;font-size:.82rem;color:var(--plomb)}}
</style>
<script type="application/ld+json">
{donnees_structurees}
</script>
</head>
<body>

<div class="haut"><header class="tete pose" id="entete"></header></div>

<nav class="ariane" aria-label="Fil d'Ariane">
  <a href="index.html">Accueil</a><span>›</span><a href="enseignements.html">Enseignements</a><span>›</span><a href="textes.html">Les textes</a><span>›</span>{theme}
</nav>

<main class="art">
  <div class="th">Enseignement &middot; {minutes} min de lecture</div>
  <h1>{titre}</h1>
  <div class="sous">Docteur Théodore Nettaud GUEU. {mots} mots. Sujet&nbsp;: {theme}.</div>
{corps}
</main>

<section class="suite">
  <h2>Dans le même thème</h2>
  <ul>
{voisins}  </ul>
</section>

<aside class="vc" id="vc" role="tooltip"></aside>

<footer class="pied-neuf"></footer>

<script src="ressources.js?v=18"></script>
<script src="commun.js?v=27"></script>
<script>
/* Les versets cites DANS CE TEXTE, et eux seuls. donnees.js pese
   164 Ko : le charger en entier pour une page qui cite une vingtaine
   de versets serait un gachis. batir_enseignements.py n'ecrit ici que
   ce dont la page se sert. */
var VERSETS = {versets};

/* L'infobulle d'un verset. Meme comportement que sur textes.html :
   elle s'ouvre au survol et au clic, car sur telephone il n'y a pas
   de survol. */
(function(){{
  var c = document.getElementById('vc');
  function texte(cle){{
    if (VERSETS[cle]) return VERSETS[cle];
    var nu = cle.replace(/[.\\s]/g, '').toLowerCase();
    for (var k in VERSETS)
      if (k.replace(/[.\\s]/g, '').toLowerCase() === nu) return VERSETS[k];
    return null;
  }}
  Array.prototype.forEach.call(document.querySelectorAll('.vr'), function(el){{
    function montre(){{
      var r = el.dataset.r.replace(/\\s+/g, ' ').trim(), t = texte(r);
      c.innerHTML = '<b></b><i></i><small>Louis Segond 1910, domaine public</small>';
      c.querySelector('b').textContent = el.dataset.r;
      c.querySelector('i').textContent = t ? ('\\u00ab ' + t + ' \\u00bb')
                                           : 'Verset absent du corpus récupéré.';
      c.classList.add('on');
      var b = el.getBoundingClientRect();
      c.style.left = Math.max(14, Math.min(b.left, innerWidth - 396)) + 'px';
      c.style.top  = (b.bottom + 12) + 'px';
    }}
    el.addEventListener('mouseenter', montre);
    el.addEventListener('click', function(ev){{ ev.stopPropagation(); montre(); }});
    el.addEventListener('mouseleave', function(){{ c.classList.remove('on'); }});
  }});
  document.addEventListener('click', function(e){{
    if (!e.target.closest('.vr')) c.classList.remove('on');
  }});
}})();
</script>
</body>
</html>
"""


def versets_cites(d, tous):
    """Les versets que ce texte cite, et eux seuls."""
    pris = {}
    for p in d['paras']:
        for m in REF.finditer(p):
            cle = re.sub(r'\s+', ' ', m.group(1)).strip()
            if cle in tous:
                pris[cle] = tous[cle]
            else:
                nu = re.sub(r'[.\s]', '', cle).lower()
                for k, v in tous.items():
                    if re.sub(r'[.\s]', '', k).lower() == nu:
                        pris[k] = v
                        break
    return pris


def structurees(d, url, site):
    """Le bloc Article, et la facon de citer le ministere.

    creditText EST LE CHAMP QUI PORTE LA CONDITION DU MINISTERE.
    Il accepte d'etre cite par les assistants a condition que le
    credit lui soit donne sous son nom complet, pas sous le seul
    sigle. Aucun fichier ne peut imposer cela : un robots.txt ouvre ou
    ferme une porte, il ne dicte pas une conduite. En revanche
    creditText dit, en toutes lettres et en langage machine, comment
    le ministere veut etre nomme. C'est le champ prevu pour cela par
    schema.org, et c'est le levier le plus direct dont on dispose.

    copyrightHolder dit a qui le texte appartient, ce qui est une
    affirmation differente et tout aussi utile."""
    nom = site['nom_affiche']
    credit = "%s (%s)" % (nom, site['sigle'])
    return json.dumps({
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": d['titre'],
        "description": resume(d),
        "inLanguage": "fr",
        "wordCount": d['mots'],
        "articleSection": d['theme'],
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "author":    {"@type": "Person", "name": "Théodore Nettaud GUEU"},
        "publisher": {"@type": "Organization", "name": site['nom_affiche'],
                      "url": site['racine'],
                      "logo": {"@type": "ImageObject",
                               "url": site['racine'] + "images/logo.png"}},
        "isPartOf":  {"@type": "WebSite", "name": nom,
                      "url": site['racine']},
        "creditText": credit,
        "copyrightHolder": {"@type": "Organization", "name": nom,
                            "alternateName": site['sigle'],
                            "url": site['racine']},
        "isAccessibleForFree": True,
    }, ensure_ascii=False, indent=2)


def fabriquer(site, tete_bloc):
    """Ecrit les vingt-quatre pages. Rend la liste de leurs adresses.

    tete_bloc est une fonction fournie par batir.py : elle construit le
    meme bloc de tete que pour les autres pages (CSP, partage, icone,
    canonique), a partir d'un nom de fichier, d'un titre, d'une
    description et des empreintes des scripts de la page."""
    E, V = donnees()
    par_theme = {}
    for d in E:
        par_theme.setdefault(d['theme'], []).append(d)

    adresses = []
    for d in E:
        nom = PREFIXE + glisse(d['titre']) + '.html'
        url = site['racine'] + nom

        corps = '\n'.join('  ' + rendre_para(p) for p in d['paras'])

        # Les voisins de theme : trois au plus, jamais le texte lui-meme.
        v = [x for x in par_theme[d['theme']] if x['id'] != d['id']][:3]
        voisins = ''.join(
            '    <li><a href="%s"><span class="t">%s</span>'
            '<span class="s">%d min de lecture</span></a></li>\n'
            % (PREFIXE + glisse(x['titre']) + '.html', ech(x['titre']),
               minutes(x['mots']))
            for x in v)
        if not voisins:
            voisins = ('    <li><a href="textes.html"><span class="t">'
                       'Tous les textes</span><span class="s">'
                       'Les vingt-quatre enseignements</span></a></li>\n')

        page = GABARIT.format(
            tete='{TETE}',                       # pose juste apres
            donnees_structurees=structurees(d, url, site),
            theme=ech(d['theme']), titre=ech(d['titre']),
            minutes=minutes(d['mots']), mots=d['mots'], corps=corps,
            voisins=voisins,
            versets=json.dumps(versets_cites(d, V), ensure_ascii=False))

        # La tete ne peut etre ecrite qu'une fois le corps connu : elle
        # contient l'empreinte des scripts de la page.
        page = page.replace('{TETE}', tete_bloc(nom, d['titre'] + ' · MIGV',
                                                resume(d), page))

        io.open(os.path.join(RACINE, nom), 'w',
                encoding='utf-8', newline='\n').write(page)
        adresses.append(nom)

    return adresses
