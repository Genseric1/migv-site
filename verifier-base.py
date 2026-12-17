# -*- coding: utf-8 -*-
"""Controle la base avant qu'elle ne serve a construire le site.

A QUOI SERT CE PROGRAMME.

C'est le gendarme. Il lit le dossier base/ et refuse de laisser passer
ce qui est mal forme. Aujourd'hui rien ne verifie quoi que ce soit :
une faute part en ligne et c'est Gens Eric qui la decouvre sur le site.
Le jour ou le portail existera, c'est ce programme qui dira au pasteur
« ton depot est refuse, et voici pourquoi », avant que ca n'atteigne
personne.

CE QU'IL VERIFIE, ET POURQUOI CHAQUE REGLE EXISTE.

  Etiquettes uniques     une cle primaire qui sert deux fois, c'est
                         deux fiches qui s'ecrasent l'une l'autre.
  Etiquettes calculees   une etiquette tapee a la main derive du titre
                         sans que personne ne s'en apercoive. C'est
                         exactement ce qui etait arrive au traite n 28,
                         dont l'etiquette avait perdu le mot « jeune ».
  Numeros uniques        deux documents avec le meme numero de recueil,
                         et le ministere ne retrouve plus le sien.
  Parutions uniques      deux enseignements au meme rang de parution,
                         et l'ordre d'affichage devient arbitraire.
  Fichiers presents      un PDF annonce mais absent du disque, et le
                         visiteur clique sur un lien mort.
  Publie = offrant       un enseignement publie sans texte, sans PDF
                         et sans audio donne une carte sur laquelle on
                         clique pour ne rien trouver.
  Liens resolus          une collection qui pointe vers un
                         enseignement inexistant est un lien mort.

COMMENT ON LE LIT.

Il ecrit une ligne par controle. A la fin, soit « AUCUN PROBLEME »,
soit la liste de ce qui cloche, et il rend un code d'erreur pour qu'un
programme appelant sache s'arreter.
"""

import io
import json
import os
import re
import sys
import unicodedata

RACINE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(RACINE, 'base')

# Les roles de media acceptes. AJOUTER UN FORMAT, C'EST AJOUTER UN MOT
# DANS CETTE LISTE, et rien d'autre : ni table, ni page a reecrire.
ROLES_ENSEIGNEMENT = {'image', 'pdf', 'audio'}
ROLES_VIDEO = {'youtube', 'facebook', 'fichier'}
# Ce qu'un enseignement doit offrir pour meriter d'etre publie.
OFFRES = {'texte', 'pdf', 'audio'}

problemes = []


def souci(ou, quoi):
    problemes.append('%-34s %s' % (ou, quoi))


def etiquette(titre):
    """La meme fonction que dans convertir-en-base.py.

    Elle est recopiee ici VOLONTAIREMENT. Si le gendarme importait sa
    regle du programme qu'il controle, il ne verifierait rien : les
    deux seraient faux ensemble. Un controle doit pouvoir dire non a
    celui qui l'a produit.
    """
    t = unicodedata.normalize('NFD', str(titre))
    t = ''.join(c for c in t if unicodedata.category(c) != 'Mn')
    t = t.replace('Œ', 'OE').replace('œ', 'oe')
    t = t.replace('Æ', 'AE').replace('æ', 'ae')
    return re.sub(r"[^a-z0-9]+", '-', t.lower()).strip('-')


def lire(nom):
    chemin = os.path.join(BASE, nom)
    if not os.path.isfile(chemin):
        souci(nom, 'FICHIER ABSENT')
        return None
    with io.open(chemin, encoding='utf-8') as f:
        return json.load(f)


def fichier_present(chemin):
    """Le chemin est relatif a la racine du site, comme dans les pages."""
    return os.path.isfile(os.path.join(RACINE, chemin.replace('/', os.sep)))


# ------------------------------------------------------------------ #

