# -*- coding: utf-8 -*-
"""
BATIR : ecrit la tete des quatorze pages du site, a partir de pages.json.

A QUOI CA SERT
--------------
Avant, chaque page portait son titre et ses balises dans son propre
fichier. Quatorze endroits a modifier pour un changement, et treize
pages sur quatorze n'avaient aucune description. Maintenant tout vient
d'un seul fichier, pages.json, que vous pouvez ouvrir et modifier sans
toucher a une ligne de code.

COMMENT S'EN SERVIR
-------------------
    python batir.py

Le script ecrit, dans chaque page, le bloc situe entre les deux
marqueurs DEBUT TETE AUTOMATIQUE et FIN TETE AUTOMATIQUE. Il ne touche
a rien d'autre.

A LANCER AVANT CHAQUE PUSH. C'est important : la politique de securite
contient l'empreinte du script de chaque page (voir plus bas). Si vous
modifiez un script sans relancer batir.py, le navigateur refusera de
l'executer et la page restera vide.

CE QUE LE BLOC CONTIENT, ET POURQUOI
------------------------------------
- le titre et la description, pris dans pages.json ;
- la balise canonique, qui dit a Google quelle est la bonne adresse
  d'une page. Sans elle, collections.html?t=Alliances et
  collections.html?t=alliances passent pour deux pages differentes au
  contenu identique, ce que Google penalise ;
- les balises Open Graph, qui font apparaitre un titre, une phrase et
  une image quand on colle un lien du site dans WhatsApp, sur Facebook
  ou sur LinkedIn. Sans elles : l'adresse brute, rien d'autre ;
- l'icone de l'onglet, qui n'existait sur aucune page ;
- la politique de securite du contenu (CSP), expliquee ci-dessous ;
- la balise noindex, tant que pages.json dit indexable: false.

LA POLITIQUE DE SECURITE DU CONTENU
-----------------------------------
C'est la liste des endroits d'ou la page accepte de charger quelque
chose. Tout le reste est refuse par le navigateur.

GitHub Pages ne permet pas d'envoyer d'en-tetes HTTP personnalises. La
seule voie est la balise <meta http-equiv>. Elle fonctionne, avec une
limite documentee : la directive frame-ancestors, qui empeche qu'on
affiche votre site dans un cadre sur un autre site, est ignoree sous
cette forme. Pour l'obtenir il faudrait changer d'hebergeur.

Le point delicat, ce sont les scripts ecrits directement dans la page.
Deux facons de les autoriser :
  - 'unsafe-inline', qui autorise n'importe quel script en ligne, y
    compris un script injecte par un attaquant. Cela revient a ne rien
    proteger du tout.
  - l'empreinte SHA-256 de chaque script, calculee ici. Le navigateur
    recalcule l'empreinte de ce qu'il trouve dans la page : si elle ne
    correspond pas au caractere pres, il refuse d'executer.
C'est la seconde qui est utilisee. D'ou l'obligation de relancer
batir.py apres chaque modification d'un script.

Pour les styles, en revanche, 'unsafe-inline' est inevitable : le site
utilise des attributs style="..." dans son HTML, et aucune empreinte
ne peut couvrir un attribut. Le risque est bien moindre : un style
injecte peut deformer une page, il ne peut pas voler de donnees.
"""

import json, io, re, os, hashlib, sys
import batir_enseignements
import prerendu

RACINE = os.path.dirname(os.path.abspath(__file__))
DEBUT  = '<!-- DEBUT TETE AUTOMATIQUE'
FIN    = '<!-- FIN TETE AUTOMATIQUE -->'



def assemblees():
    """Les huit assemblees, lues dans commun.js.

    Elles y sont deja, avec leur latitude et leur longitude exactes.
    On ne les recopie pas : on les lit, pour qu'elles ne puissent pas
    dire deux choses differentes selon l'endroit."""
    s = io.open(os.path.join(RACINE, 'commun.js'), encoding='utf-8').read()
    i = s.find('const ASSEMBLEES=')
    bloc = s[i:s.index('\n];', i)]
    out = []
    for ligne in bloc.split('\n'):
        if '{n:' not in ligne: continue
        def champ(c, defaut=''):
            m = re.search(c + r":\s*'([^']*)'", ligne)
            return m.group(1) if m else defaut
        def nombre(c):
            m = re.search(c + r':\s*(-?[\d.]+)', ligne)
            return float(m.group(1)) if m else None
        out.append({'nom': champ('n'), 'region': champ('r'),
                    'adresse': champ('a'), 'tel': champ('tel'),
                    'lat': nombre('lat'), 'lon': nombre('lon'),
                    'siege': 'siege:true' in ligne.replace(' ', '')})
    return out


