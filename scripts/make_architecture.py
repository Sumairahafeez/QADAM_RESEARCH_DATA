"""
Architecture figure for the paper (IDEAL Labs drawing guide: inputs -> preparation -> baseline
row -> proposed row -> observable output, risks F1-F3, dashed offline evaluation).

One layout spec, two outputs:
  figures/architecture.drawio          editable in diagrams.net (app.diagrams.net, File > Open)
  figures/architecture.{svg,pdf,png}   rendered with matplotlib (vector + preview)

Run from research_paper/:  .venv/Scripts/python -B scripts/make_architecture.py
"""

from __future__ import annotations

import html
import textwrap
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle  # noqa: E402

OUT = Path(__file__).resolve().parent.parent / "figures"
W, H = 1620, 948
PX = 0.72  # 1 px = 0.72 pt at 100 px/inch

STYLE = {  # fill, stroke, accent (title / output colour)
    "input": ("#EAF2FB", "#2B6CB0", "#1E4E8C"),
    "base": ("#F1F3F5", "#6B7280", "#374151"),
    "select": ("#FFF5E1", "#B7791F", "#8A5A12"),
    "prop": ("#E8F6EE", "#1F7A4D", "#17603C"),
    "example": ("#F3EEFB", "#6B46C1", "#4C2F91"),
    "eval": ("#FFFFFF", "#7A869A", "#2D3748"),
}
RISK = "#C0392B"


def col(i, span=1):
    return 20 + i * 320, 300 * span + 20 * (span - 1)


ROW1, ROW2, ROW3, ROW4 = (126, 128), (284, 128), (462, 140), (626, 80)

BOXES = []  # id, kind, x, y, w, h, title, risks, body, output


def box(bid, kind, c, row, title, body, out="", risks=(), span=1, x=None, w=None, y=None, h=None):
    cx, cw = col(c, span)
    BOXES.append(dict(id=bid, kind=kind, x=x if x is not None else cx, y=y if y is not None else row[0],
                      w=w if w is not None else cw, h=h if h is not None else row[1],
                      title=title, body=body, out=out, risks=list(risks)))


# ── Row 1: inputs and preparation (offline, done once) ────────────────────────
box("Q", "input", 0, ROW1, "Participant reply",
    '"Mere tasks aaj ke liye poore ho gaye hain."  Typed in a practice session in English, '
    "Roman Urdu or Urdu script; the current scenario s is known in the app.",
    "q = reply text")
box("D1", "input", 1, ROW1, "Scenario library",
    "SODA dialogues rewritten for Pakistan by Groq LLMs; every field in en / roman_ur / ur. "
    "113 scenarios now; scaled to 228 so far, 300 and 1,000 planned.",
    "Unit = one step (intent); 386 steps")
box("D2", "input", 2, ROW1, "Build intent documents",
    "Document = step goal + ONE exemplar reply, in all three scripts. The step's other "
    "replies are held out and become the test queries.",
    "386 documents, ID = scenario::step")
box("D3", "input", 3, ROW1, "Build indexes (frozen)",
    "BM25F field index (app) · char 3–5-gram TF-IDF · Urdu→Latin consonant-skeleton BM25 · "
    "mE5-small and MiniLM-L12 vectors (pinned versions, CPU, no fine-tuning).",
    "Five indexes sharing intent IDs")
box("D4", "input", 4, ROW1, "Merge look-alike intents",
    "Rules, no model: R1 same step id and verb · R2 same goal after removing role words · "
    "R3 last-step closings (thanks / goodbye).",
    "Canonical map 386 → 260 intents", risks=["F3"])

# ── Row 2: baseline and model selection ──────────────────────────────────────
box("B1", "base", 0, ROW2, "Keyword search (Qadam app)",
    "Field BM25: stop words, Porter stemmer, Roman Urdu letter collapsing, prefix and typo "
    "expansion. Scores only documents that share a term with q.",
    "K = ranked intent IDs + scores", risks=["F1", "F2"])
box("B2", "base", 1, ROW2, "Baseline output",
    "Return the first five intents of K. In the trace below the correct step is 8th; "
    'for "double roti" nothing is retrieved.',
    "R0 = top-5 intent IDs", risks=["F3"])
box("B3", "base", 2, ROW2, "Other baselines (23)",
    "14 classical models (Boolean, VSM, BIM, BM25, LSI, GVSM …), TF-IDF, char n-gram, "
    "translit + BM25, mE5-small, MiniLM-L12 and three RRF hybrids.",
    "Ranks of all 25 methods")