def controler_enseignements():
    dossier = os.path.join(BASE, 'enseignements')
    if not os.path.isdir(dossier):
        souci('enseignements/', 'DOSSIER ABSENT')
        return []

    fiches = []
    for nom in sorted(os.listdir(dossier)):
        if not nom.endswith('.json'):
            continue
        with io.open(os.path.join(dossier, nom), encoding='utf-8') as f:
            e = json.load(f)
        e['_fichier'] = nom
        fiches.append(e)

    vus, numeros, parutions = {}, {}, {}
    for e in fiches:
        ou = e['_fichier']

        for champ in ('id', 'genre', 'titre', 'numero'):
            if not e.get(champ) and e.get(champ) != 0:
                souci(ou, 'champ obligatoire vide : %s' % champ)

        if e.get('genre') not in ('traite', 'livre'):
            souci(ou, 'genre inconnu : %r (traite ou livre)' % e.get('genre'))

        cle = e.get('id')
        if cle in vus:
            souci(ou, 'etiquette deja prise par %s : %r' % (vus[cle], cle))
        vus[cle] = ou

        attendue = etiquette(e.get('titre', ''))
        if cle != attendue:
            souci(ou, 'etiquette %r, alors que le titre donne %r' % (cle, attendue))

        k = (e.get('genre'), e.get('numero'))
        if k in numeros:
            souci(ou, 'numero %s deja pris par %s' % (e.get('numero'), numeros[k]))
        numeros[k] = ou

        if e.get('parution') is not None:
            k = (e.get('genre'), e['parution'])
            if k in parutions:
                souci(ou, 'rang de parution %s deja pris par %s'
                          % (e['parution'], parutions[k]))
            parutions[k] = ou

        roles = set()
        for m in e.get('medias') or []:
            r = m.get('role')
            roles.add(r)
            if r not in ROLES_ENSEIGNEMENT:
                souci(ou, 'role de media inconnu : %r (%s)'
                          % (r, ', '.join(sorted(ROLES_ENSEIGNEMENT))))
            if not m.get('chemin'):
                souci(ou, 'media %r sans chemin' % r)
            elif not fichier_present(m['chemin']):
                souci(ou, 'fichier annonce mais absent du disque : %s' % m['chemin'])

        # La couleur est facultative, mais si elle est la, elle doit
        # etre un triplet RVB utilisable tel quel dans rgba().
        c = e.get('couleur')
        if c is not None:
            parts = str(c).split(',')
            if len(parts) != 3 or not all(
                    p.strip().isdigit() and 0 <= int(p) <= 255 for p in parts):
                souci(ou, 'couleur mal formee : %r (attendu « 11,23,77 »)' % c)
            elif not any(m.get('role') == 'image' for m in e.get('medias') or []):
                souci(ou, 'une couleur sans image : elle est tiree d une image '
                          'qui n est pas la')

        if e.get('texte'):
            roles.add('texte')
            paras = e['texte'].get('paras')
            if not paras:
                souci(ou, 'texte present mais sans aucun paragraphe')
            elif not isinstance(paras, list):
                souci(ou, 'texte.paras devrait etre une liste')

        if e.get('parution') is not None and not (roles & OFFRES):
            souci(ou, 'publie, mais n offre ni texte, ni PDF, ni audio : '
                      'le visiteur cliquerait pour rien')

    return fiches


def controler_videos():
    v = lire('videos.json')
    if v is None:
        return []
    vus = {}
    for i, x in enumerate(v):
        ou = 'videos.json[%d]' % i
        cle = x.get('id')
        if cle in vus:
            souci(ou, 'etiquette deja prise par %s : %r' % (vus[cle], cle))
        vus[cle] = ou
        if cle != etiquette(x.get('titre', '')):
            souci(ou, 'etiquette %r, alors que le titre donne %r'
                      % (cle, etiquette(x.get('titre', ''))))
        if x.get('format') not in ('long', 'court'):
            souci(ou, 'format inconnu : %r (long ou court)' % x.get('format'))
        medias = x.get('medias') or []
        if not medias:
            souci(ou, 'aucun media : on ne sait pas ou trouver la video')
        for m in medias:
            if m.get('role') not in ROLES_VIDEO:
                souci(ou, 'role inconnu : %r (%s)'
                          % (m.get('role'), ', '.join(sorted(ROLES_VIDEO))))
            if m.get('role') == 'fichier':
                if not m.get('chemin'):
                    souci(ou, 'media fichier sans chemin')
                elif not fichier_present(m['chemin']):
                    souci(ou, 'fichier absent du disque : %s' % m['chemin'])
            elif not m.get('reference'):
                souci(ou, 'media %r sans reference' % m.get('role'))
    return v


