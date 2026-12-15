/* En-tête, pied de page et comportements partagés par tout le site MIGV */

/* OPTION A, decidee le 6 novembre 2026.
   Le pasteur a tranche le 3 octobre : les enseignements du ministere
   SONT ses traites et ses livres. "Enseignements" est donc le
   contenant, pas une rubrique a cote des deux autres. Traites et
   Livres quittent le menu principal et s'atteignent depuis la page
   Enseignements. Collections, qui existe maintenant, prend une place. */
const PAGES=[
  ['index.html','Accueil'],
  ['dimanche.html','Le dimanche'],
  ['enseignements.html','Enseignements'],
  ['collections.html','Collections'],
  ['videos.html','Vidéos'],
  ['actualites.html','Actualités'],
  ['contact.html','Contact']
];

/* Les huit assemblées du ministère.
   lat/lon : position réelle. cote/ly : place de l'étiquette sur la carte.
   AUCUN NOM DE PASTEUR, AUCUN TELEPHONE, AUCUNE RUE. Decision du
   ministere, 14 decembre 2026. Les champs pasteur et tel ont ete
   retires, ainsi que la ligne de la carte qui les affichait : ce
   n'etait pas une donnee en attente, c'est une donnee qui ne viendra
   pas. Le champ a garde « Adresse a preciser » pour les sept
   assemblees, lat et lon ne servent qu'a placer les reperes sur la
   carte, qui illustre et n'affirme rien. */
const ASSEMBLEES=[
  {n:'Abidjan',      r:'Siège du ministère', a:'21 BP 374 Abidjan 21', lat:5.32, lon:-4.03, cote:'d', ly:530, siege:true},
  {n:'Yamoussoukro', r:'District autonome',  a:'Adresse à préciser', lat:6.82, lon:-5.28, cote:'d', ly:400},
  {n:'Bouaké',       r:'Vallée du Bandama',  a:'Adresse à préciser', lat:7.69, lon:-5.03, cote:'d', ly:250},
  {n:'Vavoua',       r:'Haut-Sassandra',     a:'Adresse à préciser', lat:7.38, lon:-6.48, cote:'g', ly:180},
  {n:'Bazra-Nattis', r:'Haut-Sassandra',     a:'Adresse à préciser', lat:7.28, lon:-6.63, cote:'g', ly:295},
  {n:'Senoufla',     r:'Marahoué',           a:'Adresse à préciser', lat:7.00, lon:-6.00, cote:'g', ly:410},
  {n:'Danané',       r:'Tonkpi',             a:'Adresse à préciser', lat:7.26, lon:-8.16, cote:'g', ly:520},
  {n:'Zouan-Hounien',r:'Tonkpi',             a:'Adresse à préciser', lat:6.90, lon:-8.20, cote:'g', ly:625}
];

/* Contour officiel de la Cote d'Ivoire (geoBoundaries ADM0, simplifie a 209 points),
   en [longitude, latitude]. */
