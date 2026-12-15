/* RENOMME LE 15 DECEMBRE 2026, et ce n'etait pas cosmetique.

   Ce fichier s'appelait _donnees.js. Or le .gitignore exclut tout ce
   qui commence par un souligne (regle « _* »), parce que ce prefixe
   designe les brouillons. Ce fichier n'est pas un brouillon : il est
   INDISPENSABLE a la construction, puisque prerendu.py l'appelle. Il
   n'etait donc pas dans le depot, et sur un clone neuf « python
   batir.py » ne pouvait pas fonctionner.

   Extrait les donnees du site en JSON, pour que batir.py lise
   EXACTEMENT ce que le navigateur lit. Pas de second analyseur en
   Python : la source est le fichier lui-meme, evalue par un vrai
   moteur JavaScript. C'est ce qui supprime tout risque d'ecart.

   DEUX PIEGES PAYES ICI, ET QUI VALENT D'ETRE DITS.

   1. Un « const » declare au premier niveau n'est PAS une propriete
      de l'objet global : il vit dans la portee lexicale de son
      script. Deux evaluations separees ne se voient donc pas. Les
      fichiers sont colles bout a bout avec l'extraction.

   2. Envelopper un fichier dans try{...} ne protege rien du tout :
      les accolades creent une PORTEE DE BLOC, et tous ses const
      deviennent invisibles au-dehors. C'est exactement ce qui faisait
      renvoyer un objet vide. Il n'y a donc aucun try : le bac a sable
      porte assez de faux DOM pour que rien ne leve. */
const fs = require('fs'), vm = require('vm');
const NOMS = ['SUJETS','LIVRES','TRAITES','VIDS','LIVRES_PARUS',
              'LIVRES_A_VENIR','TRAITES_PARUS','TRAITES_A_VENIR',
              'PRED','ASSEMBLEES','MOT_ATTENTE','MOIS','PAGES',
              'DATA_VALIDES'];
/* textes-valides.js est lu lui aussi : il porte le texte integral des
   traites publies, et convertir-en-base.py en a besoin pour ecrire la
   fiche complete d'un enseignement. prerendu.py, lui, ignore
   simplement la cle qu'il n'utilise pas. */
const src = ['ressources.js','commun.js','textes-valides.js']
  .map(f => fs.readFileSync(f,'utf8')).join('\n;\n')
  + '\n;(function(){const o={};' + NOMS.map(n =>
      `try{ if(typeof ${n}!=='undefined') o[${JSON.stringify(n)}]=${n} }catch(e){}`
    ).join('') + 'return JSON.stringify(o)})()';

const faux = () => ({style:{setProperty(){}}, classList:{add(){},remove(){},toggle(){}},
  addEventListener(){}, querySelectorAll:()=>[], querySelector:()=>null,
  setAttribute(){}, getAttribute:()=>null, appendChild(){}, remove(){},
  get innerHTML(){return ''}, set innerHTML(v){}, textContent:'', dataset:{}});
const bac = {
  document:{getElementById:()=>null, querySelector:()=>null,
            querySelectorAll:()=>[], createElement:faux, addEventListener(){},
            documentElement:faux(), body:faux(), head:faux()},
  window:{addEventListener(){}, matchMedia:()=>({matches:false,addEventListener(){}}),
          innerWidth:1280, innerHeight:800, scrollY:0, getComputedStyle:()=>({})},
  location:{search:'', pathname:'/', href:''}, navigator:{userAgent:''},
  console, setTimeout:()=>0, clearTimeout(){}, requestAnimationFrame:()=>0,
  IntersectionObserver:class{observe(){}disconnect(){}},
  ResizeObserver:class{observe(){}disconnect(){}}, Date, Math, JSON,
};
bac.globalThis = bac; bac.self = bac;

/* TOUT CE QUI MANQUE DEVIENT UNE FONCTION QUI NE FAIT RIEN.
   commun.js appelle addEventListener('scroll', ...) sans prefixe,
   c'est-a-dire sur l'objet global. Plutot que de deviner un a un les
   noms que le navigateur fournit, on repond a tous : un Proxy dont le
   piege « has » dit oui a tout, et qui rend une fonction inoffensive
   pour les noms qu'on n'a pas definis.

   Cela ne menace pas l'extraction : SUJETS, LIVRES et les autres sont
   des const de la portee lexicale du script, et une portee lexicale
   est consultee AVANT l'objet global. typeof SUJETS voit donc la
   vraie donnee, jamais le Proxy. */
const rien = new Proxy(function(){}, {get:()=>rien, apply:()=>rien,
                                      construct:()=>({})});
const global = new Proxy(bac, {
  has: () => true,
  get: (c, p) => (p in c ? c[p] : (typeof p === 'string' && /^[A-Z]/.test(p)
                                   ? rien : rien)),
});
process.stdout.write(vm.runInNewContext(src, global, {filename:'donnees-migv'}));
