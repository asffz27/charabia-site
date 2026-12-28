import sys,re
import os; R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'); sys.path.insert(0,os.path.join(R,'src'))
import common
html=common.nav('connexion.html')
html,rules=common.hover_to_css(html)
html=re.sub(r'\bhv(\d+)',r'snv\1',html); rules=re.sub(r'\.hv(\d+)',r'.snv\1',rules)
html=re.sub(r'href="index\.html(#top)?"','href="/"',html)
html=re.sub(r'href="parcours\.html#top"','href="/parcours"',html)
html=re.sub(r'href="([a-z-]+)\.html"',r'href="/\1"',html)
src=open(os.path.join(R,'src','common.py')).read()
a=src.index('  .nav-toggle { display: none; }'); b=src.index('"""',a)
css=src[a:b]
script=re.search(r'<script>[\s\S]*?</script>',html).group(0)
nav=html.replace(script,'')
open('site_nav_b.html','w').write(nav.strip()); open('site_nav_b.css','w').write(rules+"\n"+css); open('site_nav_b.js','w').write(script)
print(nav[:300]); print(len(nav), rules[:200])
