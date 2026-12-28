import json
from common import nav, footer, page
import codes_etablissements

# Contenus de chaque atelier. Quand une vidéo ou un guide est prêt :
#   "video": lien de la vidéo (YouTube non répertoriée, Vimeo…) ou chemin /assets/...mp4
#   "guide": chemin du PDF, par exemple "/assets/guides/guide-koh-lantia.pdf"
ATELIERS = [
    {"id": "koh-lantia", "nom": "Koh LantIA", "image": "/assets/espace/kl-couvercle.webp", "vignette": "/assets/espace/kl-plateau.webp", "fond": "linear-gradient(150deg,#2E8FC9 0%,#1B5FA8 55%,#0E3570 100%)",
     "texte": "L’île où les élèves déjouent les pièges et s’approprient les notions clés de l’IA.",
     "video": None, "guides": [{"titre": "Guide de l’atelier", "chemin": "/assets/guides/e27e6d6cd22c587a/koh-lantia-guide-atelier.pdf", "fichier": "CharabIA - Koh LantIA - Guide de l’atelier.pdf"},
                {"titre": "Script de l’animateur", "chemin": "/assets/guides/e27e6d6cd22c587a/koh-lantia-script-animateur.pdf", "fichier": "CharabIA - Koh LantIA - Script de l’animateur.pdf"}]},
    {"id": "spatial", "nom": "SpatIAl", "image": "/assets/espace/sp-couvercle-v2.webp", "vignette": "/assets/espace/sp-plateau.webp", "fond": "linear-gradient(150deg,#2A2E7A 0%,#16184A 55%,#0B0C26 100%)",
     "texte": "Une tempête a corrompu VEGA, l’IA de la station. Les élèves la remettent en état, jeu après jeu.",
     "video": None, "guides": [{"titre": "Guide de l’atelier", "chemin": "/assets/guides/e27e6d6cd22c587a/spatial-guide-atelier.pdf", "fichier": "CharabIA - SpatIAl - Guide de l’atelier.pdf"}]},
    {"id": "therapia", "nom": "ThérapIA", "image": None, "avenir": True,
     "texte": "Un atelier sur le bien-être et la santé mentale à l’heure de l’IA.",
     "video": None, "guides": []},
]

HEAD_JS = '<meta name="robots" content="noindex, nofollow"><script>try{if(!localStorage.getItem("charabia-etab"))location.replace("/connexion?profil=etablissement");}catch(e){location.replace("/connexion?profil=etablissement");}</script>'

ICO_PLAY = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z"/></svg>'
ICO_DOC = ('<svg class="es-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M14 3.5H7.5A2 2 0 0 0 5.5 5.5v13a2 2 0 0 0 2 2h9a2 2 0 0 0 2-2V8z"/>'
           '<path d="M14 3.5V8h4.5M9 13h6M9 16.5h4"/></svg>')

