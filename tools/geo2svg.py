# Granice jednostek administracyjnych -> uproszczone ścieżki SVG: python tools/geo2svg.py at|cz
#  at: krajów związkowych – Statistik Austria (CC BY 4.0), oprac. Flooh Perlot
#  it: regionów – ISTAT (CC BY 4.0), oprac. openpolis/geojson-italy
#  nl: prowincji – CBS/PDOK (CC BY 4.0), oprac. cartomap/nl
#  sk: krajów – ÚGKK SR, Geoportál ZBGIS, oprac. drakh/slovakia-gps-data
#  si, de: regionów statystycznych / krajów związkowych – © EuroGeographics, Eurostat GISCO NUTS 2021
#  cz: krajów – ČÚZK INSPIRE „Územní správní jednotky” (CC BY 4.0), oprac. siwekm/czech-geojson
import json, math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
CC = sys.argv[1] if len(sys.argv) > 1 else 'at'

if CC == 'at':
    SRC, ENC = 'at_laender.json', 'latin-1'
    IDS = {'1': 'bgl', '2': 'ktn', '3': 'noe', '4': 'ooe', '5': 'sbg', '6': 'stm', '7': 'tir', '8': 'vbg', '9': 'wien'}
    REGION = {'wien': 'east', 'noe': 'east', 'bgl': 'east', 'ooe': 'north', 'sbg': 'north', 'stm': 'south', 'ktn': 'south', 'tir': 'west', 'vbg': 'west'}
    NAMES = {'wien': 'Wiedeń', 'noe': 'Dolna Austria', 'bgl': 'Burgenland', 'ooe': 'Górna Austria', 'sbg': 'Salzburg', 'stm': 'Styria', 'ktn': 'Karyntia', 'tir': 'Tyrol', 'vbg': 'Vorarlberg'}
    ORDER = ['vbg', 'tir', 'sbg', 'ooe', 'ktn', 'stm', 'noe', 'bgl', 'wien']
    LAT0 = 47.6
    CREDIT = 'Granice krajów związkowych: Statistik Austria (CC BY 4.0), oprac. Flooh Perlot, uproszczone.'
    ident = lambda f, rings: IDS[f['properties']['iso']]
elif CC == 'it':
    SRC, ENC = 'it_regioni.json', 'utf-8'
    IDS = {'01': 'pie', '02': 'vda', '03': 'lom', '04': 'taa', '05': 'ven', '06': 'fvg', '07': 'lig', '08': 'emr', '09': 'tos', '10': 'umb',
           '11': 'mar', '12': 'laz', '13': 'abr', '14': 'mol', '15': 'cam', '16': 'pug', '17': 'bas', '18': 'cal', '19': 'sic', '20': 'sar'}
    NAMES = {'pie': 'Piemont', 'vda': 'Dolina Aosty', 'lom': 'Lombardia', 'taa': 'Trydent-Górna Adyga', 'ven': 'Wenecja Euganejska',
             'fvg': 'Friuli-Wenecja Julijska', 'lig': 'Liguria', 'emr': 'Emilia-Romania', 'tos': 'Toskania', 'umb': 'Umbria', 'mar': 'Marche',
             'laz': 'Lacjum', 'abr': 'Abruzja', 'mol': 'Molise', 'cam': 'Kampania', 'pug': 'Apulia', 'bas': 'Basilicata', 'cal': 'Kalabria',
             'sic': 'Sycylia', 'sar': 'Sardynia'}
    # makroregiony wg podziału ISTAT (Nord-Ovest, Nord-Est, Centro; Sud i Isole połączone)
    REGION = {'pie': 'nw', 'vda': 'nw', 'lig': 'nw', 'lom': 'nw', 'taa': 'ne', 'ven': 'ne', 'fvg': 'ne', 'emr': 'ne',
              'tos': 'center', 'umb': 'center', 'mar': 'center', 'laz': 'center',
              'abr': 'south', 'mol': 'south', 'cam': 'south', 'pug': 'south', 'bas': 'south', 'cal': 'south', 'sic': 'south', 'sar': 'south'}
    ORDER = ['vda', 'pie', 'lig', 'lom', 'taa', 'ven', 'fvg', 'emr', 'tos', 'umb', 'mar', 'laz', 'abr', 'mol', 'cam', 'pug', 'bas', 'cal', 'sic', 'sar']
    LAT0 = 42.0
    CREDIT = 'Granice regionów: ISTAT (CC BY 4.0), oprac. openpolis/geojson-italy, uproszczone.'
    ident = lambda f, rings: IDS[f['properties']['reg_istat_code']]