def structurees(nom, site):
    """Le bloc que les moteurs lisent pour comprendre ce qu'est le MIGV.

    Sur l'accueil : l'organisation elle-meme.
    Sur Contact : les huit assemblees, chacune comme un lieu de culte.

    CE QUI N'EST PAS DECLARE ICI, ET POURQUOI. Corrige le 14 decembre
    2026, apres verification de mes propres affirmations.

    PAS DE COORDONNEES GEOGRAPHIQUES. commun.js en porte pour les huit
    assemblees, mais ce sont des centres-villes arrondis au centieme
    de degre, soit environ un kilometre : Yamoussoukro vaut
    6.82 / -5.28, ce qui designe la ville, pas le lieu de culte. Un
    bloc geo sur un type Church affirme « cette eglise se trouve a ce
    point ». Personne ne connait ce point, puisque sept adresses sur
    huit restent a preciser. Les coordonnees continuent de placer les
    points sur la carte de la page, qui est une illustration ; elles
    ne sont pas affirmees a un moteur de recherche.

    PAS DE streetAddress POUR ABIDJAN. « 21 BP 374 Abidjan 21 » est
    une boite postale, pas une rue. schema.org a un champ pour cela,
    postOfficeBoxNumber, et c'est celui qui est employe.

    addressRegion SEULEMENT QUAND C'EN EST UNE. Le champ r de
    commun.js porte de vraies regions ivoiriennes (Haut-Sassandra,
    Marahoue, Tonkpi, Vallee du Bandama, District autonome), mais pour
    Abidjan il porte « Siege du ministere », qui est un role et non un
    territoire. Il n'est donc pas ecrit dans ce cas."""
    r = site['racine']
    org = {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": site['nom_affiche'],
        "alternateName": site['sigle'],
        "url": r,
        "logo": r + "images/logo.png",
        "image": r + site['image_partage'],
        # NI ADRESSE NI COURRIEL SUR L'ACCUEIL. Decision du ministere,
        # 14 decembre 2026 : aucune coordonnee de contact ne figure sur
        # la page d'accueil. contact@migv.ci reste sur la page Contact,
        # dont c'est le role. Le pays seul est conserve : il dit ou le
        # ministere exerce, il ne mene chez personne.
        "areaServed": {"@type": "Country", "name": "Côte d'Ivoire"},
        "founder": {"@type": "Person", "name": "Théodore Nettaud GUEU"},
        # Comment le ministere veut etre nomme quand on le cite : son
        # nom complet, puis le sigle. Voir batir_enseignements.py.
        "creditText": "%s (%s)" % (site['nom_affiche'], site['sigle']),
        "sameAs": [
            "https://www.youtube.com/@migvci1572",
            "https://www.facebook.com/people/Minist%C3%A8re-International-"
            "Gr%C3%A2ce-et-V%C3%A9rit%C3%A9-MIGV/100071823235173/",
        ],
    }
    if nom == 'index.html':
        return json.dumps(org, ensure_ascii=False, indent=2)

    if nom == 'contact.html':
        lieux = []
        for a in assemblees():
            lieu = {"@type": "Church", "name":
                    site['nom_affiche'] + " · " + a['nom'],
                    "parentOrganization": {"@type": "Organization",
                                           "name": site['nom_affiche'],
                                           "url": r},
                    "url": r + "contact.html"}
            adr = {"@type": "PostalAddress", "addressCountry": "CI",
                   "addressLocality": a['nom']}
            # « Siege du ministere » n'est pas une region : seules les
            # vraies circonscriptions ivoiriennes sont declarees.
            if a['region'] and 'siège' not in a['region'].lower() \
               and 'siege' not in a['region'].lower():
                adr["addressRegion"] = a['region']
            # Une adresse encore a preciser n'est pas declaree. Une
            # boite postale non plus : elle a son propre champ.
            if a['adresse'] and 'preciser' not in a['adresse'].lower() \
               and 'préciser' not in a['adresse'].lower():
                if ' BP ' in a['adresse'].upper():
                    adr["postOfficeBoxNumber"] = a['adresse']
                else:
                    adr["streetAddress"] = a['adresse']
            lieu["address"] = adr
            if a['tel']: lieu["telephone"] = a['tel']
            lieux.append(lieu)
        return json.dumps(lieux, ensure_ascii=False, indent=2)

    return None



