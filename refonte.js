/* ===================================================================
   CE QUE TOUTE PAGE REFONDUE FAIT.

   Trois choses, qui etaient recopiees dans chaque page :
     1. ecrire le pied de page ;
     2. poser l'entete sur l'encre une fois la banniere depassee ;
     3. repondre au formulaire de la lettre d'information.

   A charger APRES commun.js : commun.js remplit #entete et #pied,
   refonte.js s'occupe du reste.

   Pourquoi le pied est-il ecrit en JavaScript plutot qu'en HTML ?
   Parce qu'il est identique sur neuf pages. Ecrit en HTML, il faut le
   corriger neuf fois ; ecrit ici, une seule.
   =================================================================== */

/* --- 1. le pied : PARTI DANS commun.js ---------------------------
   Il etait ecrit ici pour cinq pages, et recopie en clair dans le
   HTML des neuf autres. Trois versions circulaient et avaient
   diverge. Il est maintenant ecrit une seule fois, dans commun.js,
   que les quatorze pages chargent deja, et chargent AVANT ce
   fichier : le pied existe donc quand le code ci-dessous cherche
   a l'observer.                                                 */

/* --- 2. la mise en place ------------------------------------------- */
(function(){
  /* commun.js a deja ecrit le pied et branche son formulaire.
     On se contente de le retrouver, pour l'observer plus bas. */
  const pied = document.querySelector('.pied-neuf');

  /* L'entete : claire tant qu'elle est sur la banniere, posee ensuite.
     Le point de bascule est le bas de .haut, moins la hauteur de
     l'entete elle-meme (90 px), pour que le changement se fasse juste
     avant que le texte ne passe dessous.                            */
  const tete = document.querySelector('.tete');
  const haut = document.querySelector('.haut');
  if(tete && haut){
    const poser = function(){
      /* La hauteur de l'entete n'est plus la meme partout : 108 px
         sur un ecran de bureau, 68 sur un telephone. Un seuil fige a
         90 faisait donc basculer l'entete trop tot sur l'un et trop
         tard sur l'autre. On lit la hauteur reelle. */
      const seuil = haut.offsetHeight - tete.offsetHeight;
      tete.classList.toggle('clair', scrollY <  seuil);
      tete.classList.toggle('pose',  scrollY >= seuil);
    };
    addEventListener('scroll', poser, {passive:true});
    addEventListener('resize', poser, {passive:true});
    poser();
  }

  /* L'entete s'efface quand le pied entre dans l'ecran : sur le pied,
     fonce lui aussi, elle n'apporte plus rien.                      */
  if(tete && pied){
    new IntersectionObserver(function(es){
      tete.classList.toggle('efface', es[0].isIntersecting);
    },{rootMargin:'0px 0px -88% 0px'}).observe(pied);
  }
})();