elif CC == 'nl':
    SRC, ENC = 'nl_provincies.json', 'utf-8'
    IDS = {'PV20': 'gr', 'PV21': 'fr', 'PV22': 'dr', 'PV23': 'ov', 'PV24': 'fl', 'PV25': 'ge', 'PV26': 'ut', 'PV27': 'nh', 'PV28': 'zh', 'PV29': 'ze', 'PV30': 'nb', 'PV31': 'li'}
    NAMES = {'gr': 'Groningen', 'fr': 'Fryzja', 'dr': 'Drenthe', 'ov': 'Overijssel', 'fl': 'Flevoland', 'ge': 'Geldria', 'ut': 'Utrecht',
             'nh': 'Holandia Północna', 'zh': 'Holandia Południowa', 'ze': 'Zelandia', 'nb': 'Brabancja Północna', 'li': 'Limburgia'}
    # makroregiony wg landsdelen CBS (NUTS 1)
    REGION = {'gr': 'north', 'fr': 'north', 'dr': 'north', 'ov': 'east', 'fl': 'east', 'ge': 'east', 'ut': 'west', 'nh': 'west', 'zh': 'west', 'ze': 'west', 'nb': 'south', 'li': 'south'}
    ORDER = ['fr', 'gr', 'dr', 'nh', 'fl', 'ov', 'zh', 'ut', 'ge', 'ze', 'nb', 'li']
    LAT0 = 52.2
    CREDIT = 'Granice prowincji: CBS/PDOK (CC BY 4.0), oprac. cartomap/nl, uproszczone.'
    ident = lambda f, rings: IDS[f['properties']['statcode']]
elif CC == 'sk':
    SRC, ENC = 'sk_kraje.json', 'utf-8'
    IDS = {1: 'ba', 2: 'tt', 3: 'tn', 4: 'nr', 5: 'za', 6: 'bb', 7: 'po', 8: 'ke'}
    NAMES = {'ba': 'Kraj bratysławski', 'tt': 'Kraj trnawski', 'tn': 'Kraj trenczyński', 'nr': 'Kraj nitrzański',
             'za': 'Kraj żyliński', 'bb': 'Kraj bańskobystrzycki', 'po': 'Kraj preszowski', 'ke': 'Kraj koszycki'}
    # makroregiony wg NUTS 2: Bratysława, Słowacja Zachodnia, Środkowa i Wschodnia
    REGION = {'ba': 'bratislava', 'tt': 'west', 'tn': 'west', 'nr': 'west', 'za': 'center', 'bb': 'center', 'po': 'east', 'ke': 'east'}
    ORDER = ['ba', 'tt', 'nr', 'tn', 'za', 'bb', 'po', 'ke']
    LAT0 = 48.7
    CREDIT = 'Granice krajów: ÚGKK SR, Geoportál ZBGIS, oprac. drakh/slovakia-gps-data, uproszczone.'
    ident = lambda f, rings: IDS[f['properties']['IDN4']]