box("S1", "select", 3, ROW2, "Prune and select (validation: 113 scenarios only)",
    "Score all 25 methods; keep the top 6 by mean MRR over merged intents plus each "
    "language's best (19 dropped). Try every 2–4-member RRF combination and keep the best "
    "per language. Freeze before any new scenario is seen.",
    "Frozen config: pool of 6 + one route per language", span=2)

# ── Row 3: proposed retrieval ─────────────────────────────────────────────────
box("P1", "prop", 0, ROW3, "◇ Language router",
    "Contains Urdu letters? Yes → Urdu. No → the app's language detector decides "
    "English or Roman Urdu. Correct for 100% of test queries.",
    "ℓ ∈ {English, Roman Urdu, Urdu}", risks=["F2"])
box("P2", "prop", 1, ROW3, "Run the route's retrievers",
    "English: mE5 + MiniLM\nRoman Urdu: (Translit-BM25 ⊕ mE5) + char n-gram\n"
    "Urdu: (BM25F ⊕ mE5) + mE5 + MiniLM\n⊕ = an existing RRF hybrid from the pool",
    "One ranked list per retriever", risks=["F1", "F2"])
box("P3", "prop", 2, ROW3, "Reciprocal rank fusion",
    "score(d) = Σ over lists 1 / (60 + rank of d). A list that does not retrieve d adds 0. "
    "Sort by score; ties by intent ID.",
    "C = fused intent ranking")
box("P4", "prop", 3, ROW3, "Collapse look-alikes",
    "Replace each intent by its canonical ID from D4 and keep its best rank, so "
    '"Thank the boss and say goodbye" and "Thank the neighbour …" count once.',
    "R1 = ranked canonical intents", risks=["F3"])
box("P5", "prop", 4, ROW3, "◇ Scenario known?",
    "Yes (in a session): rank only the steps of scenario s.\nNo (library search): "
    "keep the global ranking R1.",
    "R1 or R1s → Qadam step judge")

# ── Row 4: worked example (real queries from the benchmark) ──────────────────
box("X1", "example", 0, ROW4, "Trace: success (Roman Urdu)",
    'q = "Mere tasks aaj ke liye poore ho gaye hain."  Gold: Tell the boss you have finished '
    "your work.  B1 → rank 8 (not top 1) · mE5 alone → rank 57 · P1 Roman Urdu → P2–P4 → rank 1.",
    x=20, w=790)
box("X2", "example", 0, ROW4, "Trace: failure (F1 remains)",
    'q = "Kya aap ke paas double roti hai?"  Gold: Ask for an item you want to buy.  B1: no '
    'shared term · R1: rank 188 globally, rank 3 within the scenario. "Double roti" (bread) '
    "appears in no intent document.",
    x=830, w=770)

# ── Offline evaluation ───────────────────────────────────────────────────────
EVAL = dict(x=20, y=730, w=1580, h=150)
ew = (1580 - 2 * 14 - 3 * 14) / 4
for i, (bid, title, body) in enumerate([
    ("E1", "Reference labels",
     "Gold = the step a reply was written for. Roman Urdu replies that are really English are "
     "removed. The canonical map (D4) defines merged gold."),
    ("E2", "Rank quality",
     "R0 vs R1 on the same queries: Accuracy, P@5, R@5, MRR, nDCG@5 per language, plus "
     "within-scenario accuracy."),
    ("E3", "Held-out test",
     "Config frozen on the 113 scenarios (S1); tested unchanged on 115 new SODA scenarios "
     "(300 and 1,000 planned). Paired bootstrap."),
    ("E4", "Cost",
     "CPU time per query for each system. No paid API at query time; models run locally."),
]):
    box(bid, "eval", 0, ROW4, title, body, x=EVAL["x"] + 14 + i * (ew + 14), y=768, w=ew, h=100)

