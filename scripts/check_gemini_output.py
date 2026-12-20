"""[NEW] Validate Gemini prompt-1 output (gemini/out_prompt1_*.json) against data/intents.csv.

Checks: JSON parses, every scenario/step present, 3 Roman + 3 Urdu replies per step, the script
of each reply, empty or duplicate replies, fully-English Roman replies, exact copies of the
original Task B replies, and word overlap with the original Roman goal/exemplar text.

Usage: python3 -I -B scripts/check_gemini_output.py   (from QADAM_RESEARCH_DATA/)
"""
import csv
import json
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

RP = Path(__file__).resolve().parent.parent
G = RP / "gemini"
ARABIC = re.compile(r"[\u0600-\u06FF]")
LATIN = re.compile(r"[A-Za-z]")
WORD = re.compile(r"\w+")

# small list of very common Roman Urdu function words; a Roman reply with none of them and
# >= 3 words is flagged as possibly fully English (heuristic, checked by hand afterwards)
RU_MARKERS = set("""hai h he hain hy hay ha main mein me mai mujhe mujay muje mjhe aap ap apka aapka
apki aapki kya kia ki ka ke ko se ne bhi nahi nai nahin na ji jee haan han acha achha accha theek
thik shukriya shukria shukrya bhai beta yeh ye woh wo ho hoon hun hu kar karo karein karen karna
kahan kitne kitna kitni abhi phir fir aur or tum tu tera mera meri mere hum humein dein de do le
lo liye liya gaya gaye gayi raha rahi rahe sakta sakti sakte chahiye chahye wala wali wale kal
aaj ab sab koi kuch zara yahan wahan jaldi bohat bahut boht""".split())


def load_out():
    data, problems = {}, []
    for f in sorted(G.glob("out_prompt1_*.json")):
        txt = f.read_text(encoding="utf-8").strip()
        txt = re.sub(r"^```(?:json)?\s*|\s*```$", "", txt)
        try:
            obj = json.loads(txt)
        except json.JSONDecodeError as e:
            problems.append(f"{f.name}: JSON error {e}")
            continue
        for sc in obj.get("scenarios", []):
            data.setdefault(sc["scenario"], []).append((f.name, sc))
    return data, problems


def main():
    intents = list(csv.DictReader(open(RP / "data/intents.csv", encoding="utf-8")))
    queries = list(csv.DictReader(open(RP / "data/queries.csv", encoding="utf-8")))
    orig = {q["text"].strip().lower() for q in queries if q["task"] == "B-intent"}
    want = defaultdict(list)
    for it in intents:
        want[it["scenario"]].append(it["intent_id"])
    canon = {it["intent_id"]: it for it in intents}

    data, problems = load_out()
    print(f"scenarios returned: {len(data)} / {len(want)}")
    for s, lst in data.items():
        if len(lst) > 1:
            problems.append(f"scenario {s} appears {len(lst)} times ({[n for n, _ in lst]})")
    for s in want:
        if s not in data:
            problems.append(f"missing scenario {s}")
    for s in data:
        if s not in want:
            problems.append(f"unknown scenario id {s}")

    rows = []  # (intent, script, persona, text)
    searches = []
    got = set()
    for s, lst in data.items():
        fname, sc = lst[0]
        se = sc.get("search") or {}
        searches.append((s, se.get("roman", ""), se.get("urdu", "")))
        for st in sc.get("steps", []):
            iid = st.get("intent_id")
            if iid not in canon:
                problems.append(f"{fname}: unknown intent_id {iid}")
                continue
            got.add(iid)
            for script in ("roman", "urdu"):
                rep = st.get(script) or {}
                for p in ("P1", "P2", "P3"):
                    t = (rep.get(p) or "").strip()
                    if not t:
                        problems.append(f"{iid}: empty {script} {p}")
                        continue
                    rows.append((iid, script, p, t))
    missing = [i for s in want for i in want[s] if i not in got]
    print(f"steps returned: {len(got)} / {len(canon)}; missing: {len(missing)}")
    for m in missing[:20]:
        problems.append(f"missing step {m}")
    print(f"replies: {len(rows)} (expected {6 * len(canon)})")

    wrong_script = [r for r in rows if (r[1] == "roman" and ARABIC.search(r[3]))
                    or (r[1] == "urdu" and not ARABIC.search(r[3]))]
    latin_in_urdu = [r for r in rows if r[1] == "urdu" and LATIN.search(r[3])]
    dup = Counter((r[1], r[3].lower()) for r in rows)
    dups = {k: v for k, v in dup.items() if v > 1}
    copies = [r for r in rows if r[3].lower() in orig]
    eng = [r for r in rows if r[1] == "roman"
           and len(WORD.findall(r[3])) >= 3
           and not (set(w.lower() for w in WORD.findall(r[3])) & RU_MARKERS)]

    # word overlap of each Roman reply with the original Roman goal + exemplar (circularity proxy)
    def ov(t, ref):
        a = set(w.lower() for w in WORD.findall(t))
        b = set(w.lower() for w in WORD.findall(ref))
        return len(a & b) / max(1, len(a))
    gem_ov = [ov(r[3], canon[r[0]]["canonical_roman"] + " " + canon[r[0]]["exemplar_roman"])
              for r in rows if r[1] == "roman"]
    old = [q for q in queries if q["task"] == "B-intent" and q["script"] == "roman"
           and q["spelling_split"] == "standard"]
    old_ov = [ov(q["text"], canon[q["gold_intent_id"]]["canonical_roman"] + " "
                 + canon[q["gold_intent_id"]]["exemplar_roman"])
              for q in old if q["text"] != canon[q["gold_intent_id"]]["exemplar_roman"]]

    print(f"wrong script: {len(wrong_script)}; Latin letters inside Urdu replies: {len(latin_in_urdu)}")
    print(f"duplicate replies (same script): {len(dups)} texts, {sum(dups.values())} rows")
    print(f"exact copies of original Task B replies: {len(copies)}")
    print(f"Roman replies flagged possibly fully English (heuristic): {len(eng)}")
    for script in ("roman", "urdu"):
        for p in ("P1", "P2", "P3"):
            L = [len(WORD.findall(r[3])) for r in rows if r[1] == script and r[2] == p]
            if L:
                print(f"  words {script} {p}: mean {statistics.mean(L):.1f}, min {min(L)}, max {max(L)}")
    print(f"word overlap with original Roman goal+exemplar: Gemini {statistics.mean(gem_ov):.3f} "
          f"vs original held-out replies {statistics.mean(old_ov):.3f}")
    print(f"search queries: {len(searches)}; empty: {sum(1 for s in searches if not s[1] or not s[2])}")

    print("\nPROBLEMS:", len(problems))
    for p in problems[:40]:
        print("  -", p)
    for name, lst in (("wrong script", wrong_script), ("flagged English", eng),
                      ("copies of original", copies)):
        if lst:
            print(f"\n{name} (up to 15):")
            for r in lst[:15]:
                print("  ", r)
    if dups:
        print("\nduplicates (up to 10):")
        for k, v in list(dups.items())[:10]:
            print("  ", v, k)


if __name__ == "__main__":
    main()