elif CC == 'li':
    SRC, ENC = 'li_gemeinden.json', 'utf-8'
    IDS = {'LI-01': 'bal', 'LI-02': 'esc', 'LI-03': 'gam', 'LI-04': 'mau', 'LI-05': 'pla', 'LI-06': 'rug', 'LI-07': 'sch', 'LI-08': 'she',
           'LI-09': 'trs', 'LI-10': 'tbg', 'LI-11': 'vad'}
    NAMES = {'bal': 'Balzers', 'esc': 'Eschen', 'gam': 'Gamprin', 'mau': 'Mauren', 'pla': 'Planken', 'rug': 'Ruggell', 'sch': 'Schaan',
             'she': 'Schellenberg', 'trs': 'Triesen', 'tbg': 'Triesenberg', 'vad': 'Vaduz'}
    # dwa historyczne okręgi: Oberland (dawne hrabstwo Vaduz) i Unterland (dawne władztwo Schellenberg)
    REGION = {'bal': 'oberland', 'trs': 'oberland', 'tbg': 'oberland', 'vad': 'oberland', 'sch': 'oberland', 'pla': 'oberland',
              'esc': 'unterland', 'gam': 'unterland', 'mau': 'unterland', 'rug': 'unterland', 'she': 'unterland'}
    ORDER = ['rug', 'she', 'mau', 'gam', 'esc', 'sch', 'pla', 'vad', 'tbg', 'trs', 'bal']
    LAT0 = 47.15
    CREDIT = 'Granice gmin: OpenStreetMap (ODbL) przez geoBoundaries, uproszczone.'
    ident = lambda f, rings: IDS[f['properties']['shapeISO']]
elif CC == 'lt':
    SRC, ENC = 'lt_apskritys.json', 'utf-8'
    IDS = {'LT-VL': 'vil', 'LT-KU': 'kau', 'LT-PN': 'pan', 'LT-UT': 'ute', 'LT-KL': 'kla', 'LT-TE': 'tel', 'LT-SA': 'sia', 'LT-TA': 'tau',
           'LT-AL': 'aly', 'LT-MR': 'mar'}
    NAMES = {'vil': 'Okręg wileński', 'kau': 'Okręg kowieński', 'pan': 'Okręg poniewieski', 'ute': 'Okręg uciański', 'kla': 'Okręg kłajpedzki',
             'tel': 'Okręg telszański', 'sia': 'Okręg szawelski', 'tau': 'Okręg tauroski', 'aly': 'Okręg olicki', 'mar': 'Okręg mariampolski'}
    # grupy: Wilno; Środek i wschód (Auksztota); Zachód (Żmudź i wybrzeże); Południe (Dzukija i Suwalszczyzna)
    REGION = {'vil': 'vilnius', 'kau': 'center', 'pan': 'center', 'ute': 'center', 'kla': 'west', 'tel': 'west', 'sia': 'west', 'tau': 'west',
              'aly': 'south', 'mar': 'south'}
    ORDER = ['kla', 'tel', 'sia', 'tau', 'pan', 'ute', 'kau', 'mar', 'aly', 'vil']
    LAT0 = 55.2
    CREDIT = 'Granice okręgów: OpenStreetMap (ODbL) przez geoBoundaries, uproszczone.'
    ident = lambda f, rings: IDS[f['properties']['shapeISO']]
elif CC == 'mt':
    SRC, ENC = 'mt_dystrykty.json', 'utf-8'
    NAMES = {'shb': 'Dystrykt Portu Południowego', 'nhb': 'Dystrykt Portu Północnego', 'sea': 'Dystrykt Południowo-Wschodni',
             'wes': 'Dystrykt Zachodni', 'nor': 'Dystrykt Północny', 'goz': 'Gozo i Comino'}
    # grupy: Valletta i porty, Północ i zachód, Południowy wschód, Gozo
    REGION = {'shb': 'harbour', 'nhb': 'harbour', 'nor': 'northwest', 'wes': 'northwest', 'sea': 'southeast', 'goz': 'gozo'}
    ORDER = ['goz', 'nor', 'wes', 'nhb', 'shb', 'sea']
    LAT0 = 35.95
    CREDIT = 'Granice dystryktów: rady lokalne z geoBoundaries (d-maps.com, domena publiczna), połączone i uproszczone.'
    ident = lambda f, rings: f['properties']['district']
