# Gemini blind re-annotation vs gold (200 Task B queries)

Labelled: 200 / 200; missing: 0; unknown ids: 0; problems: 0.

Agreement = Gemini's best_step equals the gold step. Kappa = Cohen's kappa on step position (0-3) within the scenario. Lenient = gold is best_step or in also_acceptable. **This is LLM-vs-gold agreement, not agreement between human annotators.**

| Subset | n | Agreement | Cohen's κ | Lenient | 'none' |
|---|---:|---:|---:|---:|---:|
| all | 200 | 0.915 | 0.887 | 0.925 | 13 |
| script: roman | 100 | 0.900 | 0.868 | 0.920 | 6 |
| script: urdu | 100 | 0.930 | 0.906 | 0.930 | 7 |
| source: groq-synthetic:openai/gpt-oss-120b | 76 | 0.974 | 0.965 | 1.000 | 0 |
| source: groq-synthetic:openai/gpt-oss-20b | 83 | 0.819 | 0.764 | 0.819 | 13 |
| source: groq-synthetic:qwen/qwen3.8-27b | 14 | 1.000 | 1.000 | 1.000 | 0 |
| source: groq-synthetic:unrecorded | 2 | 1.000 | 1.000 | 1.000 | 0 |
| source: handwritten | 4 | 1.000 | 1.000 | 1.000 | 0 |
| source: handwritten-template | 21 | 1.000 | 1.000 | 1.000 | 0 |
| confidence: high | 162 | 0.975 | 0.967 | 0.975 | 3 |
| confidence: medium | 37 | 0.649 | 0.543 | 0.703 | 10 |
| confidence: low | 1 | 1.000 | nan | 1.000 | 0 |

## Language and naturalness (Gemini's labels)

| Script | n | roman_urdu | mixed | english | urdu_script | natural = no |
|---|---:|---:|---:|---:|---:|---:|
| roman | 100 | 43 | 42 | 15 | 0 | 40 (40%) |
| urdu | 100 | 0 | 1 | 0 | 99 | 60 (60%) |

Roman items the app's heuristic flags as English: 23; Gemini calls 15 of them 'english'. Gemini calls 15 Roman items 'english' in total.

## Disagreements (Gemini best_step ≠ gold)

| Query | Script | Gold step | Gemini best | Also acceptable | Conf. |
|---|---|---|---|---|---|
| Mujhe kisi aur jagah jana hai. | roman | `soda_5186067::explain_reason` | state_intention |  | medium |
| Mere paas tha jab mein zameen par baitha tha. | roman | `soda_4723166::describe_last_action` | recall_last_place | describe_last_action | medium |
| مجھے ایک بڑا آئسڈ لاتے چاہیے، پلیز۔ | urdu | `soda_780164::ask_order` | none |  | high |
| یہ الجھن بھرا ہے۔ | urdu | `soda_5741593::ask_problem` | none |  | high |
| Do roti aur barah anda, please. | roman | `soda_1662305::confirm_items` | list_items |  | high |
| گاڑی اچھی طرح سے نہیں چل رہی تھی اور عجیب آواز آتی تھی۔ | urdu | `soda_1904649::ask_about_issue` | none |  | medium |
| Maine abhi ek kitab khatam ki | roman | `soda_5181630::talk_about_reading` | none |  | medium |
| Galat form istemal ki aur orders swap ho gaye. | roman | `soda_2337112::explain_second_mistake` | explain_first_mistake | explain_second_mistake | medium |
| مجھے لگتا ہے سمجھ گیا۔ | urdu | `soda_3835946::confirm_understanding` | none |  | medium |
| Umeed hai acchi seats milengi. | roman | `soda_2243333::ask_about_seats` | none |  | medium |
| میں ٹھیک ہوں، شکریہ! | urdu | `soda_663923::greet_and_ask` | none |  | high |
| Mujhe mukhtalif cultures ki kitab kharidni hai. | roman | `soda_2874948::choose_book` | none |  | medium |
| جواب 6 ہے۔ | urdu | `soda_5741593::solve_step` | none |  | medium |
| Mujhe try karna hai | roman | `soda_4279058::try_on_and_size` | none |  | medium |
| Spark plugs ganday the aur air filter jam gaya tha. | roman | `soda_1904649::confirm_fix` | none |  | medium |
| Sirf naya car, shukriya. | roman | `soda_2322221::ask_type` | none |  | medium |
| مجھے انڈے اور کافی چاہیے | urdu | `soda_1417467::list_items` | none |  | medium |

