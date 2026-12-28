import json
from common import nav, footer, page
import codes_etablissements

BODY = '''<div style="background:#F3F0E9;overflow-x:hidden">
''' + nav("connexion.html") + '''

  <header class="cx-hero">
    <div class="cx-halo cx-halo1" aria-hidden="true"></div>
    <div class="cx-halo cx-halo2" aria-hidden="true"></div>
    <div class="cx-grain" aria-hidden="true"></div>
    <div class="cx-in">
      <h1 class="cx-a" style="--d:0s;margin:0 0 30px;text-wrap:balance;font-weight:400;font-size:clamp(26px,4vw,57px);line-height:1.12;letter-spacing:-0.03em;font-weight:600">
        <span translate="no" aria-label="CharabIA" style="display:inline-flex;font-size:1.6em;line-height:0.8;margin-right:0.12em;font-weight:400;align-items:baseline;font-family:'Archivo Black',system-ui,sans-serif;letter-spacing:-0.02em;text-shadow:0.03em 0.04em 0 #93A9F7"><span>C</span><span style="font-size:0.6em">H</span><span style="font-size:0.55em">A</span><span style="font-size:0.55em">R</span><span style="font-size:0.55em">A</span><span style="font-size:0.55em">B</span><span style="font-size:1.06em;color:#5C86FF">i</span><span style="color:#5C86FF">A</span></span>
        <span style="font-family:'Instrument Sans',system-ui,sans-serif;font-weight:600;color:rgba(243,240,233,0.92)"> vous souhaite la bienvenue sur votre espace&nbsp;membre</span>
      </h1>
      <p class="cx-q cx-a" id="cx-q" style="--d:.15s">Choisissez un profil</p>

      <div id="profils" class="cx-grid">
        <button type="button" id="p-benevole" class="cx-card cx-a" style="--d:.3s" aria-controls="acces">
          <span class="cx-top"><svg class="cx-ico" viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="3.6"/><path d="M4.8 20c.8-3.9 3.6-6 7.2-6s6.4 2.1 7.2 6"/></svg></span>
          <span class="cx-titre">Bénévole</span>
          <span class="cx-sous">Accéder à la formation des animateurs.</span>
          <span class="cx-pill cx-pill-on">Se connecter</span>
        </button>
        <button type="button" id="p-etab" class="cx-card cx-a" style="--d:.4s" aria-controls="acces">
          <span class="cx-top"><svg class="cx-ico" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 20h18M5 20V10l7-5 7 5v10M9.5 20v-5h5v5"/><path d="M12 8.6v.01"/></svg></span>
          <span class="cx-titre">Établissement scolaire</span>
          <span class="cx-sous">Retrouver les vidéos et les guides de vos ateliers.</span>
          <span class="cx-pill cx-pill-on">Se connecter</span>
        </button>
        <div class="cx-card cx-off cx-a" style="--d:.5s" aria-disabled="true">
          <span class="cx-top"><svg class="cx-ico" viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="7.5" width="17" height="12" rx="2.5"/><path d="M9 7.5V6a1.5 1.5 0 0 1 1.5-1.5h3A1.5 1.5 0 0 1 15 6v1.5M3.5 12.5h17"/></svg></span>
          <span class="cx-titre">Entreprise</span>
          <span class="cx-sous">L’espace des entreprises partenaires.</span>
          <span class="cx-pill">Bientôt disponible</span>
        </div>
      </div>

      <form id="acces" class="cx-form" hidden novalidate>
        <span class="cx-top"><span id="f-ico"></span><span class="cx-num" id="f-espace">Espace bénévoles</span></span>
        <label for="code" class="cx-titre" style="display:block;margin:18px 0 8px">Votre code d’accès</label>
        <p class="cx-sous" style="margin:0 0 24px">Il vous a été transmis par l’équipe CharabIA.</p>
        <div class="cx-row">
          <input id="code" class="f-in" autocomplete="off" autocapitalize="characters" spellcheck="false">
          <button type="submit" class="cx-btn" id="f-go">Accéder à la formation</button>
        </div>
        <p id="code-err" role="alert" class="cx-err"></p>
        <button type="button" id="retour" class="cx-lien">Changer de profil</button>
      </form>
    </div>
  </header>
''' + footer("connexion.html") + '''
</div>'''