BODY = '''<div style="background:#0B0D18;overflow-x:hidden">
''' + nav("connexion.html") + '''
  <main class="es">
    <div class="es-halo es-halo1" aria-hidden="true"></div>
    <div class="es-halo es-halo2" aria-hidden="true"></div>
    <div class="es-in">

      <section id="vue-accueil" hidden>
        <div class="es-tete">
          <h1 class="es-h1 es-a" id="es-nom"></h1>
          <button type="button" class="es-sortir es-a" id="sortir">Se déconnecter</button>
        </div>
        <p class="es-lead es-a" style="--d:.08s">Retrouvez ici la vidéo et le guide de chacun de vos ateliers.</p>
        <div class="es-grille" id="es-grille"></div>
        <p class="es-aide es-a" style="--d:.5s">Vous souhaitez ajouter un atelier ou vous avez une question ? <a href="contact.html">Écrivez-nous</a>.</p>
      </section>

      <section id="vue-atelier" hidden>
        <a href="#/" class="es-retour">Tous vos ateliers</a>
        <div class="es-fiche">
          <img id="at-img" class="es-fiche-img" alt="">
          <div>
            <h1 class="es-h1" id="at-nom"></h1>
            <p class="es-lead" id="at-texte" style="margin:0"></p>
          </div>
        </div>
        <div class="es-ress">
          <div class="es-bloc">
            <div class="es-vignette" id="at-vignette">
              <span class="es-play">''' + ICO_PLAY + '''</span>
            </div>
            <div class="es-bloc-txt">
              <h2 class="es-h2">Vidéo de prise en main</h2>
              <p class="es-sous">Tout ce qu’il faut savoir pour animer l’atelier avec votre classe.</p>
              <span class="es-etat" id="at-video-etat">Bientôt disponible</span>
            </div>
          </div>
          <div class="es-bloc">
            <div class="es-doc" id="at-docs"></div>
            <div class="es-bloc-txt">
              <h2 class="es-h2">Guides en PDF</h2>
              <p class="es-sous">Les objectifs, le plan et le déroulé de chaque jeu. Ouvrez un document pour le lire ici ou le télécharger.</p>
              <span class="es-etat" id="at-guide-etat">Bientôt disponible</span>
              <div class="es-btns" id="at-guides"></div>
              <p class="es-note" id="at-guide-note" hidden></p>
            </div>
          </div>
        </div>
        <p class="es-aide">Une difficulté pendant la préparation ? <a href="contact.html">Contactez l’équipe CharabIA</a>.</p>
      </section>

    </div>
  </main>
''' + footer("connexion.html") + '''
    <div class="es-modal" id="apercu" hidden role="dialog" aria-modal="true" aria-labelledby="ap-titre">
      <div class="es-modal-barre">
        <h2 class="es-h2" id="ap-titre"></h2>
        <div class="es-modal-actions">
          <button type="button" class="es-btn" id="ap-dl">Télécharger le PDF</button>
          <button type="button" class="es-btn es-btn2" id="ap-fermer">Fermer</button>
        </div>
      </div>
      <div class="es-modal-pages" id="ap-pages"></div>
    </div>

</div>'''

