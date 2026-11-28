import csv, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
r=list(csv.reader(open("results/gaas_apd_spectral_qe.csv")))
d=[list(map(float,x)) for x in r[1:] if x]
lam=[x[1]*1000 for x in d]; src=[x[2] for x in d]; av=[x[3] for x in d]
R=[x[8] for x in d]; A=[x[9] for x in d]; T=[x[10] for x in d]; I=[abs(x[13]) for x in d]
eqe=[i/s for i,s in zip(I,src)]; resp=[e*l/1239.84 for e,l in zip(eqe,lam)]
ratio=[i/a for i,a in zip(I,av)]
BLUE,ORANGE,AQUA="#257de0","#f47230","#00b894"; INK="#1f1f1f"; MUTED="#6b6b6b"; GRID="#e6e6e6"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.edgecolor":MUTED,"axes.labelcolor":INK,
 "xtick.color":MUTED,"ytick.color":MUTED,"axes.spines.top":False,"axes.spines.right":False})
def base(title,ylabel):
    f,ax=plt.subplots(figsize=(8,4.6),dpi=150)
    ax.grid(True,color=GRID,lw=0.8); ax.set_axisbelow(True)
    ax.set_title(title,loc="left",fontsize=13,color=INK,fontweight="bold",pad=12)
    ax.set_xlabel("Wavelength (nm)"); ax.set_ylabel(ylabel)
    ax.axvline(873,color=MUTED,ls="--",lw=1)
    return f,ax
# 1 responsivity
f,ax=base("Spectral responsivity at −20 V (GaAs APD, no AR coating)","Responsivity (A/W)")
ax.plot(lam,resp,color=BLUE,lw=2,marker="o",ms=5)
ax.annotate("Peak 0.63 A/W\n(820–870 nm)",xy=(850,0.632),xytext=(640,0.60),color=INK,fontsize=10,
            arrowprops=dict(arrowstyle="-",color=MUTED,lw=0.8))
ax.text(880,0.40,"E$_g$ = 1.42 eV\n(873 nm)",color=MUTED,fontsize=9)
ax.set_ylim(0,0.72); ax.set_xlim(390,910); f.tight_layout(); f.savefig("figures/spectral_responsivity.png"); plt.close(f)
# 2 optical budget stacked
f,ax=base("Where the incident light goes","Fraction of incident power")
ax.stackplot(lam,A,R,T,colors=[BLUE,ORANGE,AQUA],labels=["Absorbed","Reflected (front surface)","Transmitted"],
             edgecolor="white",linewidth=1.5)
ax.legend(loc="upper left",frameon=False,ncol=3,bbox_to_anchor=(0,-0.16))
ax.set_ylim(0,1); ax.set_xlim(400,900); f.tight_layout(); f.savefig("figures/optical_budget.png"); plt.close(f)
# 3 collected/absorbed
f,ax=base("Collected ÷ absorbed photocurrent at −20 V","I$_{anode}$ / I$_{absorbed}$")
ax.axhline(1,color=MUTED,lw=1)
ax.plot(lam[:-2],ratio[:-2],color=BLUE,lw=2,marker="o",ms=5)
ax.annotate("Blue light absorbed in the\nfield-free p⁺ window → lost",xy=(420,0.2),xytext=(470,0.15),color=INK,fontsize=10)
ax.annotate("≈1.49 = avalanche gain\n(all absorbed carriers collected)",xy=(850,1.49),xytext=(600,1.6),color=INK,fontsize=10,
            arrowprops=dict(arrowstyle="-",color=MUTED,lw=0.8))
ax.set_ylim(0,1.8); ax.set_xlim(390,910); f.tight_layout(); f.savefig("figures/collection_vs_wavelength.png"); plt.close(f)
