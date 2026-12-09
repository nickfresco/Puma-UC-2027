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

learnings = [
    dict(h="Alcance sólido en medios deportivos", p="El lanzamiento logró presencia en TV (TNT Sports y TVN 24 Horas), radio (ADN) y los principales sitios y cuentas deportivas, con mayoría de piezas Tier 1 y la camiseta nombrada en todos los títulos."),
    dict(h="La conversación se concentró en la falta de novedad", r=True, p="Cerca de 9 de cada 10 comentarios fueron negativos. El reclamo central es que el diseño se parece a los años anteriores (\"Antes/Antes\"). Parte de esa crítica apunta directo a Puma por falta de esfuerzo o creatividad."),
    dict(h="La puesta en escena se volvió meme", r=True, p="La presentación de Mario Lepe desde una cápsula tipo refrigerador y el logo del sponsor generaron decenas de bromas sobre frío y hielo. El recurso dio visibilidad, pero el tono fue de burla más que de celebración."),
    dict(h="La crítica llegó a la prensa", r=True, p="La Hora publicó una nota sobre la polémica entre los hinchas y RedGol tituló \"¿Cambió algo?\". El relato de redes empezó a influir en la cobertura editorial."),
    dict(h="Hay un ángulo positivo para potenciar", p="Los comentarios favorables valoran la sobriedad y el respeto por el diseño clásico (\"menos es más\", \"club serio\"). Para próximos lanzamientos conviene explicar desde el inicio los detalles del homenaje a los 90 años, para que la continuidad se lea como decisión y no como falta de cambio."),
    dict(h="Medios convocados por activar", p="Medios como La Tercera, Mega, Canal 13, CNN, ESPN, BioBio y LUN aún no registran publicación. Conviene hacer seguimiento con material de apoyo (fotos de detalle, historia del diseño) y revisar las ediciones impresas del 10 de diciembre."),
]
meta = dict(
    fuentes="Grilla de Clipping PUMA (Grilla PR v25), Simbiu MediaStation para TV y radio, y comentarios públicos de Instagram de los medios clipeados.",
    corte="9 de diciembre de 2026",
    pendiente="comentarios de TikTok, X y Facebook (requieren sesión iniciada); ediciones impresas del 10/12")
D = dict(clipping=clip, comments=comments, convocados=convocados, alias=alias, learnings=learnings, meta=meta)
html = (B / 'tools/template.html').read_text().replace('/*DATA*/', json.dumps(D, ensure_ascii=False).replace('</', '<\\/'))
(B / 'index.html').write_text(html)
print('ok', len(clip), 'piezas,', len(comments), 'comentarios')