const CONTOUR=[
 [-7.990,10.162],[-8.174,9.942],[-8.124,9.845],[-8.158,9.531],[-8.054,9.389],[-7.865,9.410],
 [-7.930,9.184],[-7.747,9.076],[-7.932,8.997],[-7.969,8.813],[-7.804,8.749],[-7.697,8.625],
 [-7.662,8.375],[-7.771,8.387],[-7.824,8.478],[-7.899,8.426],[-7.971,8.497],[-8.200,8.492],
 [-8.254,8.447],[-8.266,8.246],[-8.086,8.162],[-8.003,8.184],[-8.021,8.103],[-7.963,8.015],
 [-8.069,8.029],[-8.129,7.883],[-8.098,7.792],[-8.229,7.544],[-8.415,7.613],[-8.485,7.558],
 [-8.426,7.502],[-8.287,6.994],[-8.352,6.755],[-8.619,6.493],[-8.497,6.431],[-8.468,6.487],
 [-8.418,6.451],[-8.412,6.340],[-8.353,6.361],[-8.171,6.274],[-7.914,6.272],[-7.847,6.197],
 [-7.862,6.081],[-7.810,6.071],[-7.787,5.958],[-7.717,5.901],[-7.680,5.941],[-7.494,5.806],
 [-7.479,5.860],[-7.447,5.846],[-7.384,5.569],[-7.450,5.423],[-7.390,5.317],[-7.419,5.260],
 [-7.476,5.264],[-7.489,5.141],[-7.576,5.072],[-7.550,4.914],[-7.606,4.897],[-7.606,4.816],
 [-7.574,4.375],[-7.457,4.344],[-6.903,4.662],[-6.627,4.725],[-5.851,5.030],[-5.551,5.115],
 [-5.002,5.129],[-5.033,5.183],[-5.228,5.204],[-5.187,5.164],[-5.283,5.177],[-5.338,5.142],
 [-5.269,5.129],[-5.358,5.124],[-5.414,5.170],[-5.359,5.129],[-5.297,5.190],[-5.338,5.198],
 [-5.322,5.230],[-5.112,5.183],[-5.010,5.216],[-4.982,5.136],[-4.893,5.129],[-3.996,5.232],
 [-4.060,5.283],[-4.184,5.280],[-4.783,5.170],[-4.804,5.204],[-4.673,5.314],[-4.667,5.252],
 [-4.714,5.252],[-4.680,5.232],[-4.557,5.267],[-4.564,5.300],[-4.454,5.259],[-4.464,5.298],
 [-4.351,5.273],[-4.275,5.312],[-3.989,5.269],[-3.941,5.293],[-4.009,5.314],[-3.900,5.348],
 [-3.744,5.274],[-3.817,5.365],[-3.767,5.372],[-3.729,5.267],[-3.933,5.287],[-3.987,5.244],
 [-3.756,5.190],[-3.721,5.239],[-3.718,5.189],[-3.378,5.123],[-3.276,5.149],[-3.321,5.194],
 [-3.241,5.232],[-3.289,5.252],[-3.262,5.341],[-3.163,5.369],[-3.128,5.325],[-3.205,5.219],
 [-3.139,5.142],[-2.978,5.115],[-2.947,5.177],[-2.804,5.148],[-2.757,5.180],[-2.790,5.347],
 [-2.730,5.373],[-2.786,5.595],[-2.877,5.637],[-2.946,5.608],[-2.965,5.710],[-3.030,5.704],
 [-3.023,5.855],[-3.184,6.264],[-3.263,6.617],[-3.210,6.716],[-3.225,6.849],[-2.973,7.215],
 [-2.942,7.577],[-2.791,7.943],[-2.611,8.040],[-2.611,8.165],[-2.506,8.209],[-2.619,8.924],
 [-2.661,9.015],[-2.775,9.055],[-2.661,9.254],[-2.715,9.311],[-2.672,9.374],[-2.689,9.489],
 [-2.764,9.392],[-2.810,9.411],[-2.990,9.708],[-3.095,9.734],[-3.215,9.916],[-3.302,9.841],
 [-3.317,9.901],[-3.755,9.936],[-4.054,9.798],[-4.150,9.818],[-4.284,9.732],[-4.316,9.617],
 [-4.365,9.624],[-4.371,9.583],[-4.409,9.648],[-4.502,9.655],[-4.510,9.745],[-4.552,9.696],
 [-4.604,9.727],[-4.681,9.682],[-4.796,9.754],[-4.798,9.843],[-4.966,9.901],[-4.963,10.040],
 [-5.070,10.110],[-5.039,10.134],[-5.084,10.227],[-5.117,10.208],[-5.136,10.304],[-5.403,10.301],
 [-5.594,10.454],[-5.878,10.376],[-5.905,10.275],[-5.963,10.283],[-6.016,10.190],[-6.240,10.252],
 [-6.181,10.420],[-6.190,10.491],[-6.261,10.514],[-6.204,10.630],[-6.256,10.726],[-6.427,10.686],
 [-6.399,10.592],[-6.446,10.552],[-6.669,10.654],[-6.669,10.361],[-6.961,10.345],[-6.997,10.253],
 [-6.959,10.186],[-7.016,10.141],[-7.106,10.207],[-7.363,10.252],[-7.372,10.345],[-7.444,10.334],
 [-7.501,10.459],[-7.556,10.417],[-7.664,10.437],[-7.829,10.212],[-7.971,10.155]
];

/* Carte des assemblées. Les villes sont dispersées à leurs vraies coordonnées ;
   la flèche n'apparaît qu'au clic. */