# edges: (source, target, points [(x,y), ...], label, label position)
EDGES = [
    ("Q", "B1", [(170, 254), (170, 284)], "", None),
    ("Q", "P1", [(20, 200), (8, 200), (8, 540), (20, 540)], "q", (8, 380)),
    ("D1", "D2", [(640, 190), (660, 190)], "", None),
    ("D2", "D3", [(960, 190), (980, 190)], "", None),
    ("D2", "D4", [(810, 126), (810, 116), (1450, 116), (1450, 126)], "intent IDs + goals", (1130, 116)),
    ("D3", "B1", [(1050, 254), (1050, 268), (250, 268), (250, 284)], "indexes (shared intent IDs)", (640, 268)),
    ("D3", "P2", [(970, 268), (970, 448), (590, 448), (590, 462)], "indexes", (780, 448)),
    ("B1", "B2", [(320, 348), (340, 348)], "", None),
    ("B3", "S1", [(960, 348), (980, 348)], "", None),
    ("B1", "P2", [(250, 412), (250, 436), (420, 436), (420, 462)], "BM25F ranking reused", (335, 436)),
    ("S1", "P2", [(1290, 412), (1290, 424), (500, 424), (500, 462)], "frozen pool + routes", (900, 424)),
    ("D4", "P4", [(1600, 190), (1610, 190), (1610, 448), (1130, 448), (1130, 462)], "canonical map", (1370, 448)),
    ("P1", "P2", [(320, 532), (340, 532)], "", None),
    ("P2", "P3", [(640, 532), (660, 532)], "", None),
    ("P3", "P4", [(960, 532), (980, 532)], "", None),
    ("P4", "P5", [(1280, 532), (1300, 532)], "", None),
    ("P5", "X2", [(1450, 602), (1450, 626)], "R1", (1470, 614)),
    ("X1", "E2", [(820, 706), (820, 730)], "R0 and R1 for every held-out query", (1000, 718)),
]

PROBLEM = [
    ("Research problem", "Which scenario step did the participant's reply mean?", None),
    ("F1  Spelling and wording", "Roman Urdu has no fixed spelling (shukriya / shukria) and "
     "synonyms share no keywords.", "F1"),
    ("F2  Script gap", "Urdu script and Latin text share no tokens, so keyword search cannot "
     "cross scripts.", "F2"),
    ("F3  Look-alike intents", '"Thanks, see you" fits 104 closing steps in 101 scenarios.', "F3"),
]
LEGEND = [("input", "Q, D  Inputs and preparation"), ("base", "B  Baseline"),
          ("select", "S  Selection (validation only)"), ("prop", "P  Proposed retrieval"),
          ("example", "X  Worked example")]
TITLE = "Cross-script intent retrieval for an English / Roman Urdu / Urdu role-play coach"
ABBR = ("BM25F = field BM25 · RRF = reciprocal rank fusion · mE5 = multilingual-E5-small · "
        "MRR = mean reciprocal rank · nDCG = normalised discounted cumulative gain · "
        "◇ = decision · arrow labels name the object carried")