elif CC == 'ee':
    SRC, ENC = 'ee_maakonnad.json', 'utf-8'
    IDS = {'EE-37': 'har', 'EE-70': 'rap', 'EE-51': 'jar', 'EE-59': 'lvi', 'EE-44': 'ivi', 'EE-39': 'hii', 'EE-74': 'saa', 'EE-57': 'lae',
           'EE-67': 'par', 'EE-78': 'tar', 'EE-49': 'jog', 'EE-65': 'pol', 'EE-86': 'vor', 'EE-82': 'val', 'EE-84': 'vil'}
    NAMES = {'har': 'Prowincja Harju', 'rap': 'Prowincja Rapla', 'jar': 'Prowincja Järva', 'lvi': 'Prowincja Lääne-Viru', 'ivi': 'Prowincja Ida-Viru',
             'hii': 'Prowincja Hiiu', 'saa': 'Prowincja Saare', 'lae': 'Prowincja Lääne', 'par': 'Prowincja Pärnu', 'tar': 'Prowincja Tartu',
             'jog': 'Prowincja Jõgeva', 'pol': 'Prowincja Põlva', 'vor': 'Prowincja Võru', 'val': 'Prowincja Valga', 'vil': 'Prowincja Viljandi'}
    # grupy wg NUTS 3: Tallinn z Harju; Środek (Kesk-Eesti) z Kirde-Eesti; Zachód z wyspami; Południe
    REGION = {'har': 'tallinn', 'rap': 'east', 'jar': 'east', 'lvi': 'east', 'ivi': 'east', 'hii': 'west', 'saa': 'west', 'lae': 'west',
              'par': 'west', 'tar': 'south', 'jog': 'south', 'pol': 'south', 'vor': 'south', 'val': 'south', 'vil': 'south'}
    ORDER = ['har', 'rap', 'jar', 'lvi', 'ivi', 'hii', 'saa', 'lae', 'par', 'vil', 'jog', 'tar', 'pol', 'val', 'vor']
    LAT0 = 58.7
    CREDIT = 'Granice prowincji: OpenStreetMap (ODbL) przez geoBoundaries, uproszczone.'
    ident = lambda f, rings: IDS[f['properties']['shapeISO']]
elif CC == 'si':
    SRC, ENC = 'si_regije.json', 'utf-8'
    IDS = {'SI031': 'pom', 'SI032': 'pod', 'SI033': 'kor', 'SI034': 'sav', 'SI035': 'zas', 'SI036': 'pos', 'SI037': 'jvs', 'SI038': 'pri',
           'SI041': 'osr', 'SI042': 'gor', 'SI043': 'gos', 'SI044': 'obk'}
    NAMES = {'pom': 'Region pomurski', 'pod': 'Region podrawski', 'kor': 'Region koroški', 'sav': 'Region sawiński', 'zas': 'Region zasawski',
             'pos': 'Region posawski', 'jvs': 'Słowenia Płd.-Wschodnia', 'pri': 'Region primorsko-notrański', 'osr': 'Region środkowosłoweński',
             'gor': 'Region gorenjski', 'gos': 'Region goriški', 'obk': 'Region nadmorsko-krasowy'}
    # grupy wg krain historycznych: Przymorze, Kraina z Lublaną, Dolenjska z Posawiem, Styria z Karyntią i Prekmuriem
    REGION = {'gos': 'west', 'obk': 'west', 'pri': 'west', 'osr': 'center', 'gor': 'center', 'zas': 'center', 'jvs': 'south', 'pos': 'south',
              'pod': 'east', 'sav': 'east', 'kor': 'east', 'pom': 'east'}
    ORDER = ['gor', 'gos', 'obk', 'pri', 'osr', 'zas', 'jvs', 'pos', 'kor', 'sav', 'pod', 'pom']
    LAT0 = 46.1
    CREDIT = 'Granice regionów statystycznych: © EuroGeographics, Eurostat GISCO (NUTS 2021), uproszczone.'
    ident = lambda f, rings: IDS[f['properties']['NUTS_ID']]