CSS = """  .es { position: relative; min-height: 100svh; color: #F3F0E9; overflow: hidden; isolation: isolate;
    background: #0B0D18 radial-gradient(120% 90% at 80% 0%, #1B45F2 0%, #0b1a6e 42%, #0B0D18 82%); }
  .es [hidden] { display: none !important; }
  .es-halo { position: absolute; border-radius: 50%; filter: blur(80px); pointer-events: none; z-index: -1; }
  .es-halo1 { width: 44vw; height: 44vw; left: -14vw; top: 40%; background: rgba(92,134,255,.22); animation: esF1 20s ease-in-out infinite alternate; }
  .es-halo2 { width: 28vw; height: 28vw; right: 4vw; top: 6vw; background: rgba(147,169,247,.16); animation: esF2 24s ease-in-out infinite alternate; }
  @keyframes esF1 { to { transform: translate(12vw,-10vw) scale(1.1); } }
  @keyframes esF2 { to { transform: translate(-8vw,8vw) scale(.9); } }
  .es-in { position: relative; max-width: 1140px; margin: 0 auto; padding: clamp(120px,12vw,152px) 24px clamp(72px,8vw,112px); box-sizing: border-box; }
  .es-a { animation: esMonte .7s cubic-bezier(.22,1,.36,1) var(--d,0s) both; }
  @keyframes esMonte { from { opacity: 0; transform: translateY(16px); } to { opacity: 1; transform: none; } }
  .es-tete { display: flex; flex-wrap: wrap; gap: 16px 24px; align-items: flex-end; justify-content: space-between; margin-bottom: 18px; }
  .es-h1 { margin: 0; font-size: clamp(38px,5.6vw,72px); line-height: 1.02; font-weight: 600; letter-spacing: -.035em; }
  .es-lead { margin: 0 0 clamp(36px,4.5vw,56px); font-size: clamp(18px,1.9vw,22px); line-height: 1.5; color: rgba(243,240,233,.78); }
  .es-sortir { font: inherit; font-size: 14.5px; font-weight: 600; color: rgba(243,240,233,.8); background: transparent; border: 1px solid rgba(243,240,233,.28); border-radius: 99px; padding: 10px 18px; cursor: pointer; transition: background .2s ease, color .2s ease; }
  .es-sortir:hover { background: #F3F0E9; color: #0B0D18; }
  .es-grille { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 18px; }
  .es-carte { position: relative; display: flex; flex-direction: column; text-decoration: none; color: inherit; border-radius: 24px; overflow: hidden;
    background: rgba(243,240,233,.06); border: 1px solid rgba(243,240,233,.2); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
    transition: transform .35s cubic-bezier(.22,1,.36,1), border-color .25s ease, box-shadow .35s ease, background .25s ease; }
  a.es-carte:hover { transform: translateY(-5px); border-color: rgba(243,240,233,.5); background: rgba(243,240,233,.1); box-shadow: 0 28px 64px -24px rgba(5,6,12,.7); }
  a.es-carte:focus-visible, .es-btn:focus-visible, .es-sortir:focus-visible, .es-retour:focus-visible { outline: 3px solid #93A9F7; outline-offset: 3px; }
  .es-carte-img { aspect-ratio: 16 / 10; display: flex; align-items: center; justify-content: center; overflow: hidden; }
  .es-carte-img img { height: 78%; aspect-ratio: 1; object-fit: cover; border-radius: 14px; box-shadow: 0 18px 40px -12px rgba(5,6,12,.6); transition: transform .5s cubic-bezier(.22,1,.36,1); }
  a.es-carte:hover .es-carte-img img { transform: translateY(-4px) rotate(-2deg); }
  a.es-carte, a.es-carte:hover, a.es-carte:visited { color: #F3F0E9 !important; text-decoration: none !important; }
  a.es-carte:hover .es-carte-nom { color: #F3F0E9; }
  a.es-carte:hover .es-carte-txt { color: rgba(243,240,233,.8); }
  .es-carte-corps { position: relative; display: flex; flex-direction: column; gap: 10px; padding: 24px 26px 26px; background: rgba(11,13,24,.35); flex: 1; }
  .es-carte-nom { font-size: 28px; font-weight: 600; letter-spacing: -.02em; line-height: 1.1; }
  .es-carte-txt { font-size: 15.5px; line-height: 1.55; color: rgba(243,240,233,.72); margin-bottom: 10px; }
  .es-pill { align-self: flex-start; margin-top: auto; font-size: 14px; font-weight: 600; padding: 9px 18px; border-radius: 99px; background: #F3F0E9; color: #0B0D18; transition: background .2s ease, color .2s ease; }
  a.es-carte:hover .es-pill { background: #1B45F2; color: #F3F0E9; }
  .es-avenir { cursor: default; }
  .es-avenir .es-carte-img { background: linear-gradient(135deg, #2A2D3A, #1A1C26); display: flex; align-items: center; justify-content: center; }
  .es-avenir .es-carte-img span { font-family: 'Archivo Black', system-ui, sans-serif; font-size: 34px; color: rgba(243,240,233,.28); letter-spacing: -.01em; }
  .es-avenir .es-carte-corps { filter: grayscale(1); opacity: .55; }
  .es-voile { position: absolute; inset: 0; background: rgba(40,42,52,.45); display: flex; align-items: flex-start; justify-content: flex-end; padding: 18px; pointer-events: none; }
  .es-voile b { font-size: 14px; font-weight: 600; padding: 8px 16px; border-radius: 99px; background: rgba(243,240,233,.92); color: #0B0D18; }
  .es-aide { margin: clamp(36px,4vw,52px) 0 0; font-size: 16px; color: rgba(243,240,233,.7); }
  .es-aide a, .es-aide a:hover, .es-aide a:visited { color: #F3F0E9 !important; font-weight: 600; text-underline-offset: 4px; }
  .es-retour, .es-retour:visited { display: inline-flex; margin-bottom: 28px; font-size: 15px; font-weight: 600; color: rgba(243,240,233,.8); text-decoration: underline; text-underline-offset: 4px; }
  .es-retour:hover { color: #F3F0E9 !important; }
  .es-fiche { display: flex; align-items: center; gap: clamp(22px,3vw,40px); margin-bottom: clamp(36px,4.5vw,56px); animation: esMonte .6s cubic-bezier(.22,1,.36,1) both; }
  .es-fiche-img { width: clamp(120px,16vw,200px); aspect-ratio: 1; object-fit: cover; border-radius: 22px; flex-shrink: 0; box-shadow: 0 24px 56px -20px rgba(5,6,12,.7); }
  .es-fiche .es-h1 { margin-bottom: 12px; }
  .es-ress { display: grid; grid-template-columns: 1.35fr 1fr; gap: 18px; animation: esMonte .6s cubic-bezier(.22,1,.36,1) .1s both; }
  .es-bloc { display: flex; flex-direction: column; border-radius: 24px; overflow: hidden; background: rgba(243,240,233,.06); border: 1px solid rgba(243,240,233,.2); backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); }
  .es-vignette { position: relative; aspect-ratio: 16 / 9; display: flex; align-items: center; justify-content: center; overflow: hidden; }
  .es-vignette .es-plateau { position: absolute; height: 82%; aspect-ratio: 1; object-fit: cover; border-radius: 16px; box-shadow: 0 22px 50px -14px rgba(5,6,12,.65); }
  .es-vignette::after { content: ""; position: absolute; inset: 0; background: radial-gradient(60% 70% at 50% 50%, rgba(11,13,24,.05), rgba(11,13,24,.35)); pointer-events: none; }
  .es-vignette .es-play { z-index: 1; }
  .es-play { position: relative; width: 76px; height: 76px; border-radius: 50%; background: rgba(243,240,233,.92); display: flex; align-items: center; justify-content: center; box-shadow: 0 12px 32px rgba(5,6,12,.45); }
  .es-play svg { width: 30px; height: 30px; fill: #0B0D18; margin-left: 4px; }
  .es-vignette.pret { cursor: pointer; }
  .es-vignette.pret:hover .es-play { background: #1B45F2; }
  .es-vignette.pret:hover .es-play svg { fill: #F3F0E9; }
  .es-vignette iframe, .es-vignette video { position: absolute; inset: 0; width: 100%; height: 100%; border: 0; }
  .es-doc { display: flex; align-items: center; justify-content: center; gap: 6%; padding: 28px 24px; box-sizing: border-box; min-height: 0; background: linear-gradient(160deg, rgba(27,69,242,.35), rgba(11,13,24,.2)); }
  .es-page { position: relative; flex: 0 0 auto; width: min(38%, 230px); height: auto; aspect-ratio: 210 / 297; padding: 0; border: 0; border-radius: 6px; background: #F3F0E9; cursor: pointer; overflow: hidden;
    box-shadow: 0 16px 36px -10px rgba(5,6,12,.7); transition: transform .35s cubic-bezier(.22,1,.36,1), box-shadow .35s ease; }
  .es-page:nth-child(1) { transform: rotate(-3deg); } .es-page:nth-child(2) { transform: rotate(3deg); }
  .es-page:only-child { transform: rotate(-2deg); width: min(44%, 250px); }
  .es-page:hover, .es-page:focus-visible { transform: translateY(-6px) rotate(0deg); box-shadow: 0 26px 48px -12px rgba(5,6,12,.8); }
  .es-page:focus-visible { outline: 3px solid #93A9F7; outline-offset: 3px; }
  .es-page canvas { position: absolute; inset: 0; width: 100%; height: 100%; }
  .es-modal { position: fixed; inset: 0; z-index: 100000; color: #F3F0E9; display: flex; flex-direction: column; background: rgba(8,9,18,.92); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px); animation: esMonte .35s cubic-bezier(.22,1,.36,1) both; }
  .es-modal-barre { display: flex; flex-wrap: wrap; gap: 12px 20px; align-items: center; justify-content: space-between; padding: 16px clamp(16px,4vw,40px); border-bottom: 1px solid rgba(243,240,233,.14); }
  .es-modal-actions { display: flex; gap: 10px; }
  .es-modal-actions .es-btn { margin-top: 0; }
  .es-modal-pages { flex: 1; overflow-y: auto; display: flex; flex-direction: column; align-items: center; gap: 18px; padding: 28px 16px 48px; }
  .es-modal-pages canvas { width: min(860px, 100%); height: auto; background: #fff; border-radius: 4px; box-shadow: 0 18px 40px -16px rgba(0,0,0,.7); }
  .es-chargement { margin: 18vh 0 0; font-size: 16px; color: rgba(243,240,233,.75); }
  body.es-bloque { overflow: hidden; }
  .es-modal[hidden] { display: none !important; }
  .es-ico { width: 64px; height: 64px; fill: none; stroke: #F3F0E9; stroke-width: 1.4; stroke-linecap: round; stroke-linejoin: round; }
  .es-doc span { font-size: 14px; font-weight: 600; letter-spacing: .06em; color: rgba(243,240,233,.7); }
  .es-bloc-txt { display: flex; flex-direction: column; align-items: flex-start; gap: 10px; padding: 24px 26px 26px; flex: 1; }
  .es-h2 { margin: 0; font-size: 24px; font-weight: 600; letter-spacing: -.015em; }
  .es-sous { margin: 0; font-size: 15.5px; line-height: 1.55; color: rgba(243,240,233,.72); }
  .es-etat { margin-top: auto; font-size: 14px; font-weight: 600; padding: 8px 16px; border-radius: 99px; border: 1px solid rgba(243,240,233,.25); color: rgba(243,240,233,.7); }
  .es-btn { margin-top: auto; font: inherit; font-size: 15px; border: 0; cursor: pointer; font-weight: 600; padding: 12px 22px; border-radius: 99px; background: #F3F0E9; color: #0B0D18; text-decoration: none; transition: background .2s ease, color .2s ease; }
  .es-btn, .es-btn:visited { color: #0B0D18 !important; }
  .es-btn:hover { background: #1B45F2; color: #F3F0E9 !important; }
  .es-btns { margin-top: auto; display: flex; flex-wrap: wrap; gap: 10px; }
  .es-btns .es-btn { margin-top: 0; }
  .es-btn2, .es-btn2:visited { background: transparent; color: #F3F0E9 !important; box-shadow: inset 0 0 0 1px rgba(243,240,233,.4); }
  .es-btn2:hover { background: #F3F0E9; color: #0B0D18 !important; }
  .es-btn[disabled] { opacity: .6; cursor: wait; }
  .es-note { margin: 0; font-size: 13.5px; color: rgba(243,240,233,.6); }
  @media (max-width: 900px) { .es-grille { grid-template-columns: 1fr 1fr; } .es-ress { grid-template-columns: 1fr; } }
  @media (max-width: 600px) { .es-grille { grid-template-columns: 1fr; } .es-fiche { flex-direction: column; align-items: flex-start; } }
  @media (prefers-reduced-motion: reduce) { .es-a, .es-fiche, .es-ress, .es-halo { animation: none !important; } a.es-carte:hover, a.es-carte:hover .es-carte-img { transform: none; } }
"""

