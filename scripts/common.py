"""
Shared helpers for the research_paper experiments.

READ-ONLY with respect to the project: this module imports the backend's own search code
(QADAM-BACKEND/app/search/...) and reads the scenario YAML files, but never writes inside
QADAM-BACKEND. Bytecode writing is disabled so no __pycache__ appears in the repo.

The backend's scenario loader needs pydantic + app settings (.env), which are not needed
for retrieval. We therefore install two tiny stand-in modules *in memory only*:
  app.scenarios.schema  -> LocalizedText = dict, ScenarioDef = object (type hints only)
  app.scenarios.loader  -> load_dir(): yaml.safe_load each file into attribute objects
The real loader does exactly yaml.safe_load + pydantic validation with defaults
(entry_line=None, success_keywords=[], suggested_replies=[]); all 113 files are
status: approved, and load_dir does not filter on status, so the stand-in is equivalent
for search purposes. reproduce_check() in run_taskA.py verifies this against the
committed numbers in evaluation/search_results.md.
"""

from __future__ import annotations

import math
import os
import random
import re
import sys
import types
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

sys.dont_write_bytecode = True

SCRIPTS = Path(__file__).resolve().parent
RP = SCRIPTS.parent  # research_paper/
WS = RP.parent  # workspace root containing the three repos
BACKEND = Path(os.environ.get("QADAM_BACKEND", WS / "QADAM-BACKEND")).expanduser()
SCENARIO_DIR = BACKEND / "scenarios"
QUERY_FILE = BACKEND / "evaluation" / "search_queries.yaml"
DATA = RP / "data"
RESULTS = RP / "results"
FIGURES = RP / "figures"

if str(BACKEND) not in sys.path:
    sys.path.insert(0, str(BACKEND))

import yaml  # noqa: E402


# ── In-memory stand-ins for the pydantic-based schema / loader ────────────────
class NS(types.SimpleNamespace):
    pass


_STEP_DEFAULTS = {"entry_line": None, "success_keywords": [], "suggested_replies": []}


def _scenario_ns(raw: dict) -> NS:
    steps = [NS(**{**_STEP_DEFAULTS, **st}) for st in raw["steps"]]
    return NS(**{**raw, "character": NS(**raw["character"]), "steps": steps})


def load_dir(directory) -> dict[str, NS]:
    out = {}
    for path in sorted(Path(directory).glob("*.yaml")):
        raw = yaml.safe_load(path.read_text(encoding="utf-8"))
        assert raw["id"] == path.stem, path
        out[raw["id"]] = _scenario_ns(raw)
    return out


def _install_stubs() -> None:
    import app  # noqa: F401  (real package, empty __init__)
    import app.scenarios  # noqa: F401  (real package, empty __init__)

    schema = types.ModuleType("app.scenarios.schema")
    schema.LocalizedText = dict
    schema.ScenarioDef = object
    loader = types.ModuleType("app.scenarios.loader")
    loader.load_dir = load_dir
    sys.modules["app.scenarios.schema"] = schema
    sys.modules["app.scenarios.loader"] = loader


_install_stubs()

from app.engine.language import detect_form  # noqa: E402
from app.search import scenarios as appsearch  # noqa: E402  (the production search code)
from app.search.scenarios import ScenarioIndex, normalize, terms, words  # noqa: E402,F401


# ── Provenance of each scenario file ──────────────────────────────────────────
HANDWRITTEN = {"kiryana_shop", "office", "reception"}


def provenance(sid: str) -> str:
    """'handwritten', 'handwritten-template' (scripts/soda_topics.py) or 'llm:<model>'."""
    if sid in HANDWRITTEN:
        return "handwritten"
    head = (SCENARIO_DIR / f"{sid}.yaml").read_text(encoding="utf-8").split("\nid:")[0]
    m = re.search(r"Rewritten for Pakistan in English, Roman Urdu and Urdu by (.+?)\.\s*$", head, re.M)
    if m:
        return f"llm:{m.group(1)}" if "/" in m.group(1) else "llm:unrecorded"
    if "build_soda_scenarios.py from scripts/soda_topics.py" in head:
        return "handwritten-template"
    return "unknown"