function carteCI(hote){
  const VB_W=1240;
  const LON=[-8.72,-2.41], LAT=[4.26,10.82];
  const dLon=LON[1]-LON[0], dLat=LAT[1]-LAT[0];
  const kmLon=dLon*110.6*Math.cos(7.5*Math.PI/180), kmLat=dLat*110.6;

  /* LA TAILLE DU PAYS DEPEND DE LA LARGEUR DE L'ECRAN, ET VOICI
     POURQUOI. Le dessin fait toujours 1240 unites de large. Ce que
     le pays n'occupe pas, ce sont les deux marges ou s'ecrivent le
     nom de la ville et sa region.

     Sur ordinateur le pays mesure 596 de haut et laisse 296 unites
     de chaque cote : largement assez, puisque le dessin y est
     reduit de 11 pour cent seulement.

     Sur telephone le meme dessin est reduit au quart. Pour que la
     region reste lisible il lui faut environ 30 unites de corps, et
     « Vallee du Bandama » en reclame alors pres de 370. Les 296
     disponibles ne suffisaient pas : c'est la raison pour laquelle
     la region avait d'abord disparu.

     On retrecit donc le pays sur telephone, de 596 a 430 de haut.
     Les marges passent de 296 a 375 unites, et la region tient. Le
     pays y perd : d'environ 142 px de large il descend vers 102. Le
     CSS grossit ses points en consequence.

     Il faut redessiner, et non pas seulement recadrer : la position
     des etiquettes et le trace des fleches dependent tous deux de
     la taille du pays. */
  const petit = matchMedia('(max-width:820px)');

  function dessiner(){
    const MH = petit.matches ? 430 : 596;
    const MW = MH*(kmLon/kmLat);

    /* LE DESSIN EST PLUS HAUT SUR TELEPHONE, ET C'EST LA CLEF.
       Les huit etiquettes sont posees a des hauteurs fixes, espacees
       de 115 unites. Cela suffit a des lignes de 23 et 13 unites,
       pas a celles de 48 et 32 qu'il faut sur telephone pour rester
       lisibles : mesure faite, deux etiquettes voisines s'y
       chevauchaient de pres de 4 px.

       On ne peut pas reprendre cette hauteur au pays, deja reduit.
       Mais sur un telephone la hauteur ne coute rien : on l'allonge.
       Le dessin passe de 700 a 960 unites de haut et les etiquettes
       s'ecartent dans la meme proportion. 900 suffisait deja a
       supprimer tout chevauchement, mais laissait le couple le plus
       serre, Danane et Zouan-Hounien, a 3,7 px l'un de l'autre :
       ces deux villes sont posees 105 unites l'une sous l'autre et
       non 115 comme les autres. 960 les porte a environ 6 px.

       Le pays est alors recentre sur le milieu des etiquettes, comme
       il l'est sur ordinateur. */
    const VB_H = petit.matches ? 960 : 700;
    const KY = VB_H/700;
    const MX = (VB_W-MW)/2;
    const MY = petit.matches ? 402.5*KY - MH/2 : 42;
    const px=lon=>MX+((lon-LON[0])/dLon)*MW;
    const py=lat=>MY+((LAT[1]-lat)/dLat)*MH;
    /* L'ecart entre la cote et l'etiquette : 40 unites sur
       ordinateur, 30 sur telephone. Dix unites de moins de chaque
       cote, ce sont dix unites de plus pour ecrire la region. */
    const ECART = petit.matches ? 30 : 40;
    const GAUCHE=MX-ECART, DROITE=MX+MW+ECART;
    /* L'ECART ENTRE LE NOM ET SA REGION, ET POURQUOI IL EST SI
       DIFFERENT D'UNE LARGEUR A L'AUTRE.

       Ce ne sont pas les memes corps de part et d'autre de 820 px :
       23 et 13 unites sur ordinateur, 48 et 32 sur telephone, parce
       que le dessin y est quatre fois plus reduit. Garder le meme
       ecart de 27 unites revenait donc a serrer deux lignes presque
       deux fois plus hautes dans le meme intervalle.

       Mesure faite au navigateur, entre le bas reel des lettres du
       nom et le haut reel de celles de la region :
         ordinateur, 27 unites  ->  + 7,0 px, soit un tiers de la
                                    hauteur du nom ;
         telephone,  36 unites  ->  - 2,0 px, c'est-a-dire que les
                                    deux lignes se CHEVAUCHAIENT.

       64 unites retablissent sur telephone la meme proportion que
       sur ordinateur : un tiers de la hauteur du nom. */
    const DY = petit.matches ? 64 : 27, DY2 = petit.matches ? 104 : 49;

    const trace='M'+CONTOUR.map(p=>px(p[0]).toFixed(1)+' '+py(p[1]).toFixed(1)).join(' L')+' Z';
    let pts='',labs='',fls='';

    ASSEMBLEES.forEach((v,i)=>{
      const x=px(v.lon), y=py(v.lat), ly=v.ly*KY;
      pts+=`<g class="g-ville" data-i="${i}">
          <circle class="halo" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="18"/>
          <circle class="pt${v.siege?' siege':''}" cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="${v.siege?12:9}"/>
        </g>`;
      const dr=v.cote==='d', lx=dr?DROITE:GAUCHE, anc=dr?'start':'end';
      labs+=`<g class="lab" data-i="${i}">
          <rect class="zone" x="${dr?lx-10:lx-270}" y="${(ly-32*KY).toFixed(1)}" width="280" height="${(84*KY).toFixed(1)}"/>
          <text class="nom" x="${lx}" y="${ly.toFixed(1)}" text-anchor="${anc}">${v.n}</text>
          <text class="reg" x="${lx}" y="${(ly+DY).toFixed(1)}" text-anchor="${anc}">${v.r}</text>
        </g>`;
      const dep=dr?lx-ECART*0.45:lx+ECART*0.45, dx=x-(dr?14:-14),
            cx=(dep+dx)/2, cy=ly-52*KY;
      fls+=`<path class="fleche" data-i="${i}" marker-end="url(#fl-${hote.id})"
          d="M${dep} ${(ly-9).toFixed(1)} Q${cx.toFixed(1)} ${cy.toFixed(1)} ${dx.toFixed(1)} ${y.toFixed(1)}"/>`;
    });

    hote.innerHTML=`<svg viewBox="0 0 ${VB_W} ${VB_H}" class="carte-ci" role="img"
        aria-label="Carte de la Côte d'Ivoire situant les huit assemblées du ministère">
      <defs><marker id="fl-${hote.id}" markerWidth="10" markerHeight="10" refX="9" refY="5" orient="auto">
        <path d="M0 0 L10 5 L0 10 z" fill="var(--accent)"/></marker></defs>
      <path class="pays" d="${trace}"/>
      <g class="g-fl">${fls}</g>${pts}${labs}
    </svg>`;

    hote.querySelectorAll('.fleche').forEach(f=>f.style.setProperty('--len',f.getTotalLength()));
    brancher();
  }

  /* Les ecouteurs sont reposes a chaque dessin : innerHTML remplace
     les elements, donc ceux d'avant n'existent plus. */
  function brancher(){
    let actif=null;
    const eteindre=()=>{actif=null;
      hote.querySelectorAll('.fleche.on,.lab.actif,.g-ville.actif,.halo.on')
        .forEach(e=>e.classList.remove('on','actif'))};
    const choisir=i=>{
      if(actif===i){eteindre();return}
      eteindre(); actif=i;
      hote.querySelector(`.fleche[data-i="${i}"]`).classList.add('on');
      hote.querySelector(`.lab[data-i="${i}"]`).classList.add('actif');
      const g=hote.querySelector(`.g-ville[data-i="${i}"]`);
      g.classList.add('actif'); g.querySelector('.halo').classList.add('on');
    };
    hote.querySelectorAll('.lab,.g-ville').forEach(el=>
      el.addEventListener('click',e=>{e.stopPropagation();choisir(+el.dataset.i)}));
    hote.querySelector('svg').addEventListener('click',eteindre);
  }

  dessiner();
  petit.addEventListener('change', dessiner);
}