JS = """<script>
(function(){
  var AT=""" + json.dumps(ATELIERS, ensure_ascii=False) + """;
  var E; try{E=JSON.parse(localStorage.getItem("charabia-etab")||"null");}catch(x){E=null;}
  if(!E){location.replace("/connexion?profil=etablissement");return;}
  function esc(s){return String(s).replace(/[&<>"]/g,function(c){return {"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c];});}
  function achete(id){return E.ateliers.indexOf(id)>-1;}
  var acc=document.getElementById("vue-accueil"), fic=document.getElementById("vue-atelier");
  document.getElementById("es-nom").textContent=E.nom;
  var g="", d=.16;
  AT.forEach(function(a){
    if(a.avenir){g+='<div class="es-carte es-avenir es-a" style="--d:'+d+'s" aria-disabled="true"><div class="es-carte-img"><span>'+esc(a.nom)+'</span></div><div class="es-carte-corps"><span class="es-carte-nom">'+esc(a.nom)+'</span><span class="es-carte-txt">'+esc(a.texte)+'</span></div><div class="es-voile"><b>À venir</b></div></div>';d+=.08;return;}
    if(!achete(a.id))return;
    g+='<a class="es-carte es-a" style="--d:'+d+'s" href="#/'+a.id+'"><div class="es-carte-img" style="background:'+a.fond+'"><img src="'+a.image+'" alt="" loading="lazy"></div><div class="es-carte-corps"><span class="es-carte-nom">'+esc(a.nom)+'</span><span class="es-carte-txt">'+esc(a.texte)+'</span><span class="es-pill">Ouvrir l’atelier</span></div></a>';d+=.08;
  });
  document.getElementById("es-grille").innerHTML=g;
  document.getElementById("sortir").onclick=function(){try{localStorage.removeItem("charabia-etab");}catch(x){}location.href="/connexion";};
  function embed(u){var m=u.match(/(?:youtu\\.be\\/|v=|embed\\/)([\\w-]{11})/);if(m)return '<iframe src="https://www.youtube-nocookie.com/embed/'+m[1]+'?autoplay=1&rel=0" allow="autoplay; fullscreen" allowfullscreen title="Vidéo"></iframe>';
    m=u.match(/vimeo\\.com\\/(\\d+)/);if(m)return '<iframe src="https://player.vimeo.com/video/'+m[1]+'?autoplay=1" allow="autoplay; fullscreen" allowfullscreen title="Vidéo"></iframe>';
    return '<video src="'+esc(u)+'" controls autoplay></video>';}
  var pdfLibP=null;
  function chargerPdfLib(){if(window.PDFLib)return Promise.resolve();if(pdfLibP)return pdfLibP;
    pdfLibP=new Promise(function(ok,ko){var s=document.createElement("script");s.src="/js/pdf-lib.min.js";s.onload=ok;s.onerror=ko;document.head.appendChild(s);});return pdfLibP;}
  function nettoie(t){return String(t).replace(/[\u2018\u2019]/g,"'").replace(/[\u201C\u201D]/g,'"').replace(/[^\x20-\x7E\u00A0-\u00FF\u0152\u0153\u2013\u2014]/g,"");}
  var cache={};
  function filigrane(a){
    if(cache[a.chemin])return cache[a.chemin];
    cache[a.chemin]=Promise.all([chargerPdfLib(),fetch(a.chemin).then(function(r){if(!r.ok)throw 0;return r.arrayBuffer();})]).then(function(res){
      var L=window.PDFLib;return Promise.all([L.PDFDocument.create(),L.PDFDocument.load(res[1])]).then(function(dd){
        var doc=dd[0],src=dd[1];
        return doc.embedPages(src.getPages()).then(function(pages){
        return doc.embedFont(L.StandardFonts.HelveticaBold).then(function(fb){return doc.embedFont(L.StandardFonts.Helvetica).then(function(fr){
          var nom=nettoie(E.nom), pied=nettoie("Document réservé à "+E.nom+" · CharabIA · ne pas diffuser");
          pages.forEach(function(ep){
            var w=ep.width,h=ep.height,pg=doc.addPage([w,h]);pg.drawPage(ep,{x:0,y:0,width:w,height:h});
            var diag=Math.sqrt(w*w+h*h),size=Math.min(64,diag*0.7/Math.max(1,fb.widthOfTextAtSize(nom,1)));
            var ang=Math.atan2(h,w), tw=fb.widthOfTextAtSize(nom,size), c=Math.cos(ang), sn=Math.sin(ang);
            pg.drawText(nom,{x:w/2-c*tw/2+sn*size*0.35,y:h/2-sn*tw/2-c*size*0.35,size:size,font:fb,color:L.rgb(0.106,0.271,0.949),opacity:0.1,rotate:L.degrees(ang*180/Math.PI)});
            var ps=7.5;pg.drawText(pied,{x:(w-fr.widthOfTextAtSize(pied,ps))/2,y:14,size:ps,font:fr,color:L.rgb(0.4,0.4,0.45)});
          });
          doc.setTitle(a.titre+" — "+nom);doc.setAuthor("CharabIA");
          return doc.save();});});});});
    });
    cache[a.chemin].catch(function(){delete cache[a.chemin];});
    return cache[a.chemin];
  }
  var pdfjsP=null;
  function chargerPdfjs(){if(pdfjsP)return pdfjsP;
    pdfjsP=new Promise(function(ok,ko){var s=document.createElement("script");s.src="/js/pdfjs/pdf.min.js";s.onload=function(){window.pdfjsLib.GlobalWorkerOptions.workerSrc="/js/pdfjs/pdf.worker.min.js";ok(window.pdfjsLib);};s.onerror=ko;document.head.appendChild(s);});return pdfjsP;}
  function ouvrirPdf(data){return chargerPdfjs().then(function(lib){return lib.getDocument({data:data,standardFontDataUrl:"/js/pdfjs/standard_fonts/"}).promise;});}
  function dessiner(pdf,n,canvas,largeur){return pdf.getPage(n).then(function(p){
    var v1=p.getViewport({scale:1}),r=Math.min(window.devicePixelRatio||1,2),sc=largeur*r/v1.width,vp=p.getViewport({scale:sc});
    canvas.width=Math.round(vp.width);canvas.height=Math.round(vp.height);
    return p.render({canvasContext:canvas.getContext("2d"),viewport:vp}).promise;});}
  function enregistrer(a,bytes){
    var url=URL.createObjectURL(new Blob([bytes],{type:"application/pdf"})),l=document.createElement("a");
    l.href=url;l.download=a.fichier||"CharabIA.pdf";document.body.appendChild(l);l.click();l.remove();setTimeout(function(){URL.revokeObjectURL(url);},4000);}
  var modal=document.getElementById("apercu"), apPages=document.getElementById("ap-pages"), apDl=document.getElementById("ap-dl"), dernierBouton=null, jeton=0;
  function fermerApercu(){modal.hidden=true;document.body.classList.remove("es-bloque");apPages.innerHTML="";jeton++;if(dernierBouton)dernierBouton.focus();}
  document.getElementById("ap-fermer").onclick=fermerApercu;
  document.addEventListener("keydown",function(ev){if(ev.key==="Escape"&&!modal.hidden)fermerApercu();});
  function ouvrirApercu(a,depuis){
    dernierBouton=depuis;var j=++jeton;
    document.getElementById("ap-titre").textContent=a.titre;
    apPages.innerHTML='<p class="es-chargement">Préparation du document…</p>';
    modal.hidden=false;document.body.classList.add("es-bloque");document.getElementById("ap-fermer").focus();
    apDl.onclick=function(){var t=apDl.textContent;apDl.disabled=true;filigrane(a).then(function(b){enregistrer(a,b);}).catch(alertGuide).then(function(){apDl.disabled=false;apDl.textContent=t;});};
    filigrane(a).then(function(bytes){return ouvrirPdf(bytes.slice(0));}).then(function(pdf){
      if(j!==jeton)return;apPages.innerHTML="";
      var larg=Math.min(860,apPages.clientWidth-32), n=1;
      function suivant(){if(j!==jeton||n>pdf.numPages)return;var c=document.createElement("canvas");c.setAttribute("aria-label","Page "+n+" sur "+pdf.numPages);apPages.appendChild(c);
        dessiner(pdf,n,c,larg).then(function(){n++;suivant();});}
      suivant();
    }).catch(function(){if(j===jeton)apPages.innerHTML='<p class="es-chargement">Le document n’a pas pu s’ouvrir. Réessayez ou écrivez-nous.</p>';});
  }
  function miniatures(G){
    var box=document.getElementById("at-docs");box.innerHTML="";
    G.forEach(function(g){var b=document.createElement("button");b.type="button";b.className="es-page";b.setAttribute("aria-label","Ouvrir : "+g.titre);
      var c=document.createElement("canvas");b.appendChild(c);b.onclick=function(){ouvrirApercu(g,b);};box.appendChild(b);
      fetch(g.chemin).then(function(r){return r.arrayBuffer();}).then(ouvrirPdf).then(function(pdf){return dessiner(pdf,1,c,b.clientWidth||160);}).catch(function(){});
    });
  }
  function alertGuide(){var n=document.getElementById("at-guide-note");n.hidden=false;n.textContent="Le téléchargement n’a pas abouti. Réessayez ou écrivez-nous.";}
  function route(){
    var id=location.hash.replace(/^#\\/?/,""), a=null;
    AT.forEach(function(x){if(x.id===id&&!x.avenir&&achete(x.id))a=x;});
    window.scrollTo(0,0);
    if(!a){acc.hidden=false;fic.hidden=true;document.title=E.nom+" — CharabIA";return;}
    acc.hidden=true;fic.hidden=false;document.title=a.nom+" — CharabIA";
    var img=document.getElementById("at-img");img.src=a.image;img.alt="Couvercle de la boîte "+a.nom;
    document.getElementById("at-nom").textContent=a.nom;document.getElementById("at-texte").textContent=a.texte;
    var v=document.getElementById("at-vignette");v.style.background=a.fond;
    v.innerHTML='<img class="es-plateau" src="'+(a.vignette||a.image)+'" alt=""><span class="es-play">"""+ICO_PLAY.replace('"','\\"')+"""</span>';
    v.classList.toggle("pret",!!a.video);v.onclick=null;v.removeAttribute("role");v.removeAttribute("tabindex");
    document.getElementById("at-video-etat").hidden=!!a.video;
    if(a.video){v.setAttribute("role","button");v.setAttribute("tabindex","0");v.setAttribute("aria-label","Lire la vidéo de prise en main");
      v.onclick=function(){v.innerHTML=embed(a.video);v.onclick=null;v.classList.remove("pret");};
      v.onkeydown=function(ev){if(ev.key==="Enter"||ev.key===" "){ev.preventDefault();v.onclick&&v.onclick();}};}
    var gz=document.getElementById("at-guides"), gn=document.getElementById("at-guide-note"), G=a.guides||[];
    document.getElementById("at-guide-etat").hidden=G.length>0;gn.hidden=!G.length;gz.innerHTML="";
    gn.textContent="Chaque document porte le nom de votre établissement.";
    G.forEach(function(g,i){var bt=document.createElement("button");bt.type="button";bt.className="es-btn"+(i?" es-btn2":"");bt.textContent=g.titre;bt.onclick=function(){ouvrirApercu(g,bt);};gz.appendChild(bt);});
    document.getElementById("at-docs").hidden=!G.length;miniatures(G);
  }
  window.addEventListener("hashchange",route);route();
})();
</script>"""

def build():
    return page("Espace établissement — CharabIA", "#0B0D18", BODY, CSS, JS,
                desc="Espace réservé aux établissements scolaires partenaires de CharabIA.", head_js=HEAD_JS)
