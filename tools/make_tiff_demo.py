"""Build the benchmark card from the publicly pinned evidence JSON.
Usage: python make_tiff_demo.py benchmark_results.json tiff-benchmark.png
Requires matplotlib. No network calls, data images, or raw CT.
"""
import json
import statistics
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

data=json.loads(Path(sys.argv[1]).read_text())
rows=[dict(x,group="300",workers=1,checks=x["checks"]["checks"]) for x in data["initial_two_pair"]]+data["extended"]
groups=["300","s1","s4","s5","mixed"]
labels=["2 × 300³", "2 × 172³ (S1)", "2 × 236³ (S4)", "2 × 170³ (S5)", "6 mixed → 192³"]
med=lambda g,a: statistics.median(x["seconds"] for x in rows if x["group"]==g and x["arm"]==a)
base=[med(g,"upstream") for g in groups]
candidate=[med(g,"candidate") for g in groups]
checks=[c for x in rows for c in x["checks"]]
assert len(rows)==24 and len(checks)==96 and all(c["exact"] for c in checks)
pct=[100*(b-c)/b for b,c in zip(base,candidate)]
fig,ax=plt.subplots(figsize=(10,5.7),dpi=140)
fig.patch.set_facecolor("#f7f8fa")
ax.set_facecolor("#f7f8fa")
Y=list(range(len(groups)))
ax.barh([y-0.17 for y in Y],base,height=.29,color="#9aa7b5",label="Original")
ax.barh([y+0.17 for y in Y],candidate,height=.29,color="#137e78",label="Fast discovery")
for y,b,c,p in zip(Y,base,candidate,pct):
    ax.text(b+.07,y-.17,f"{b:.3f} s",va="center",fontsize=10,color="#334155")
    ax.text(c+.07,y+.17,f"{c:.3f} s",va="center",fontsize=10,color="#0c5c58",weight="medium")
    ax.text(8.0,y,f"−{p:.2f}%",va="center",ha="right",fontsize=12,color="#0c5c58",weight="bold")
ax.set_yticks(Y,labels,fontsize=11)
ax.invert_yaxis()
ax.set_xlim(0,8.2)
ax.set_xticks(range(7))
ax.set_xlabel("Median elapsed time (seconds) · lower is better",fontsize=10,color="#475569")
ax.grid(axis="x",alpha=.18)
ax.set_axisbelow(True)
ax.tick_params(length=0,pad=6)
for spine in ax.spines.values():spine.set_visible(False)
fig.text(.06,.94,"ASHBORN RESEARCH LABS  /  V SWARM",fontsize=11,weight="bold",color="#137e78")
fig.text(.06,.875,"Faster TIFF-to-Zarr conversion",fontsize=22,weight="bold",color="#172b3b")
fig.text(.06,.82,"24 native CPU CLI runs  •  96/96 exact decoded-array checks",fontsize=11,color="#334155")
ax.legend(loc="upper right",bbox_to_anchor=(1.0,1.12),frameon=False,ncol=2,fontsize=9)
fig.text(.06,.11,"Five authentic Dataset059 workloads. Four observations per arm for 300³; two per arm otherwise.",fontsize=9,color="#475569")
fig.text(.06,.075,"One worker except mixed (four). Warm/unflushed cache; fresh outputs. Not a full-dataset scaling study.",fontsize=9,color="#475569")
fig.text(.06,.04,"Source: pinned v-swarm-tiff-fast-discovery benchmark_results.json · Project-reported, not external reproduction.",fontsize=9,color="#475569")
fig.subplots_adjust(left=.23,right=.96,top=.73,bottom=.23)
fig.savefig(sys.argv[2],dpi=140,facecolor=fig.get_facecolor())
from PIL import Image
out=Path(sys.argv[2])
with Image.open(out) as img:
    compact=img.convert("RGB").quantize(colors=128,method=Image.Quantize.MEDIANCUT)
compact.save(out,optimize=True)
