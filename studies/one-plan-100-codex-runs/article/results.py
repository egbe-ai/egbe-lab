"""Build the English edition's derived tables and three main figures.

Run after measure.py. The only required inputs are in this study folder.
"""
import csv
from collections import Counter
from pathlib import Path
import re
from statistics import median

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter, StrMethodFormatter

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
SECTIONS = ["Purpose", "Route and learning material", "Practice, Dictionary, and Audio",
            "Progress", "Implementation"]
INK, MUTED, GRID = "#19233b", "#526077", "#dce3eb"
BLUE, TEAL = "#4356a9", "#007667"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11, "text.color": INK,
    "xtick.color": MUTED, "ytick.color": MUTED, "axes.labelcolor": MUTED,
    "axes.spines.top": False, "axes.spines.bottom": False,
    "axes.spines.left": False, "axes.spines.right": False,
    "xtick.major.size": 0, "ytick.major.size": 0,
    "axes.axisbelow": True, "savefig.dpi": 175, "figure.facecolor": "white",
})


def read(name):
    with (HERE / name).open(encoding="utf-8") as file:
        return list(csv.DictReader(file, delimiter="\t"))


def write(name, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as file:
        out = csv.DictWriter(file, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        out.writeheader()
        out.writerows(rows)


def words(s):
    return len(re.findall(r"\w+", s.casefold()))


def data():
    runs, matches = read("runs.tsv"), read("version-rules.tsv")
    scores = read("scores.tsv")
    assert [int(r["draft"]) for r in scores] == [0,5,10,15,20,25,30,50,75,100]
    reviews = {}
    for name in ("ANALYSIS.MD", "ANALYSIS-100.MD"):
        for line in (DATA / name).read_text().splitlines():
            if m := re.match(r"^\| \[(\d+)\]\(planner-history/\1\.md\) \|", line):
                values = [x.strip().replace("—","") for x in line.split("|")[2:8]]
                previous = reviews.setdefault(int(m[1]),values)
                assert previous == values
    assert reviews == {int(s["draft"]): list(s.values())[1:] for s in scores}
    assert all(v == reviews[20] for n, v in reviews.items() if n > 20)
    assert len(runs) == len(matches) == 101
    rows = []
    for i, (run, scans) in enumerate(zip(runs, matches)):
        assert i == int(run["run"]) == int(scans["run"])
        doc = (DATA / f"planner-history/{i:03}.md").read_text(encoding="utf-8")
        parts = re.split(r"^## (.+)\n", doc, flags=re.M)
        assert parts[1::2] == SECTIONS
        values = {name:words(body) for name,body in zip(SECTIONS,parts[2::2])}
        length = words(doc)
        assert sum(values.values()) + words(parts[0]) + sum(map(words,SECTIONS)) == length == int(run["words"])
        count, total = int(scans["version_rules"]), int(scans["sentences"])
        rows.append(dict(run=i, status=run["status"], words=length,
                         net_words=length-rows[-1]["words"] if i else None,
                         flagged=count, prose_sentences=total, flagged_share=count/total,
                         net_flagged=count-rows[-1]["flagged"] if i else None, **values))
    write("by-draft.tsv",rows)
    summary = []
    for lo,hi in [(1,25),(26,50),(51,75),(76,100),(21,100)]:
        edits = [r for r in runs[lo:hi+1] if r["status"]=="edited"]
        summary.append(dict(first=lo,last=hi,edits=len(edits),
            grew=sum(int(r["delta_words"])>0 for r in edits),
            all_sections=sum(r["sections"]=="5" for r in edits),
            all_sections_10_words=sum(r["sections_10_words"]=="5" for r in edits),
            median_net_words=median(int(r["delta_words"]) for r in edits),
            median_loss_10=median(1-float(r["old_retained_10"]) for r in edits),
            median_new_10=median(int(r["new_windows_10"]) for r in edits)))
    write("periods.tsv",summary)
    labels = read("version-rule-labels.tsv")
    marked = []
    for row in labels:
        positions = [i for i,line in enumerate(doc.splitlines(),1) if row["sentence"] in line]
        where = [s for s,p in zip(SECTIONS,parts[2::2]) if row["sentence"] in p]
        assert len(positions) == len(where) == 1
        marked.append({**row,"section":where[0],"line":positions[0]})
    assert len(marked) == rows[-1]["flagged"]
    write("reviewed-matches.tsv",marked)
    counts = Counter(r["label"] for r in marked)
    assert sum(r["section"]=="Implementation" and r["label"]=="draft-only" for r in marked) == 65
    print("Final matches", counts)
    print("Cuts and net change in matches", [(r["run"],r["net_words"],r["net_flagged"]) for r in rows[1:] if r["net_words"]<0])
    return rows, scores


def canvas(title, caption, height):
    fig = plt.figure(figsize=(10.5,height))
    fig.text(.045,1-.42/height,title,size=18,weight="bold")
    fig.text(.045,1-.75/height,caption,color=MUTED,size=11)
    return fig


def save(fig, name, note):
    fig.text(.045,.035,note,color=MUTED,size=9.6)
    fig.savefig(HERE / (name+".png"))
    plt.close(fig)


def curve(ax, y, top, ticks, color, annotations):
    ax.set(xlim=(0,100),ylim=(0,top),yticks=ticks,xticks=[0,20,40,60,80,100])
    ax.grid(axis="y",color=GRID,lw=.85)
    ax.plot(range(101),y,color=color,lw=2.4)
    for i,label,xoff,yoff in annotations:
        ax.scatter(i,y[i],color=color,edgecolor="white",linewidth=1.3,s=51,zorder=3,clip_on=False)
        ax.annotate(label,(i,y[i]),xytext=(xoff,yoff),textcoords="offset points",
                    ha="right" if xoff<0 else "left",size=10.5,weight="bold",color=INK)


def growth(rows,scores):
    change = rows[100]["words"] - rows[20]["words"]
    cut = min(rows[1:], key=lambda d: d["net_words"])
    fig=canvas(f"The plan grew by {change:,} words after draft 20",
               "One reviewer gave draft 20 and all five later checkpoints the same six ratings.",7.8)
    ax=fig.add_axes([.117,.586,.825,.245])
    curve(ax,[r["words"] for r in rows],59000,[0,15000,30000,45000],BLUE,
          [(0,f"{rows[0]['words']:,}",5,12), (20,f"{rows[20]['words']:,}",-4,12),
           (cut["run"],f"Largest cut · {-cut['net_words']:,} words",4,-19),
           (100,f"{rows[100]['words']:,}",-7,7)])
    ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
    ax.set_ylabel("Words")
    ax.set_xlabel("Run",labelpad=4)
    fig.text(.045,.45,"How Codex rated each draft it reviewed",weight="bold",size=13)
    ax=fig.add_axes([.32,.095,.64,.30])
    scale=["#f1f3f6","#e5ecf9","#c2d2ec","#839fcd","#304e88"]
    names=["Learning goal","Progression and feedback","Transfer to a new setting",
           "Coherence and readability","First release scope","Feasibility and acceptance"]
    for x,s in enumerate(scores):
        for y,value in enumerate(list(s.values())[1:]):
            ax.add_patch(plt.Rectangle((x-.48,y-.46),.96,.92,facecolor=scale[int(value)] if value else "#f2f3f6"))
            ax.text(x,y,value or "—",ha="center",va="center",color="white" if value=="4" else INK,weight="bold")
    ax.set(xlim=(-.5,9.5),ylim=(5.5,-.5),xticks=range(10),xticklabels=[s["draft"] for s in scores],
           yticks=range(6),yticklabels=names)
    ax.xaxis.tick_top()
    save(fig,"growth-and-ratings","Columns show reviewed drafts only. Scores range from 0 to 4. A dash means the criterion did not apply.")


def compatibility(rows):
    peak = max(rows, key=lambda d: d["flagged_share"])
    fig=canvas("The count kept rising after the share peaked",
               "We searched each draft for wording about prior versions, old saves and migrations.",6.65)
    a=fig.add_axes([.11,.548,.836,.248])
    b=fig.add_axes([.11,.165,.836,.248])
    fig.text(.11,.833,"Sentences matching the search",size=12,weight="bold")
    curve(a,[r["flagged"] for r in rows],119,[0,25,50,75,100],BLUE,
          [(n,str(rows[n]["flagged"]),dx,dy) for n,dx,dy in [(20,2,11),(57,-7,6),(100,-7,5)]])
    a.tick_params(labelbottom=False)
    fig.text(.11,.451,"Share of all prose sentences",size=12,weight="bold")
    curve(b,[r["flagged_share"] for r in rows],.055,[0,.02,.04],TEAL,
          [(20,f"{rows[20]['flagged_share']:.2%}",5,-13),
           (peak["run"],f"{peak['flagged_share']:.2%} · draft {peak['run']}",7,2),
           (100,f"{rows[100]['flagged_share']:.2%}",-6,9)])
    b.yaxis.set_major_formatter(PercentFormatter(1,decimals=0))
    b.set_xlabel("Run")
    save(fig,"version-mentions","Search matches include false positives. Only draft 100 received sentence labels. Headings and table rows are excluded.")


def sections(rows):
    diff={s:rows[100][s]-rows[20][s] for s in SECTIONS}
    total=rows[100]["words"]-rows[20]["words"]
    assert sum(diff.values())==total
    fig=canvas(f"Implementation accounted for {diff['Implementation']/total:.1%} of the growth",
               "Net change in words by section from draft 20 to draft 100. The five section titles stayed the same.",4.45)
    ax=fig.add_axes([.32,.185,.625,.535])
    items=sorted(diff,key=diff.get,reverse=True)
    names=[s.replace("Practice, Dictionary, and Audio","Practice, dictionary & audio") for s in items]
    ax.barh(range(5),[diff[k] for k in items],height=.62,color=[TEAL]+[BLUE]*4)
    ax.set(yticks=range(5),yticklabels=names,xlim=(0,29000),ylim=(4.5,-.5),xticks=[])
    ax.tick_params(pad=9)
    for i,k in enumerate(items):
        ax.text(diff[k]+470,i,f"+{diff[k]:,}  ·  {diff[k]/total:.1%}",va="center",size=10.8,weight="bold")
    save(fig,"section-growth","Net word counts describe the document. They do not measure engineering effort or the number of features.")


if __name__=="__main__":
    rows, scores = data()
    growth(rows,scores)
    compatibility(rows)
    sections(rows)