# ── Task B: intents (scenario steps) and queries (participant replies) ────────
FORMS = ("en", "roman_ur", "ur")


@dataclass
class Intent:
    intent_id: str  # "<scenario_id>::<step_id>"
    scenario: str
    step_id: str
    step_index: int
    goal: dict
    exemplar: dict  # the first suggested reply (== example_reply in 379/386 steps)
    provenance: str


@dataclass
class Query:
    query_id: str
    text: str
    script: str  # "urdu" | "roman"
    gold: str  # intent_id
    scenario: str
    source: str
    split: str  # "standard" | "noisy"
    setting: str  # which doc setting this query belongs to: "goal+ex" held-out or "goal" all
    roman_is_english: bool = False
    base_query_id: str = ""  # for noisy queries: the standard query they perturb
    extra: dict = field(default_factory=dict)


def _distinct_replies(st) -> list[dict]:
    seen, out = set(), []
    for r in [st.example_reply, *st.suggested_replies]:
        key = (r.get("roman_ur", ""), r.get("ur", ""), r.get("en", ""))
        if key not in seen:
            seen.add(key)
            out.append(r)
    return out


def build_task_b():
    scen = load_dir(SCENARIO_DIR)
    intents: list[Intent] = []
    queries: list[Query] = []
    qn = 0
    for sid, s in scen.items():
        prov = provenance(sid)
        source = (
            "groq-synthetic:" + prov.split(":", 1)[1] if prov.startswith("llm:") else prov
        )
        for i, st in enumerate(s.steps):
            iid = f"{sid}::{st.id}"
            replies = _distinct_replies(st)
            exemplar = st.suggested_replies[0] if st.suggested_replies else st.example_reply
            intents.append(Intent(iid, sid, st.id, i, dict(st.goal), dict(exemplar), prov))
            ex_key = (exemplar.get("roman_ur", ""), exemplar.get("ur", ""), exemplar.get("en", ""))
            for r in replies:
                held_out = (r.get("roman_ur", ""), r.get("ur", ""), r.get("en", "")) != ex_key
                settings = ["goal"] + (["goal+ex"] if held_out else [])
                for script, form in (("roman", "roman_ur"), ("urdu", "ur")):
                    text = (r.get(form) or "").strip()
                    if not text:
                        continue
                    qn += 1
                    rie = script == "roman" and (
                        detect_form(text) == "en"
                        or text.casefold() == (r.get("en") or "").strip().casefold()
                    )
                    for setting in settings:
                        queries.append(
                            Query(f"B{qn:05d}", text, script, iid, sid, source, "standard",
                                  setting, rie)
                        )
    return scen, intents, queries


# ── Synthetic Roman Urdu spelling noise (NEW; not in the repo) ────────────────
# Rules model spelling variation seen in real Roman Urdu texting (vowel length,
# final -e/-ay, dropped vowels, h-dropping in aspirates). Deterministic given the seed.
_NOISE_RULES: list[tuple[str, str]] = [
    ("aa", "a"), ("a", "aa"), ("ee", "i"), ("i", "ee"), ("oo", "u"), ("u", "oo"),
    ("ay$", "e"), ("e$", "ay"), ("ai", "ay"), ("ai", "e"),
    ("chh", "ch"), ("kh", "k"), ("bh", "b"), ("ph", "f"),
    ("q", "k"), ("w", "v"), ("v", "w"),
]
_VOWEL_IN = re.compile(r"(?<=[b-df-hj-np-tv-z])[aeiou](?=[b-df-hj-np-tv-z])")


def perturb_word(w: str, rng: random.Random) -> str:
    if len(w) < 3 or not w.isalpha() or not w.isascii():
        return w
    options = []
    for pat, rep in _NOISE_RULES:
        for m in re.finditer(pat, w):
            options.append(w[: m.start()] + rep + w[m.end():])
    for m in _VOWEL_IN.finditer(w):  # texting-style vowel drop: kitne -> ktne
        options.append(w[: m.start()] + w[m.end():])
    options = [o for o in options if o != w and len(o) >= 2 and not re.search(r"(.)\1\1", o)]
    return rng.choice(options) if options else w


