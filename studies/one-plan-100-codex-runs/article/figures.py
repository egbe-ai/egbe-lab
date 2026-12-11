"""Render publication figures from measure.py's two TSV files."""
import csv
from collections import Counter
from pathlib import Path
from statistics import median

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

HERE = Path(__file__).resolve().parent
BLUE = "#185779"
TEAL = "#107369"
RUST = "#a44724"
INK = "#20303b"
GRID = "#dce4e7"
MUTED = "#4e6069"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": INK,
    "axes.labelcolor": INK, "axes.edgecolor": GRID, "xtick.color": MUTED,
    "ytick.color": MUTED, "figure.facecolor": "white", "axes.facecolor": "white",
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.titleweight": "bold", "axes.titlecolor": INK, "savefig.dpi": 180,
})


def read(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f, delimiter="\t"))


def heading(fig, title, caption):
    fig.text(.055,.93,title,fontsize=20,weight="bold")
    fig.text(.055,.864,caption,fontsize=11.5,color=MUTED)


def save(fig, name, foot):
    fig.text(.055,.036,foot,fontsize=9.6,color=MUTED)
    fig.savefig(HERE / name)
    plt.close(fig)


def structure(rows, edits):
    fig, (a,b) = plt.subplots(1,2,figsize=(11.6,4.9))
    fig.subplots_adjust(left=.095,right=.965,top=.695,bottom=.22,wspace=.31)
    heading(fig, "One improvement could reach every section",
            "The prompt encouraged revisions and asked the model to reconcile affected sections.")
    counts = Counter(int(r["sections"]) for r in edits)
    a.bar(range(1,6),[counts[n] for n in range(1,6)],color=[GRID,GRID,BLUE,BLUE,TEAL],width=.64)
    for n in range(1,6):
        a.text(n,counts[n]+1.5,str(counts[n]),ha="center",weight="bold")
    a.set(xticks=range(1,6),ylim=(0,74),yticks=[0,20,40,60],xlabel="Top-level sections changed (out of five)",
          ylabel="Number of successful runs")
    a.set_title("How far did each edit reach?",loc="left",pad=12,fontsize=13.5)
    b.plot([int(r["run"]) for r in rows],[float(r["median_words_line"]) for r in rows],color=BLUE,lw=2.2)
    for n in [0,100]:
        v=float(rows[n]["median_words_line"])
        b.scatter(n,v,s=33,color=TEAL,zorder=3)
        b.annotate(f"{v:g}",(n,v),xytext=(5 if n==0 else -2,8),ha="left" if n==0 else "right",
                   textcoords="offset points",weight="bold")
    b.set(xlim=(-2,102),ylim=(0,150),yticks=[0,50,100,150],xticks=[0,25,50,75,100],
          xlabel="Run number",ylabel="Words per nonempty line (median)")
    b.set_title("How dense was the Markdown?",loc="left",pad=12,fontsize=13.5)
    for ax in (a,b):
        ax.grid(axis="y",color=GRID)
        ax.set_axisbelow(True)
    save(fig,"structure.png","Source: 101 Russian snapshots. The left panel excludes two failed runs. Markdown line breaks come from the source files.")


def retention(rows, edits):
    fig,(a,b)=plt.subplots(1,2,figsize=(11.6,4.9))
    fig.subplots_adjust(left=.095,right=.965,top=.695,bottom=.22,wspace=.31)
    heading(fig,"How much wording survives the next edit?",
            "Each fragment is ten consecutive words. Overlapping fragments are counted in their original language.")
    qlabels=["1–25","26–50","51–75","76–100"]
    loss=[100*median(1-float(r["old_retained_10"]) for r in edits if 25*i < int(r["run"]) <= 25*(i+1))
          for i in range(4)]
    a.bar(qlabels,loss,width=.62,color=RUST)
    for i,val in enumerate(loss):
        a.text(i,val+.12,f"{val:.1f}%",ha="center",weight="bold")
    a.set(ylim=(0,8),yticks=[0,2,4,6,8],xlabel="Runs grouped in quarters",ylabel="Previous fragments missing")
    a.yaxis.set_major_formatter(PercentFormatter(100,decimals=0))
    a.set_title("After one edit · median loss",loc="left",pad=12,fontsize=13.5)
    points=[r for r in rows if r["later"]=="100"]
    vals=[100*float(r["share"]) for r in points]
    b.bar([r["earlier"] for r in points],vals,color=TEAL,width=.62)
    for i,val in enumerate(vals):
        b.text(i,val+1.5,f"{val:.0f}%",ha="center",weight="bold")
    b.set(ylim=(0,100),xlabel="Earlier snapshot",ylabel="Earlier fragments still present")
    b.yaxis.set_major_formatter(PercentFormatter(100,decimals=0))
    b.set_title("In the final plan · retained wording",loc="left",pad=12,fontsize=13.5)
    for ax in (a,b):
        ax.grid(axis="y",color=GRID)
        ax.set_axisbelow(True)
    save(fig,"retention.png","The left panel uses 25, 25, 25 and 23 successful edits. The right compares each earlier snapshot directly with run 100.")


def focus_map(edits):
    fig,ax=plt.subplots(figsize=(11.6,4.9))
    fig.subplots_adjust(left=.205,right=.958,top=.715,bottom=.245)
    heading(fig,"Where did the model make its next change?",
            "One dot per successful run, using the main setting described in the run log.")
    labels={"lesson":"Lesson or preparation","assessment":"Assessment","review":"Scheduled review",
            "final":"End-of-unit scenario","cross":"Shared or other practice"}
    for i,(tag,label) in enumerate(labels.items()):
        group=[int(r["run"]) for r in edits if r["focus"]==tag]
        ax.hlines(i,.5,100.5,color=GRID,lw=.8,zorder=0)
        ax.scatter(group,[i]*len(group),s=34,color=BLUE)
    ax.axvspan(73.55,78.45,color="#ffe6cb",alpha=.85,zorder=-2)
    for n in (74,75,76,78):
        cat=next(r["focus"] for r in edits if int(r["run"])==n)
        ax.scatter(n,list(labels).index(cat),s=40,color=RUST,zorder=4)
    for n in (77,95):
        ax.axvline(n,color="#76868c",lw=.8,ls=":",zorder=-1)
    ax.set(yticks=list(range(5)),yticklabels=list(labels.values()),xticks=[1,10,20,30,40,50,60,70,80,90,100],
           xlim=(.1,101),ylim=(4.5,-.5),xlabel="Run number")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y",length=0,pad=8)
    fig.text(.055,.115,"Highlighted: the same oral self-check was applied in four different settings over four successive successful edits.",
             color=RUST,fontsize=10.6,weight="bold")
    save(fig,"focus.png","One retrospective label per edit. Dotted lines mark unsuccessful runs 77 and 95. Multi-setting changes are described in the source log.")


if __name__=="__main__":
    snapshots=read("runs.tsv")
    edits=[r for r in snapshots if r["status"]=="edited"]
    structure(snapshots,edits)
    retention(read("retention.tsv"),edits)
    focus_map(edits)
