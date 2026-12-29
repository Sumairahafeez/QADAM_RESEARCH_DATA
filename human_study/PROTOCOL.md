# Human reply study: protocol (not yet run)

**Status: no replies have been collected.** The paper must keep saying so until this is finished.

## Before collecting
1. Get the university ethics decision (approval or written exemption) and record its number for the paper.
2. Freeze the model: use `results/scale/fusion_config.json` as it is. Do not change a route after seeing a reply.
3. Recruit 8 to 10 adult bilingual writers and at least 2 native-reader graders. Graders must not be writers,
   nor anyone who built the system. Do not recruit patients or programme participants.

## Consent text (read and agreed before starting)
> We are testing how well software recognises everyday replies in Roman Urdu and Urdu. You will read short
> made-up situations and type what you would say. It takes about 60 to 90 minutes. Taking part is voluntary and
> you may stop at any time without giving a reason. Please do not type real names, phone numbers, addresses or
> health information. We store a code, not your name. Your replies, without your identity, may be published as a
> research dataset. After publication they cannot be withdrawn. This is not a medical service.
>
> [ ] I am 18 or older. [ ] I agree to take part. [ ] I agree that my anonymous replies may be published.

## Collecting (`collection_prompts.csv`, `replies_template.csv`)
- 100 prompts, one from each of 100 held-out scenarios. Two writers per prompt, per script, gives 200 Roman
  Urdu and 200 Urdu replies; three writers give 300 of each.
- Writers see the situation, the other speaker and the task in English only. They never see an example reply.
- Instruction: "Type what you would really say, the way you normally text." Do not correct spelling.
- A writer uses one script per prompt, so nobody translates their own reply.

## Grading, blind (`grading_template.csv`)
- Two graders work separately. They see the reply, the situation and the scenario's steps in random order.
  They do not see the gold step, the writer, or any system output. Never give them the KEY file.
- They record the step the reply performs (or none), other acceptable steps, naturalness from 1 to 5, the
  language, and the same reply in standard spelling.
- Report Cohen's kappa for the step and weighted kappa for naturalness, before discussion. Settle
  disagreements with a third reader and publish both versions.

## Separating spelling errors from intent errors
Run the frozen system on the reply as typed and on the grader's standard spelling:

| As typed | Standard spelling | Count as |
|---|---|---|
| wrong | right | spelling error |
| wrong | wrong | intent error |
| right | wrong | report separately |
| graders chose "none" or another step | any | writer or label problem: report separately, not as a system error |

## Main analysis, fixed in advance
Within-scenario top-one accuracy on Roman Urdu: language-routed fusion against BM25F+mE5-small, same replies,
paired bootstrap by scenario. Everything else is secondary. Make no claim about clinical benefit.
