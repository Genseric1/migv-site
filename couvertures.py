# -*- coding: utf-8 -*-
"""Extrait la page de garde de chaque livre, et sa couleur dominante.

A QUOI CA SERT.

Chaque livre du ministere nous arrive en PDF, et sa premiere page
porte une image : une vraie couverture pour « Les aspects visibles et
invisibles de Dieu », une illustration pour « Le temps avant les temps
des nations ». Sur la page Livres, cette image devient le fond floute
de la carte, et sa couleur dominante teinte le cadre. Chaque livre a
donc sa propre couleur, prise sur lui et non choisie par nous.

CE QU'IL ECRIT.

  images/livres/<etiquette>.webp   l'image, reduite
  et, sur la sortie standard, la ligne de donnees a coller dans
  ressources.js : le chemin de l'image et le triplet RVB.

POURQUOI UN TRIPLET « 27,42,107 » ET NON UN DIESE « #1B2A6B ».

Parce que la carte a besoin de la MEME couleur a deux transparences
differentes : un voile a 10 % pour le fond, un filet a 38 % pour le
bord. Avec un triplet, la feuille de style ecrit rgba(var(--liv),.10)
et rgba(var(--liv),.38) a partir d'une seule valeur. Avec un diese il
faudrait soit stocker deux couleurs deja calculees, soit color-mix(),
qui est recent et que les telephones d'entree de gamme ne
comprennent pas tous.

ON NE LE LANCE PAS A CHAQUE CONSTRUCTION. Une fois par livre, quand le
ministere en remet un :

    python couvertures.py
"""

import colorsys
import io
import os
import sys

RACINE = os.path.dirname(os.path.abspath(__file__))
SORTIE = os.path.join(RACINE, 'images', 'livres')

# Largeur de l'image gardee. Elle ne sert que de fond floute derriere
# une carte de 250 px environ : la flouter detruit de toute facon le
# detail, donc garder 1200 px serait du poids pour rien.
LARGEUR = 520


def dominante(img):
    """Rend la couleur dominante d'une image, en (r, v, b).

    COMMENT, ET POURQUOI PAS « LA COULEUR LA PLUS FREQUENTE ».

    La plus frequente est presque toujours un blanc casse ou un gris :
    les couvertures ont de grandes zones claires, et le blanc gagne.
    On veut la couleur qui CARACTERISE le livre, pas celle qui occupe
    le plus de pixels.

    On note donc chaque couleur par frequence x saturation x un bonus
    pour les tons ni trop sombres ni trop clairs. Un bleu marine franc
    sur un quart de l'image bat un blanc casse sur la moitie.

    quantize() regroupe d'abord les millions de nuances en 16 paquets,
    sinon deux pixels a un point d'ecart compteraient pour deux
    couleurs differentes et aucune ne ressortirait.
    """
    petite = img.convert('RGB').resize((160, 160))
    paquets = petite.quantize(colors=16, method=2)
    palette = paquets.getpalette()
    meilleur, note_max = None, -1.0
    total = sum(n for n, _ in paquets.getcolors())

    for n, i in paquets.getcolors():
        r, v, b = palette[i * 3:i * 3 + 3]
        h, l, s = colorsys.rgb_to_hls(r / 255.0, v / 255.0, b / 255.0)
        part = n / float(total)
        # Un ton moyen porte mieux la couleur qu'un presque noir ou un
        # presque blanc. La cloche vaut 1 au milieu et tombe aux bords.
        cloche = 1.0 - abs(l - 0.45) * 1.8
        if cloche < 0.05:
            cloche = 0.05
        note = part * (s ** 1.4) * cloche
        if note > note_max:
            meilleur, note_max = (r, v, b), note

    if meilleur is None:                      # image entierement grise
        return (114, 87, 58)                  # var(--terre), le neutre du site
    return meilleur


def ajuster(rvb):
    """Rend la couleur utilisable comme teinte de carte.

    Une couleur prise sur une couverture peut etre tres claire, et un
    filet a 38 % d'un jaune pale ne se voit pas. On impose donc une
    luminosite maximale : si la couleur est trop claire, on la fonce
    sans toucher a sa teinte ni a sa saturation. Elle reste la couleur
    du livre, elle devient seulement visible.
    """
    r, v, b = [x / 255.0 for x in rvb]
    h, l, s = colorsys.rgb_to_hls(r, v, b)
    if l > 0.55:
        l = 0.55
    if s < 0.18:          # presque gris : on garde, mais on fonce un peu
        l = min(l, 0.45)
    r, v, b = colorsys.hls_to_rgb(h, l, s)
    return tuple(int(round(x * 255)) for x in (r, v, b))


def etiquette(titre):
    """La meme regle que convertir-en-base.py : accents enleves, tirets."""
    import re
    import unicodedata
    t = unicodedata.normalize('NFD', str(titre))
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')


def livres():
    """Les livres publies, lus dans ressources.js par le vrai moteur JS."""
    import json
    import subprocess
    s = subprocess.run(['node', os.path.join(RACINE, 'extraire-donnees.js')],
                       cwd=RACINE, capture_output=True, timeout=60)
    if s.returncode != 0:
        raise SystemExit('extraire-donnees.js a echoue : '
                         + s.stderr.decode('utf-8', 'replace')[:400])
    return [l for l in json.loads(s.stdout.decode('utf-8'))['LIVRES']
            if l.get('pdf')]


def main():
    try:
        from PIL import Image
        from pypdf import PdfReader
    except ImportError as e:
        raise SystemExit('Il manque une bibliotheque : %s\n'
                         'Installer avec : pip install pypdf pillow' % e)

    os.makedirs(SORTIE, exist_ok=True)
    lignes = []

    for l in livres():
        chemin = os.path.join(RACINE, l['pdf'].replace('/', os.sep))
        if not os.path.isfile(chemin):
            print('  ABSENT   %s' % l['pdf'])
            continue

        page = PdfReader(chemin).pages[0]
        images = list(page.images)
        if not images:
            print('  SANS IMAGE  %s : la premiere page n en porte aucune, '
                  'ce livre gardera le cadre neutre.' % l['t'])
            continue

        # La plus grande image de la page : une couverture occupe la
        # page entiere, les petits logos et filets ne comptent pas.
        img = max((i.image for i in images), key=lambda im: im.size[0] * im.size[1])
        rvb = ajuster(dominante(img))

        larg, haut = img.size
        if larg > LARGEUR:
            img = img.convert('RGB').resize(
                (LARGEUR, int(round(haut * LARGEUR / float(larg)))),
                Image.LANCZOS)
        else:
            img = img.convert('RGB')

        nom = etiquette(l['t']) + '.webp'
        img.save(os.path.join(SORTIE, nom), 'WEBP', quality=72, method=6)
        poids = os.path.getsize(os.path.join(SORTIE, nom))

        print('  %-46s %4dx%-4d  %5.1f Ko  rgb(%d,%d,%d)'
              % (nom, img.size[0], img.size[1], poids / 1024.0, *rvb))
        lignes.append((l['n'], 'images/livres/' + nom, '%d,%d,%d' % rvb))

    print()
    print('A REPORTER DANS ressources.js, sur la ligne de chaque livre :')
    for n, chemin, coul in lignes:
        print('  n:%-3d  img:"%s", coul:"%s"' % (n, chemin, coul))
    return 0


if __name__ == '__main__':
    sys.exit(main())
