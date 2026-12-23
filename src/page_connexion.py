from common import nav, footer, page
from page_index import HERO_GRAD

BODY = f'''<div style="background:#F3F0E9;overflow-x:hidden">
{nav("connexion.html")}

  <header class="cx-hero">
    <shader-gradient id="cxGrad" class="cx-sg" aria-hidden="true" url="{HERO_GRAD}"></shader-gradient>
    <div class="cx-voile" aria-hidden="true"></div>
    <div class="cx-in">
      <p class="cx-eyebrow">Espace membres</p>
      <h1 class="cx-h1" id="cx-h1">Je suis…</h1>

      <div id="profils" class="cx-grid">
        <button type="button" id="p-benevole" class="cx-card" aria-controls="acces">
          <span class="cx-titre">Un bénévole</span>
          <span class="cx-sous">Accéder à la formation des animateurs.</span>
          <span class="cx-pill cx-pill-on">Se connecter</span>
        </button>
        <div class="cx-card cx-off" aria-disabled="true">
          <span class="cx-titre">Un établissement scolaire</span>
          <span class="cx-sous">L’espace des établissements partenaires.</span>
          <span class="cx-pill">Bientôt disponible</span>
        </div>
        <div class="cx-card cx-off" aria-disabled="true">
          <span class="cx-titre">Une entreprise</span>
          <span class="cx-sous">L’espace des entreprises partenaires.</span>
          <span class="cx-pill">Bientôt disponible</span>
        </div>
      </div>

      <form id="acces" class="cx-form" hidden novalidate>
        <p class="cx-titre" style="margin:0 0 6px">Espace bénévoles</p>
        <p class="cx-sous" style="margin:0 0 26px">Saisissez le code transmis par l’équipe CharabIA.</p>
        <label for="code" class="cx-label">Code d’accès</label>
        <div class="cx-row">
          <input id="code" class="f-in" autocomplete="off" autocapitalize="characters" spellcheck="false">
          <button type="submit" class="cx-btn">Accéder à la formation</button>
        </div>
        <p id="code-err" role="alert" class="cx-err"></p>
        <button type="button" id="retour" class="cx-lien">Changer de profil</button>
      </form>
    </div>
  </header>
{footer("connexion.html")}
</div>'''

