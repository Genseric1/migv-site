/* ===================================================================
   LES RESSOURCES NON TEXTUELLES ET LES SUJETS.

   Ce fichier est lu par videos.html, videos-toutes.html, collections.html
   et collection.html. Avant, la liste des videos etait recopiee dans
   chaque page : une correction devait etre faite plusieurs fois, et une
   page finissait toujours par etre oubliee. Elle n'existe plus qu'ici.

   Les textes, eux, restent dans donnees.js (DATA_ENSEIGNEMENTS).
   =================================================================== */

/* --- les videos ---------------------------------------------------
   src indique la plateforme. Quand le ministere aura transmis les liens
   Facebook, il suffira de passer src:'facebook' et de remplacer
   l'identifiant : rien d'autre ne bouge.

   L'ORDRE DU TABLEAU EST L'ORDRE EDITORIAL : la premiere ligne est la
   plus recente. Pour publier une nouvelle video, on l'ajoute EN HAUT.

   deb:1 marque la selection "Par ou commencer". C'est un choix
   editorial, pas une mesure d'audience : nous n'avons aucun chiffre de
   vues. Le jour ou YouTube fournira ces chiffres, cette rangee pourra
   devenir "Les plus regardees" avec de vraies donnees.                */
const VIDS=[
 {src:'youtube',id:'6J-DWHU9QaY',t:"Peut-on perdre le salut ?",s:'Le salut',d:'48 min',deb:1},
 {src:'youtube',id:'OZs4RjCjqrE',t:"Testament I : De Canaan à la cité céleste",s:'Alliances',d:'56 min',deb:1},
 {src:'youtube',id:'6epc8lQEgnI',t:"La justification par la foi",s:'La grâce',d:'41 min',deb:1},
 {src:'youtube',id:'XpVnqgOBUcY',t:"La régénération",s:'La grâce',d:'37 min'},
 {src:'youtube',id:'WAzGdK_EQGA',t:"Aux pieds du Seigneur : Marthe, Marie et vous",s:'Vie chrétienne',d:'52 min',deb:1},
 {src:'youtube',id:'OqzeZ1uLRbE',t:"Le salut, comment y parvenir",s:'Le salut',d:'45 min'},
 {src:'youtube',id:'jcsYfzfH52I',t:"Le royaume de Dieu attaque Satan",s:'Le Royaume',d:'49 min',deb:1},
 {src:'youtube',id:'BLZaXjufGB4',t:"L'amour parfait",s:'Vie chrétienne',d:'38 min'}
];

/* --- les sujets ---------------------------------------------------
   Un sujet est une COLLECTION. Le meme nom sert aux enseignements, aux
   videos et, demain, aux traites, aux livres et aux podcasts. C'est ce
   seul vocabulaire partage qui permet de les rassembler.

   ordre : celui d'affichage sur la page Collections.
   image : une des six photographies, une par sujet.
   ligne : l'accroche affichee sous le nom. A relire par le ministere. */
const SUJETS=[
 {n:'Vie chrétienne', img:'h-mains-pages', ligne:"Ce que la foi change dans les jours ordinaires."},
 {n:'La grâce',       img:'h-lumiere',     ligne:"La faveur imméritée, de la justification à la régénération."},
 {n:'Le Royaume',     img:'h-chaises',     ligne:"Le règne annoncé, inauguré, et encore attendu."},
 {n:'Le salut',       img:'h-carnet',      ligne:"Ce qu'il est, comment on y entre, et ce qu'il engage."},
 {n:'Alliances',      img:'h-rayonnage',   ligne:"Les deux testaments, leurs promesses et leurs héritiers."},
 {n:'Apologétique',   img:'h-brochures',   ligne:"Répondre, avec les textes, aux objections courantes."}
];