elif CC == 'de':
    SRC, ENC = 'de_laender.json', 'utf-8'
    IDS = {'DEF': 'sh', 'DE6': 'hh', 'DE5': 'hb', 'DE9': 'ni', 'DE8': 'mv', 'DE3': 'be', 'DE4': 'bb', 'DEE': 'st', 'DED': 'sn', 'DEG': 'th',
           'DEA': 'nw', 'DE7': 'he', 'DEB': 'rp', 'DEC': 'sl', 'DE1': 'bw', 'DE2': 'by'}
    NAMES = {'sh': 'Szlezwik-Holsztyn', 'hh': 'Hamburg', 'hb': 'Brema', 'ni': 'Dolna Saksonia', 'mv': 'Meklemburgia-Pomorze Przednie',
             'be': 'Berlin', 'bb': 'Brandenburgia', 'st': 'Saksonia-Anhalt', 'sn': 'Saksonia', 'th': 'Turyngia', 'nw': 'Nadrenia Płn.-Westfalia',
             'he': 'Hesja', 'rp': 'Nadrenia-Palatynat', 'sl': 'Saara', 'bw': 'Badenia-Wirtembergia', 'by': 'Bawaria'}
    # grupy: Północ, Wschód (dawna NRD z Berlinem), Zachód, Południe
    REGION = {'sh': 'north', 'hh': 'north', 'hb': 'north', 'ni': 'north', 'mv': 'north', 'be': 'east', 'bb': 'east', 'st': 'east', 'sn': 'east',
              'th': 'east', 'nw': 'west', 'he': 'west', 'rp': 'west', 'sl': 'west', 'bw': 'south', 'by': 'south'}
    ORDER = ['sh', 'ni', 'mv', 'bb', 'st', 'sn', 'th', 'nw', 'he', 'rp', 'sl', 'bw', 'by', 'hh', 'hb', 'be']
    LAT0 = 51.0
    CREDIT = 'Granice krajów związkowych: © EuroGeographics, Eurostat GISCO (NUTS 2021), uproszczone.'
    ident = lambda f, rings: IDS[f['properties']['NUTS_ID']]
else:
    SRC, ENC = 'cz_kraje.json', 'utf-8'
    # punkt wewnątrz każdego kraju (stolica kraju; dla środkowoczeskiego Kolín, bo Praga jest enklawą)
    PTS = {'pha': (14.42, 50.08), 'stc': (15.20, 50.03), 'kvk': (12.87, 50.23), 'plk': (13.38, 49.75), 'jck': (14.47, 48.97),
           'ulk': (14.03, 50.66), 'lbk': (15.05, 50.77), 'hkk': (15.83, 50.21), 'pak': (15.78, 49.95), 'vys': (15.59, 49.40),
           'jmk': (16.61, 49.20), 'olk': (17.25, 49.59), 'zlk': (17.67, 49.23), 'msk': (18.29, 49.83)}
    NAMES = {'pha': 'Praga', 'stc': 'Kraj środkowoczeski', 'kvk': 'Kraj karlowarski', 'plk': 'Kraj pilzneński', 'jck': 'Kraj południowoczeski',
             'ulk': 'Kraj usteński', 'lbk': 'Kraj liberecki', 'hkk': 'Kraj hradecki', 'pak': 'Kraj pardubicki', 'vys': 'Kraj Wysoczyna',
             'jmk': 'Kraj południowomorawski', 'olk': 'Kraj ołomuniecki', 'zlk': 'Kraj zliński', 'msk': 'Kraj morawsko-śląski'}
    REGION = {'pha': 'center', 'stc': 'center', 'kvk': 'west', 'plk': 'west', 'jck': 'west', 'ulk': 'north', 'lbk': 'north', 'hkk': 'north',
              'pak': 'north', 'vys': 'moravia', 'jmk': 'moravia', 'olk': 'moravia', 'zlk': 'moravia', 'msk': 'moravia'}
    ORDER = ['kvk', 'plk', 'jck', 'ulk', 'lbk', 'hkk', 'pak', 'stc', 'pha', 'vys', 'jmk', 'olk', 'zlk', 'msk']
    LAT0 = 49.8
    CREDIT = 'Granice krajów: ČÚZK, INSPIRE Územní správní jednotky (CC BY 4.0), uproszczone.'

    def inside(pt, ring):
        x, y = pt; c = False
        for i in range(len(ring)):
            x1, y1 = ring[i][:2]; x2, y2 = ring[i - 1][:2]
            if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
                c = not c
        return c

    def ident(f, rings):
        outer = rings[0][0]
        for k, p in PTS.items():
            if inside(p, outer) and not any(inside(p, h) for h in rings[0][1:]):
                return k
        raise SystemExit('nie rozpoznano kraju')

