# Task B accuracy by intent type (goal+ex, mixed index, Roman + Urdu standard, clean)

40 types = Ward clustering of mE5-small vectors of the 386 English step goals (`results/intent_types.csv`); a type is named after its most common step id. Intent R@1 = exact step at rank 1; Type acc = top-1 step is of the gold type.

| Type | steps | queries | BM25F R@1 | Char R@1 | mE5 R@1 | BM25F+mE5 R@1 | BM25F+mE5 R@1 roman / urdu | BM25F+mE5 type acc | example goal |
|---|---:|---:|---:|---:|---:|---:|---|---:|---|
| T00_greet_and_ask_item | 23 | 51 | 0.55 | 0.43 | 0.45 | 0.55 | 0.52 / 0.58 | 0.59 | Ask for an item you want to buy |
| T14_ask_for_information | 23 | 45 | 0.29 | 0.44 | 0.47 | 0.38 | 0.43 / 0.33 | 0.51 | Ask for the information you need |
| T05_close_conversation | 24 | 45 | 0.11 | 0.13 | 0.11 | 0.11 | 0.10 / 0.12 | 0.62 | Thank coach and say goodbye |
| T16_close_conversation | 16 | 28 | 0.00 | 0.07 | 0.04 | 0.04 | 0.08 / 0.00 | 0.25 | Thank and say goodbye |
| T19_ask_price | 13 | 26 | 0.23 | 0.23 | 0.27 | 0.23 | 0.23 / 0.23 | 0.73 | Ask how much it costs |
| T34_close | 13 | 26 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 / 0.00 | 0.08 | Finish the conversation politely |
| T17_clarify | 11 | 26 | 0.58 | 0.50 | 0.46 | 0.54 | 0.54 / 0.54 | 0.54 | Ask a follow-up to understand clearly |
| T01_suggest_game | 13 | 26 | 0.62 | 0.62 | 0.50 | 0.65 | 0.62 / 0.69 | 0.73 | Ask the friend for a game idea |
| T02_ask_day | 14 | 25 | 0.28 | 0.24 | 0.36 | 0.24 | 0.23 / 0.25 | 0.48 | Give your name for the parchi |
| T30_state_reason | 11 | 24 | 0.46 | 0.46 | 0.46 | 0.67 | 0.64 / 0.69 | 0.67 | Say why you have come |
| T04_thank_coach | 12 | 23 | 0.39 | 0.22 | 0.43 | 0.30 | 0.27 / 0.33 | 0.43 | Thank the driver for letting you on. |
| T12_close_conversation | 12 | 22 | 0.14 | 0.14 | 0.14 | 0.14 | 0.10 / 0.17 | 0.23 | Thank the boss and say goodbye politely. |
| T39_close_conversation | 11 | 21 | 0.00 | 0.00 | 0.05 | 0.05 | 0.00 / 0.09 | 0.05 | Politely end the conversation |
| T08_introduce_yourself | 11 | 21 | 0.43 | 0.38 | 0.43 | 0.43 | 0.40 / 0.45 | 0.43 | Introduce yourself |
| T13_order_food | 11 | 21 | 0.67 | 0.62 | 0.67 | 0.62 | 0.70 / 0.55 | 0.62 | Ask for a meal |
| T25_express_excitement | 10 | 20 | 0.25 | 0.35 | 0.30 | 0.35 | 0.30 / 0.40 | 0.45 | Show your enthusiasm for the new job |
| T06_mention_tiredness | 10 | 20 | 0.45 | 0.40 | 0.55 | 0.35 | 0.30 / 0.40 | 0.40 | Explain briefly why you are leaving. |
| T11_close_conversation | 10 | 20 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 / 0.00 | 0.05 | Thank the assistant and end the conversation |
| T18_talk_family | 9 | 18 | 0.28 | 0.39 | 0.33 | 0.50 | 0.44 / 0.56 | 0.56 | Mention your family is doing well |
| T03_ask_size | 9 | 18 | 0.67 | 0.56 | 0.50 | 0.61 | 0.56 / 0.67 | 0.72 | Ask if the shoes are in your size |
| T09_accept_price | 9 | 17 | 0.41 | 0.53 | 0.41 | 0.47 | 0.50 / 0.44 | 0.65 | Accept the final price and say thank you. |
| T27_talk_training | 9 | 15 | 0.53 | 0.47 | 0.40 | 0.33 | 0.33 / 0.33 | 0.60 | Mention training and ask for advice |
| T20_offer_flowers | 8 | 15 | 0.13 | 0.40 | 0.13 | 0.27 | 0.00 / 0.44 | 0.40 | Offer the flowers |
| T22_ask_like | 9 | 14 | 0.50 | 0.50 | 0.29 | 0.36 | 0.29 / 0.43 | 0.64 | Ask if the mother likes the haircut |
| T33_ask_for_car_type | 7 | 13 | 0.85 | 0.85 | 0.38 | 0.69 | 0.50 / 0.86 | 0.69 | Ask for a safe and reliable car |
| T38_ask_job | 7 | 13 | 0.08 | 0.15 | 0.00 | 0.15 | 0.00 / 0.29 | 0.31 | Ask about the boss's job |
| T26_choose_book | 6 | 12 | 0.42 | 0.33 | 0.42 | 0.50 | 0.50 / 0.50 | 0.92 | Ask if there are any books |
| T23_list_items | 6 | 12 | 0.50 | 0.58 | 0.67 | 0.75 | 0.67 / 0.83 | 0.75 | Tell the assistant what you need to buy. |
| T10_introduce_and_offer_help | 7 | 12 | 0.33 | 0.25 | 0.33 | 0.42 | 0.20 / 0.57 | 0.50 | Introduce yourself and say you will clean the wind |
| T37_inform_completion | 5 | 10 | 0.50 | 0.50 | 0.50 | 0.50 | 0.40 / 0.60 | 0.60 | Tell the boss you are giving two weeks notice. |
| T24_close_conversation | 5 | 10 | 0.40 | 0.20 | 0.00 | 0.20 | 0.20 / 0.20 | 0.30 | Thank the neighbour |
| T31_receive_advice | 5 | 10 | 0.30 | 0.20 | 0.30 | 0.40 | 0.40 / 0.40 | 0.40 | Acknowledge the coach's suggestion to get water. |
| T36_ask_for_icecream | 5 | 10 | 1.00 | 1.00 | 0.90 | 1.00 | 1.00 / 1.00 | 1.00 | Ask for a strawberry ice cream |
| T28_share_math_grade | 6 | 10 | 0.80 | 0.80 | 0.80 | 0.80 | 0.75 / 0.83 | 0.80 | Tell your grandmother you got an A on math |
| T15_ask_for_problem | 6 | 10 | 0.40 | 0.40 | 0.70 | 0.60 | 0.50 / 0.75 | 0.60 | Ask which problem she needs help with |
| T32_close_conversation | 6 | 9 | 0.00 | 0.00 | 0.22 | 0.22 | 0.25 / 0.20 | 0.22 | Close the conversation politely |
| T29_greet | 5 | 8 | 0.25 | 0.12 | 0.38 | 0.38 | 0.00 / 0.60 | 0.50 | Say hello and ask how you are |
| T07_ask_for_apples | 4 | 8 | 0.50 | 0.38 | 0.62 | 0.50 | 0.50 / 0.50 | 0.50 | Ask if the shop has apples. |
| T21_pick_up_clothes | 3 | 6 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 / 1.00 | 1.00 | Pick up all clothes from the floor and put them in |
| T35_explain_first_mistake | 2 | 4 | 1.00 | 0.75 | 0.50 | 0.75 | 0.50 / 1.00 | 0.75 | Explain the first mistake and why it happened |

| Overall | Intent R@1 | Type acc |
|---|---:|---:|
| BM25F (app) | 0.360 | 0.472 |
| Char n-gram TF-IDF | 0.353 | 0.473 |
| mE5-small | 0.352 | 0.465 |
| Hybrid RRF: BM25F(app)+mE5-small | 0.380 | 0.509 |