def perturb(text: str, rng: random.Random, rate: float = 0.5) -> str:
    def sub(m):
        w = m.group(0)
        if rng.random() >= rate:
            return w
        low = perturb_word(w.lower(), rng)
        return low if w.islower() else (low.capitalize() if w[:1].isupper() else low)

    return re.sub(r"[A-Za-z]+", sub, text)


def add_noisy(queries: list[Query], seed: int = 13, rate: float = 0.5) -> list[Query]:
    rng = random.Random(seed)
    out = []
    by_text: dict[tuple, str] = {}
    for q in queries:
        if q.script != "roman" or q.split != "standard":
            continue
        key = (q.query_id,)
        if key not in by_text:
            by_text[key] = perturb(q.text, rng, rate)
        out.append(Query(q.query_id + "n", by_text[key], "roman", q.gold, q.scenario,
                         q.source + "+rule-noise", "noisy", q.setting, q.roman_is_english,
                         base_query_id=q.query_id))
    return out


# ── Rule-based Urdu-script → Latin "consonant skeleton" transliteration (NEW) ─
_UR2LAT = {
    "ا": "", "آ": "", "أ": "", "ع": "", "ء": "", "ئ": "", "ؤ": "", "ى": "", "ي": "", "ی": "", "ے": "",
    "و": "", "ہ": "", "ھ": "", "ح": "", "ة": "", "ۃ": "", "ه": "",
    "ب": "b", "پ": "p", "ت": "t", "ٹ": "t", "ط": "t", "ث": "s", "س": "s", "ص": "s",
    "ج": "j", "چ": "c", "خ": "x", "د": "d", "ڈ": "d", "ذ": "z", "ز": "z", "ض": "z", "ظ": "z",
    "ژ": "z", "ر": "r", "ڑ": "r", "ش": "S", "غ": "g", "گ": "g", "ف": "f", "ق": "k", "ک": "k",
    "ك": "k", "ل": "l", "م": "m", "ن": "n", "ں": "n",
}
_UR_INITIAL_VOWEL = set("اآأع")
_DIGRAPHS = [("kh", "x"), ("sh", "S"), ("ch", "c"), ("gh", "g"), ("zh", "z"), ("q", "k"), ("ph", "p")]
_DROP_LAT = set("aeiouhywv")
_SKELETON_ALIASES = {"c": "c"}


def skeleton(word: str) -> str:
    """One word (Roman Urdu, English or Urdu script) → consonant skeleton key.
    Short vowels are not written in Urdu script, so both scripts are reduced to
    consonants; a word-initial vowel is kept as 'a' (اور -> 'ar', aur -> 'ar')."""
    w = unicodedata.normalize("NFKC", word).casefold()
    w = appsearch._URDU_DIACRITICS.sub("", w).translate(appsearch._URDU_VARIANTS)
    if not w:
        return ""
    if any("؀" <= ch <= "ۿ" for ch in w):
        head = "a" if w[0] in _UR_INITIAL_VOWEL else ""
        body = "".join(_UR2LAT.get(ch, "") for ch in w)
    else:
        w = re.sub(r"[^a-z0-9]", "", w)
        if not w:
            return ""
        if w.isdigit():
            return w
        for a, b in _DIGRAPHS:
            w = w.replace(a, b)
        head = "a" if w[0] in "aeiou" else ""
        body = "".join(ch for ch in w if ch not in _DROP_LAT)
    out = re.sub(r"(.)\1+", r"\1", head + body)
    return out


_SKEL_STOP = None


def skeleton_stopwords() -> set[str]:
    global _SKEL_STOP
    if _SKEL_STOP is None:
        src = list(appsearch.ROMAN_URDU_STOPWORDS) + list(appsearch.URDU_STOPWORDS)
        _SKEL_STOP = {skeleton(w) for w in src} - {""}
    return _SKEL_STOP


def skeleton_terms(text: str) -> list[str]:
    stop = skeleton_stopwords()
    out = []
    for w in re.findall(r"\w+", text):
        k = skeleton(w)
        if len(k) >= 2 and k not in stop:
            out.append(k)
    return out