function entete(actif){
  const liens=PAGES.map(([h,t])=>`<a href="${h}"${h===actif?' class="ici"':''}>${t}</a>`).join('');
  return `<div class="bar">
    <a class="logo" href="index.html">
      <img src="images/logo.png" alt="" width="130" height="156">
      <b>MIGV<span>Ministère International Grâce &amp; Vérité</span></b>
    </a>
    <button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span></button>
    <nav id="nav">${liens}</nav>
  </div>`;
}

function pied(){
  return `<div class="wrap">
    <div class="sigle">
      <span class="mig">MIGV</span>
      <span class="def">Ministère International Grâce &amp; Vérité</span>
    </div>
    <div class="pcol">
      <div><h5>Le siège</h5><p>21 BP 374 Abidjan 21<br>Abidjan, Côte d'Ivoire</p></div>
      <div><h5>Écrire</h5><a href="contact.html">contact@migv.ci</a><a href="contact.html">Nos huit assemblées</a></div>
      <div><h5>Lire</h5><a href="enseignements.html">Enseignements</a><a href="traites.html">Traités</a><a href="livres.html">Livres</a><a href="dimanche.html">Le dimanche</a></div>
      <div><h5>Regarder</h5><a href="videos.html">Les vidéos</a><a href="actualites.html">Actualités</a><a href="#">Facebook</a><a href="#">YouTube</a><a href="#">TikTok</a></div>
    </div>
    <div class="pfin"><span>Jusqu'aux extrémités de la terre</span><span>MIGV 2026</span></div>
  </div>`;
}

