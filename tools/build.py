"""Builds site/index.html from template.html and the data files.
Update site/data/clipping.json (rows from the grid) and comments_classified.json, then run: python3 tools/build.py"""
import json, pathlib
B = pathlib.Path(__file__).parent.parent
clip = json.loads((B / 'data/clipping.json').read_text())
com = json.loads((B / 'tools/comments_classified.json').read_text())
comments = [dict(medio=c['medio'], plat=c['plat'], t=c['t'], l=c['l'], s=c['s'], tema=c['tema']) for c in com]
(B / 'data/comments.json').write_text(json.dumps(comments, ensure_ascii=False, indent=0))

convocados = ["La Tercera", "RedGol", "Mundo Cracks", "CNN Chile", "TVN", "CHV", "TNT Sports", "Mega", "ESPN",
              "Radio ADN", "Bolavip", "Minuto 90", "Frecuencia Cruzada", "Dap Media", "DLT", "En Cancha", "BioBio",
              "LUN", "Emol", "La Cuarta", "Somos la Cábala", "DirecTV", "DSports", "Red Noticias Chile",
              "Radio Sports", "Señal Deportiva", "Canal 13", "Cooperativa"]
alias = {}

meta = dict(
    fuentes="Grilla de Clipping PUMA (Grilla PR v25), Simbiu MediaStation para TV y radio, y comentarios públicos de Instagram de los medios clipeados.",
    corte="9 de diciembre de 2026",
    pendiente="comentarios de TikTok, X y Facebook (requieren sesión iniciada); ediciones impresas del 10/12")
D = dict(clipping=clip, comments=comments, convocados=convocados, alias=alias, meta=meta)
html = (B / 'tools/template.html').read_text().replace('/*DATA*/', json.dumps(D, ensure_ascii=False).replace('</', '<\\/'))
(B / 'index.html').write_text(html)
print('ok', len(clip), 'piezas,', len(comments), 'comentarios')
