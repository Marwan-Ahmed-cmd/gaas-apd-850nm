"""Gain vs reverse bias: ATLAS-extracted points (Deck 2 `extract` statements)
plus a least-squares Miller fit M = 1 / (1 - (V/Vbr)^n)."""
import numpy as np, matplotlib
matplotlib.use("Agg"); import matplotlib.pyplot as plt
Vbr=37.12
V=np.array([20,30,35,36.0]); M=np.array([1.40302679742913,3.03234540038607,9.52673284297411,17.6500843854238])
x=np.log(V/Vbr); y=np.log(1-1/M); n=float((x@y)/(x@x))
print("n per point:",np.round(y/x,2)," fitted n = %.2f"%n)
BLUE,ORANGE="#257de0","#f47230"; INK="#1f1f1f"; MUTED="#6b6b6b"; GRID="#e6e6e6"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":11,"axes.edgecolor":MUTED,"axes.labelcolor":INK,"xtick.color":MUTED,"ytick.color":MUTED})
f,ax=plt.subplots(figsize=(8,4.6),dpi=150)
Vf=np.linspace(10,36.95,400)
ax.semilogy(Vf,1/(1-(Vf/Vbr)**n),color=BLUE,lw=2,label=f"Miller fit, n = {n:.2f}")
ax.semilogy(V,M,"o",color=ORANGE,ms=8,mec="white",mew=2,label="ATLAS (extracted)")
ax.axvline(Vbr,color=MUTED,ls="--",lw=1); ax.text(Vbr-0.3,1.1,f"V$_{{br}}$ = {Vbr:.1f} V",ha="right",color=MUTED,fontsize=9.5)
for v,m in zip(V,M): ax.annotate(f"M = {m:.1f}",(v,m),xytext=(-12,6),textcoords="offset points",ha="right",fontsize=9.5,color=INK)
ax.set_xlabel("Reverse bias (V)"); ax.set_ylabel("Multiplication gain M"); ax.set_xlim(10,38.5); ax.set_ylim(0.9,100)
ax.grid(True,which="both",color=GRID,lw=0.8); ax.legend(frameon=False,loc="upper left")
for s in ("top","right"): ax.spines[s].set_visible(False)
ax.set_title("Avalanche gain vs reverse bias (850 nm, unity at −10 V)",loc="left",fontweight="bold",fontsize=12,color=INK)
f.tight_layout(); f.savefig("figures/gain_vs_bias.png")