/* ================= LA GAMME =================
   Chaque page declare son point de depart dans la feuille de style :
       :root{--depart:3}
   teinte(n) rend la couleur du n-ieme element d'une serie, en tournant
   sur les cinq teintes. Une serie de cinq montre donc les cinq couleurs,
   et jamais deux fois la meme de suite. */
const GAMME=['var(--t1)','var(--t2)','var(--t3)','var(--t4)','var(--t5)'];
let _depart=null;
function depart(){
  if(_depart===null){
    const v=parseInt(getComputedStyle(document.documentElement).getPropertyValue('--depart'),10);
    _depart=(isNaN(v)?1:v)-1;
  }
  return _depart;
}
function teinte(n){ return GAMME[(depart()+n)%GAMME.length]; }

/* ================= ANIMATIONS DE TEXTE =================
   decouper() enveloppe chaque mot d'un .mot sans toucher aux balises
   qui se trouvent a l'interieur : un <em> ou un <b> reste intact. */
function decouper(el){
  let i=0;
  (function marche(n){
    [].slice.call(n.childNodes).forEach(function(c){
      if(c.nodeType===3){
        if(!c.textContent.trim())return;
        const frag=document.createDocumentFragment();
        c.textContent.split(/(\s+)/).forEach(function(t){
          if(!t)return;
          if(/^\s+$/.test(t)){frag.appendChild(document.createTextNode(t));return}
          const m=document.createElement('span');
          m.className='mot'; m.textContent=t;
          m.style.transitionDelay=(i++*0.075).toFixed(3)+'s';
          frag.appendChild(m);
        });
        n.replaceChild(frag,c);
      } else if(c.nodeType===1){ marche(c) }
    });
  })(el);
}

function preparerTextes(){
  document.querySelectorAll('.mots:not([data-prete])').forEach(function(el){
    el.dataset.prete='1'; decouper(el);
  });
  document.querySelectorAll('.monte:not([data-prete])').forEach(function(el){
    el.dataset.prete='1';
    const d=document.createElement('span'); d.className='dedans';
    while(el.firstChild)d.appendChild(el.firstChild);
    el.appendChild(d);
  });
}

/* e. compteur : monte de zero jusqu'a la valeur, puis s'arrete net */
function compter(el){
  const fin=parseFloat(el.dataset.fin||el.textContent)||0;
  let t0=null;
  const pas=function(t){
    if(t0===null)t0=t;
    const k=Math.min(1,(t-t0)/1100);
    el.textContent=Math.round(fin*(1-Math.pow(1-k,3)));
    if(k<1)requestAnimationFrame(pas); else el.textContent=fin;
  };
  requestAnimationFrame(pas);
  setTimeout(function(){el.textContent=fin},1700);   // filet : si rAF ne tourne pas
}

const ANIMES='.mots,.monte,.surligne,.filet,.compteur';
function allumer(el){
  if(el.classList.contains('vu'))return;
  el.classList.add('vu');
  if(el.classList.contains('compteur'))compter(el);
}

const MOIS=['Janvier','Février','Mars','Avril','Mai','Juin','Juillet','Août','Septembre','Octobre','Novembre','Décembre'];

