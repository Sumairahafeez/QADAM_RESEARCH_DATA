# Analysis

All numbers come from files in `results/`. The primary setting is Task B `goal+ex` (386 intents,
390 held-out queries per script) unless stated otherwise. Significance: paired bootstrap, 1000
resamples (`results/taskB_bootstrap.*`, `results/taskA_bootstrap.csv`). With ~10 comparisons per
cell and no correction, **p < 0.005** is the conservative threshold; p-values between 0.005 and 0.05
are reported as "nominal".

## 1. Ranking of methods

### Task B, MRR (R@1 in brackets)

| Method | Roman, mixed index | Urdu, mixed index | Roman-noisy, mixed | Roman → Urdu index | Urdu → Roman index |
|---|---:|---:|---:|---:|---:|
| BM25 | 0.430 (0.349) | 0.435 (0.362) | 0.361 (0.300) | 0.023 (0.021) | 0.022 (0.021) |
| BM25F (app) | 0.437 (0.356) | 0.438 (0.362) | 0.395 (0.310) | 0.023 (0.021) | 0.022 (0.021) |
| Char n-gram TF-IDF [NEW] | **0.451** (0.362) | 0.434 (0.349) | **0.425** (0.338) | 0.027 (0.023) | 0.025 (0.021) |
| Translit+BM25 [NEW] | 0.371 (0.292) | 0.353 (0.269) | 0.373 (0.295) | 0.277 (0.195) | 0.289 (0.213) |
| MiniLM-L12 multilingual [NEW] | 0.272 (0.215) | 0.461 (0.377) | 0.181 (0.126) | 0.125 (0.077) | 0.148 (0.097) |
| mE5-small [NEW] | 0.382 (0.297) | **0.509** (0.415) | 0.314 (0.231) | 0.215 (0.144) | 0.234 (0.182) |
| RRF BM25F(app)+mE5 [NEW] | **0.451** (0.356) | 0.487 (0.405) | 0.411 (0.318) | 0.214 (0.144) | 0.234 (0.182) |
| RRF Translit+BM25+mE5 [NEW] | 0.438 (0.354) | 0.465 (0.379) | 0.413 (0.326) | **0.293** (0.197) | **0.293** (0.208) |
| RRF BM25F(app)+MiniLM [NEW] | 0.355 (0.267) | 0.481 (0.397) | 0.292 (0.195) | 0.130 (0.079) | 0.153 (0.105) |

Full tables, including R@5, R@10 and the `goal` setting: `results/taskB_summary.md`.
Figures: `figures/taskB_MRR_by_method_and_script.png`, `figures/taskB_R1_by_method_and_script.png`,
`figures/taskB_recall_at_k.png`.

**The ranking does not hold across scripts. It flips between Roman Urdu and Urdu script.**

- **Roman Urdu queries (the research question):** lexical methods lead. The app's BM25F, char
  n-grams and the BM25F+mE5 hybrid are statistically tied (best vs runner-up: Δ MRR = +0.000,
  p = 0.98). **mE5-small is worse than plain BM25** (Δ MRR −0.048, 95% CI [−0.082, −0.011],
  p = 0.014, nominal). **MiniLM is much worse** (Δ −0.159, p < 0.001). The multilingual encoders
  read Urdu script far better than Romanised Urdu. A spot check shows the same: MiniLM scores
  "Say goodbye" as the closest goal to *Yeh kitne ka hai?* ("how much is this?").
- **Urdu-script queries:** mE5-small is best (MRR 0.509 vs BM25 0.435, Δ +0.075, CI [+0.041,
  +0.111], p < 0.001). Fusing it with BM25F does not help: the hybrid is slightly below mE5 alone
  (Δ MRR −0.023, p = 0.08 in the mixed index; −0.030, p = 0.01 in urdu→urdu).
- **Noisy Roman Urdu:** spelling noise lowers BM25 by 0.069 MRR (0.430 → 0.361) and mE5-small by
  0.068 (0.382 → 0.314). The app's typo matching halves the loss for BM25F (0.437 → 0.395, −0.042).
  Char n-grams lose only 0.026, and Translit+BM25 loses nothing (0.371 → 0.373), because its skeleton
  key absorbs exactly the vowel-type noise our rules inject (circular in part; see §4). On noisy
  queries, char n-grams (+0.065 vs BM25, p < 0.001) and both mE5 hybrids (+0.050/+0.052,
  p = 0.006/0.010) beat BM25. Char n-grams vs the best hybrid is not significant (p = 0.50).
