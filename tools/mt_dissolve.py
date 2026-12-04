# Łączy 68 rad lokalnych Malty (geoBoundaries, d-maps.com, domena publiczna) w 6 dystryktów statystycznych NSO.
# Usuwa wspólne krawędzie sąsiednich gmin i skleja pozostałe w pierścienie. Wynik: tools/mt_dystrykty.json
import json, os, collections
HERE = os.path.dirname(os.path.abspath(__file__))
D = {
 'shb': ['Valletta', 'Birgu', 'Bormla', 'Isla', 'Floriana', 'Kalkara', 'Fgura', 'Marsa', 'Paola', "Saint Lucia's", 'Tarxien', 'Xagħra', 'Żabbar', 'Luqa'],  # w danych źródłowych nazwy Xgħajra i Xagħra są zamienione
 'nhb': ['Birkirkara', 'Gżira', 'Ħamrun', 'Msida', 'Pembroke', 'Pietà', 'Qormi', 'Saint John', 'Santa Venera', "Saint Julian's", 'Swieqi', "Ta' Xbiex", 'Sliema'],
 'sea': ['Birżebbuġa', 'Għaxaq', 'Gudja', 'Kirkop', 'Marsaskala', 'Marsaxlokk', 'Mqabba', 'Qrendi', 'Safi', 'Żejtun', 'Żurrieq'],
 'wes': ['Attard', 'Balzan', 'Dingli', 'Iklin', 'Lija', 'Mdina', 'Mtarfa', 'Rabat Malta', 'Siġġiewi', 'Żebbuġ Malta'],
 'nor': ['Għargħur', 'Mellieħa', 'Mġarr', 'Mosta', 'Naxxar', "Saint Paul's Bay"],
 'goz': ['Fontana', 'Ghajnsielem', 'Gharb', 'Ghasri', 'Kerċem', 'Munxar', 'Nadur', 'Qala', 'Rabat Gozo', 'Saint Lawerence', 'Sannat', 'Xgħajra', 'Xewkija', 'Żebbuġ Gozo'],
}
d = json.load(open(os.path.join(HERE, 'mt_kunsilli.json'), encoding='utf-8'))
by = {f['properties']['shapeName']: f for f in d['features']}
assert sorted(sum(D.values(), [])) == sorted(by), set(by) ^ set(sum(D.values(), []))
R = lambda p: (round(p[0], 6), round(p[1], 6))
out = []
for did, names in D.items():
    edges = collections.Counter()
    for n in names:
        g = by[n]['geometry']
        polys = g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']]
        for poly in polys:
            ring = [R(p) for p in poly[0]]
            for a, b in zip(ring, ring[1:]):
                if a != b:
                    edges[(a, b)] += 1
    keep = [e for e in edges if (e[1], e[0]) not in edges]
    nxt = collections.defaultdict(list)
    for a, b in keep:
        nxt[a].append(b)
    rings, used = [], set()
    for a, b in keep:
        if (a, b) in used:
            continue
        ring = [a]; cur = (a, b)
        while cur not in used:
            used.add(cur); ring.append(cur[1])
            cand = [c for c in nxt[cur[1]] if (cur[1], c) not in used]
            if not cand:
                break
            cur = (cur[1], cand[0])
        if len(ring) > 3:
            rings.append([list(p) for p in ring])
    out.append({'type': 'Feature', 'properties': {'district': did}, 'geometry': {'type': 'MultiPolygon', 'coordinates': [[r] for r in rings]}})
    print(did, len(names), 'gmin ->', len(rings), 'pierścieni', [len(r) for r in rings][:8])
json.dump({'type': 'FeatureCollection', 'features': out}, open(os.path.join(HERE, 'mt_dystrykty.json'), 'w', encoding='utf-8'))