def prerendre_textes(site):
    """Ecrit la liste des vingt-quatre enseignements dans textes.html."""
    E, _ = batir_enseignements.donnees()
    lignes = []
    for d in sorted(E, key=lambda x: x['titre']):
        lignes.append(
            '<a class="ligne" href="%s" data-id="%s">'
            '<span><span class="etq">Texte &middot; %d min de lecture</span>'
            '<h3>%s</h3></span>'
            '<span class="tag">%s</span></a>'
            % (batir_enseignements.PREFIXE
               + batir_enseignements.glisse(d['titre']) + '.html',
               batir_enseignements.ech(d['id']),
               batir_enseignements.minutes(d['mots']),
               batir_enseignements.ech(d['titre']),
               batir_enseignements.ech(d['theme'])))

    chemin = os.path.join(RACINE, 'textes.html')
    s = io.open(chemin, encoding='utf-8', newline='').read()
    deb = '<div class="liste" id="liste">'
    i = s.find(deb)
    if i < 0: return 0
    j = s.find('</div>', i)
    neuf = (deb + '\n<!-- Liste ecrite par batir.py. Le JavaScript la remplace\n'
            '     par la meme, enrichie de la recherche et des filtres.\n'
            '     Elle est ici pour qui ne lit pas le JavaScript. -->\n'
            + '\n'.join(lignes) + '\n')
    s = s[:i] + neuf + s[j:]
    io.open(chemin, 'w', encoding='utf-8', newline='\n').write(s)
    return len(lignes)


def echapper(t):
    """Un guillemet droit dans une description casserait l'attribut."""
    return (t.replace('&', '&amp;').replace('<', '&lt;')
             .replace('>', '&gt;').replace('"', '&quot;'))


def empreintes_scripts(html):
    """L'empreinte SHA-256 de chaque script ecrit dans la page.

    Le navigateur hache le contenu du script exactement tel qu'il le
    trouve, entre la balise ouvrante et la balise fermante. Un espace
    de plus et l'empreinte change."""
    out = []
    for m in re.finditer(r'<script(?![^>]*\bsrc=)[^>]*>(.*?)</script>', html, re.S):
        h = hashlib.sha256(m.group(1).encode('utf-8')).digest()
        import base64
        out.append("'sha256-" + base64.b64encode(h).decode() + "'")
    return out


def politique(hashes):
    d = [
        "default-src 'self'",
        "base-uri 'self'",
        "object-src 'none'",
        "img-src 'self' data:",
        "font-src 'self'",
        "style-src 'self' 'unsafe-inline'",
        "script-src 'self' " + ' '.join(hashes) if hashes else "script-src 'self'",
        "connect-src 'self'",
        # Les videos. youtube-nocookie et non youtube : voir ressources.js.
        "frame-src https://www.youtube-nocookie.com https://www.facebook.com",
        "form-action 'self'",
        "upgrade-insecure-requests",
    ]
    return '; '.join(d)


def bloc(nom, p, site, hashes):
    r   = site['racine']
    url = r + ('' if nom == 'index.html' else nom)
    img = r + site['image_partage']
    t, desc = echapper(p['titre']), echapper(p['description'])
    noindex = ('' if site.get('indexable') else
               '<meta name="robots" content="noindex, nofollow">\n'
               '<!-- Le site est encore en relecture. Cette balise part toute seule\n'
               '     le jour ou pages.json dira indexable: true. -->\n')
    ld = structurees(nom, site)
    ld = ('\n<script type="application/ld+json">\n' + ld + '\n</script>') if ld else ''
    return (
f"""{DEBUT} : ecrit par batir.py, a partir de pages.json.
     NE PAS MODIFIER A LA MAIN. Le prochain batir.py effacerait tout.
     Pour changer ce titre ou cette description : ouvrir pages.json. -->
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{politique(hashes)}">
<meta name="referrer" content="strict-origin-when-cross-origin">
{noindex}<title>{t}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{echapper(site['nom_affiche'])}">
<meta property="og:locale" content="{site['langue']}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{echapper(site['nom_affiche'])}">
<meta name="twitter:card" content="summary_large_image">
<!-- La police est annoncee des la tete. Sans cette ligne, le navigateur
     ne la decouvre qu'apres avoir lu style.css, ce qui retarde d'autant
     l'affichage du texte dans sa vraie police. -->
<link rel="preload" href="polices/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="images/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="images/apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<meta name="theme-color" content="#0A1440">{ld}
{FIN}""")


