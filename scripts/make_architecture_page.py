"""Wrap figures/architecture.svg in the review page the IDEAL Labs guide asks for:
figure, intro paragraph, caption, risk table, worked example and failure case.
Writes figures/architecture.html."""

from pathlib import Path

FIG = Path(__file__).resolve().parent.parent / "figures"
svg = (FIG / "architecture.svg").read_text(encoding="utf-8")
svg = svg.replace('width="1500" height="1030" ', "", 1)

page = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Proposed architecture: trilingual step detection</title>
<meta name="claude:search" content="A research architecture figure for detecting which scenario step a participant performed from an English, Roman Urdu or Urdu reply. It traces a keyword baseline and a proposed language-routed fusion of retrievers with look-alike intent merging, followed by an offline evaluation. Includes the caption, a risk table, a worked example and a failure case, like a methods figure page from a paper.">
<link href="https://fonts.googleapis.com/css2?family=Hanken+Grotesk:wght@400;500;700&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#ffffff,#171716);--ink:light-dark(#141414,#ecebe7);--mute:light-dark(#55595e,#a9a8a2);--plane:light-dark(#efefec,#232321);--line:light-dark(#d8d8d4,#3a3a37);--acc:#ffe600}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 "Hanken Grotesk",Arial,sans-serif;overflow-x:clip}
main{max-width:1240px;margin:0 auto;padding:28px 20px 64px}
h1{font-size:clamp(28px,4vw,42px);line-height:1.08;font-weight:700;margin:0 0 10px;max-width:22ch}
h2{font-size:22px;line-height:1.2;margin:44px 0 10px}
p{max-width:72ch;margin:0 0 12px}
.lede{color:var(--mute);font-size:17px}
figure{margin:24px 0 0;background:#fff;border:1px solid var(--line);padding:12px}
figure svg{display:block;width:100%;height:auto}
figcaption{color:#2b3640;font-size:14.5px;line-height:1.5;padding:10px 4px 2px;max-width:none}
.scroll{overflow-x:auto}
table{border-collapse:collapse;width:100%;font-size:15px;margin:8px 0 14px}
th,td{text-align:left;vertical-align:top;padding:8px 10px;border-bottom:1px solid var(--line)}
th{background:var(--plane);font-weight:700}
td.n,th.n{text-align:right;font-variant-numeric:tabular-nums}
.hit td{background:color-mix(in srgb,var(--acc) 35%,transparent)}
.f{display:inline-block;font-weight:700;color:#b03a2e;background:#fbe3df;border:1px solid #b03a2e;border-radius:3px;padding:0 5px;font-size:13px}
.q{font-weight:700}
.box{background:var(--plane);padding:16px 18px;margin:12px 0;max-width:none}
.box p{max-width:80ch}
code{font-size:14px;overflow-wrap:anywhere}
ul{max-width:72ch;padding-left:20px}
li{margin:4px 0}
@media(max-width:600px){table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal;font-weight:700}}
</style>
<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})</script>
</head><body><main>

<h1>A participant's reply can match a look-alike step from the wrong scenario</h1>
<p class="lede">Figure 1 compares the app's keyword baseline with a proposed system that detects the reply's
language, fuses the retrievers that suit that language, merges look-alike intents and then picks the
step inside the current scenario.</p>