/* Les prédications publiées. Une entrée par dimanche. */
const PRED={
 '2026-08-02':{
   titre:"Melchisédek, la dîme et la soumission à l'autorité que Dieu établit",
   orateur:"Pasteur Théodore Nettaud GUEU",
   cit:"« C'est lui qui change les temps et les circonstances, qui renverse et qui établit les rois. »",
   ref:"Daniel 2:21",
   img:"images/dim-2026-08-02.webp",
   chapo:"En partant de la campagne de Kedorlaomer et de la rencontre d'Abraham avec Melchisédek, le pasteur montre comment Dieu gouverne les temps, ce qu'implique la consécration totale, et pourquoi le croyant se soumet aux autorités établies.",
   points:[
     {t:"Dieu change les temps",
      x:"Kedorlaomer semblait invincible et inarrêtable, car c'était son temps. Mais Dieu seul élève et abaisse les rois, en son temps.",
      r:"Daniel 2:21"},
     {t:"Ne pas toucher à ce qui est à Dieu",
      x:"Kedorlaomer a tout pillé sans conséquence, jusqu'à toucher à Lot, lié à Abraham. C'est cet acte-là qui a causé sa chute, car on ne touche pas à ce qui appartient à Dieu.",
      r:"Genèse 14:11-16"},
     {t:"La consécration totale",
      x:"Abraham donne la dîme de tout à Melchisédek et refuse tout bien du roi de Sodome, montrant qu'il faut se consacrer entièrement à Dieu, sans réserve.",
      r:"Genèse 14:18-24"},
     {t:"Melchisédek annonce Christ",
      x:"Melchisédek, roi de justice et de paix, sacrificateur sans commencement ni fin, préfigure Jésus-Christ, seul vrai Roi de justice et sacrificateur éternel.",
      r:"Hébreux 7:1-3"},
     {t:"Se soumettre aux autorités que Dieu a établies",
      x:"Puisque Dieu contrôle les temps et les circonstances des nations, le croyant doit se soumettre aux autorités établies et servir loyalement là où il est placé.",
      r:"Romains 13:1"}
   ],
   min:5}
,
 '2026-08-16':{
   titre:"Le bon combat de la foi contre les puissances spirituelles",
   orateur:"Pasteur Théodore Nettaud GUEU",
   cit:"« Nous n'avons pas à lutter contre la chair et le sang, mais contre les dominations, contre les autorités, contre les princes de ce monde de ténèbres. »",
   ref:"Éphésiens 6:12",
   img:"images/dim-2026-08-16.webp",
   chapo:"Le combat du croyant ne se livre pas sur le terrain des hommes. Le pasteur montre contre qui il se livre réellement, ce que la croix a déjà réglé, et l'autorité que le croyant a reçue pour délivrer les autres.",
   points:[
     {t:"Une guerre spirituelle, pas humaine",
      x:"Le combat du croyant n'est pas contre des hommes, mais contre des puissances spirituelles organisées en hiérarchie, comme l'illustre la résistance du « prince de Perse » à un ange pendant vingt et un jours.",
      r:"Éphésiens 6:12 ; Daniel 10:13"},
     {t:"La croix, piège tendu à Satan",
      x:"Christ s'est fait homme pour déjouer la stratégie de Satan. Il a porté nos péchés, il est mort puis ressuscité, dépouillant publiquement les puissances des ténèbres.",
      r:"Colossiens 2:15"},
     {t:"Une autorité donnée au croyant, pas aux anges",
      x:"En Christ, le croyant reçoit une position de prêtre et de roi dans l'armée céleste, une autorité que les anges eux-mêmes n'ont pas reçue.",
      r:"Apocalypse 1:6"},
     {t:"Le croyant hors de portée du malin",
      x:"Celui qui est né de Dieu est délivré du pouvoir des ténèbres, et le malin ne peut le toucher.",
      r:"Colossiens 1:13 ; 1 Jean 5:18"},
     {t:"Envoyé pour libérer les autres",
      x:"Avec toute l'autorité reçue de Christ, le croyant a pour mission d'ouvrir les yeux des hommes, pour qu'ils passent des ténèbres à la lumière.",
      r:"Matthieu 28:18-20 ; Actes 26:17-18"}
   ],
   min:5}
};

/* La cle du dimanche publie le plus recent. L'accueil s'en sert pour
   afficher toujours la derniere affiche, sans qu'on touche au code. */
function dernierDimanche(){
  const cles=Object.keys(PRED).sort();
  return cles[cles.length-1];
}


/* ================= LE PIED DE PAGE REFONDU =================
   IL ETAIT ECRIT A DIX ENDROITS, EN TROIS VERSIONS QUI AVAIENT
   DIVERGE. Cinq pages le recevaient de refonte.js ; les neuf autres
   le portaient en clair dans leur HTML. Et sur ces neuf, index.html
   n'avait pas tout a fait le meme que les huit autres.

   Resultat : corriger le pied demandait dix modifications, et il a
   suffi d'en oublier une pour que les versions s'ecartent. C'est ce
   qui s'est passe trois fois : les icones, la mention de droits, et
   le message du formulaire.

   Il est desormais ici, dans commun.js, que LES QUATORZE PAGES
   chargent deja. Un seul endroit, donc plus de derive possible.

   CE QUI A ETE RETENU DE CHAQUE VERSION, ET POURQUOI :
   - LES ICONES viennent d'index.html. Les neuf autres pages et
     refonte.js portaient un TikTok deforme et un microphone ; sur
     index.html le TikTok est correct et le dernier cercle est la
     marque Spotify, qui correspond au canal annonce sur la page
     Contact. C'est une correction, pas une preference.
   - LA MENTION DE DROITS garde « Tous droits reserves », que treize
     pages sur quatorze affichaient. Seule index.html ne l'avait pas.
   - LE MESSAGE DU FORMULAIRE garde la formulation precise des neuf
     pages, et non le « sera relie des la mise en ligne » de
     refonte.js, qui promet une date que personne ne tient.

   Les deux colonnes de liens portent chacune un titre. Sur un grand
   ecran elles se lisaient d'elles-memes ; sur un telephone elles
   s'empilent, et le pied devenait douze liens d'affilee sans la
   moindre articulation. Les titres sont ecrits ici plutot qu'en CSS
   parce qu'ils disent quelque chose, et qu'ils servent aussi a la
   lecture vocale.

   CINQ LIENS ET CINQ depuis le 15 decembre 2026. Il y en avait six
   a droite, et les deux derniers ouvraient LA MEME page : « Nos
   assemblees » et « Nous ecrire » menaient tous deux a contact.html.
   Ce doublon faisait onze liens, donc un nombre impair, donc une
   colonne plus courte que l'autre d'une ligne : l'escalier qu'on
   voyait en bas du pied.

   « Nous ecrire » est parti, et rien n'est devenu inaccessible :
   « Contact » figure dans le menu principal, en haut de chaque page.
   Les deux colonnes se terminent maintenant sur la meme ligne. « Le dimanche » dit QUAND l'assemblee se reunit, ce qui
   n'est ni a lire ni a voir ; il se tient a cote de « Nos
   assemblees », qui dit OU.                                      */
