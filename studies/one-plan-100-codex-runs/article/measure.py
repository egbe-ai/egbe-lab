"""Recompute the article's descriptive measures on the English edition in data/.

Run with Python, NumPy and SciPy. The separate figures.py script uses Matplotlib.
"""
from collections import Counter
import csv
from pathlib import Path
import math
import re
from statistics import median
import numpy as np
from scipy.stats import spearmanr

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent / "data"
FAILED = {77, 95}
HEADINGS = ["Purpose", "Route and learning material", "Practice, Dictionary, and Audio",
            "Progress", "Implementation"]
SIZES = (5, 10, 20)
# Wording that tells an engineer how to treat state saved under an earlier form of
# the plan. This search can miss plain resume rules and include unrelated uses.
VERSION_RULE = re.compile(
    r"previous (?:version|format|rule|route|mode)s?\b"
    r"|\bold (?:version|format|rule|attempt|save|pair|single|card|lesson|step|round|set)s?\b"
    r"|\b(?:older|earlier) (?:version|format|save|round)s?\b"
    r"|before the update|\bon update\b|when updating|updating from"
    r"|migrat|compatib|without a version|according to its version", re.I)
# Named mechanics that the plan introduced. A term stays on this list only while it is
# absent from the baseline, which describes the app that had actually shipped.
PLAN_ONLY = ["assessment", "mini-dialogue", "final", "finale", "fair", "rehearsal", "two-stage",
             "three-turn", "short check", "breakdown", "tryout", "scaffold", "Ask and Act",
             "New Situation", "stall", "paired", "city check", "price turn", "warm-up",
             "clarification"]


def read_focus():
    focus = {}
    with (HERE / "focus.tsv").open() as f:
        for row in csv.DictReader(f, delimiter="\t"):
            for n in map(int, row["run_numbers"].split()):
                assert n not in focus
                focus[n] = row["focus"]
    assert set(focus) == set(range(1, 101)) - FAILED
    return focus


def file_text(n):
    return (ROOT / f"planner-history/{n:03}.md").read_text()


def section_text(text):
    blocks = re.split(r"^## (.+)\n", text, flags=re.M)
    assert blocks[1::2] == HEADINGS
    return blocks[2::2]


def word_lines(text):
    return [words for line in text.splitlines() if (words := re.findall(r"\w+", line.casefold()))]


def fragments(lines, size):
    counts = Counter()
    for words in lines:
        counts.update(tuple(words[i:i + size]) for i in range(len(words) - size + 1))
    return counts


def sentences(text):
    """Prose sentences of a plan, without headings and table rows."""
    found = []
    for line in text.splitlines():
        line = re.sub(r"^[-*] +", "", line.strip())
        if not line or line.startswith(("#", "|")):
            continue
        found.extend(s.strip() for s in re.split(r"(?<=[.!?])\s+(?=[A-Z“\"(*])", line) if s.strip())
    return found