# ── matplotlib renderer ──────────────────────────────────────────────────────
def render():
    fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)
    ax.axis("off")
    plt.rcParams["font.family"] = "DejaVu Sans"

    def t(x, y, s, size, **kw):
        ax.text(x, y, s, fontsize=size * PX, va="top", **kw)

    t(20, 12, TITLE, 15, weight="bold", color="#1A202C")
    ax.add_patch(Rectangle((20, 44), 1580, 64, color="#1C2E4A"))
    cw = 1580 / 4
    for i, (head, body, risk) in enumerate(PROBLEM):
        x = 20 + i * cw + 12
        if risk:
            ax.add_patch(FancyBboxPatch((x, 52), 26, 16, boxstyle="round,pad=0,rounding_size=3",
                                        fc="#F8D7D3", ec=RISK, lw=1))
            t(x + 13, 54, risk, 10, weight="bold", color=RISK, ha="center")
            t(x + 34, 53, head[4:], 12, weight="bold", color="white")
        else:
            t(x, 53, head, 12, weight="bold", color="white")
        t(x, 74, textwrap.fill(body, 62), 10, color="#D6DEE8", linespacing=1.25)

    ax.add_patch(FancyBboxPatch((EVAL["x"], EVAL["y"]), EVAL["w"], EVAL["h"],
                                boxstyle="round,pad=0,rounding_size=6", fc="#FAFBFC",
                                ec="#7A869A", lw=1.2, ls=(0, (5, 3))))
    t(EVAL["x"] + 14, EVAL["y"] + 10, "OFFLINE EVALUATION", 11.5, weight="bold", color="#2D3748")
    t(EVAL["x"] + 190, EVAL["y"] + 11, "Same held-out replies for every system. Gold labels never "
      "enter an index, a model or the selection on new scenarios.", 10.5, color="#4A5568")

    for b in BOXES:
        fill, stroke, acc = STYLE[b["kind"]]
        ax.add_patch(FancyBboxPatch((b["x"], b["y"]), b["w"], b["h"],
                                    boxstyle="round,pad=0,rounding_size=5", fc=fill, ec=stroke, lw=1.3))
        ax.add_patch(Rectangle((b["x"], b["y"] + 3), 4, b["h"] - 6, color=stroke))
        t(b["x"] + 12, b["y"] + 8, f"{b['id']}  {b['title']}", 11.5, weight="bold", color=acc)
        for k, r in enumerate(reversed(b["risks"])):
            rx = b["x"] + b["w"] - 34 - k * 32
            ax.add_patch(FancyBboxPatch((rx, b["y"] + 7), 26, 16, boxstyle="round,pad=0,rounding_size=3",
                                        fc="#FDECEA", ec=RISK, lw=1))
            t(rx + 13, b["y"] + 9, r, 10, weight="bold", color=RISK, ha="center")
        chars = int((b["w"] - 22) / 5.55)
        body = "\n".join(textwrap.fill(p, chars) for p in b["body"].split("\n"))
        t(b["x"] + 12, b["y"] + 29, body, 10, color="#2D3748", linespacing=1.28)
        if b["out"]:
            t(b["x"] + 12, b["y"] + b["h"] - 20, b["out"], 10.5, weight="bold", color=acc)

    for _, _, pts, label, lpos in EDGES:
        xs, ys = zip(*pts)
        ax.plot(xs[:-1] + (xs[-1],), ys[:-1] + (ys[-1],), color="#4A5568", lw=1.1,
                solid_capstyle="butt", zorder=1)
        ax.annotate("", xy=pts[-1], xytext=pts[-2],
                    arrowprops=dict(arrowstyle="-|>", color="#4A5568", lw=1.1,
                                    mutation_scale=9, shrinkA=0, shrinkB=0))
        if label:
            ax.text(*lpos, label, fontsize=9.5 * PX, ha="center", va="center", color="#1A202C",
                    style="italic", bbox=dict(fc="white", ec="none", pad=1.2))

    y = 896
    x = 20
    for kind, label in LEGEND:
        fill, stroke, _ = STYLE[kind]
        ax.add_patch(Rectangle((x, y), 14, 14, fc=fill, ec=stroke, lw=1.3))
        t(x + 20, y + 1, label, 10.5, color="#2D3748")
        x += 20 + len(label) * 6.3 + 26
    ax.add_patch(Rectangle((x, y), 22, 14, fc="white", ec="#7A869A", lw=1.1, ls=(0, (4, 2))))
    t(x + 28, y + 1, "Offline evaluation", 10.5, color="#2D3748")
    x += 28 + 120 + 20
    ax.add_patch(FancyBboxPatch((x, y), 22, 14, boxstyle="round,pad=0,rounding_size=3",
                                fc="#FDECEA", ec=RISK, lw=1))
    t(x + 11, y + 2, "F", 9.5, weight="bold", color=RISK, ha="center")
    t(x + 28, y + 1, "Risk named above", 10.5, color="#2D3748")
    t(20, 922, ABBR, 9.5, color="#4A5568")

    OUT.mkdir(exist_ok=True)
    for ext in ("svg", "pdf", "png"):
        fig.savefig(OUT / f"architecture.{ext}", dpi=200 if ext == "png" else 100)
    plt.close(fig)