/* --- les livres ---------------------------------------------------
   La bibliographie du dossier remis par le ministere, dans son ordre.
   Decision du 3 octobre 2026 : les livres ne sont PAS vendus. Acces
   libre et gratuit, en ligne et en PDF.
   pdf : le fichier, quand il nous a ete remis.                      */
const LIVRES=[
 {n:1,t:"Doit-on encore payer la dîme ?"},
 {n:2,t:"Donner à Dieu aujourd'hui"},
 {n:3,t:"Symphonie de la grâce : Le dessein de Dieu pour les nations"},
 {n:4,t:"Le salut présent et le salut futur"},
 {n:5,t:"Le Père, le Fils, le Saint-Esprit : Trois ou un ?"},
 {n:6,t:"Le testament de Dieu pour les nations"},
 {n:7,p:1,t:"Les aspects visibles et invisibles de Dieu",
  pdf:'documents/les-aspects-de-dieu.pdf'},
 {n:8,t:"Le chrétien et la tradition"},
 {n:9,p:2,t:"Le temps avant les temps des nations",pdf:'documents/le-temps-avant-les-temps-des-nations.pdf'},
 {n:10,t:"L'Ekklésia de Dieu"},
 {n:11,t:"Le royaume de Dieu est proche"},
 {n:12,t:"La prière par le silence"},
 {n:13,t:"Structure de l'Apocalypse"},
 {n:14,t:"Visions pérennes (Daniel-Apocalypse)"},
 {n:15,t:"Le sabbat, une pratique révolue"}
];

/* --- les traites --------------------------------------------------
   La liste remise par le ministere. Le pasteur precise qu'elle "n'est
   pas exhaustive ; elle est a titre indicatif", et que les traites
   sont "generalement des extraits de nos livres et quelques fois des
   resumes de nos predications".

   La numerotation est la sienne : elle saute le 8 et le 52, et nous la
   gardons telle quelle plutot que de renumeroter, pour qu'un traite
   porte toujours le meme numero ici et dans ses papiers.

   txt : l'identifiant du texte dans DATA_ENSEIGNEMENTS, quand nous
   l'avons. Cinq seulement pour l'instant : ce sont les seuls dont le
   texte a ete retrouve sur l'ancien site.
   pdf : le fichier, quand il nous a ete remis.

   Aucun sujet n'est attribue ici. Classer 72 traites par theme serait
   une decision doctrinale, elle revient au ministere. Tant qu'elle
   n'est pas prise, les traites n'apparaissent pas dans les collections.  */
