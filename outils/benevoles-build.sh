cd /home/claude/benevoles && python3 - <<'PY'
import re
P='/home/claude/parcours2/'
t=open(P+'template.html').read()
head=t[:t.index('<style>')].replace('Socle commun de l’IA · Parcours en ligne · CharabIA','Formation des animateurs · CharabIA')
head=re.sub(r'<meta name="description"[^>]*>','<meta name="robots" content="noindex, nofollow">',head)+'<link rel="preconnect" href="https://i.ytimg.com">\n'
# accès réservé : sans le code saisi sur /connexion, retour à la page de connexion
head+='<script>try{if(localStorage.getItem("charabia-acces-benevole")!=="1")location.replace("/connexion?profil=benevole");}catch(e){}</script>\n'
css=open('base.css').read()+open('extra.css').read()+open(P+'site_nav_b.css').read()+"""
.nav-bar a,.nav-bar a:hover{text-decoration:none!important}
.nav-bar{line-height:normal;min-height:0!important}.nav-bar .nav-cta{min-height:0;display:block}
.nav-bar.solid{background:rgba(11,13,24,.94)!important}
.ile{position:fixed!important;top:76px!important;left:50%!important;transform:translateX(-50%)!important;z-index:49;box-shadow:0 8px 24px rgba(5,6,12,.28);background:rgba(11,13,24,.86)!important;backdrop-filter:blur(16px);-webkit-backdrop-filter:blur(16px);max-width:min(440px,calc(100vw - 32px))!important}
.ile-panel{top:128px!important}
.ile[hidden]{display:none!important}
main{padding-top:152px}
#app>.dark:first-child,#app>.stack>.dark:first-child{margin-top:-152px}
"""
nav=open(P+'site_nav_b.html').read()+'\n<button type="button" class="ile" id="ile" aria-expanded="false" aria-controls="ile-panel" aria-label="Progression et sommaire"><span class="ile-anneau" aria-hidden="true"></span><span class="ile-lib">Sommaire</span><span class="ile-pct">0 %</span></button>\n<div class="ile-panel" id="ile-panel" hidden></div>'
js=open('app.js').read().replace('__Q_IA__',open('q_ia.json').read()).replace('__SHEETS_URL__','https://script.google.com/macros/s/AKfycbxXlmcUTrmXg_m8rfo3tNYyr-OBqShJcyUZZvS1Q1JsaBY6WO522UurdEC4buMPSEHh0w/exec')
open('/home/claude/charabia-site/dist/benevoles.html','w').write(head+'<style>'+css+'</style>\n</head>\n<body>\n'+nav+'\n<main><div class="wrap" id="app"></div></main>\n<footer><div class="wrap row" style="justify-content:space-between"><span>CharabIA · Formation des animateurs</span><span>Vidéos : 3Blue1Brown (Grant Sanderson)</span></div></footer>\n<script>'+js+'</script>\n'+open(P+'site_nav_b.js').read()+'\n<script src="/js/shader-gradient.js"></script>\n</body>\n</html>\n')
PY
