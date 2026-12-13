"""Technopool ve Groutart Rapid performans sonuçları: 3 test yapan (İÇ, CE, AA) üzerinden ortalama ve aralık."""
import os, json, re, numpy as np, openpyxl
from openpyxl.utils import column_index_from_string as ci
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
ws = openpyxl.load_workbook('veri/kaynak/SKT_Performans_Sonuclari.xlsx', data_only=True).active
def num(v):
    if isinstance(v, (int, float)): return float(v), False
    if isinstance(v, str):
        m = re.fullmatch(r'\s*>\s*([\d.,]+)\s*', v)
        if m: return float(m.group(1).replace(',', '.')), True
    return None, False
def ort(r, a, b):
    vals, alt = [], False
    for c in range(ci(a), ci(b) + 1):
        x, g = num(ws.cell(r, c).value)
        if x is not None: vals.append(x); alt |= g
    return (float(np.mean(vals)) if vals else None), len(vals), alt
AMB = lambda s: 'Ref' if 'Referans' in s else s.split()[-2]
TP = [  # (anahtar, ad, birim, ilk sütun, son sütun)
 ('kayma', 'Kayma (EN 1308)', 'mm', 'M', 'M'),
 ('kuru7', '7 günlük kuru çekme (EN 1348)', 'N/mm²', 'Z', 'AF'),
 ('kuru28', '28 günlük kuru çekme (EN 1348)', 'N/mm²', 'CW', 'DC'),
 ('islak', 'Islak çekme (EN 1348)', 'N/mm²', 'DW', 'EJ'),
 ('sicak', 'Sıcak çekme (EN 1348)', 'N/mm²', 'DH', 'DU'),
 ('acik7_30', '7 günlük açık zaman, 30. dk (EN 1346)', 'N/mm²', 'BO', 'BT'),
 ('acik28_30', '28 günlük açık zaman, 30. dk (EN 1346)', 'N/mm²', 'FZ', 'GE'),
 ('esneklik', 'Esneklik, 28 gün (EN 12002)', 'mm', 'IY', 'JD'),
]
GR = [
 ('yayilma', 'Yayılma, 0. dk', 'mm', 'N', 'N'),
 ('egme1s', '1 saatlik eğilme', 'N/mm²', 'Z', 'Z'),
 ('egme1g', '1 günlük eğilme', 'N/mm²', 'AC', 'AC'),
 ('egme7g', '7 günlük eğilme', 'N/mm²', 'AF', 'AF'),
 ('basma1s', '1 saatlik basınç', 'N/mm²', 'AL', 'AM'),
 ('basma24s', '24 saatlik basınç', 'N/mm²', 'AU', 'AV'),
 ('basma7g', '7 günlük basınç', 'N/mm²', 'AZ', 'BA'),
 ('karot7', '7 günlük betona yapışma (karot)', 'N/mm²', 'BR', 'BV'),
 ('kilcal', 'Kılcal su emme (EN 13057)', 'kg/m²·h⁰·⁵', 'DL', 'DL'),
]
def oku(r0, r1, ozellik):
    d = {}
    for r in range(r0, r1 + 1):
        urun = ws.cell(r, 1).value
        if not urun: continue
        amb = AMB(ws.cell(r, 2).value); kisi = ws.cell(r, 5 if 'Technopool' in urun else 7).value
        for k, ad, br, a, b in ozellik:
            m, n, alt = ort(r, a, b)
            d.setdefault(k, {}).setdefault(amb, {})[kisi] = {'ort': m, 'n': n, 'alt': alt}
    return d
tp = oku(15, 23, TP); gr = oku(27, 38, GR)
# Groutart 28 günlük karot: metin notları
gr28 = {}
for r in range(27, 39):
    amb = AMB(ws.cell(r, 2).value); kisi = ws.cell(r, 7).value
    m, n, _ = ort(r, 'CA', 'CE'); notu = ws.cell(r, ci('CA')).value
    gr28.setdefault(amb, {})[kisi] = m if m is not None else str(notu)
def ozet(d, sira):
    out = {}
    for k, amb in d.items():
        out[k] = {}
        for a in sira:
            if a not in amb: continue
            v = [x['ort'] for x in amb[a].values() if x['ort'] is not None]
            out[k][a] = {'ort': float(np.mean(v)), 'min': min(v), 'max': max(v), 'n_kisi': len(v),
                         'kisi': {p: x['ort'] for p, x in amb[a].items()}, 'alt_sinir': any(x['alt'] for x in amb[a].values())}
        ref = out[k].get('Ref', {}).get('ort')
        for a in out[k]:
            out[k][a]['fark_yuzde'] = None if not ref else 100 * (out[k][a]['ort'] - ref) / ref
    return out
S = {'technopool': ozet(tp, ['Ref', '12', '20']), 'groutart': ozet(gr, ['Ref', '12', '20', '30']), 'groutart_karot28': gr28,
     'tanim': {'technopool': [(k, a, b) for k, a, b, _, _ in TP], 'groutart': [(k, a, b) for k, a, b, _, _ in GR]}}
json.dump(S, open('sekiller/performans.json', 'w'), ensure_ascii=False, indent=1)
for urun in ('technopool', 'groutart'):
    print('==', urun)
    for k, ad, br in S['tanim'][urun]:
        print('%-42s' % ad, '  '.join('%s %.2f (%.2f–%.2f) %s%s' % (a, v['ort'], v['min'], v['max'],
              '' if v['fark_yuzde'] is None else '%+.0f%%' % v['fark_yuzde'], '*' if v['alt_sinir'] else '') for a, v in S[urun][k].items()))
print('karot28', gr28)