# Les robots d'intelligence artificielle, separes en deux familles.
# DECISION DU MINISTERE, 14 decembre 2026 : les enseignements peuvent
# etre CITES dans les reponses des moteurs, ils ne doivent pas servir
# a ENTRAINER des modeles.
#
# Les deux familles portent des noms differents, c'est ce qui rend la
# distinction possible. Verifie avant d'ecrire ces listes : un blocage
# trop large attrape le robot de citation en meme temps que celui
# d'entrainement, et fait disparaitre le ministere des reponses.
ROBOTS_ENTRAINEMENT = [
    ('GPTBot',               "OpenAI, entrainement des modeles"),
    ('ClaudeBot',            "Anthropic, entrainement"),
    ('anthropic-ai',         "Anthropic, ancien nom"),
    ('CCBot',                "Common Crawl, qui alimente de nombreux corpus"),
    ('Applebot-Extended',    "Apple, entrainement"),
    ('Meta-ExternalAgent',   "Meta, entrainement"),
    ('Bytespider',           "ByteDance, entrainement"),
    ('Omgilibot',            "revente de corpus"),
]
ROBOTS_CITATION = [
    ('OAI-SearchBot',   "ce qui permet a ChatGPT de citer le ministere"),
    ('ChatGPT-User',    "une page ouverte a la demande d'un utilisateur"),
    ('Claude-SearchBot', "ce qui permet a Claude de citer le ministere"),
    ('Claude-User',     "une page ouverte a la demande d'un utilisateur"),
    ('PerplexityBot',   "Perplexity"),
    ('Perplexity-User', "une page ouverte a la demande d'un utilisateur"),
]


def robots(site):
    """Ecrit robots.txt, pilote par le meme interrupteur que les pages.

    Tant que pages.json dit indexable: false, TOUT est ferme, y compris
    les robots de citation : une maquette ne doit pas etre citee.

    GOOGLE-EXTENDED N'EST PAS BLOQUE, ET C'EST UN ARBITRAGE.
    Ce reglage commande deux choses a la fois chez Google : l'
    entrainement de Gemini ET le fait que Gemini puisse s'appuyer sur
    le site pour repondre. On ne peut pas refuser l'un en gardant
    l'autre. Le ministere a choisi la citation : le reglage reste donc
    ouvert, au prix de l'entrainement de Gemini. Pour trancher dans
    l'autre sens, ajouter Google-Extended a ROBOTS_ENTRAINEMENT.

    Googlebot n'est jamais bloque : c'est la recherche Google
    ordinaire, et c'est aussi lui qui commande les resumes d'IA
    affiches dans les resultats."""
    ouvert = bool(site.get('indexable'))
    L = ["# Ministere International Grace et Verite",
         "# Ecrit par batir.py. Ne pas modifier a la main : la",
         "# prochaine construction effacerait la modification.",
         ""]
    if not ouvert:
        L += ["# LE SITE EST EN RELECTURE. Tout est ferme, robots de",
              "# citation compris : une maquette ne doit pas etre citee",
              "# au nom du ministere. Passer indexable a true dans",
              "# pages.json ouvre la porte et retire les noindex.",
              "", "User-agent: *", "Disallow: /", ""]
    else:
        L += ["# LES MOTEURS DE RECHERCHE ORDINAIRES : bienvenue.",
              "User-agent: *", "Allow: /", "",
              "# CITATION AUTORISEE. Le ministere accepte d'etre cite",
              "# dans les reponses des assistants, a condition que le",
              "# credit lui soit donne sous son nom complet. Aucun",
              "# fichier ne peut imposer ce credit : robots.txt ouvre",
              "# ou ferme une porte, il ne dicte pas une conduite. Ce",
              "# que le site fait, lui, c'est rendre le credit facile",
              "# et difficile a se tromper : chaque page porte le nom",
              "# complet et le sigle en donnees structurees, et chaque",
              "# enseignement porte un champ creditText qui dit mot",
              "# pour mot comment citer le ministere."]
        for nom, quoi in ROBOTS_CITATION:
            L += ["", "User-agent: %s" % nom, "Allow: /", "# %s" % quoi]
        L += ["", "# ENTRAINEMENT REFUSE. Les enseignements du ministere",
              "# ne doivent pas servir a entrainer des modeles."]
        for nom, quoi in ROBOTS_ENTRAINEMENT:
            L += ["", "User-agent: %s" % nom, "Disallow: /", "# %s" % quoi]
    L += ["", "Sitemap: %ssitemap.xml" % site['racine'], ""]
    io.open(os.path.join(RACINE, 'robots.txt'), 'w',
            encoding='utf-8', newline='\n').write('\n'.join(L))
    return ouvert