const TRAITES=[
 {n:1,t:"Dieu comment est-il ?"},
 {n:2,t:"Jésus-Christ un Esprit vivifiant"},
 {n:3,t:"Jésus-Christ le Dieu véritable"},
 {n:4,t:"Le Saint-Esprit qui est-il ?"},
 {n:5,t:"Le Saint-Esprit ce qu'il fait"},
 {n:6,t:"Le Saint-Esprit comment le recevoir ?"},
 {n:7,t:"Le Père et le Fils deux personnes ?"},
 {n:9,t:"Un Dieu unique en 3 personnes ?"},
 {n:10,t:"La gloire de Dieu nous est destinée"},
 {n:11,t:"La grâce source de salut"},
 {n:12,t:"Le salut y parvenir ?"},
 {n:13,t:"La grâce a surabondé"},
 {n:14,t:"Les bénéfices du salut"},
 {n:15,t:"Peut-on perdre le salut ?",vieuxtxt:'peut-on-perdre-le-salut'},
 {n:16,t:"L'évangile le vrai"},
 {n:17,t:"La justification une bénédiction"},
 {n:18,t:"La régénération une métamorphose",vieuxtxt:'la-r-g-n-ration'},
 {n:19,t:"La repentance pourquoi ?"},
 {n:20,t:"Réconciliation en Christ"},
 {n:21,t:"L'homme naturel"},
 {n:22,t:"La nouvelle créature"},
 {n:23,t:"Le chrétien charnel"},
 {n:24,t:"Recréés pour vaincre"},
 {n:25,t:"Dans le monde mais pas du monde",vieuxtxt:'dans-le-monde-mais-pas-du-monde'},
 {n:26,t:"La perfection en Christ"},
 {n:27,t:"Aux pieds du Seigneur",vieuxtxt:'aux-pieds-du-seigneur'},
 {n:28,p:1,t:"Le jeûne et la prière par le silence",txt:'la-pri-re-par-le-silence',
  img:'images/traites/le-jeune-et-la-priere-par-le-silence.webp'},
 {n:29,t:"La maison de Dieu"},
 {n:30,t:"Le sacerdoce nouveau"},
 {n:31,t:"Adam, Moïse et Jésus-Christ"},
 {n:32,t:"Tout est accompli"},
 {n:33,t:"Les prophètes une lampe"},
 {n:34,t:"De la loi à l'Esprit"},
 {n:35,t:"La loi de Moïse exclut les païens"},
 {n:36,t:"De Canaan à la cité céleste"},
 {n:37,t:"De la loi à l'évangile"},
 {n:38,t:"L'onction sous la loi"},
 {n:39,t:"L'onction en Christ"},
 {n:40,t:"La Pâque juive"},
 {n:41,t:"La Pâque chrétienne"},
 {n:42,t:"Les prémices sous la loi"},
 {n:43,t:"Les prémices en Christ"},
 {n:44,t:"La Pentecôte en Christ"},
 {n:45,t:"Le Jubilé en Christ"},
 {n:46,t:"La dot biblique de Moïse à Jésus"},
 {n:47,t:"Le mariage chrétien"},
 {n:48,t:"Où va-t-on après la mort ?"},
 {n:49,t:"Le sein du Christ et celui d'Abraham"},
 {n:50,t:"Le royaume de Dieu attaque Satan"},
 {n:51,t:"Le chrétien dans le combat"},
 {n:53,t:"Le royaume au-dedans de nous"},
 {n:54,t:"Le royaume céleste de Dieu"},
 {n:55,t:"Le royaume terrestre de Dieu"},
 {n:56,t:"La fin des temps : l'enlèvement"},
 {n:57,t:"Témoignage : la folle guérie"},
 {n:58,t:"Un temps pour tout"},
 {n:59,t:"La dîme à Melchisédech"},
 {n:60,t:"Melchisédech, l'ombre du Christ"},
 {n:61,t:"Jésus-Christ la fin de la loi"},
 {n:62,t:"La nature de la dîme"},
 {n:63,t:"La dîme les bénéficiaires"},
 {n:64,t:"La dîme en Christ, une hérésie"},
 {n:65,t:"La bénédiction en Jésus-Christ"},
 {n:66,t:"Ce que le Coran dit de Jésus-Christ"},
 {n:67,t:"L'église un corps"},
 {n:68,t:"L'église une plante"},
 {n:69,t:"L'église un sacerdoce"},
 {n:70,t:"Lève-toi et brille"},
 {n:71,t:"Brebis perdues"},
 {n:72,t:"Où va le monde ? La mondialisation"},
 {n:73,t:"Semer sur les eaux"},
 {n:74,t:"Croire et demeurer"}
];