def controler_dimanches():
    d = lire('dimanches.json')
    if d is None:
        return []
    vus = {}
    for i, p in enumerate(d):
        ou = 'dimanches.json[%d]' % i
        jour = p.get('jour')
        if not re.match(r'^\d{4}-\d{2}-\d{2}$', str(jour)):
            souci(ou, 'date mal formee : %r (attendu AAAA-MM-JJ)' % jour)
        if jour in vus:
            souci(ou, 'deux predications le meme jour : %s' % jour)
        vus[jour] = ou
        if not p.get('titre'):
            souci(ou, 'sans titre')
        for m in p.get('medias') or []:
            if m.get('chemin') and not fichier_present(m['chemin']):
                souci(ou, 'image absente du disque : %s' % m['chemin'])
    return d


def controler_assemblees():
    a = lire('assemblees.json')
    if a is None:
        return []
    vus, sieges = {}, 0
    for i, x in enumerate(a):
        ou = 'assemblees.json[%d]' % i
        cle = x.get('id')
        if cle in vus:
            souci(ou, 'etiquette deja prise par %s : %r' % (vus[cle], cle))
        vus[cle] = ou
        if x.get('siege'):
            sieges += 1
        # La Cote d'Ivoire tient entre 4.2 et 10.8 de latitude nord et
        # entre -8.7 et -2.4 de longitude. Un point hors de ces bornes
        # est une coordonnee inversee ou mal saisie, et le point
        # tomberait a la mer.
        lat, lon = x.get('lat'), x.get('lon')
        if not (isinstance(lat, (int, float)) and 4.0 <= lat <= 11.0):
            souci(ou, 'latitude hors de la Cote d Ivoire : %r' % lat)
        if not (isinstance(lon, (int, float)) and -9.0 <= lon <= -2.0):
            souci(ou, 'longitude hors de la Cote d Ivoire : %r' % lon)
    if sieges != 1:
        souci('assemblees.json', '%d siege(s) du ministere, il en faut exactement 1'
                                 % sieges)
    return a


def controler_liens(fiches, vid):
    """La table de liaison : enseignement ou video vers collection.

    ELLE EST VIDE AUJOURD HUI, ET C EST UNE DECISION. Le ministere n'a
    pas dit comment il veut ranger. Le controle existe quand meme, pour
    que le premier lien ecrit soit verifie des le premier jour.
    """
    cols = lire('collections.json')
    liens = lire('collections-liens.json')
    if cols is None or liens is None:
        return
    connus = {c.get('id') for c in cols}
    ens = {e.get('id') for e in fiches}
    vids = {v.get('id') for v in vid}
    for i, l in enumerate(liens):
        ou = 'collections-liens.json[%d]' % i
        if l.get('collection_id') not in connus:
            souci(ou, 'collection inconnue : %r' % l.get('collection_id'))
        quoi = l.get('enseignement_id') or l.get('video_id')
        if l.get('enseignement_id') and l['enseignement_id'] not in ens:
            souci(ou, 'enseignement inconnu : %r' % l['enseignement_id'])
        if l.get('video_id') and l['video_id'] not in vids:
            souci(ou, 'video inconnue : %r' % l['video_id'])
        if not quoi:
            souci(ou, 'ne pointe vers rien : ni enseignement_id ni video_id')


# ------------------------------------------------------------------ #

def main():
    if not os.path.isdir(BASE):
        print('base/ n existe pas. Lancer d abord : python convertir-en-base.py')
        return 1

    fiches = controler_enseignements()
    vid = controler_videos()
    dim = controler_dimanches()
    ass = controler_assemblees()
    controler_liens(fiches, vid)

    publies = [e for e in fiches if e.get('parution') is not None]
    print('Lu : %d enseignements (%d en ligne), %d videos, %d dimanches, '
          '%d assemblees.' % (len(fiches), len(publies), len(vid), len(dim), len(ass)))

    if problemes:
        print()
        print('--- %d PROBLEME(S) ---' % len(problemes))
        for p in problemes:
            print('  ' + p)
        return 1

    print('--- AUCUN PROBLEME ---')
    return 0


if __name__ == '__main__':
    sys.exit(main())