- **Cross-script (query and intents in different scripts):** BM25, BM25F and char n-grams find almost
  nothing (MRR ≈ 0.02). Their few hits are digits and English words that occur in Urdu-script text, e.g. "350"
  in *Theek hai, 350 rupay*. **Transliteration + BM25 is the best single method** (roman→urdu
  MRR 0.277 vs 0.023; Δ +0.254, p < 0.001), ahead of mE5-small (0.215). The Translit+mE5 hybrid is
  highest (0.293), but it is not significantly better than Translit+BM25 alone (Δ +0.017, p = 0.27).
- **Transliteration costs accuracy within a script:** collapsing words to consonant skeletons
  merges different words, so Translit+BM25 is 0.06–0.08 MRR below BM25 when the scripts already match
  (p < 0.001 in both mixed cells).

### Answer to the research question

For a Roman Urdu query with inconsistent spelling:
1. If the intent library is indexed in Roman Urdu (or all forms, as in the app), **lexical
   matching with spelling tolerance is best**: char n-grams or the app's BM25F with typo matching, or
   their fusion with mE5-small. Out-of-the-box multilingual embeddings do **not** help and can hurt.
2. If the intents exist only in Urdu script, **transliteration + BM25 is required**. Embeddings
   recover about three quarters of its MRR. Plain BM25 fails completely.
3. No single method is best in all cells. The most robust is **RRF(Translit+BM25, mE5-small)**: it is
   within 0.025 MRR of the best method in every Roman and cross-script cell, and best in two of them.
   Where it was the runner-up it was not significantly worse (roman-noisy→roman vs char n-grams:
   Δ −0.023, p = 0.16; roman-noisy, mixed: Δ −0.012, p = 0.50). It was not tested pairwise against the
   best method in the other cells. In the Urdu mixed cell, mE5 alone is higher by 0.044 MRR.

### In-session retrieval (within the scenario)

When the scenario is known and only its 2–4 steps compete, absolute accuracy is much higher, and
**embeddings help the most** (within-scenario R@1, `goal+ex`):

| Method | Roman, mixed | Urdu, mixed |
|---|---:|---:|
| BM25 | 0.749 | 0.754 |
| BM25F (app) | 0.751 | 0.754 |
| Char n-gram TF-IDF | 0.805 | 0.792 |
| mE5-small | 0.818 | **0.920** |
| RRF BM25F(app)+mE5 | **0.851** | 0.882 |

These differences were not bootstrap-tested (only global R@1/MRR were). This is the setting that
matches the live practice loop, where the app's step judge decides whether the reply fits the current
step.

### `goal` setting (no exemplar, goal text only)

All methods drop (Roman mixed MRR 0.17–0.33) because the documents are short instructions
("Ask the price") and the queries are replies ("Yeh kitne ka hai?"). The ordering is unchanged:
lexical ≥ fusion > mE5 > MiniLM on Roman, embeddings/fusion > lexical on Urdu, and on roman→urdu
Translit+BM25 (0.192) and RRF Translit+mE5 (0.223) > mE5 (0.152) > BM25 (0.000).

### Task A (79 human-written scenario-search queries)