CSS = """  .cx-hero { position: relative; min-height: 100svh; display: flex; align-items: center; color: #F3F0E9; overflow: hidden; isolation: isolate;
    background: #0B0D18 radial-gradient(120% 120% at 80% 20%, #1B45F2 0%, #0b1a6e 45%, #0B0D18 85%); }
  .cx-hero [hidden] { display: none !important; }
  .cx-halo { position: absolute; border-radius: 50%; filter: blur(70px); pointer-events: none; z-index: -1; }
  .cx-halo1 { width: 46vw; height: 46vw; left: -12vw; bottom: -18vw; background: rgba(92,134,255,.28); animation: cxFlotte1 18s ease-in-out infinite alternate; }
  .cx-halo2 { width: 30vw; height: 30vw; right: 6vw; top: 8vw; background: rgba(147,169,247,.18); animation: cxFlotte2 22s ease-in-out infinite alternate; }
  .cx-grain { position: absolute; inset: 0; z-index: -1; opacity: .06; pointer-events: none;
    background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='140' height='140'%3E%3Cfilter id='n'%3E%3CfeTurbulence baseFrequency='.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E"); }
  @keyframes cxFlotte1 { to { transform: translate(14vw,-8vw) scale(1.15); } }
  @keyframes cxFlotte2 { to { transform: translate(-10vw,10vw) scale(.9); } }
  .cx-in { position: relative; width: 100%; max-width: 1140px; margin: 0 auto; padding: clamp(120px,13vw,160px) 24px clamp(64px,7vw,104px); box-sizing: border-box; }
  .cx-a { opacity: 0; }
  .cx-pret .cx-a { opacity: 1; animation: cxMonte .8s cubic-bezier(.22,1,.36,1) var(--d,0s) both; }
  @keyframes cxMonte { from { opacity: 0; transform: translateY(18px); } to { opacity: 1; transform: none; } }
  .cx-entre { animation: cxMonte .55s cubic-bezier(.22,1,.36,1) both; }
  .cx-badge { display: flex; align-items: center; gap: 14px; margin: 0 0 18px; font-size: 13px; font-weight: 500; letter-spacing: .08em; text-transform: uppercase; color: rgba(243,240,233,.72); }
  .cx-rule { width: 32px; height: 1px; background: rgba(243,240,233,.5); transform-origin: left; animation: cxRegle .9s cubic-bezier(.22,1,.36,1) .3s both; }
  @keyframes cxRegle { from { transform: scaleX(0); } to { transform: scaleX(1); } }
  .cx-q { margin: 0 0 clamp(32px,4vw,48px); font-size: clamp(21px,2.4vw,31px); line-height: 1.3; font-weight: 500; letter-spacing: -.022em; }
  .cx-grid { display: grid; grid-template-columns: repeat(3, minmax(0,1fr)); gap: 16px; }
  .cx-card { --x: 50%; --y: 0%; position: relative; display: flex; flex-direction: column; align-items: flex-start; gap: 10px; text-align: left; font: inherit; color: #F3F0E9;
    background: rgba(243,240,233,.06); border: 1px solid rgba(243,240,233,.16); border-radius: 22px; padding: 26px 26px 26px; min-height: 260px; overflow: hidden;
    box-sizing: border-box; backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px);
    transition: background .25s ease, color .25s ease, border-color .25s ease, transform .35s cubic-bezier(.22,1,.36,1), box-shadow .35s ease; }
  .cx-card::before { content: ""; position: absolute; inset: 0; border-radius: inherit; pointer-events: none; opacity: 0; transition: opacity .3s ease;
    background: radial-gradient(260px circle at var(--x) var(--y), rgba(147,169,247,.28), transparent 70%); }
  .cx-card:hover::before { opacity: 1; }
  .cx-card > * { position: relative; }
  button.cx-card { cursor: pointer; border-color: rgba(243,240,233,.3); }
  button.cx-card:hover { background: rgba(243,240,233,.1); border-color: rgba(243,240,233,.5); transform: translateY(-4px); box-shadow: 0 24px 60px -20px rgba(5,6,12,.6); }
  button.cx-card:hover .cx-pill-on { background: #1B45F2; color: #F3F0E9; border-color: #1B45F2; }
  button.cx-card:focus-visible, .cx-btn:focus-visible, .cx-lien:focus-visible { outline: 3px solid #93A9F7; outline-offset: 3px; }
  .cx-off { color: rgba(243,240,233,.55); }
  .cx-off .cx-sous { color: rgba(243,240,233,.45); }
  .cx-off .cx-ico { stroke: rgba(243,240,233,.45); background: rgba(243,240,233,.04); }
  .cx-top { display: flex; width: 100%; align-items: center; justify-content: space-between; margin-bottom: 18px; }
  .cx-ico { width: 44px; height: 44px; padding: 10px; box-sizing: border-box; border-radius: 14px; background: rgba(243,240,233,.1); fill: none; stroke: #F3F0E9; stroke-width: 1.6; stroke-linecap: round; stroke-linejoin: round; }
  .cx-num { font-size: 13px; font-weight: 500; letter-spacing: .08em; text-transform: uppercase; color: rgba(243,240,233,.55); }
  .cx-titre { font-size: clamp(24px,2.4vw,30px); font-weight: 600; letter-spacing: -.02em; line-height: 1.15; }
  .cx-sous { font-size: 16px; line-height: 1.55; color: rgba(243,240,233,.75); }
  .cx-pill { margin-top: auto; font-size: 14px; font-weight: 600; padding: 9px 18px; border-radius: 99px; border: 1px solid rgba(243,240,233,.22); color: rgba(243,240,233,.6); transition: background .25s ease, color .25s ease, border-color .25s ease; }
  .cx-pill-on { background: #F3F0E9; color: #0B0D18; border-color: #F3F0E9; }
  .cx-form { max-width: 640px; background: rgba(243,240,233,.06); border: 1px solid rgba(243,240,233,.22); border-radius: 22px; padding: 28px 32px 26px;
    backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); box-shadow: 0 24px 60px -20px rgba(5,6,12,.6); }
  .cx-form .cx-top { margin-bottom: 0; }
  .cx-row { display: flex; flex-wrap: wrap; gap: 12px; }
  .f-in { flex: 1 1 220px; box-sizing: border-box; background: rgba(5,6,12,.3); border: 1px solid rgba(243,240,233,.3); border-radius: 99px; padding: 14px 22px;
    font: inherit; font-size: 17px; font-weight: 600; color: #F3F0E9; letter-spacing: .14em; text-transform: uppercase; transition: border-color .2s ease, box-shadow .2s ease; }
  .f-in:focus { outline: none; border-color: #93A9F7; box-shadow: 0 0 0 4px rgba(147,169,247,.25); }
  .f-in[aria-invalid="true"] { border-color: #FF8A80; animation: cxSecoue .35s ease; }
  @keyframes cxSecoue { 25% { transform: translateX(-6px); } 50% { transform: translateX(5px); } 75% { transform: translateX(-3px); } }
  .cx-btn { background: #F3F0E9; color: #0B0D18; font: inherit; font-size: 15.5px; font-weight: 600; padding: 14px 26px; border: 0; border-radius: 99px; cursor: pointer; transition: background .22s ease, color .22s ease; }
  .cx-btn:hover { background: #1B45F2; color: #F3F0E9; }
  .cx-err { margin: 10px 0 0; min-height: 1.2em; font-size: 14px; color: #FFB4AB; }
  .cx-lien { margin-top: 6px; background: none; border: 0; padding: 4px 0; font: inherit; font-size: 14.5px; font-weight: 600; color: rgba(243,240,233,.75); text-decoration: underline; text-underline-offset: 4px; cursor: pointer; }
  .cx-lien:hover { color: #F3F0E9; }
  @media (max-width: 860px) { .cx-grid { grid-template-columns: 1fr; } .cx-card { min-height: 0; } .cx-pill { margin-top: 10px; } .cx-top { margin-bottom: 8px; } .cx-halo1 { width: 90vw; height: 90vw; } .cx-halo2 { width: 60vw; height: 60vw; } }
  @media (prefers-reduced-motion: reduce) { .cx-pret .cx-a, .cx-entre, .cx-rule, .cx-halo, .f-in[aria-invalid="true"] { animation: none !important; } button.cx-card:hover { transform: none; } }
"""