CSS = """  .cx-hero { position: relative; min-height: 100svh; display: flex; align-items: center; color: #F3F0E9; overflow: hidden;
    background: #0b1a6e radial-gradient(130% 120% at 28% 38%, #1B45F2 0%, #1236b8 42%, #0b1a6e 78%, #070F38 100%); }
  .cx-sg { position: absolute; inset: 0; opacity: 0; transition: opacity .7s ease; }
  .cx-voile { position: absolute; inset: 0; background: linear-gradient(to bottom, rgba(5,6,12,.3) 0%, rgba(5,6,12,.34) 50%, rgba(5,6,12,.72) 100%); }
  .cx-in { position: relative; width: 100%; max-width: 1140px; margin: 0 auto; padding: clamp(120px,13vw,160px) 24px clamp(64px,7vw,104px); box-sizing: border-box; }
  .cx-eyebrow { margin: 0 0 22px; font-size: 17px; font-weight: 600; color: #93A9F7; }
  .cx-h1 { margin: 0 0 clamp(36px,4.5vw,56px); font-size: clamp(48px,8vw,112px); line-height: .95; letter-spacing: -.04em; font-weight: 600; }
  .cx-hero [hidden] { display: none !important; }
  .cx-grid { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 16px; }
  .cx-card { display: flex; flex-direction: column; align-items: flex-start; gap: 10px; text-align: left; font: inherit; color: #F3F0E9;
    background: rgba(243,240,233,.07); border: 1px solid rgba(243,240,233,.18); border-radius: 22px; padding: 30px 28px 28px; min-height: 230px;
    box-sizing: border-box; backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
    transition: background .22s ease, color .22s ease, border-color .22s ease, transform .22s ease; }
  button.cx-card { cursor: pointer; }
  button.cx-card:hover { background: #F3F0E9; color: #0B0D18; border-color: #F3F0E9; transform: translateY(-2px); }
  button.cx-card:hover .cx-sous { color: #585463; }
  button.cx-card:hover .cx-pill-on { background: #1B45F2; color: #F3F0E9; border-color: #1B45F2; }
  button.cx-card:focus-visible, .cx-btn:focus-visible, .cx-lien:focus-visible { outline: 3px solid #93A9F7; outline-offset: 3px; }
  .cx-off { opacity: .6; }
  .cx-titre { font-size: clamp(24px,2.5vw,30px); font-weight: 600; letter-spacing: -.02em; line-height: 1.15; }
  .cx-sous { font-size: 16px; line-height: 1.55; color: rgba(243,240,233,.78); transition: color .22s ease; }
  .cx-pill { margin-top: auto; font-size: 14px; font-weight: 600; padding: 8px 16px; border-radius: 99px; border: 1px solid rgba(243,240,233,.28); color: rgba(243,240,233,.85); transition: all .22s ease; }
  .cx-pill-on { background: #F3F0E9; color: #0B0D18; border-color: #F3F0E9; }
  .cx-form { max-width: 620px; background: rgba(243,240,233,.07); border: 1px solid rgba(243,240,233,.18); border-radius: 22px; padding: 34px 32px 26px;
    backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); }
  .cx-label { display: block; font-size: 14.5px; font-weight: 600; margin-bottom: 8px; color: rgba(243,240,233,.9); }
  .cx-row { display: flex; flex-wrap: wrap; gap: 12px; }
  .f-in { flex: 1 1 220px; box-sizing: border-box; background: rgba(5,6,12,.28); border: 1px solid rgba(243,240,233,.3); border-radius: 99px; padding: 14px 20px;
    font: inherit; font-size: 16px; color: #F3F0E9; letter-spacing: .08em; text-transform: uppercase; }
  .f-in:focus { outline: none; border-color: #93A9F7; box-shadow: 0 0 0 3px rgba(147,169,247,.3); }
  .f-in[aria-invalid="true"] { border-color: #FF8A80; }
  .cx-btn { background: #F3F0E9; color: #0B0D18; font: inherit; font-size: 15.5px; font-weight: 600; padding: 14px 26px; border: 0; border-radius: 99px; cursor: pointer; transition: background .22s ease, color .22s ease; }
  .cx-btn:hover { background: #1B45F2; color: #F3F0E9; }
  .cx-err { margin: 10px 0 0; min-height: 1em; font-size: 14px; color: #FFB4AB; }
  .cx-lien { margin-top: 14px; background: none; border: 0; padding: 4px 0; font: inherit; font-size: 14.5px; font-weight: 600; color: rgba(243,240,233,.8); text-decoration: underline; text-underline-offset: 4px; cursor: pointer; }
  .cx-lien:hover { color: #F3F0E9; }
  @media (max-width: 860px) { .cx-grid { grid-template-columns: 1fr; } .cx-card { min-height: 0; } .cx-pill { margin-top: 8px; } }
  @media (prefers-reduced-motion: reduce) { .cx-card, .cx-sg { transition: none; } button.cx-card:hover { transform: none; } }
"""

JS = """<script src="/js/shader-gradient.js"></script>
<script>
(function(){
  var g=document.getElementById("cxGrad");
  if(g){var show=function(){g.style.opacity="1";}; if(g._ready) show(); else g.addEventListener("ready",show,{once:true});}
  var EMPREINTE="e59df4429e66af547a30e312e1ac66a7ad877b28009109b3ff84afb170e3f25d";
  var b=document.getElementById("p-benevole"), p=document.getElementById("profils"), f=document.getElementById("acces"), c=document.getElementById("code"), e=document.getElementById("code-err");
  function ouvrir(o){document.getElementById("cx-h1").textContent=o?"Je suis bénévole":"Je suis…";p.hidden=o;f.hidden=!o;if(o){c.focus();}else{e.textContent="";c.removeAttribute("aria-invalid");b.focus();}}
  b.addEventListener("click",function(){ouvrir(true);});
  document.getElementById("retour").addEventListener("click",function(){ouvrir(false);});
  function hex(buf){return Array.prototype.map.call(new Uint8Array(buf),function(x){return ("0"+x.toString(16)).slice(-2);}).join("");}
  f.addEventListener("submit",function(ev){ev.preventDefault();
    var v=c.value.replace(/\\s+/g,"").toUpperCase();
    if(!v){e.textContent="Saisissez le code transmis par CharabIA.";c.setAttribute("aria-invalid","true");return;}
    crypto.subtle.digest("SHA-256",new TextEncoder().encode(v)).then(function(h){
      if(hex(h)===EMPREINTE){try{localStorage.setItem("charabia-acces-benevole","1");}catch(x){}location.href="/benevoles";}
      else{e.textContent="Ce code n’est pas valide. Vérifiez-le auprès de l’équipe CharabIA.";c.setAttribute("aria-invalid","true");c.select();}
    });
  });
  if(location.search.indexOf("profil=benevole")>-1) ouvrir(true);
})();
</script>"""

def build():
    return page("Connexion — CharabIA", "#F3F0E9", BODY, CSS, JS, desc="Espace membres de CharabIA : bénévoles, établissements scolaires et entreprises.")