/* --- les petits outils partages ----------------------------------- */
function lienVideo(v){
  return v.src==='facebook'
    ? 'https://www.facebook.com/plugins/video.php?href='+encodeURIComponent(v.id)+'&autoplay=1'
    /* youtube-nocookie et non youtube : sur le domaine ordinaire,
       YouTube depose ses cookies de suivi des que le cadre s'ouvre,
       avant meme que le visiteur ait lance la video. Le domaine
       -nocookie est celui que YouTube publie lui-meme pour cet usage.
       La video fonctionne exactement pareil. */
    : 'https://www.youtube-nocookie.com/embed/'+v.id+'?autoplay=1';
}
function vignetteVideo(v){ return 'images/videos/'+v.id+'.jpg'; }
function minutesVideo(v){ return parseInt(v.d,10)||0; }
function echapper(s){
  return String(s).replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/"/g,'&quot;');
}
/* --- l'adresse d'un enseignement -----------------------------------
   Chaque enseignement a maintenant sa page : enseignement-<titre>.html.
   On repart du titre et non de l'identifiant de donnees.js, parce que
   celui-ci est illisible : une vieille extraction a retire les accents
   en laissant des trous (abraham-mo-se-j-sus).

   LA MEME FONCTION EXISTE EN PYTHON, dans batir_enseignements.py, sous
   le nom glisse(). Les deux doivent rendre exactement la meme chose,
   sans quoi les liens de cette page pointeraient vers des pages qui
   n'existent pas. verifier-rendu.html le controle sur les 24 titres. */