def main():
    cfg  = json.load(io.open(os.path.join(RACINE, 'pages.json'), encoding='utf-8'))
    site, pages = cfg['site'], cfg['pages']

    alertes, faits = [], 0

    # Le pre-rendu D'ABORD : il ecrit dans le corps des pages, et les
    # empreintes de la CSP doivent etre calculees sur le HTML final.
    n = prerendre_textes(site)
    pr, alertes_pr = prerendu.fabriquer()
    alertes.extend(alertes_pr)
    print('%d enseignements ecrits dans la liste de textes.html.' % n)
    print('%d conteneurs pre-rendus dans les pages de liste.' % pr)

    for nom, p in pages.items():
        chemin = os.path.join(RACINE, nom)
        if not os.path.exists(chemin):
            alertes.append('%s : fichier introuvable' % nom); continue

        s  = io.open(chemin, encoding='utf-8', newline='').read()
        nl = '\r\n' if '\r\n' in s else '\n'
        plat = s.replace('\r\n', '\n')

        neuf = bloc(nom, p, site, empreintes_scripts(plat))

        if DEBUT in plat:
            i = plat.find(DEBUT)
            j = plat.find(FIN) + len(FIN)
        else:
            # Premier passage : on remplace la tete d'origine, du charset
            # jusqu'au lien vers les polices Google, qui disparait avec.
            i = plat.find('<meta charset')
            k = plat.find('fonts.googleapis.com/css2')
            if i < 0 or k < 0:
                alertes.append('%s : tete non reconnue, page ignoree' % nom); continue
            j = plat.find('rel="stylesheet">', k) + len('rel="stylesheet">')

        plat = plat[:i] + neuf + plat[j:]
        # Toujours en LF : c'est ce que GitHub Pages sert, et c'est donc
        # sur du LF que le navigateur recalculera l'empreinte du script.
        io.open(chemin, 'w', encoding='utf-8', newline='\n').write(plat)
        faits += 1

        n = len(p['description'])
        if n < 120: alertes.append('%s : description de %d caracteres, un peu courte (viser 120 a 160)' % (nom, n))
        if n > 160: alertes.append('%s : description de %d caracteres, Google la coupera (viser 120 a 160)' % (nom, n))

    # Les vingt-quatre pages d'enseignement. Elles recoivent la meme
    # tete que les autres : meme politique de securite, meme image de
    # partage, meme icone. Leur titre et leur description ne sont pas
    # dans pages.json : ils sont tires du texte lui-meme, parce que
    # vingt-quatre descriptions a ecrire a la main seraient vingt-quatre
    # occasions d'oublier.
    def tete_pour(nom, titre, desc, html):
        return bloc(nom, {'titre': titre, 'description': desc},
                    site, empreintes_scripts(html))

    textes = batir_enseignements.fabriquer(site, tete_pour)
    print('%d pages d\'enseignement fabriquees.' % len(textes))

    # Le plan du site : la liste des adresses que l'on veut voir
    # indexees. Il est ecrit a chaque fois, pour qu'il ne puisse pas
    # dire autre chose que pages.json. Tant que le site est en
    # relecture, il est ecrit mais ne sert a personne : robots.txt
    # ferme encore la porte.
    r = site['racine']
    lignes = ['<?xml version="1.0" encoding="UTF-8"?>',
              '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for nom in list(pages) + textes:
        adr = r + ('' if nom == 'index.html' else nom)
        prio = ('1.0' if nom == 'index.html'
                else '0.6' if nom.startswith(batir_enseignements.PREFIXE)
                else '0.7')
        lignes += ['  <url>', '    <loc>%s</loc>' % adr,
                   '    <priority>%s</priority>' % prio, '  </url>']
    lignes.append('</urlset>')
    io.open(os.path.join(RACINE, 'sitemap.xml'), 'w',
            encoding='utf-8', newline='\n').write('\n'.join(lignes) + '\n')

    ouvert = robots(site)
    print('%d pages ecrites, plus sitemap.xml et robots.txt.' % faits)
    print('Robots : %s' % ('citation autorisee, entrainement refuse'
                           if ouvert else 'tout ferme (site en relecture)'))
    print('Indexable : %s' % ('OUI' if site.get('indexable') else 'non, noindex pose sur toutes les pages'))
    if alertes:
        print('\nA REGARDER :')
        for a in alertes: print('  - ' + a)
    return 0 if faits == len(pages) else 1


if __name__ == '__main__':
    sys.exit(main())
