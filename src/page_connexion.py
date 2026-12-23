from common import nav, page

CARTE = "display:flex;flex-direction:column;gap:10px;text-align:left;background:#F3F0E9;border:0;padding:32px 28px;min-height:190px;font:inherit;color:#0B0D18"

BODY = f'''<div style="background:#F3F0E9;min-height:100svh;overflow-x:hidden">
{nav("connexion.html")}

  <header style="padding:clamp(112px,12vw,152px) 24px clamp(32px,4vw,48px)">
    <div style="max-width:1140px;margin:0 auto">
      <p style="margin:0 0 22px;font-size:17px;font-weight:600;color:#1B45F2">Espace membres</p>
      <h1 style="margin:0;font-size:clamp(40px,6vw,80px);line-height:1;letter-spacing:-0.035em;font-weight:600">Je suis…</h1>
    </div>
  </header>

  <main style="padding:0 24px clamp(90px,11vw,150px)">
    <div style="max-width:1140px;margin:0 auto">
      <div class="profils">
        <button type="button" id="p-benevole" class="profil" aria-expanded="false" aria-controls="acces" style="{CARTE};cursor:pointer">
          <span style="font-size:clamp(24px,2.6vw,32px);font-weight:600;letter-spacing:-0.02em">Un bénévole</span>
          <span style="font-size:16px;line-height:1.55;color:#585463">Accéder à la formation des animateurs.</span>
        </button>
        <div class="profil off" aria-disabled="true" style="{CARTE}">
          <span style="font-size:clamp(24px,2.6vw,32px);font-weight:600;letter-spacing:-0.02em">Un établissement scolaire</span>
          <span style="font-size:16px;line-height:1.55;color:#585463">Bientôt disponible.</span>
        </div>
        <div class="profil off" aria-disabled="true" style="{CARTE}">
          <span style="font-size:clamp(24px,2.6vw,32px);font-weight:600;letter-spacing:-0.02em">Une entreprise</span>
          <span style="font-size:16px;line-height:1.55;color:#585463">Bientôt disponible.</span>
        </div>
      </div>

      <form id="acces" hidden novalidate style="margin-top:40px;max-width:560px">
        <label for="code" style="display:block;font-size:14.5px;font-weight:600;margin-bottom:8px">Code d’accès des bénévoles</label>
        <div style="display:flex;flex-wrap:wrap;gap:12px">
          <input id="code" class="f-in" autocomplete="off" autocapitalize="characters" spellcheck="false" style="flex:1 1 240px">
          <button type="submit" style="background:#0B0D18;color:#F3F0E9;font:inherit;font-size:15.5px;font-weight:600;padding:14px 28px;border:0;border-radius:99px;cursor:pointer" style-hover="background:#1B45F2;color:#F3F0E9">Accéder à la formation</button>
        </div>
        <p id="code-err" role="alert" style="margin:10px 0 0;font-size:14px;color:#B42318"></p>
      </form>
    </div>
  </main>
</div>'''

CSS = """  .profils { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1px; background: rgba(11,13,24,0.14); border: 1px solid rgba(11,13,24,0.14); border-radius: 22px; overflow: hidden; }
  .profil { transition: background 0.2s ease; }
  button.profil:hover, button.profil[aria-expanded="true"] { background: #EAE6DC !important; }
  button.profil:focus-visible { outline: 3px solid #1B45F2; outline-offset: -3px; }
  .profil.off { opacity: .55; }
  .f-in { box-sizing: border-box; background: #F3F0E9; border: 1px solid rgba(11,13,24,0.2); border-radius: 12px; padding: 13px 14px; font: inherit; font-size: 16px; color: #0B0D18; letter-spacing: .06em; text-transform: uppercase; }
  .f-in:focus { outline: none; border-color: #1B45F2; box-shadow: 0 0 0 3px rgba(27,69,242,0.18); }
  .f-in[aria-invalid="true"] { border-color: #B42318; }
  @media (max-width: 760px) { .profils { grid-template-columns: 1fr; } }
"""

JS = """<script>
(function(){
  var EMPREINTE="e59df4429e66af547a30e312e1ac66a7ad877b28009109b3ff84afb170e3f25d";
  var b=document.getElementById("p-benevole"), f=document.getElementById("acces"), c=document.getElementById("code"), e=document.getElementById("code-err");
  b.addEventListener("click",function(){var o=b.getAttribute("aria-expanded")!=="true";b.setAttribute("aria-expanded",o?"true":"false");f.hidden=!o;if(o)c.focus();});
  function hex(buf){return Array.prototype.map.call(new Uint8Array(buf),function(x){return ("0"+x.toString(16)).slice(-2);}).join("");}
  f.addEventListener("submit",function(ev){ev.preventDefault();
    var v=c.value.replace(/\\s+/g,"").toUpperCase();
    if(!v){e.textContent="Saisissez le code transmis par CharabIA.";c.setAttribute("aria-invalid","true");return;}
    crypto.subtle.digest("SHA-256",new TextEncoder().encode(v)).then(function(h){
      if(hex(h)===EMPREINTE){try{localStorage.setItem("charabia-acces-benevole","1");}catch(x){}location.href="/benevoles";}
      else{e.textContent="Ce code n’est pas valide. Vérifiez-le auprès de l’équipe CharabIA.";c.setAttribute("aria-invalid","true");c.select();}
    });
  });
  if(location.search.indexOf("profil=benevole")>-1) b.click();
})();
</script>"""

def build():
    return page("Connexion — CharabIA", "#F3F0E9", BODY, CSS, JS, desc="Espace membres de CharabIA : bénévoles, établissements scolaires et entreprises.")