const PIED_COLONNES = [
  ['\u00c0 lire et \u00e0 voir',
   [['enseignements.html','Enseignements'],
   ['traites.html','Trait\u00e9s'],
   ['livres.html','Livres'],
   ['collections.html','Collections'],
   ['videos.html','Les vid\u00e9os']]],
  ['Le minist\u00e8re',
   [['actualites.html','Actualit\u00e9s'],
   ['histoire.html','Notre histoire'],
   ['biographie.html','Le fondateur'],
   ['dimanche.html','Le dimanche'],
   ['contact.html','Nos assembl\u00e9es']]]
];

/* Un trace SVG par reseau, sans fichier a telecharger ni police
   d'icones. Les liens sont encore des diese : le ministere n'a pas
   transmis les adresses. */
const PIED_RESEAUX = [
  ['YouTube',  '<path d="M3 7.5a3 3 0 0 1 3-3h12a3 3 0 0 1 3 3v9a3 3 0 0 1-3 3H6a3 3 0 0 1-3-3Z"/><path d="M10 9.2 15 12l-5 2.8Z"/>'],
  ['Facebook', '<path d="M14.5 21v-8h2.7l.5-3h-3.2V8.2c0-.9.3-1.5 1.6-1.5h1.7V4a22 22 0 0 0-2.5-.1c-2.5 0-4.2 1.5-4.2 4.3V10H8v3h3.1v8Z"/>'],
  ['Instagram','<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.1" cy="6.9" r=".9" fill="currentColor" stroke="none"/>'],
  ['WhatsApp', '<path d="M12 3.5a8.5 8.5 0 0 0-7.3 12.8L3.5 20.5l4.4-1.1A8.5 8.5 0 1 0 12 3.5Z"/><path d="M9 9.4c.3-.7.6-.7.9-.7.3 0 .6.1.8.6l.5 1.2-.7.8c.5 1 1.3 1.8 2.3 2.3l.8-.7 1.2.5c.5.2.6.5.6.8 0 .3 0 .6-.7.9-.8.3-2 .2-3.5-.8a7 7 0 0 1-2.4-2.5c-.8-1.4-.9-2.1-.6-2.4Z"/>'],
  ['TikTok',   '<path d="M10.5 21a4.2 4.2 0 1 1 4.2-4.2V3.2c.3 2.3 2 4 4.3 4.2"/>'],
  ['Podcast',  '<circle cx="12" cy="12" r="8.5"/><path d="M7.6 9.6q4.4-1.2 8.8.9M8.1 13q3.6-1 7.1.8M8.7 16q2.7-.8 5.3.6"/>']
];

