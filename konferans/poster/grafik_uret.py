# ASES 2026 poster grafikleri (XRD, FTIR) — gerekir: pip install matplotlib
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.rcParams.update({"font.family":"Liberation Serif","font.size":30,"axes.linewidth":2,
 "xtick.major.width":2,"ytick.major.width":2,"xtick.major.size":9,"ytick.major.size":9,"svg.fonttype":"none"})
# Veriler: veriler/csh-sentez/ (bu klasörden çalıştırın)
V="../../veriler/csh-sentez/"
L=open(V+"XRD_CSH_Sentez.csv").read().split("[Scan points]")[1].strip().splitlines()[1:]
x=np.array([[float(v) for v in l.split(",")] for l in L])
f=np.loadtxt(V+"FTIR_CSH.csv",delimiter=",",skiprows=2)
L={"tr":dict(xi="Şiddet (sayım)",xa="2θ (°), Cu Kα",fa="Dalga sayısı (cm⁻¹)",ft="Geçirgenlik (%)",
   C="C-S-H",P="Portlandit",K="Karbonat"),
   "en":dict(xi="Intensity (counts)",xa="2θ (°), Cu Kα",fa="Wavenumber (cm⁻¹)",ft="Transmittance (%)",
   C="C-S-H",P="Portlandite",K="Carbonate")}
CS,PC,KC="#1f5a3a","#b5462f","#2e5c8a"
for lg,d in L.items():
    fig,ax=plt.subplots(figsize=(12.2,5.8))
    ax.plot(x[:,0],x[:,1]/1000,color="#222",lw=2)
    ax.set_xlim(5,70); ax.set_ylim(0,7.2)
    ax.set_xlabel(d["xa"]); ax.set_ylabel(d["xi"]+" ×10³")
    for t,y,c,s in [(29.35,5.25,CS,"C"),(31.95,2.35,CS,"C"),(49.99,1.6,CS,"C"),
                    (18.0,2.8,PC,"P"),(34.13,1.95,PC,"P"),(47.1,1.4,PC,"P")]:
        ax.annotate("●" if s=="C" else "▼",(t,y),ha="center",color=c,fontsize=26)
    ax.plot([],[],"o",color=CS,ms=14,label=d["C"]); ax.plot([],[],"v",color=PC,ms=14,label=d["P"])
    ax.legend(frameon=False,loc="upper right")
    fig.tight_layout(); fig.savefig(f"xrd_{lg}.svg"); plt.close(fig)
    fig,ax=plt.subplots(figsize=(12.2,5.8))
    m=f[:,0]<=4000
    ax.plot(f[m,0],f[m,1],color="#222",lw=2); ax.set_xlim(4000,650); ax.set_ylim(50,102)
    ax.set_xlabel(d["fa"]); ax.set_ylabel(d["ft"])
    for w,y,c,s in [(3400,93.5,"#555","O–H"),(1720,93.5,"#555","H–O–H"),(1486,75.5,KC,"CO₃²⁻"),
                    (965,50.8,CS,"Si–O\n965"),(655,99.5,CS,"Si–O–Si")]:
        ax.text(w,y,s,ha="right" if w<700 else "center",va="top",color=c,fontsize=24)
    fig.tight_layout(); fig.savefig(f"ftir_{lg}.svg"); plt.close(fig)