<figure>
""" + svg + """
<figcaption><b>Figure 1.</b> Proposed step detection for English, Roman Urdu and Urdu replies in a trilingual
role-play library built from SODA. Q and D1–D4 are inputs and preparation; S1–S4 choose the retriever pool
and per-language fusion once, on the 113 original scenarios only. B1–B4 are the baseline (the app's BM25F).
P1–P5 produce a fused ranking R1 and an in-session step s1. The dashed region is the independent offline
evaluation. The process ends at a ranked list and a predicted step; no text is generated.</figcaption>
</figure>

<p style="margin-top:16px">P3 chooses one fusion recipe per language, keyed by P1. Each member list adds
1/(60 + rank) for every intent it ranks; the sums are sorted to give C. The recipes and the 6-retriever pool
were fixed by S1–S4 on the 113 original scenarios and are reused unchanged on the 300- and 1000-scenario
sets. We will compare R0 with R1 and s0 with s1 on the same held-out replies, per language.</p>

<h2>Where each risk occurs and how it is tested</h2>
<table class="stack">
<thead><tr><th>Risk</th><th>Baseline location</th><th>Proposed change</th><th>Test</th></tr></thead>
<tbody>
<tr><td><span class="f">F1</span> Spelling and script</td><td>B2 matches exact words only, so "shukria" misses "shukriya".</td><td>P2 adds char n-grams, an Urdu→Latin skeleton and multilingual vectors.</td><td>Does the gold intent reach the top five (R@5) in each language?</td></tr>
<tr><td><span class="f">F2</span> Look-alike intents</td><td>B3 ranks all raw intents; a closing step from another scenario can lead.</td><td>D4 and P4 merge look-alikes; P5 restricts to the current scenario.</td><td>How often is an intent with a different meaning ranked first? Within-scenario accuracy.</td></tr>
<tr><td><span class="f">F3</span> One model for all</td><td>B2 applies the same ranker to every language.</td><td>P1 and P3 send each language to its own fusion.</td><td>MRR per language against the best single model; paired bootstrap.</td></tr>
</tbody></table>

<h2>Worked example: a look-alike is fixed by routing</h2>
<p>Held-out reply <span class="q">Q000100</span>: <i>"Theek hoon, shukriya. Aur aap?"</i>
(<i>"I'm fine, thanks. And you?"</i>). Gold intent: <code>soda_133915::greet_and_ask</code>, "Ask how the friend
is doing". These are the ranks the code produced on the 113-scenario set.</p>
<ul>
<li><b>B2–B3.</b> BM25F puts <code>soda_3423044::greet_back</code> ("Reply to the neighbour's greeting") first; the gold intent is third. R0 is wrong at the top.</li>
<li><b>P1.</b> No Urdu letters; detect_form returns Roman Urdu, so P3 uses the RU recipe.</li>
<li><b>P2–P3.</b> The two RU members disagree with BM25F:</li>
</ul>
<div class="scroll"><table>
<thead><tr><th>Intent</th><th class="n">BM25F (K)</th><th class="n">Translit-BM25</th><th class="n">mE5</th><th class="n">Member 1: Translit-BM25 + mE5</th><th class="n">Member 2: char n-gram</th><th class="n">Fused score</th><th class="n">Rank in C</th></tr></thead>
<tbody>
<tr class="hit"><td>greet_and_ask (friend), gold</td><td class="n">3</td><td class="n">7</td><td class="n">3</td><td class="n">1</td><td class="n">2</td><td class="n">1/61 + 1/62 = 0.03252</td><td class="n">1</td></tr>
<tr><td>greet_back (neighbour)</td><td class="n">1</td><td class="n">4</td><td class="n">8</td><td class="n">4</td><td class="n">14</td><td class="n">1/64 + 1/74 = 0.02914</td><td class="n">9</td></tr>
</tbody></table></div>
<ul>
<li><b>P4–P5.</b> R1 starts with the gold canonical intent. Inside scenario <code>soda_133915</code> the next step, talk_family, sits at rank 15 in C, so s1 is correct.</li>
<li><b>Why P4 matters (Q000097).</b> <i>"Shukriya, phir milte hain."</i> has gold <code>soda_1316257::close_conversation</code>. In both BM25F and C, 38 closing steps from other scenarios rank above it (rank 39). They all belong to one canonical intent, so after P4 the reply ranks first, and it is first within its scenario too.</li>
</ul>

<h2>Failure case: no shared words and no shared meaning</h2>
<div class="box">
<p>Held-out reply <span class="q">Q000026</span>: <i>"Yeh form kahan jama karana hai?"</i> (<i>"Where do I submit this form?"</i>).
Gold: <code>office::ask_for_information</code>, "Ask for the information you need". Its only exemplar is
<i>"Apna result transcript kaise milega?"</i></p>
<p>BM25F and Translit-BM25 do not retrieve it at all, because no word is shared. mE5 puts it at 107 and char n-gram at 33.
In C it is 80th (58th after P4). Inside the scenario, P5 still prefers <code>office::request_followup</code>, so s1 is wrong.</p>
<p>The goal is generic and one exemplar does not cover the ways people ask for information. Possible fixes, not yet
tested: more exemplars per intent, or a confidence threshold that asks the participant to rephrase.</p>
</div>

<h2>Review statement</h2>
<p>For a participant's reply in Roman Urdu, the baseline may rank a look-alike step from another scenario first at
B3. I propose language-routed fusion with look-alike merging (P1–P5), because no single retriever was best in all three
languages and many steps repeat across scenarios. I will compare BM25F (R0, s0) with P1–P5 (R1, s1) on held-out
replies from 113, 300 and 1000 SODA scenarios using Accuracy, P@5, R@5, MRR, nDCG@5 and within-scenario accuracy.
When a reply shares neither words nor meaning with any exemplar, the system still returns its best guess. A
rephrase fallback is proposed but not yet tested.</p>
<p><b>Final check.</b> Remove P4 and the ranking is scored over raw intents (the "raw global" column in E2).
Replace P3 with the best single model and routing is removed. Both ablations use the same held-out replies.</p>

<h2>Files</h2>
<ul>
<li><code>figures/architecture.drawio</code>: editable in diagrams.net</li>
<li><code>figures/architecture.svg</code>: vector figure for the paper; PowerPoint can convert it to editable shapes</li>
<li><code>scripts/make_architecture.py</code>: draws both from one box list</li>
</ul>
</main></body></html>
"""
(FIG / "architecture.html").write_text(page, encoding="utf-8")
print("wrote", FIG / "architecture.html")
