"""Kalan_Sonuclar.xlsx: Izolatex Plus, Macunart, Mastar 10 performans ozetleri -> sekiller/performans_kalan.json"""
import re, json, statistics as st, openpyxl
from openpyxl.utils import column_index_from_string as ci
from pathlib import Path
B = Path(__file__).resolve().parent.parent
ws = openpyxl.load_workbook(B/'veri/kaynak/SKT_Kalan_Sonuclar.xlsx', data_only=True).active
def num(v):
    return v if isinstance(v, (int, float)) else None
def grup(satirlar, ambalaj_col, keys):
    out = {}
    for k, (a, b) in keys.items():
        d = {}
        for r in satirlar:
            t = str(ws.cell(r, ci(ambalaj_col)).value); m = re.search(r'(\d+)\s*M', t, re.I); amb = m.group(1) if m else 'referans'
            vals = [num(ws.cell(r, c).value) for c in range(ci(a), ci(b) + 1)]
            d.setdefault(amb, []).extend(v for v in vals if v is not None)
        out[k] = {amb: {'ort': round(st.mean(v), 3), 'min': min(v), 'max': max(v), 'n': len(v)} for amb, v in d.items() if v}
    return out
R = {}
R['IZ'] = grup(range(3, 15), 'B', {'kuru': ('KD', 'KL'), 'islak': ('KY', 'LG'), 'karot7': ('NW', 'OA'), 'karot28': ('OP', 'OT'),
                                   'catlak1504': ('GB', 'GD'), 'catlak14891': ('GW', 'GY'), 'su15': ('FF', 'FH')})
R['MA'] = grup(range(18, 30), 'B', {'egme7': ('AK', 'AK'), 'egme28': ('AQ', 'AR'), 'basma7': ('BH', 'BI'), 'basma28': ('BS', 'BV'),
                                    'karot7': ('DO', 'DS'), 'karot28': ('DY', 'EC'), 'yayilma': ('P', 'P'), 'islenebilme': ('O', 'O')})
R['M10'] = grup(range(33, 42), 'B', {'egme24': ('AJ', 'AJ'), 'egme28': ('AQ', 'AR'), 'basma24': ('BL', 'BM'), 'basma28': ('BX', 'CA'),
                                     'asinma': ('EV', 'EW'), 'ilkpriz': ('U', 'U'), 'sonpriz': ('V', 'V'), 'yayilma': ('N', 'O'), 'viskozite': ('M', 'M')})
(B/'sekiller/performans_kalan.json').write_text(json.dumps(R, ensure_ascii=False, indent=1))
for u, d in R.items():
    print('##', u)
    for k, v in d.items():
        ref = v.get('referans', {}).get('ort')
        print(f'{k:12s}', '  '.join(f"{a}:{x['ort']:.3g} [{x['min']}-{x['max']}]" + (f" ({100*(x['ort']/ref-1):+.0f}%)" if ref and a!='referans' else '') for a, x in v.items()))