# ── A plain BM25 with the app's formula (same IDF, same k1/b defaults) ─────────
class BM25:
    def __init__(self, docs: list[list[str]], k1: float = 0.5, b: float = 0.75):
        self.k1, self.b, self.n = k1, b, len(docs)
        self.tf = [Counter(d) for d in docs]
        self.len = [len(d) for d in docs]
        self.avg = (sum(self.len) / self.n) or 1.0
        self.df = Counter(t for c in self.tf for t in c)
        self.post: dict[str, list[tuple[int, int]]] = {}
        for i, c in enumerate(self.tf):
            for t, f in c.items():
                self.post.setdefault(t, []).append((i, f))

    def idf(self, t):
        df = self.df.get(t, 0)
        return math.log(1 + (self.n - df + 0.5) / (df + 0.5))

    def scores(self, q: list[str]):
        import numpy as np

        s = np.zeros(self.n)
        for t in dict.fromkeys(q):  # each query term once, as in the app
            for i, f in self.post.get(t, ()):
                norm = 1 - self.b + self.b * self.len[i] / self.avg
                ptf = f / norm
                s[i] += self.idf(t) * ptf * (self.k1 + 1) / (ptf + self.k1)
        return s


# ── Character n-gram TF-IDF (NEW baseline, robust to spelling) ────────────────
class CharNgram:
    def __init__(self, docs: list[str], n_min=3, n_max=5):
        import numpy as np

        self.n_min, self.n_max = n_min, n_max
        grams = [self._grams(d) for d in docs]
        self.df = Counter(g for gs in grams for g in set(gs))
        self.N = len(docs)
        self.vocab = {g: i for i, g in enumerate(self.df)}
        self.idf = np.array([math.log((1 + self.N) / (1 + self.df[g])) + 1 for g in self.vocab])
        self.M = np.vstack([self._vec(gs) for gs in grams]) if docs else None

    def _grams(self, text):
        out = []
        for w in words(text):
            w = f" {appsearch._REPEATED.sub(r'\1', w) if w.isascii() else w} "
            for n in range(self.n_min, self.n_max + 1):
                out.extend(w[i:i + n] for i in range(max(1, len(w) - n + 1)))
        return out

    def _vec(self, grams):
        import numpy as np

        v = np.zeros(len(self.vocab))
        for g, c in Counter(grams).items():
            j = self.vocab.get(g)
            if j is not None:
                v[j] = (1 + math.log(c)) * self.idf[j]
        nrm = np.linalg.norm(v)
        return v / nrm if nrm else v

    def scores(self, text):
        return self.M @ self._vec(self._grams(text))


# ── Ranking metrics ───────────────────────────────────────────────────────────
def rank_of(scores, gold_idx: int, positive_only: bool = True) -> float:
    """1-based rank of gold among all docs (ties broken pessimistically against gold
    only for docs with strictly higher score; equal scores share the better rank
    order by index, as the app does). inf if gold is not retrieved (score <= 0)."""
    import numpy as np

    g = scores[gold_idx]
    if positive_only and g <= 0:
        return math.inf
    higher = int(np.sum(scores > g))
    ties_before = int(np.sum(scores[:gold_idx] == g))
    return 1 + higher + ties_before


def metrics_from_ranks(ranks: list[float], ks=(1, 5, 10)) -> dict[str, float]:
    n = len(ranks) or 1
    out = {f"R@{k}": sum(r <= k for r in ranks) / n for k in ks}
    out["MRR"] = sum((1 / r) if r != math.inf else 0.0 for r in ranks) / n
    return out


def paired_bootstrap(a, b, n_boot=1000, seed=7):
    """Paired bootstrap over queries: mean(a-b), 95% CI, two-sided p."""
    import numpy as np

    a, b = np.asarray(a, float), np.asarray(b, float)
    d = a - b
    rng = np.random.default_rng(seed)
    idx = rng.integers(0, len(d), size=(n_boot, len(d)))
    means = d[idx].mean(axis=1)
    lo, hi = np.percentile(means, [2.5, 97.5])
    p = 2 * min((means <= 0).mean(), (means >= 0).mean())
    return float(d.mean()), float(lo), float(hi), float(min(1.0, p))