def version_rules():
    """Count search matches. The final snapshot has a separate manual review."""
    baseline = file_text(0)
    unshipped = [t for t in PLAN_ONLY if not re.search(r"\b" + re.escape(t), baseline, re.I)]
    assert unshipped == PLAN_ONLY
    names_unshipped = re.compile(r"\b(?:" + "|".join(map(re.escape, unshipped)) + ")", re.I)
    counts = {}
    with (HERE / "version-rules.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["run", "sentences", "version_rules", "version_rules_naming_unshipped"])
        for run in range(101):
            all_sentences = sentences(file_text(run))
            hits = [s for s in all_sentences if VERSION_RULE.search(s)]
            counts[run] = (len(hits), sum(bool(names_unshipped.search(s)) for s in hits))
            writer.writerow([run, len(all_sentences), *counts[run]])
    print("version rules (all, naming a plan-only mechanic)",
          {run: counts[run] for run in (5, 10, 20, 30, 50, 57, 75, 100)})
    # One reader labeled every flagged sentence of the final plan by hand.
    final = [s for s in sentences(file_text(100)) if VERSION_RULE.search(s)]
    with (HERE / "version-rule-labels.tsv").open() as stream:
        labeled = list(csv.DictReader(stream, delimiter="\t"))
    assert [row["sentence"] for row in labeled] == final
    print("hand labels for the final plan", Counter(row["label"] for row in labeled))


def measure_plans(focus):
    rows = []
    previous_blocks = None
    previous_fragments = {}
    for run in range(101):
        text = file_text(run)
        blocks = section_text(text)
        lines = word_lines(text)
        lengths = [len(line) for line in lines]
        row = dict(run=run, status="baseline" if not run else "failed" if run in FAILED else "edited",
                   focus=focus.get(run, ""), chars=len(text), words=sum(lengths),
                   median_words_line=median(lengths), h2=len(blocks),
                   h3=len(re.findall(r"^### ", text, re.M)),
                   bold_bullets=len(re.findall(r"^- \*\*", text, re.M)),
                   table_lines=len(re.findall(r"^\|", text, re.M)))
        if run:
            changed = [int(a != b) for a, b in zip(previous_blocks, blocks)]
            row.update(delta_chars=row["chars"] - rows[-1]["chars"],
                       delta_words=row["words"] - rows[-1]["words"], sections=sum(changed))
            row.update({f"section_{i+1}": val for i, val in enumerate(changed)})
            # A count insensitive to punctuation, case and line wrapping.
            distances = []
            for old, new in zip(previous_blocks, blocks):
                a = Counter(re.findall(r"\w+", old.casefold()))
                b = Counter(re.findall(r"\w+", new.casefold()))
                distances.append(max((a-b).total(), (b-a).total()))
            row["sections_10_words"] = sum(d >= 10 for d in distances)
        for size in SIZES:
            counts = fragments(lines, size)
            if run:
                prev = previous_fragments[size]
                common = (counts & prev).total()
                row[f"old_windows_{size}"] = prev.total()
                row[f"lost_windows_{size}"] = prev.total() - common
                row[f"new_windows_{size}"] = counts.total() - common
                row[f"old_retained_{size}"] = common / prev.total()
            previous_fragments[size] = counts
        rows.append(row)
        previous_blocks = blocks
    return rows


def journal_similarity(run_ids):
    journal = (ROOT / "RUNS.MD").read_text()
    entries = dict((int(n), t) for n, t in re.findall(r"^\| (\d+) \| (.*?) \|$", journal, re.M))
    vectors = []
    freq = Counter()
    for run in run_ids:
        grams = Counter()
        for word in re.findall(r"[^\W\d_]+", entries[run].lower()):
            padded = " " + word + " "
            for k in (3, 4, 5):
                grams.update(padded[i:i+k] for i in range(len(padded)-k+1))
        freq.update(grams.keys())
        vectors.append(grams)
    dense = np.zeros((len(vectors), len(freq)))
    lookup = {g:i for i,g in enumerate(freq)}
    for i, v in enumerate(vectors):
        for g, count in v.items():
            dense[i,lookup[g]] = (1 + math.log(count)) * (1 + math.log((1+len(vectors))/(1+freq[g])))
    dense /= np.linalg.norm(dense, axis=1)[:,None]
    return dense @ dense.T


def order_test(rows, focus):
    runs = np.array([r["run"] for r in rows if r["status"] == "edited"])
    labels = np.array([focus[n] for n in runs])
    similarity = journal_similarity(runs)
    blocks = [np.flatnonzero((runs-1)//10 == i) for i in range(10)]
    seg = np.arange(len(runs))
    rng = np.random.default_rng(20261211)
    def score(order):
        a,b = order[:-1],order[1:]
        return np.mean(labels[a]==labels[b]), np.mean(similarity[a,b])
    print("observed adjacent focus match & lexical cosine", score(seg))
    for local in (False, True):
        sample = np.array([score(np.concatenate([rng.permutation(b) for b in blocks]) if local
                                 else rng.permutation(seg)) for _ in range(10000)])
        print("shuffled", "within tens" if local else "all",
              "means",sample.mean(axis=0),"95% reference range", np.quantile(sample,[.025,.975],axis=0))
    print("focus counts",Counter(labels))
    for lag in (1,2,3,5,10,20):
        print("lag",lag, "matches", (labels[:-lag]==labels[lag:]).sum(),
              "pairs",len(runs)-lag,"cosine",np.mean(similarity[seg[:-lag],seg[lag:]]))


def long_horizon():
    milestones = [0, 10, 25, 50, 75, 100]
    fragments_at = {n: fragments(word_lines(file_text(n)), 10) for n in milestones}
    with (HERE / "retention.tsv").open("w") as stream:
        writer = csv.writer(stream, delimiter="\t", lineterminator="\n")
        writer.writerow(["earlier", "later", "earlier_windows", "still_present", "share"])
        for n in milestones:
            old = fragments_at[n]
            for m in milestones:
                if n >= m:
                    continue
                count = (old & fragments_at[m]).total()
                writer.writerow([n, m, old.total(), count, count / old.total()])
                if m == 100:
                    print("share still in 100", n, count / old.total())
    sentence = ("A started two-stage assessment continues from the current stage with the "
                "original assignments, separate confirmations, and replay rules.")
    present = [n for n in range(101) if sentence in file_text(n)]
    print("unchanged compatibility sentence", min(present), max(present), len(present))
    assert present == list(range(57, 101))


def main():
    focus = read_focus()
    rows = measure_plans(focus)
    columns = list(dict.fromkeys(k for row in rows for k in row))
    with (HERE / "runs.tsv").open("w") as f:
        out = csv.DictWriter(f, fieldnames=columns, delimiter="\t", lineterminator="\n")
        out.writeheader()
        out.writerows(rows)
    edits=[r for r in rows if r["status"]=="edited"]
    assert [r["run"] for r in rows[1:] if r["sections"]==0] == sorted(FAILED)
    print("words", {r["run"]: r["words"] for r in rows if r["run"] in (0, 5, 10, 15, 20, 25, 30, 50, 75, 100)})
    print("edits that lengthened / shortened the plan (words)",
          sum(r["delta_words"] > 0 for r in edits), sum(r["delta_words"] < 0 for r in edits),
          "shorter:", [(r["run"], r["delta_words"]) for r in edits if r["delta_words"] < 0])
    version_rules()
    print("Structural breadth",Counter(r["sections"] for r in edits))
    print("Sections changed totals",[sum(r[f"section_{i}"] for r in edits) for i in range(1,6)])
    for lo,hi in [(1,25),(26,50),(51,75),(76,100)]:
        sub=[r for r in edits if lo<=r["run"]<=hi]
        keys=["old_retained_5","old_retained_10","old_retained_20","lost_windows_10","new_windows_10","delta_chars","sections"]
        print("quarter",lo,hi,len(sub),{k:round(median(r[k] for r in sub),4) for k in keys})
    for key in ["old_retained_5","old_retained_10","old_retained_20","delta_chars","sections","lost_windows_10","new_windows_10"]:
        vals=[r[key] for r in edits]
        print(key,"rho with run",spearmanr([r["run"] for r in edits],vals).statistic,
              "lag-1 rho",spearmanr(vals[:-1],vals[1:]).statistic)
    print("layout",[(r["run"],r["median_words_line"],r["bold_bullets"],r["h3"],r["table_lines"])
                     for r in rows if r["run"] in (0,25,50,75,100)])
    print("10-word section guard", Counter(r["sections_10_words"] for r in edits))
    long_horizon()
    order_test(rows,focus)


if __name__ == "__main__":
    main()