d = json.load(open(os.path.join(HERE, SRC), encoding=ENC))
k = math.cos(math.radians(LAT0))

def polys(f):
    g = f['geometry']
    return g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]

pts = [p for f in d['features'] for poly in polys(f) for ring in poly for p in ring]
xs = [p[0] * k for p in pts]; ys = [-p[1] for p in pts]
minx, maxx, miny, maxy = min(xs), max(xs), min(ys), max(ys)
W = 1000.0; s = W / (maxx - minx); H = (maxy - miny) * s; pad = 6
proj = lambda p: ((p[0] * k - minx) * s + pad, (-p[1] - miny) * s + pad)

def area(r):
    return sum(r[i][0] * r[(i + 1) % len(r)][1] - r[(i + 1) % len(r)][0] * r[i][1] for i in range(len(r))) / 2

states = []
for f in d['features']:
    P = polys(f)
    sid = ident(f, P)
    parts = []; big = None; bigA = 0
    for poly in P:
        for ri, ring in enumerate(poly):
            pr = [proj(p) for p in ring]
            out = [pr[0]]
            for q in pr[1:]:
                if math.hypot(q[0] - out[-1][0], q[1] - out[-1][1]) >= {'at': 1.2, 'cz': 3.0, 'nl': 2.0, 'sk': 2.5, 'si': 2.0, 'de': 3.0, 'ee': 2.0, 'mt': 0.8, 'li': 1.5, 'lt': 2.0}.get(CC, 3.0):
                    out.append(q)
            if len(out) < 4:
                continue
            parts.append('M' + 'L'.join(f'{x:.0f},{y:.0f}' for x, y in out) + 'Z')
            A = abs(area(out))
            if ri == 0 and A > bigA:
                bigA = A; big = out
    cx = sum(p[0] for p in big) / len(big); cy = sum(p[1] for p in big) / len(big)
    states.append({'id': sid, 'name': NAMES[sid], 'region': REGION[sid], 'd': ''.join(parts), 'cx': round(cx), 'cy': round(cy)})
assert len({x['id'] for x in states}) == len(NAMES), 'brak lub duplikat jednostki'
states.sort(key=lambda x: ORDER.index(x['id']))
data = {'w': round(W + 2 * pad), 'h': round(H + 2 * pad), 'states': states, 'credit': CREDIT}
out = os.path.join(HERE, '..', 'content-src', CC, 'map.json')
os.makedirs(os.path.dirname(out), exist_ok=True)
json.dump(data, open(out, 'w', encoding='utf-8'), ensure_ascii=False)
print('OK', CC, data['w'], data['h'], os.path.getsize(out))