`results/taskA_summary.md`. The app's Field BM25 reaches MRR@10 0.908 overall. The repo's own committed
numbers reproduce exactly (`results/taskA_reproduction_check.md`; MRR here is cut at 10, which
explains 0.908 vs the repo's 0.909). Best overall: RRF FieldBM25(app)+MiniLM 0.940 and RRF
FieldBM25(app)+mE5 0.925. **Neither is significantly better** (p = 0.14 and 0.44). On the 17 Roman Urdu
queries, MiniLM is significantly worse than Field BM25 (0.667 vs 0.863, p = 0.004), consistent with
Task B. Transliteration does not help (0.728, p = 0.16), and the Translit+mE5 hybrid is the best
Roman method (0.901, n.s.). All six Urdu-script queries are solved at rank 1 by every method
except TF-IDF/GVSM/LSI, so they cannot separate methods. Embeddings help mostly on the 7
vocabulary-mismatch queries (mE5 0.786 vs 0.559; n = 7, not significant).

## 2. Error analysis

Every failure (gold not at rank 1) in five `goal+ex` cells is assigned one category by ordered,
mechanical rules (`scripts/analyze.py`, docstring). Counts: `results/error_categories.csv`.
48 failures (4 per method × cell, stratified by category) were read by hand: `results/error_analysis_sample.csv`,
listed in §2.3.

### 2.1 Category shares (failed queries per method)

| Cell / method | Failed | Near-duplicate intent | Roman field is English* | Same scenario, other step | Spelling variation | Translit collision | No match | Lexical gap | Other (ranking / semantic) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Roman mixed / BM25F (app) | 251 | 74 (29%) | 33 | 12 | – | – | 0 | 46 | 86 |
| Roman mixed / Char n-gram | 249 | 89 (36%) | 33 | 10 | – | – | 0 | 44 | 73 |
| Roman mixed / mE5-small | 274 | 90 (33%) | 33 | 11 | – | – | 0 | – | 140 |
| Roman mixed / Translit+BM25 | 276 | 79 (29%) | 40 | 7 | – | 36 | 1 | 34 | 79 |
| Roman-noisy / BM25F (app) | 269 | 78 | 35 | 10 | 20 | – | 0 | 60 | 66 |
| Roman-noisy / mE5-small | 300 | 84 | 35 | 8 | 30 | – | 0 | – | 143 |
| Roman-noisy / Char n-gram | 258 | 86 | 34 | 8 | 13 | – | 0 | 55 | 62 |
| Urdu mixed / mE5-small | 228 | 97 (43%) | – | 6 | – | – | 0 | – | 125 |
| Roman→Urdu / BM25F (app) | 382 | 0 | 51 | 0 | – | – | **320** | 9 | 2 |
| Roman→Urdu / Translit+BM25 | 314 | 79 | 49 | 7 | – | 40 | 4 | 46 | 90 |
| Roman→Urdu / mE5-small | 334 | 62 | 36 | 8 | – | – | 0 | – | 228 |

\*Heuristic flag from the app's `detect_form`. The manual audit (`data/roman_english_audit.csv`) confirms
64 of its 103 flags as fully English; the remaining 39 are Roman Urdu or code-mixed
(`Thanks, kal milte hain`). So this column over-counts by about a third.

### 2.2 What the categories show

1. **Near-duplicate / generic intents (≈30–43% of all failures, the largest category for every
   method).** 99 of the 386 intents (26%) are a closing step (close / thank / goodbye), and
   `close_conversation` alone occurs in 53 scenarios. A reply such as *Shukriya, phir milenge*
   matches any of them equally well. In a global ranking, these failures are a property of
   the intent inventory, not of the retriever. Embeddings suffer most here, because they map all
   "thanks, goodbye" lines to nearly the same point. This category vanishes in the within-scenario
   setting.
2. **Cross-script "no match" (lexical methods).** 320 of the 382 BM25F failures on roman→urdu return
   nothing at all: no token is shared across scripts.
3. **Lexical gap / paraphrase.** The reply and the goal share no term: *Aap kitna kharch karna
   chahte hain?* vs "Ask the customer's budget"; *Ek ticket kitne ka hai?* vs "Ask the fare". This is
   where embeddings should help and sometimes do (they turn these into "semantic confusion" at better
   ranks), but on Roman Urdu they often land on unrelated intents (*Kya yeh badal sakte hain?*
   "can these be changed?" → "Ask the friend for a game idea", gold at rank 82).
4. **Spelling variation (noisy split).** These are failures where the same method got the clean query
   right: mE5 30, BM25F 20, Translit+mE5 hybrid 14, char n-gram 13. Examples: *Yeh kitna mehnga he?*
   (`hai`→`he`) loses BM25F's match to "Ask the price"; *Fir milte hain!* (`phir`→`fir`).
5. **Transliteration collisions** (36–44 per cell for Translit+BM25). The skeleton merges different
   words, e.g. `baat`/`bohat` → `bt`, `ke/ki/ka/ko/kya` → `k`, which pulls in intents that share only a
   skeleton.
6. **Same scenario, wrong step (≈3–5%).** These are adjacent steps that a person would also
   confuse: "Ask the coach if you will start" vs "Tell the coach you are ready to play";
   "Say you want to return something" vs "Choose an exchange or refund".
7. **Data errors.** English text in the Roman Urdu field (64 confirmed), and gold labels that are
   arguably wrong. *Mujhe paise wapas chahiye* ("I want my money back") is gold for "Choose an
   exchange or refund", which is fine, but some replies fit a neighbouring step as well as their own.
   No second annotator has checked the gold labels (see gaps §4).

### 2.3 Sampled failures (48, read by hand)

Generated from `results/error_analysis_sample.csv` (rank `inf` = gold not retrieved at all):

#### near-duplicate-intent (11)

| Cell | Method | Query | Gold intent (goal) | Wrong top-1 (goal) | Gold rank |
|---|---|---|---|---|---:|
| mixed: roman | BM25F (app) | Shukriya, phir milenge. | `soda_plans::close` (Finish the conversation politely) | `soda_4102287::close_conversation` (Thank the hairdresser and say goodbye) | 113 |
| mixed: roman | Translit+BM25 | Thanks, phir milte hain! | `soda_2587543::close_conversation` (Thank the boss and say goodbye) | `soda_5249101::close_conversation` (Thank the neighbour and say goodbye) | inf |
| mixed: roman | mE5-small | Mujhe baat karna pasand aaya, phir milte hain. | `soda_362929::close_conversation` (Thank the friend and say goodbye) | `soda_1581018::close_conversation` (Thank the cousin and say goodbye politely) | 130 |
| mixed: roman | Hybrid RRF: Translit+BM25+mE5-small | Shukriya, phir milenge. | `soda_market::close` (Finish the conversation politely) | `soda_3055896::say_goodbye` (Say goodbye) | 67 |
| mixed: roman-noisy | BM25F (app) | Fir milte hain! | `soda_654857::closing` (Thank and say goodbye) | `soda_5249101::close_conversation` (Thank the neighbour and say goodbye) | inf |
| mixed: roman-noisy | Translit+BM25 | Thik hoon, shukrya. Aur aap? | `soda_133915::greet_and_ask` (Ask how the friend is doing) | `soda_3055896::ask_how_are_you` (Ask how you are doing) | 7 |
| mixed: roman-noisy | mE5-small | Shukriya, bad mein meelte hain! | `soda_3905449::close` (Thank the shop assistant and say goodbye) | `soda_462584::close_conversation` (End the chat politely.) | 49 |
| mixed: roman-noisy | Hybrid RRF: Translit+BM25+mE5-small | Shukreeya, fir milengay. | `soda_job_interview::close` (Finish the conversation politely) | `soda_2557598::give_thanks` (Thank the waiter) | 87 |
| roman->urdu | Translit+BM25 | Shukriya, main baad mein wapas aungi. | `soda_1667305::thank_and_goodbye` (Thank the assistant and end the conversation) | `soda_5153261::close_conversation` (Thank the waiter and leave) | 91 |
| roman->urdu | mE5-small | Shukriya, kal milte hain. | `soda_2417202::close_conversation` (Politely end the conversation) | `soda_1904649::thank_and_leave` (Thank the mechanic and say goodbye.) | 72 |
| roman->urdu | Hybrid RRF: Translit+BM25+mE5-small | Shukriya, baad mein milte hain. | `soda_1724169::close_conversation` (Thank and say goodbye) | `soda_2142436::thank_goodbye` (Thank the coach and say goodbye.) | 34 |

#### roman-field-is-English (9)

| Cell | Method | Query | Gold intent (goal) | Wrong top-1 (goal) | Gold rank |
|---|---|---|---|---|---:|
| mixed: roman | BM25F (app) | The crab cakes taste great, thanks! | `soda_984858::give_feedback` (Tell the waiter you like the food) | `soda_984858::order_starter` (Order a starter) | 66 |
| mixed: roman | mE5-small | Thanks, alvida. | `soda_3871543::close_conversation` (Thank the shop assistant and say goodbye.) | `soda_1316257::close_conversation` (Thank the boss and say goodbye politely.) | 23 |
| mixed: roman | Hybrid RRF: Translit+BM25+mE5-small | Sure, I can add more distance. | `soda_1012191::suggest_mileage` (Accept mileage advice and agree to try) | `soda_3816495::confirm_decision` (Confirm that you are sure about this choice.) | 27 |
| mixed: roman-noisy | BM25F (app) | Hello, I am feene. Aand you? | `soda_1012191::greet` (Say hello and ask how you are) | `soda_5277441::greet` (Say hello and ask how grandma is) | 4 |
| mixed: roman-noisy | mE5-small | Thnks, kaal milte haain. | `soda_5854693::close_conversation` (Thank your mother and say goodnight.) | `soda_market::ask_item` (Ask for what you want and how much) | 23 |
| mixed: roman-noisy | Hybrid RRF: Translit+BM25+mE5-small | Thnks, alveeda! | `soda_4102287::close_conversation` (Thank the hairdresser and say goodbye) | `soda_2004982::close_conversation` (Politely end the chat.) | 54 |
| roman->urdu | BM25F (app) | Can I help you? | `soda_499461::ask_for_help` (Ask if you need help) | — (nothing retrieved) | inf |
| roman->urdu | mE5-small | Barah-e-karam poore baal kaat dein. | `soda_1936875::ask_shave` (Ask to shave all your hair) | `soda_2417202::request_feedback` (Ask the boss for feedback on your work) | 4 |
| roman->urdu | Hybrid RRF: Translit+BM25+mE5-small | I just started a new job in tech. | `soda_5277441::share_job` (Tell grandma about your new job) | `reception::state_reason` (Say why you have come) | 18 |

#### no-match (4)

| Cell | Method | Query | Gold intent (goal) | Wrong top-1 (goal) | Gold rank |
|---|---|---|---|---|---:|
| mixed: roman | Translit+BM25 | Hello, main aap hoon. | `soda_1940559::introduce_yourself` (Introduce yourself) | — (nothing retrieved) | inf |
| mixed: roman-noisy | Translit+BM25 | Hello, maain aap hoon. | `soda_1940559::introduce_yourself` (Introduce yourself) | — (nothing retrieved) | inf |
| roman->urdu | BM25F (app) | Shukriya madad ka. Bye! | `soda_6001878::close_conversation` (Thank the waiter and leave politely) | — (nothing retrieved) | inf |
| roman->urdu | Translit+BM25 | Problem 4 mushkil hai. | `soda_3835946::ask_for_problem` (Ask which problem she needs help with) | — (nothing retrieved) | inf |

#### lexical-gap (6)

| Cell | Method | Query | Gold intent (goal) | Wrong top-1 (goal) | Gold rank |
|---|---|---|---|---|---:|
| mixed: roman | BM25F (app) | Ek ticket kitne ka hai? | `soda_bus_ticket::ask_fare` (Ask the fare) | `soda_2243333::talk_about_tickets` (Tell your friend you bought tickets) | inf |
| mixed: roman | Translit+BM25 | Aap kitna kharch karna chahte hain? | `soda_5368152::ask_budget` (Ask the customer’s budget) | `soda_4694001::report_introduction` (Say you are here to report and get paid) | inf |
| mixed: roman-noisy | BM25F (app) | Yeh kitna mehnga he? | `soda_5181068::ask_price` (Ask the price) | `soda_bus_ticket::ask_fare` (Ask the fare) | inf |
| mixed: roman-noisy | Translit+BM25 | Theek hai, main tag khlne ke liye tayyr hoon. | `soda_1227377::agree_play` (Agree to start the game) | `soda_2142436::agree_to_play` (Tell the coach you are ready to play.) | inf |
| roman->urdu | BM25F (app) | Kya main saath aa sakta hoon? | `soda_1417467::ask_to_join` (Ask to join) | `soda_3871543::choose_apple_type` (Specify the type of apple you want.) | inf |
| roman->urdu | Translit+BM25 | Kya yahan se door hai? | `soda_directions::check_understanding` (Check you understood) | `soda_3423044::share_activity` (Tell the neighbour about your morning run) | inf |

#### same-scenario-wrong-step (6)

| Cell | Method | Query | Gold intent (goal) | Wrong top-1 (goal) | Gold rank |
|---|---|---|---|---|---:|
| mixed: roman | mE5-small | Kya main pehle khelun? | `soda_2142436::confirm_start` (Ask the coach if you will start the game.) | `soda_2142436::agree_to_play` (Tell the coach you are ready to play.) | 2 |
| mixed: roman | Hybrid RRF: Translit+BM25+mE5-small | Kya yeh badal sakte hain? | `soda_return_item::say_return` (Say you want to return something) | `soda_return_item::choose_option` (Choose an exchange or refund) | 91 |
| mixed: roman-noisy | mE5-small | Park ke grd ride kartay hain aaur yahin vapas aate hain. | `soda_3108865::choose_route` (Suggest a simple route for the ride.) | `soda_3108865::confirm_meeting_spot` (Confirm where you will meet before the ride.) | 5 |
| mixed: roman-noisy | Hybrid RRF: Translit+BM25+mE5-small | Main apni bti ke liyay dress dhoond raha hoon. | `soda_5656082::ask_for_dress` (Ask if they need a dress) | `soda_5656082::choose_dress` (Select a dress) | 2 |
| roman->urdu | mE5-small | Mere tasks aaj ke liye poore ho gaye hain. | `soda_2417202::inform_completion` (Tell the boss you have finished your work for the day) | `soda_2417202::request_feedback` (Ask the boss for feedback on your work) | 37 |
| roman->urdu | Hybrid RRF: Translit+BM25+mE5-small | Yeh dress bohat khoobsurat lag rahi hai, kya fitting room mein dekh sakti hoon? | `soda_1667305::express_interest` (Show interest in a specific dress) | `soda_1667305::ask_for_recommendations` (Ask the assistant for dress recommendations) | 7 |

#### ranking-error (6)

| Cell | Method | Query | Gold intent (goal) | Wrong top-1 (goal) | Gold rank |
|---|---|---|---|---|---:|
| mixed: roman | BM25F (app) | Kya main pani le sakta hoon? | `soda_5153261::ask_for_water` (Ask for water) | `soda_2004982::receive_advice` (Acknowledge the coach's suggestion to get water.) | 3 |
| mixed: roman | Translit+BM25 | Ek cup chai de dein. | `soda_restaurant::choose_drink` (Choose a drink) | `soda_73280::order_coffee` (Order a coffee) | 2 |
| mixed: roman-noisy | BM25F (app) | Meray tasks aaj ke liye pure ho gaye haeen. | `soda_2417202::inform_completion` (Tell the boss you have finished your work for the day) | `soda_3816495::confirm_decision` (Confirm that you are sure about this choice.) | 8 |
| mixed: roman-noisy | Translit+BM25 | Main aisi kitab dhoond rha hoon jo riwyat sikhaaye. | `soda_2874948::choose_book` (Ask which book to buy) | `soda_3816495::explain_new_job` (Say you found a cleaner job at the local school.) | 6 |
| roman->urdu | BM25F (app) | Theek hai, 350 rupay, shukriya. | `soda_780164::confirm_price` (Confirm the price) | `soda_4994667::pay_for_milk` (Pay for the milk) | 2 |
| roman->urdu | Translit+BM25 | Main aapka shukriya ada karta hoon, alvida! | `soda_3108865::close_conversation` (Thank the friend and say goodbye.) | `soda_6211195::express_gratitude` (Thank the boss for the promotion) | 27 |

#### semantic-confusion (6)

| Cell | Method | Query | Gold intent (goal) | Wrong top-1 (goal) | Gold rank |
|---|---|---|---|---|---:|
| mixed: roman | mE5-small | Kya yeh badal sakte hain? | `soda_return_item::say_return` (Say you want to return something) | `soda_1227377::suggest_game` (Ask the friend for a game idea) | 82 |
| mixed: roman | Hybrid RRF: Translit+BM25+mE5-small | Mujhe paise wapas chahiye. | `soda_return_item::choose_option` (Choose an exchange or refund) | `soda_5181068::state_budget` (Explain you have no money) | 2 |
| mixed: roman-noisy | mE5-small | Ek cup cheeni mil skti hai? | `soda_neighbour::ask_borrow` (Ask to borrow something) | `soda_5368152::ask_mileage` (Ask about the car’s mileage) | 34 |
| mixed: roman-noisy | Hybrid RRF: Translit+BM25+mE5-small | Kyaa ap ke paas doublay roti hay? | `kiryana_shop::greet_and_ask_item` (Ask for an item you want to buy) | `soda_1417467::list_items` (Ask what the neighbour needs) | 75 |
| roman->urdu | mE5-small | Mujhe kisi aur jagah jana hai. | `soda_5186067::explain_reason` (Explain why you are leaving) | `soda_return_item::say_return` (Say you want to return something) | 347 |
| roman->urdu | Hybrid RRF: Translit+BM25+mE5-small | Main high school mein janitor ke tor par kaam karunga. | `soda_3816495::explain_new_job` (Say you found a cleaner job at the local school.) | `soda_2417202::request_feedback` (Ask the boss for feedback on your work) | 28 |

Notes from reading the sample: row *Barah-e-karam poore baal kaat dein* is tagged "roman-field-is-English" by the heuristic but is Roman Urdu (a false positive, see the audit). Several "ranking-error" rows are near-duplicates that the mechanical rule misses because the step ids differ (*Ek cup chai de dein*: "Choose a drink" vs "Order a coffee"; *Theek hai, 350 rupay*: "Confirm the price" vs "Pay for the milk"), so the near-duplicate share above is a lower bound.

## 3. Confusion pairs

Most frequent (gold → wrong top-1) pairs over all nine methods, mixed-index Roman and Urdu cells (`results/confusion_pairs.csv`; by step id: `results/confusion_step_ids.csv`):

| Gold intent | Predicted intent | Count | Gold goal | Predicted goal |
|---|---|---:|---|---|
| `soda_1316257::close_conversation` | `soda_5249101::close_conversation` | 18 | Thank the boss and say goodbye politely. | Thank the neighbour and say goodbye |
| `soda_3108865::confirm_meeting_spot` | `soda_3108865::choose_route` | 18 | Confirm where you will meet before the ride. | Suggest a simple route for the ride. |
| `soda_53542::ask_price` | `soda_5181068::ask_price` | 18 | Ask for the price | Ask the price |
| `soda_60293::confirm_main_order` | `soda_restaurant::order_food` | 18 | Confirm you want the main dish | Order something to eat |
| `kiryana_shop::close` | `soda_bus_ticket::close` | 17 | Finish the conversation politely | Finish the conversation politely |
| `soda_1417467::list_items` | `soda_73280::order_coffee` | 17 | Ask what the neighbour needs | Order a coffee |
| `soda_library::ask_book` | `soda_1289457::ask_books` | 17 | Ask for a book | Ask if there are any books |
| `soda_1724169::confirm_purchase` | `soda_5368152::confirm_purchase` | 16 | Confirm you want to buy the car | Confirm the purchase and say thank you |
| `soda_3692675::close_conversation` | `soda_1417467::close_conversation` | 16 | Thank your brother and say goodbye. | Thank the neighbour |
| `soda_3955250::close_conversation` | `soda_1417467::close_conversation` | 16 | Thank dad and say goodbye | Thank the neighbour |
| `soda_4723166::recall_last_place` | `soda_4723166::suggest_search_spot` | 16 | Tell the mother where you think you had the toy last. | Suggest a place to check next. |
| `soda_76001::close_conversation` | `soda_1417467::close_conversation` | 16 | Thank the friend and say goodbye politely. | Thank the neighbour |
| `soda_780164::confirm_price` | `soda_4994667::pay_for_milk` | 16 | Confirm the price | Pay for the milk |
| `soda_haircut::pay` | `soda_2490105::pay_money` | 16 | Ask the price and pay | Give the money to the cashier |
| `soda_library::give_card` | `soda_2490105::pay_money` | 16 | Give your library card | Give the money to the cashier |

By step id (all scenarios pooled):

| Gold step id | Predicted step id | Count |
|---|---|---:|
| close_conversation | close_conversation | 465 |
| close | say_goodbye | 176 |
| close_conversation | thank_goodbye | 89 |
| close | close_conversation | 60 |
| ask_price | ask_price | 49 |
| close_conversation | say_goodbye | 45 |
| close_conversation | close | 36 |
| close_conversation | thank_and_goodbye | 33 |

Reading: the top confusions are of two kinds. (a) **Generic intents across scenarios**:
closing (`close_conversation`→`close_conversation` 465 times, `close`→`say_goodbye` 176) and
`ask_price`/`confirm_purchase`. Here the texts are near-identical ("Ask for the price" vs "Ask the
price"; "Finish the conversation politely" in two scenarios). (b) **Adjacent steps or same-domain
intents**: "Confirm where you will meet" vs "Suggest a simple route"; "Confirm you want the main
dish" vs "Order something to eat"; "Give your library card" vs "Give the money to the cashier".
Type (a) argues for intent-type labels or within-scenario evaluation. Type (b) is the genuinely hard
part of the task.

## 4. Threats to validity

1. **Synthetic queries (the main threat).** Every Task B query was written by an LLM (98 scenarios:
   gpt-oss-120b, gpt-oss-20b, qwen3.8-27b via Groq) or by the scenario authors (15). None was written
   by a participant or an independent speaker. Real users write shorter, messier and more
   code-mixed text. The only human queries (Task A) are 17 Roman Urdu and 6 Urdu, too few for
   per-script conclusions (all 6 Urdu ones are solved by every method).
2. **Circularity.**
   - Intents and queries come from the **same LLM answer**. The model wrote the goal, the exemplar
     and the held-out reply together, so they share vocabulary more than an independent user would.
     This favours lexical methods and probably inflates their scores relative to embeddings.
   - Urdu and Roman Urdu are **parallel versions from the same English source**, written in the same
     answer. Roman and Urdu results are therefore paired, not independent replications, and the
     cross-script task is easier than with independently written text, because the Urdu-script
     intent is a near-literal rendering of the Roman one.
   - The noisy split uses **our own rules**, and Translit+BM25 uses a skeleton that removes exactly
     the vowel variation those rules add. Its perfect robustness to noise (0.371 → 0.373) is partly by
     construction and should not be claimed as robustness to real spelling.
   - The app's keyword step judge was not evaluated, because the generator added keywords until every
     suggested reply passed.
3. **Translation and generation quality.** No native-speaker check exists. 64 of 776 "Roman Urdu"
   replies (8.2%) are plain English. The app's language detector both misses and over-flags these
   (39 false positives). Urdu-script quality is unverified. Roman Urdu spelling is fairly consistent
   *within* the LLM output: 109 strict variant groups cover 19% of tokens, but most groups are dominated
   by one spelling. That is much less variation than users produce.
4. **Size and dependence.** 390 held-out queries per script, about 1 per intent; 386 intents from 113
   scenarios. Queries from the same scenario are correlated, and the bootstrap resamples queries,
   not scenarios, so CIs are optimistic. ~10 comparisons per cell are not corrected; treat p between 0.005
   and 0.05 as suggestive.
5. **Gold labels and the intent inventory.** Gold = the step a reply was generated for, never
   checked by a second person. Because 26% of intents are closings, global R@1 punishes "correct type,
   wrong scenario". The within-scenario numbers and intent-type grouping (gaps §3) are fairer for the
   clinical use case.
6. **Untuned and small models.** BM25 k1/b (0.5/0.75) and RRF k = 60 are defaults; the repo's own grid
   shows nDCG@10 moving by ±0.01 across k1/b on Task A. Only two small (384-d) encoders were tried,
   without fine-tuning; larger ones (e5-base/large, LaBSE, BGE-M3) may change the Roman picture. The
   transliteration is a hand-written rule set, not a learned transliterator.
7. **Implementation.** The app's search code is imported unchanged through an in-memory YAML loader.
   Task A reproduces the committed numbers exactly, which supports equivalence. Task B wraps each intent
   as a one-step pseudo-scenario so `ScenarioIndex` can rank intents; field weights other than goals/replies
   are unused there.
8. **Ecological validity.** Retrieval is used before practice (search) and, in this study, as a proxy
   for in-session step recognition. Neither was tested with participants, and no clinical review of
   the 98 generated scenarios has happened (README: shipped as approved for the MVP).

## Addendum: clean-up and intent types (`scripts/cleanup_and_types.py`)

- **Clean set.** Dropping the 64 English Roman replies and the 13 replies whose gold step fits no
  step of the scenario (Gemini 'none', all gpt-oss-20b) changes MRR by at most 0.025 and does not
  change the ranking: Roman mixed, char n-gram 0.448, hybrid BM25F+mE5 0.445, BM25F 0.436 (neither
  is significant vs BM25F); Urdu mixed, mE5 0.508 (+0.067, p < 0.001); roman→urdu, Translit+BM25
  0.292 and Translit+BM25+mE5 0.289 vs mE5 0.190 (`results/taskB_clean_summary.md`).
- **gpt-oss-20b labels.** A rule that flags a reply when neither BM25F nor mE5 ranks its gold step
  first within its scenario catches 5 of the 17 known disagreements, with 29 false alarms
  (precision 0.15), so it cannot replace a second annotator. The rest of the gpt-oss-20b set is
  still unchecked (`results/gpt20b_label_check.md`).
- **Intent types (40).** Overall type accuracy is 0.47–0.51, against an exact-step R@1 of
  0.35–0.38: about a fifth of the top-1 errors land on a step of the same type. The weakest types
  are the closing clusters (R@1 0.00–0.14), because every scenario has a near-identical goodbye.
  Goal-specific types (game idea, state reason, clarify) reach 0.5–0.7
  (`results/taskB_by_intent_type.md`).

## Addendum: accuracy, precision, recall, F1 and the FYP's classical models (`scripts/prf.py`)

The 14 classical IR models from the FYP (`QADAM-BACKEND/scripts/eval_models.py`: BM25, BIM, VSM
cosine, GVSM, LSI, TF-IDF sum, term overlap, Boolean, extended Boolean, fuzzy AND/OR, proximal
nodes, overlapped and non-overlapped lists) now run on Task B as well, imported unchanged and
returning full rankings. Task B: accuracy = top-1 correct, with macro P/R/F1 over intents.
Task A: accuracy = Hit@1, with P/R/F1@10. Results are in `results/prf_summary.md` and
`figures/prf_by_method.png`.

- **Roman (clean).** The best F1 is the hybrid BM25F+mE5 (0.311), then char n-gram (0.302). The
  best classical model is BM25 (0.294). LSI (0.20), fuzzy and Boolean (≈0.10) are far behind.
- **Urdu.** mE5 is best on all four metrics (accuracy 0.413, F1 0.361). The best classical model
  is BM25 (F1 ≈0.30).
- **Roman→Urdu.** Every classical model scores ≈0.02 F1, because there is no shared vocabulary.
  Only Translit+BM25 (F1 0.158) and the embeddings (0.09) work.
- **Task A.** The hybrids lead on F1@10 (0.416) and accuracy (0.911). LSI and GVSM are the best
  classical models, which matches the FYP's own comparison.
