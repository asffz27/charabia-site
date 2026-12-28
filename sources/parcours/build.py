import json, sys
d = json.load(open('data2.json'))
js = "\n".join(f"var {k} = {json.dumps(d[k], ensure_ascii=False)};" for k in ('REFS','THEMES','BANK','DIAG','FINAL'))
t = open('template.html').read().replace('/*__DATA__*/', js)
url = sys.argv[1] if len(sys.argv) > 1 else '__SHEETS_URL__'
t = t.replace('"__SHEETS_URL__"', json.dumps(url))
open('parcours.html', 'w').write(t)
print(len(t))
