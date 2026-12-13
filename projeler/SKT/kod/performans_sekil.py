import os, json
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib import rcParams
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
rcParams.update({'font.family':'DejaVu Sans','font.size':8.5,'axes.spines.top':False,'axes.spines.right':False,
                 'axes.edgecolor':'#8a8984','xtick.color':'#52514e','ytick.color':'#52514e'})
S = json.load(open('sekiller/performans.json', encoding='utf8'))
REN = {'12':'#2a78d6','20':'#eb6834','30':'#1baf7a'}; MRK = {'12':'o','20':'^','30':'D'}
DUSUK = {'kayma', 'kilcal'}
def ciz(urun, dosya, haric=()):
    tan = [t for t in S['tanim'][urun] if t[0] not in haric]
    d = S[urun]; n = len(tan)
    fig, ax = plt.subplots(figsize=(7.2, 0.42 * n + 1.0), dpi=200)
    for i, (k, ad, br) in enumerate(tan):
        y = n - 1 - i
        ref = d[k]['Ref']; rm = ref['ort']
        ax.fill_betweenx([y - 0.35, y + 0.35], 100*(ref['min']-rm)/rm, 100*(ref['max']-rm)/rm, color='#e6e5e0', lw=0, zorder=0)
        amb = [a for a in ('12','20','30') if a in d[k]]
        for j, a in enumerate(amb):
            v = d[k][a]; yy = y + (j - (len(amb)-1)/2) * 0.22
            ax.plot([100*(v['min']-rm)/rm, 100*(v['max']-rm)/rm], [yy, yy], color=REN[a], lw=1.2, alpha=0.6)
            ax.plot(100*(v['ort']-rm)/rm, yy, MRK[a], color=REN[a], ms=6, mec='white', mew=0.8, label=f'{a} µm' if i == 0 else None)
    ax.axvline(0, color='#3b3a37', lw=0.9)
    ax.set_yticks(range(n)); ax.set_yticklabels([ad + (' (düşük daha iyi)' if k in DUSUK else '') for k, ad, br in tan][::-1])
    ax.set_xlabel('Referansa göre fark (%)')
    ax.grid(axis='x', color='#e6e5e0', lw=0.6); ax.legend(frameon=False, fontsize=7.5, loc='lower right')
    fig.tight_layout(); fig.savefig(dosya, bbox_inches='tight'); plt.close(fig)
ciz('technopool', 'sekiller/TP_PERF.png')
ciz('groutart', 'sekiller/GR_PERF.png', haric=('yayilma',))
print('ok')
