import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrow
BLUE,ORANGE,AQUA="#257de0","#f47230","#00b894"; INK="#1f1f1f"; MUTED="#6b6b6b"; GRID="#e6e6e6"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.edgecolor":MUTED,"axes.labelcolor":INK,
 "xtick.color":MUTED,"ytick.color":MUTED})
layers=[(0.0,0.2,"p⁺ window","1×10¹⁸",  "#f7c8b0"),
        (0.2,1.4,"π absorber","1×10¹⁴ (p)","#dcebfb"),
        (1.4,1.8,"p charge / multiplication","7×10¹⁶","#9cc6f3"),
        (1.8,2.3,"n⁺ contact","1×10¹⁸ (n)","#c9e8dc")]
f,(a1,a2)=plt.subplots(1,2,figsize=(11,5.2),dpi=150,gridspec_kw={"width_ratios":[1.25,1]},sharey=True)
for y0,y1,name,dop,c in layers:
    a1.add_patch(Rectangle((0,y0),10,y1-y0,facecolor=c,edgecolor="white",lw=2))
    sep="  ·  " if y1-y0<0.3 else "\n"
    a1.text(5,(y0+y1)/2,f"{name}{sep}{dop} cm⁻³  ·  {y1-y0:.1f} µm",ha="center",va="center",fontsize=9 if y1-y0<0.3 else 9.5,color=INK)
a1.add_patch(Rectangle((0,-0.08),10,0.08,facecolor="#808080"))
a1.add_patch(Rectangle((0,2.3),10,0.08,facecolor="#808080"))
a1.text(10.15,-0.04,"anode",va="center",fontsize=9,color=MUTED); a1.text(10.15,2.34,"cathode",va="center",fontsize=9,color=MUTED)
for x in (3.5,5,6.5):
    a1.annotate("",xy=(x,-0.1),xytext=(x,-0.55),arrowprops=dict(arrowstyle="-|>",color=ORANGE,lw=1.8))
a1.text(5,-0.62,"light, 400–900 nm (6 µm beam window)",ha="center",fontsize=9.5,color=INK)
a1.set_xlim(-0.3,11.6); a1.set_ylim(2.5,-0.75); a1.set_xlabel("x (µm)"); a1.set_ylabel("Depth y (µm)")
for s in ("top","right"): a1.spines[s].set_visible(False)
a1.set_title("Cross-section (2-D, 10 µm wide)",loc="left",fontweight="bold",fontsize=12,color=INK)
y=np.linspace(0,2.3,2000)
N=np.select([y<0.2,y<1.4,y<1.8],[1e18,1e14,7e16],1e18)
pa=np.where(y<1.8,N,np.nan); nd=np.where(y>=1.8,N,np.nan)
a2.semilogx(pa,y,color=BLUE,lw=2,label="Acceptors (p)"); a2.semilogx(nd,y,color=ORANGE,lw=2,label="Donors (n)")
a2.set_xlim(3e13,3e18); a2.set_xlabel("Doping (cm⁻³)"); a2.grid(True,color=GRID,lw=0.8)
a2.legend(frameon=False,loc="lower left")
for s in ("top","right"): a2.spines[s].set_visible(False)
a2.set_title("Doping profile",loc="left",fontweight="bold",fontsize=12,color=INK)
f.tight_layout(); f.savefig("figures/device_structure.png"); plt.close(f)

exec(open("scripts/field_analytic.py").read().split("res={}")[0])
f,ax=plt.subplots(figsize=(8,4.6),dpi=150)
for y0,y1,_,_,c in layers: ax.axvspan(y0,y1,color=c,alpha=0.45,lw=0)
for V,col in ((10,AQUA),(20,BLUE),(37,ORANGE)):
    yy,E=solve(V); m=E>0
    ax.plot(yy[m],E[m]/1e5,color=col,lw=2,label=f"−{V} V")
    ax.text(1.79,E.max()/1e5+0.12,f"−{V} V",ha="right",fontsize=9.5,color=INK)
ax.set_xlabel("Depth y (µm)"); ax.set_ylabel("|E| (×10⁵ V/cm)"); ax.set_xlim(0,2.3); ax.set_ylim(0,6.5)
ax.grid(True,color=GRID,lw=0.8); ax.legend(frameon=False,loc="upper left",bbox_to_anchor=(0.22,0.93))
for s in ("top","right"): ax.spines[s].set_visible(False)
ax.set_title("Electric-field profile (analytic depletion approximation)",loc="left",fontweight="bold",fontsize=12,color=INK)
for x,t in ((0.1,"p⁺"),(0.8,"π absorber"),(1.6,"charge"),(2.05,"n⁺")): ax.text(x,6.2,t,ha="center",fontsize=9,color=MUTED)
f.tight_layout(); f.savefig("figures/efield_profile_analytic.png"); plt.close(f)