function piedRefonte(){
  const cols = PIED_COLONNES.map(function(c){
    return '<div><h4>' + c[0] + '</h4>' + c[1].map(function(l){
      return '<a href="' + l[0] + '">' + l[1] + '</a>';
    }).join('') + '</div>';
  }).join('');

  const res = PIED_RESEAUX.map(function(r){
    return '<li><a href="#" aria-label="' + r[0] + '" title="' + r[0] + '">'
         + '<svg viewBox="0 0 24 24" aria-hidden="true">' + r[1] + '</svg></a></li>';
  }).join('');

  return '<div class="wrap">'
    + '<div class="appel">'
    +   '<p>Tout ce que le minist\u00e8re publie est en acc\u00e8s libre, et le restera.</p>'
    + '</div>'
    + '<div class="corps">'
    +   '<div class="colonnes">' + cols + '</div>'
    +   '<div class="lettre">'
    +     '<form id="lettre-form">'
    +       '<input id="courriel" type="email" placeholder="Adresse e-mail" required '
    +              'aria-label="Votre adresse e-mail">'
    +       '<button type="submit">Abonnez-vous</button>'
    +     '</form>'
    +     '<p class="note" id="note"></p>'
    +   '</div>'
    + '</div>'
    + '<div class="bas">'
    +   '<ul class="reseaux">' + res + '</ul>'
    +   '<p class="droits">&copy; 2026 Minist\u00e8re International Gr\u00e2ce et V\u00e9rit\u00e9. '
    +   'Tous droits r\u00e9serv\u00e9s.</p>'
    + '</div>'
    + '</div>';
}

(function(){
  const actif=(location.pathname.split('/').pop()||'index.html');
  const e=document.querySelector('#entete'), p=document.querySelector('#pied');
  if(e)e.innerHTML=entete(actif);
  if(p)p.innerHTML=pied();

  /* Le pied refondu. refonte.js l'ecrivait pour cinq pages ; il
     est ecrit ici pour les quatorze. Le formulaire est branche
     juste apres, car il n'existe qu'une fois le pied pose.
     L'ancien pied ci-dessus (#pied) sert aux prototypes, qui ne
     portent pas de .pied-neuf : les deux cohabitent sans se
     marcher dessus. */
  const pn=document.querySelector('.pied-neuf');
  if(pn){
    pn.innerHTML=piedRefonte();
    const f=document.getElementById('lettre-form');
    if(f)f.addEventListener('submit',function(ev){
      ev.preventDefault();
      document.getElementById('note').textContent =
        "Merci. Le formulaire n'est pas encore reli\u00e9 : il le sera quand "
        + "le minist\u00e8re aura choisi son service d'envoi.";
    });
  }

  const burger=document.querySelector('#burger'), nav=document.querySelector('#nav');
  if(burger&&nav)burger.onclick=()=>{
    /* aria-expanded doit suivre l'etat reel du menu : sans lui, un
       lecteur d'ecran annonce « Menu, bouton » sans jamais dire si
       le menu est ouvert ou ferme. aria-controls le relie au <nav>
       qu'il commande. */
    const ouvert = nav.classList.toggle('ouvert');
    burger.setAttribute('aria-expanded', ouvert ? 'true' : 'false');
  };
  if(e&&!e.classList.contains('clair'))e.classList.add('pose');

  const io=new IntersectionObserver(es=>{
    es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('on');io.unobserve(x.target)}});
  },{threshold:.08});
  function reveler(){
    document.querySelectorAll('.rv:not(.on)').forEach(el=>{
      io.observe(el);
      if(el.getBoundingClientRect().top<innerHeight*0.94)el.classList.add('on');
    });
  }
  /* animations de texte : meme principe, une seule fois par bloc */
  preparerTextes();
  const ioa=new IntersectionObserver(es=>{
    es.forEach(x=>{if(x.isIntersecting){allumer(x.target);ioa.unobserve(x.target)}});
  },{threshold:.2});
  function animer(){
    document.querySelectorAll(ANIMES).forEach(el=>{
      if(el.classList.contains('vu'))return;
      ioa.observe(el);
      if(el.getBoundingClientRect().top<innerHeight*0.92)allumer(el);
    });
  }

  addEventListener('scroll',()=>{reveler();animer()},{passive:true});
  addEventListener('resize',()=>{reveler();animer()},{passive:true});
  reveler(); animer();

  /* Filet de securite. Il ne force que ce qui est deja a l'ecran, sinon
     l'effet au defilement serait annule des la troisieme seconde.
     Une veille repasse toutes les 1,5 s pendant une minute, au cas ou
     l'observateur ou les evenements de defilement ne repondraient pas.
     Passe ce delai, tout est affiche : rien ne peut rester invisible. */
  let tours=0;
  const veille=setInterval(()=>{
    reveler(); animer();
    if(++tours>40){
      clearInterval(veille);
      document.querySelectorAll('.rv:not(.on)').forEach(el=>el.classList.add('on'));
      document.querySelectorAll(ANIMES).forEach(allumer);
    }
  },1500);

  /* rendu par une page apres coup : themes charges, liste refiltree, etc. */
  window.rafraichirAnimations=function(){preparerTextes();animer()};
})();