## Unnatural (Gemini: natural = no)

- (urdu) سور، میں تمہیں کارنر پر پک کر لوں گا۔
- (urdu) میرا وقت 25 منٹ تھا
- (urdu) کل دام کیا ہے؟
- (urdu) مجھے ۹۰،۰۰۰ روپے پیش کرنا ہے۔
- (roman) Unhein tamam credit milna chahiye.
- (urdu) میرے پاس ایک نئی نوکری ہے ٹیک کمپنی میں۔
- (urdu) آج صبح اٹھا اور سوچا کہ اب وقت ہے۔
- (urdu) شکریہ ترقی کے لیے، میں قدر کرتا ہوں
- (roman) Mere paas tha jab mein zameen par baitha tha.
- (urdu) ہم چل کر جا سکتے ہیں
- (urdu) ویک اینڈ کا انتظار ہے آرام کے لیے۔
- (roman) Haan, ab main cut ke liye tayyar hoon.
- (roman) Kya koi kitabain hain?
- (urdu) میں کھانا خریدنا چاہتا ہوں۔ یہ 10 روپے کا ہے۔
- (roman) Hello, dost! Mein bike chal raha hoon.
- (urdu) مجھے ایک بڑا آئسڈ لاتے چاہیے، پلیز۔
- (roman) Kya mujhe ek gallon dhoodh mil sakta hai?
- (urdu) آپ کا پہلا پروجیکٹ کیا ہے جس میں میں کام کروں؟
- (roman) Badlaav jald hi ho jayenge.
- (urdu) یہ الجھن بھرا ہے۔
- (roman) Aap ka shukriya dekhne ke liye, coach!
- (urdu) شکریہ، ماں۔ الوداع!
- (roman) Yahan hai. Shukriya!
- (urdu) میں شرٹس، کتابیں اور ٹرنکیٹس بیچ رہا ہوں۔
- (roman) Do roti aur barah anda, please.
- (roman) Thanks, alvida!
- (roman) Main groceries dhoond raha hoon.
- (urdu) پلیز مجھے وہ کھلونا دے۔
- (urdu) شکریہ، اچھا دن ہو!
- (roman) Mujhe ummeed hai ke main khelte rahunga.
- (urdu) مجھے خوشی ہے جائن کر کے سب کے ساتھ کام کرنے کی
- (roman) Main bohat acha mehsoos kar raha hoon, shukriya. Aap kaise hain?
- (urdu) میں ہڑبڑی کی وجہ سے پارٹس غلط جگہ رکھ دیا۔
- (urdu) شکریہ، میں شروع کرنے کا انتظار کر رہا ہوں۔ خدا حافظ!
- (roman) Galat form istemal ki aur orders swap ho gaye.
- (urdu) تھینکس، الوداع۔
- (urdu) سوری، مجھے جانا ضروری ہے۔
- (roman) Chalein lake ke paas chal kar.
- (urdu) آج صبح چھوٹی سی جاگ کی۔
- (roman) Main musician hoon, zyada tar rock music
- (urdu) میں صرف کال کرنا چاہتا تھا اور بتانا چاہتا ہوں کہ کتنا ہیکٹک ہے
- (roman) Ab main gym regular ja raha hoon aur khane mein sabziyan zyada daal raha hoon.
- (urdu) مجھے تازہ ہوا اور ایکسرسائز چاہیے، آپ میری حمایت کریں گے؟
- (urdu) کیا آپ مجھے ڈریس ریکمینڈ کر سکتی ہیں؟
- (urdu) آپ کا شکریہ، کوچ۔ الوداع!
- (urdu) کیا آپ کو ٹائر کی مدد چاہیے؟
- (urdu) مجھے سانا کہتے ہیں۔
- (urdu) آپ کے وقت کے لیے شکریہ۔ الوداع۔
- (urdu) مجھے پسند آیا، تمہیں بھی!
- (urdu) پھر شکریہ۔ پھر ملیں گے۔
- (urdu) مجھے لگتا ہے سمجھ گیا۔
- (roman) Mujhe ek kilo chawal kharidna hai.
- (roman) Mujhe aap ka card udhar chahiye kitab kharidne ke liye.
- (urdu) اب زمین وییکوم ہو گئی ہے۔
- (roman) Kya aapke liye busy din hai?
- (urdu) ایک سیڈان 60,000 کلومیٹر کے ساتھ اسی قیمت میں ہے۔
- (roman) Mujhe ganit ki test mein A mila
- (roman) Kya chicken biryani mein koi side hai?
- (urdu) پریوار ٹھیک ہے؟
- (urdu) ہی، آئی ایم ریڈی فار دی لیسن۔
- (urdu) کچھ خبر کچن کی؟
- (roman) X ko hum solve karte hain.
- (urdu) ملنے کا شکریہ!
- (roman) Hello, I need food.
- (roman) Khayaal rakhna, alvida!
- (roman) Shukriya, Maa. Agar zaroorat hui to bataungi.
- (urdu) شکریہ، میں اس کی قدر کرتا ہوں۔
- (urdu) لگ بھگ ریڈی ہوں، صرف کچھ چیزیں باقی ہیں۔
- (urdu) مجھے تھوڑا اوورویلمڈ لگ رہا ہے لیکن ٹھیک ہوں
- (urdu) سنوائی کا شکریہ۔ الوداع۔
- (urdu) یہ 350 روپے کا ہوگا۔
- (urdu) ٹھیک ہے، میں میلج بڑھانے کی کوشش کروں گا۔
- (urdu) میں آپ کا شکریہ ادا کرتا ہوں، الوداع!
- (urdu) کیا آپ بتا سکتے ہیں کہ مجھے کہاں بہتر ہونا چاہیے؟
- (roman) Shukriya, alvida!
- (roman) Mujhe khud par bohat ghuroor hai.
- (roman) Shukriya sunne ke liye, alvida!
- (urdu) کیا میں کافی لے سکتا ہوں؟
- (urdu) مجھے اسکول پلے میں لیڈ مل رہا ہے
- (roman) Abhi 90,000 aur baad mein 10,000 dene ka irada hai.
- (urdu) مجھے اپنی سلیری کے لیے رپورٹ کرنا ہے
- (urdu) شرٹ کی قیمت دو روپے ہے۔
- (roman) Shukriya, alvida.
- (urdu) ہیلو، میں آپ ہوں۔
- (roman) Shukriya. Aapka din shandar ho!
- (urdu) مجھے آپ کو دکھانے دیں کہ میں کیسے کھیلتا ہوں۔
- (roman) Thanks, alvida!
- (roman) Sirf naya car, shukriya.
- (urdu) کیا ہم آئس کریم لے لیں؟
- (urdu) نہیں، کوئی بال نہیں رہنا چاہیے۔
- (roman) Good morning, mother!
- (urdu) شکریہ، الوداع۔
- (urdu) کیا نیلا کرتا ہے؟
- (roman) Mujhe batayein aap ne abhi kya kiya hai.
- (urdu) میرے ٹاسکس آج کے لیے پورے ہو گئے ہیں۔
- (roman) Shukriya gaari theek karne ke liye. Alvida.
- (urdu) میں اس ڈریس کو چاہتا ہوں۔
- (roman) Main ek law firm mein intern hoon. Maine abhi class khatam ki aur ab kaam ja raha hoon.
- (roman) Shukriya, alvida!
- (urdu) شکریہ for the service!