function glisseTexte(titre){
  var t = String(titre).normalize('NFD').replace(/[̀-ͯ]/g, '');
  t = t.toLowerCase().replace(/['’]/g, ' ');
  t = t.replace(/[^a-z0-9]+/g, '-').replace(/^-+/, '').replace(/-+$/, '');
  return t.slice(0, 70).replace(/-+$/, '');
}
function pageTexte(titre){ return 'enseignement-' + glisseTexte(titre) + '.html'; }

/* le temps de lecture : 200 mots a la minute, jamais moins d'une minute */
function minutesTexte(mots){ return Math.max(1,Math.round(mots/200)); }

/* --- un paragraphe de texte ----------------------------------------
   Les textes viennent de l'ancien site migv.ci, archive. Chaque entree
   de paras est un paragraphe, a trois exceptions pres que l'on
   reconnait ici :

   - celle qui commence par « # » est un INTERTITRE de l'original
     (« 1- IL FAUT FAIRE SILENCE », « CONCLUSION »). Elle devient un
     h3 et non un paragraphe : c'est ce qui redonne au texte sa
     structure, que l'ancienne extraction avait aplatie ;
   - celle qui s'ouvre par un guillemet est une CITATION biblique. La
     classe cit la met en retrait ;
   - partout, REF repere les references de versets, « (Jn. 3:16) », et
     les enveloppe pour que la feuille de style les distingue.

   Les deux lecteurs du site, textes.html et traites.html, appellent
   cette seule fonction. Changer le rendu d'un texte se fait donc ici,
   a un seul endroit. */
/* Les noms de livres bibliques, du plus long au plus court : sans cet
   ordre « Ex » l'emporterait sur « Exode ». L'archive abrege (Jn. 3:16),
   le document du pasteur ecrit en toutes lettres (Exode 14:14) ; les
   deux formes doivent etre reconnues. */
const REF=/((?:[1-3]\s?)?(?:Thessaloniciens|Ecclésiastes|Lamentations|Corinthiens|Deutéronome|Philippiens|Apocalypse|Colossiens|Ephésiens|Lévitique|Proverbes|Cantique|Ezéchiel|Malachie|Matthieu|Philémon|Sophonie|Timothée|Zacharie|Galates|Habacuc|Habaquq|Hébreux|Jacques|Jérémie|Mathieu|Nombres|Néhémie|Psaumes|Romains|Abdias|Daniel|Esdras|Esther|Genèse|Michée|Pierre|Actes|Aggée|Esaïe|Exode|Jonas|Josué|Juges|Nahum|Amos|Jean|Joël|Jude|Marc|Matt|Osée|Phlp|Rois|Ruth|Tite|Act|Apo|Col|Cor|Dan|Ecc|Eph|Esd|Est|Gal|Héb|Jcq|Jon|Jos|Luc|Mch|Nbr|Phm|Php|Rom|Sam|Ths|Tim|Tit|Zch|Ab|Ac|Ag|Ap|Ch|Ct|Dn|Dt|Es|Ex|Ez|Gn|Ha|Hb|Jb|Jg|Jl|Jn|Jq|Jr|Lm|Lv|Mc|Mi|Ml|Mt|Na|Nb|Ne|Pi|Pr|Ps|Rt|So|Za)\.?\s?\d{1,3}\s?[:.]\s?\d{1,3}(?:\s?-\s?\d{1,3})?)/g;
function estCapitales(t){
  /* On enleve les accents avant de regarder : sans cela « PECHE » passe
     mais « PECHÉ » echoue, les lettres accentuees n'ayant pas de
     casse reconnue par isLowerCase sur certains navigateurs anciens. */
  const nu = t.normalize('NFD').replace(/[̀-ͯ]/g,'');
  const lettres = nu.replace(/[^A-Za-z]/g,'');
  return lettres.length > 0 && lettres === lettres.toUpperCase();
}
function rendrePara(p){
  const verset = function(t){
    return echapper(t).replace(REF,'<span class="vr" data-r="$1">$1</span>');
  };
  if(p.indexOf('# ')===0){
    const t = p.slice(2);
    /* Le numero d'une section : « 1- », mais aussi « I- », l'ancien
       site numerotant certains textes en chiffres romains. */
    const m = t.match(/^([IVX]{1,4}|\d{1,2})\s*-\s*([\s\S]+)$/);
    return m
      ? '<h3 class="st"><span class="no">'+m[1]+'</span><span>'+echapper(m[2])+'</span></h3>'
      : '<h3 class="st st-seul'+(/^(CONCLUSION|INTRODUCTION)/.test(t) ? ' st-fin' : '')+'">'+echapper(t)+'</h3>';
  }
  if(/^[«"“]/.test(p.trim())) return '<p class="cit">'+verset(p)+'</p>';
  if(estCapitales(p))                   return '<p class="note">'+verset(p)+'</p>';
  return '<p>'+verset(p)+'</p>';
}
/* --- ce qui est en ligne, et ce qui suit ---------------------------
   Les quinze livres et les soixante-douze traites existent tous : ce
   n'est pas leur ecriture qui s'echelonne, c'est leur mise en ligne.
   Le ministere ne veut pas d'un catalogue de titres qu'on ne peut pas
   ouvrir, donc seuls figurent sur le site les traites dont le texte
   nous est parvenu et les livres dont le fichier nous a ete remis.
   Ils portent le champ p : leur numero d'ordre de MISE EN LIGNE.

   Ce numero ne bouge jamais. Un traite publie plus tard prend le
   suivant et ne decale pas ceux d'avant, de sorte que « le traite
   n° 3 » designe toujours le meme texte, meme dans deux ans. C'est la
   raison d'etre de ce champ : numeroter 1, 2, 3 dans l'ordre de la
   liste du recueil aurait decale tout le monde a chaque parution.

   n reste le numero du recueil du ministere. Il ne s'affiche nulle
   part : il sert au ministere a retrouver un traite dans ses papiers.

   Pour publier un traite : lui donner le p suivant, et son txt. Pour
   publier un livre : lui donner le p suivant, et son pdf. Rien
   d'autre a toucher, les pages se mettent a jour seules.          */
/* txt et vieuxtxt. txt designe le texte que le ministere a valide :
   aujourd'hui le seul traite du document « MIGV SITE WEB », le n° 28.
   vieuxtxt designe un texte retrouve sur l'ancien site, en ligne de
   2016 a 2025, dont rien ne dit qu'il soit a jour. La comparaison du
   n° 28 a montre l'ecart : l'ancien site en donnait seize sections,
   le document du pasteur dix-sept, et le titre lui-meme differait.
   Ces textes-la restent ici parce qu'ils serviront le jour ou le
   ministere les aura relus, mais ils ne s'affichent pas.

   Pour mettre un traite en ligne : lui donner le p suivant, et un
   txt dont le contenu vient du ministere. */
const PAR_PARUTION    = (a,b) => a.p - b.p;
/* ================= L'IMAGE D'UN TRAITE ==============================

   Chaque traite PEUT porter une image de couverture. C'est un champ
   facultatif, « img », a cote de « t » et de « txt » :

     {n:28,p:1,t:"Le jeune et la priere par le silence",
      txt:'la-pri-re-par-le-silence',
      img:'images/traites/le-silence.jpg'},

   Le fichier se depose dans maquette/images/traites/. Rien d'autre
   n'est a toucher : la ligne de liste se met a afficher l'image a la
   place de son numero, partout ou vignetteTraite() est appelee.

   LE NOM EST « vignetteTraite » ET NON « vignette », ET C'EST UNE
   CORRECTION. Appelee « vignette », cette fonction ecrasait la
   declaration const vignette=vignetteVideo que videos.html et
   videos-toutes.html portent depuis le premier jour. Deux
   declarations du meme nom au premier niveau levent une
   SyntaxError, et une SyntaxError n'arrete pas une ligne : elle
   annule TOUT le script de la page. Les deux pages de videos
   n'affichaient donc plus rien du tout. Mesure du 14 decembre sur le
   site en ligne : zero video, zero theme, titre de la vedette vide.

   LA REGLE : LE CADRE EST PETIT, L'IMAGE N'EST JAMAIS ROGNEE.
   Le cadre fait 62 px de cote. Une image large y laisse deux bandes
   en haut et en bas, une image haute deux bandes sur les cotes, et
   on la voit toujours ENTIERE. C'est « object-fit: contain » qui s'en
   charge, dans la feuille de style de la page ; son contraire,
   « cover », remplirait le cadre en coupant les bords, ce que nous ne
   voulons pas. Le ministere peut donc deposer la photo qu'il veut,
   quelle que soit sa forme, sans avoir a la recadrer.
   =================================================================== */

/* Pas de loading="lazy" ici, et c'est delibere : une image differee
   n'est PAS chargee tant que sa ligne est hors de l'ecran, et le
   cadre reste vide jusqu'a ce qu'on fasse defiler. Sur des vignettes
   de 62 pixels, differer ne fait rien gagner et coute l'affichage.

   Rend la pastille de gauche d'une ligne : l'image si le traite en a
   une, son numero de parution sinon. Le numero est passe a part, car
   il differe selon la liste (parution pour les traites en ligne,
   rang pour ceux a venir). */
function vignetteTraite(t, numero){
  if(!t || !t.img) return '<span class="no">'+numero+'</span>';
  return '<span class="vg" data-no="'+echapper(String(numero))+'">'
       + '<img src="'+echapper(t.img)+'" alt="" width="1080" height="1350"></span>';
}

/* Un filet de securite : si le fichier manque ou a ete renomme, la
   ligne retombe sur son numero plutot que d'afficher l'icone d'image
   cassee. On traite les deux cas : l'image qui echouera tout a
   l'heure (onerror), et celle qui a DEJA echoue avant que ce code ne
   passe (complete sans naturalWidth). */
function vignettesSures(racine){
  var zone = racine || document;
  Array.prototype.forEach.call(zone.querySelectorAll('.vg img'), function(im){
    function retomber(){
      var cadre = im.parentNode;
      if(!cadre) return;
      var s = document.createElement('span');
      s.className = 'no';
      s.textContent = cadre.getAttribute('data-no') || '';
      cadre.parentNode.replaceChild(s, cadre);
    }
    im.addEventListener('error', retomber);
    if(im.complete && !im.naturalWidth) retomber();
  });
}

const TRAITES_PARUS   = TRAITES.filter(t => t.p).sort(PAR_PARUTION);
const LIVRES_PARUS    = LIVRES.filter(l => l.p).sort(PAR_PARUTION);
const TRAITES_A_VENIR = TRAITES.filter(t => !t.p);
const LIVRES_A_VENIR  = LIVRES.filter(l => !l.p);