JS = """<script>
(function(){
  var hero=document.querySelector('.cx-hero'), pret=function(){hero.classList.add('cx-pret');};
  if(document.fonts&&document.fonts.ready){document.fonts.ready.then(pret);setTimeout(pret,1500);}else pret();
  document.querySelectorAll(".cx-card").forEach(function(k){
    k.addEventListener("pointermove",function(ev){var r=k.getBoundingClientRect();k.style.setProperty("--x",(ev.clientX-r.left)+"px");k.style.setProperty("--y",(ev.clientY-r.top)+"px");});
  });
  var EMPREINTE="e59df4429e66af547a30e312e1ac66a7ad877b28009109b3ff84afb170e3f25d";
  var ETABS=""" + json.dumps(codes_etablissements.table(), ensure_ascii=False) + """;
  var PROFILS={
    benevole:{btn:"p-benevole",q:"Vous êtes bénévole",espace:"Espace bénévoles",go:"Accéder à la formation"},
    etablissement:{btn:"p-etab",q:"Vous êtes un établissement scolaire",espace:"Espace établissements",go:"Accéder à mes ateliers"}};
  var cur=null, p=document.getElementById("profils"), f=document.getElementById("acces"), c=document.getElementById("code"), e=document.getElementById("code-err");
  function ouvrir(k){var P=PROFILS[k];document.getElementById("cx-q").textContent=k?P.q:"Choisissez un profil";p.hidden=!!k;f.hidden=!k;
    if(k){cur=k;document.getElementById("f-espace").textContent=P.espace;document.getElementById("f-go").textContent=P.go;
      document.getElementById("f-ico").innerHTML=document.querySelector("#"+P.btn+" .cx-ico").outerHTML;c.value="";}
    var w=k?f:p;w.classList.remove("cx-entre");void w.offsetWidth;w.classList.add("cx-entre");
    if(k){c.focus();}else{e.textContent="";c.removeAttribute("aria-invalid");document.getElementById(PROFILS[cur].btn).focus();}}
  Object.keys(PROFILS).forEach(function(k){document.getElementById(PROFILS[k].btn).addEventListener("click",function(){ouvrir(k);});});
  document.getElementById("retour").addEventListener("click",function(){ouvrir(null);});
  function hex(buf){return Array.prototype.map.call(new Uint8Array(buf),function(x){return ("0"+x.toString(16)).slice(-2);}).join("");}
  f.addEventListener("submit",function(ev){ev.preventDefault();
    var v=c.value.replace(/\\s+/g,"").toUpperCase();
    if(!v){e.textContent="Saisissez le code transmis par CharabIA.";c.setAttribute("aria-invalid","true");return;}
    crypto.subtle.digest("SHA-256",new TextEncoder().encode(v)).then(function(h){
      h=hex(h);
      if(cur==="benevole"&&h===EMPREINTE){try{localStorage.setItem("charabia-acces-benevole","1");}catch(x){}location.href="/benevoles";return;}
      if(cur==="etablissement"&&ETABS[h]){try{localStorage.setItem("charabia-etab",JSON.stringify(ETABS[h]));}catch(x){}location.href="/espace-etablissement";return;}
      e.textContent="Ce code n’est pas valide. Vérifiez-le auprès de l’équipe CharabIA.";c.setAttribute("aria-invalid","true");c.select();
    });
  });
  var m=location.search.match(/profil=(benevole|etablissement)/); if(m) ouvrir(m[1]);
})();
</script>"""

def build():
    return page("Connexion — CharabIA", "#0B0D18", BODY, CSS, JS, desc="Espace membres de CharabIA : bénévoles, établissements scolaires et entreprises.")