# ── draw.io (diagrams.net) writer ────────────────────────────────────────────
def drawio():
    cells, n = [], [1]
    by_id = {b["id"]: b for b in BOXES}

    def nid():
        n[0] += 1
        return f"c{n[0]}"

    def vertex(value, x, y, w, h, style, cid=None):
        cid = cid or nid()
        cells.append(f'<mxCell id="{cid}" value="{html.escape(value)}" style="{style}" vertex="1" parent="1">'
                     f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry"/></mxCell>')
        return cid

    vertex(f"<b>{TITLE}</b>", 20, 8, 1200, 30, "text;html=1;fontSize=18;align=left;verticalAlign=middle;")
    cw = 1580 / 4
    for i, (head, body, risk) in enumerate(PROBLEM):
        tag = f'<font color="#F5B7B1">[{risk}]</font> {head[4:]}' if risk else head
        vertex(f"<b>{tag}</b><br><font color='#D6DEE8' style='font-size:11px'>{body}</font>",
               20 + i * cw, 44, cw, 64,
               "rounded=0;whiteSpace=wrap;html=1;fillColor=#1C2E4A;strokeColor=none;fontColor=#FFFFFF;"
               "align=left;verticalAlign=top;spacingLeft=10;spacingTop=4;fontSize=13;")
    vertex("<b>OFFLINE EVALUATION</b>  Same held-out replies for every system. Gold labels never enter "
           "an index, a model or the selection on new scenarios.",
           EVAL["x"], EVAL["y"], EVAL["w"], EVAL["h"],
           "rounded=1;arcSize=3;dashed=1;whiteSpace=wrap;html=1;fillColor=#FAFBFC;strokeColor=#7A869A;"
           "align=left;verticalAlign=top;spacingLeft=12;spacingTop=6;fontSize=12;")
    for b in BOXES:
        fill, stroke, acc = STYLE[b["kind"]]
        risks = " ".join(f'<font color="{RISK}"><b>[{r}]</b></font>' for r in b["risks"])
        body = html.escape(b["body"]).replace("\n", "<br>")
        out = f'<br><b><font color="{acc}">{html.escape(b["out"])}</font></b>' if b["out"] else ""
        val = (f'<b><font color="{acc}">{b["id"]}  {html.escape(b["title"])}</font></b> {risks}'
               f'<br><span style="font-size:11px">{body}</span>{out}')
        vertex(val, b["x"], b["y"], b["w"], b["h"],
               f"rounded=1;arcSize=4;whiteSpace=wrap;html=1;fillColor={fill};strokeColor={stroke};"
               "align=left;verticalAlign=top;spacingLeft=8;spacingTop=4;fontSize=12;" +
               ("dashed=0;" if b["kind"] != "eval" else ""), cid=b["id"])
    for s, tgt, pts, label, _ in EDGES:
        sb, tb = by_id[s], by_id[tgt]
        (x0, y0), (x1, y1) = pts[0], pts[-1]
        ex, ey = (x0 - sb["x"]) / sb["w"], (y0 - sb["y"]) / sb["h"]
        nx, ny = (x1 - tb["x"]) / tb["w"], (y1 - tb["y"]) / tb["h"]
        way = "".join(f'<mxPoint x="{x}" y="{y}"/>' for x, y in pts[1:-1])
        style = (f"edgeStyle=orthogonalEdgeStyle;rounded=0;html=1;endArrow=block;endSize=6;"
                 f"strokeColor=#4A5568;fontSize=11;fontStyle=2;exitX={ex:.3f};exitY={ey:.3f};"
                 f"exitDx=0;exitDy=0;entryX={nx:.3f};entryY={ny:.3f};entryDx=0;entryDy=0;")
        cells.append(f'<mxCell id="{nid()}" value="{html.escape(label)}" style="{style}" edge="1" parent="1" '
                     f'source="{s}" target="{tgt}"><mxGeometry relative="1" as="geometry">'
                     f'<Array as="points">{way}</Array></mxGeometry></mxCell>')
    x = 20
    for kind, label in LEGEND:
        fill, stroke, _ = STYLE[kind]
        vertex(label, x, 894, 190, 18, f"rounded=0;html=1;fillColor={fill};strokeColor={stroke};fontSize=11;")
        x += 200
    vertex("Offline evaluation", x, 894, 140, 18, "rounded=0;dashed=1;html=1;fillColor=none;"
           "strokeColor=#7A869A;fontSize=11;")
    vertex(f'<font color="{RISK}"><b>[F]</b></font> Risk named above', x + 150, 894, 150, 18,
           "text;html=1;fontSize=11;")
    vertex(ABBR, 20, 918, 1580, 18, "text;html=1;fontSize=10;align=left;fontColor=#4A5568;")
    xml = ('<mxfile host="app.diagrams.net"><diagram name="Architecture">'
           f'<mxGraphModel dx="1600" dy="950" grid="1" gridSize="10" pageWidth="{W}" pageHeight="{H}" '
           'page="1" math="0"><root><mxCell id="0"/><mxCell id="1" parent="0"/>'
           + "".join(cells) + "</root></mxGraphModel></diagram></mxfile>")
    (OUT / "architecture.drawio").write_text(xml, encoding="utf-8")


if __name__ == "__main__":
    render()
    drawio()
    print("wrote", ", ".join(str(OUT / f"architecture.{e}") for e in ("drawio", "svg", "pdf", "png")))
