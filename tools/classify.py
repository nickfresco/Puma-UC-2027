import json,re,glob,collections
C=[]
for f in ['raw/ig_tvn.json','raw/ig_chv.json']:
    d=json.load(open(f))
    for x in d['c']:
        t,l=(x['t'],x['l']) if isinstance(x,dict) else x
        C.append(dict(medio=d['medio'],plat=d['plataforma'],link=d['link'],t=t,l=l))
for f in sorted(glob.glob('raw/*.txt')):
    L=open(f).read().strip().split('\n'); m,p,lk=L[0][1:].split('|')
    for s in L[1:]:
        a,b=s.split('|',1); C.append(dict(medio=m,plat=p,link=lk,t=b,l=int(a)))
POS=[r'linda',r'más linda',r'elegante',r'club serio',r'^bonita$',r'siiii es igual',r'prefiero que sea siempre igual',r'grande capit',r'mario lepe es cat',r'^buen modelo$',r'^simple']
def rx(ps,t): return any(re.search(p,t) for p in ps)
def cls(t):
    s=t.lower()
    if rx(POS,s): return 'Positivo','Valoración positiva / diseño clásico'
    if rx([r'barat',r'costar',r'precio',r'doble'],s): return 'Negativo','Precio'
    if rx([r'puma',r'diseñ',r'creativ',r'esfuerzo',r'voluntad',r'volundad',r'\bia\b',r'innova',r'original',r'imaginaci',r'trabaj',r'ganas',r'pasi[oó]n',r'flojo',r'novedos',r'cuello azul',r'marcas',r'under armour',r'cuello',r'bordao',r'chat gtp',r'cari[ñn]o',r'noventa',r'insignia',r'escudo',r'cruz\?'],s): return 'Negativo','Crítica al diseño / falta de esfuerzo de Puma'
    if rx([r'fr[ií][oa]',r'refri',r'nevera',r'hielo',r'congel',r'helad',r'helao',r'freezer',r'polar',r'🥶',r'🧊',r'ant[aá]rtida',r'no frost',r't[eé]rmica',r'chisporro',r'nieve',r'tirit',r'polo norte',r'impermeable',r'❄',r'☃',r'pascuero',r'c[aá]psula',r'holograma',r'pantalla'],s): return 'Negativo','Frío / refri / hielo (presentación y sponsor)'
    if rx([r'misma',r'mismo',r'igual',r'antes',r'diferencia',r'nuev',r'novedad',r'cambi',r'distint',r'a[ñn]os',r'20\d\d',r'iphone',r'resubido',r'vieja',r'copiar',r'\bfc\b',r'cubo',r'franja',r'trapo',r'trapero',r'todav[ií]a',r'before',r'60 segundos',r'hoy$',r'feria',r'n[uú]nero 90',r'diferente',r'importante',r'sorpresa',r'edici[oó]n especial'],s): return 'Negativo','"Es la misma de siempre" / sin novedad'
    if rx([r'equipo',r'monja',r'hincha',r'[ií]dolo',r'historia',r'nepe',r'2do',r'cotill',r'estadio',r'sotana',r'misa',r'pecho',r'pa ir',r'fome',r'lepe',r'rossel',r'zampedri',r'nacional',r'brillo',r'15 personas',r'50 weones',r'aplaudieron',r'cri cri',r'parmalat',r'1xbet',r'bice',r'guata',r'kast',r'meme',r'futurama',r'panam',r'n[uú]meros',r'zamperkin',r'rosell',r'pelo largo',r'cuicos',r'miguelito',r'malos recuerdos',r'copec',r'dockers',r'webeo',r'cabros'],s): return 'Negativo','Burlas de rivales / al club y la presentación'
    if rx([r'fea',r'feo',r'horrible',r'penca',r'charcha',r'rasca',r'ordinari',r'mierda',r'terrible',r'peeen',r'plop',r'🤮',r'una mier',r'lata',r'limpiar el piso',r'mal en peor',r'mira esa'],s): return 'Negativo','Rechazo general al diseño'
    return 'Neutro','Neutro / humor sin postura / otros'
for c in C: c['s'],c['tema']=cls(c['t'])
json.dump(C,open('comments_classified.json','w'),ensure_ascii=False,indent=0)
print(len(C))
print(collections.Counter(c['s'] for c in C))
print(collections.Counter(c['tema'] for c in C).most_common())
for c in C:
    if c['s']=='Positivo': print(c['s'][:3],c['l'],c['t'][:60])
