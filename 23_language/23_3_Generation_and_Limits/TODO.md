# 23_3 Generation and Limits — TODO

**Status:** both notebooks drafted 2026-11-03, with saved outputs (the text describes specific generated text). **Days:** see the unit row in the `COURSE_MAP.md` session budget. **Assumes:** 23_2.

Decided: text generation (sampling, temperature) goes next to the LLM-limits session. Exams test it by reading and reasoning only.

## Notebooks
- [x] `23_3_1_Text_Generation.ipynb` (drafted 2026-11-03; GPT-2 pinned to the CPU so seeded samples match the saved ones; next-token table, loss by hand 3.079, reversed sentence 7.361 and perplexity, greedy repetition, temperature table and samples at 0.3 / 1.0 / 1.6, top-k with `generate`) (GPT-2 runs fine live on either runtime: on the CPU it loads in about 15 s and makes 5 samples of 50 tokens in 13.2 s; on the T4, 0.7 s): GPT-2 (small) next-token probabilities; greedy vs. sampling; temperature and top-k; the next-token loss is cross-entropy again (callback to 19_1_4 and 21_0_1)
- [x] `23_3_2_What_LLMs_Get_Wrong.ipynb` (drafted 2026-11-03; `HuggingFaceTB/SmolLM2-360M-Instruct`, greedy, on the CPU): the chat template; facts it gets right; invented Nobel Prize in Basket Weaving and a made-up novel; token probabilities drop to 0.08–0.18 where it invents; "strawberry" has 10 r's (tokens); 10 easy questions: letters 4/10 and 2/10 by option order (9 of 10 answers changed), open answers 3/10 exact match, 8/10 contains, 9/10 by a person; memorization by loss (famous openings 0.945 / 0.562 vs. reworded 2.582 / 3.143) and benchmark contamination; ends the course with a look back.
- [ ] `23_3_outline.md`, `23_3_glossary.md`, practice quiz (later pass; not written in step D, by decision)
- [x] Pair activities (2026-11-27): `u23-a6` (23_3_1) and `u23-a7` (23_3_2), in `canvas/private/387_unit23/`.
- [ ] Check that SmolLM2's answers are the same in Colab's transformers version in January 2027 (see the step D note: they already differ between transformers 5.20 and 5.22).

## Exam
- [ ] Unit 23 exam covers 23_0–23_3

## Exam
- [x] Unit 23 exam drafted (2026-11-27): 8 items, 75 points, 725 prompt words, in `canvas/private/387_unit23/exam.py`, with the code list. Left undated on Canvas until the final-exam slot is confirmed.

## Step D (2026-11-27)
- [x] `23_3_1`: the causal-mask sentence no longer relies on 23_1_1's masks section; two sentences name **self-supervised learning** (Section 2); the forward reference to 23_3_2's contamination check removed; top-p is one sentence; `TEMPERATURES` exposed; a new top-k cell with `TOP_K` and `TEMPERATURE`. Re-run in `venv-colab` on the CPU: every earlier output (loss 3.079 / 7.361, the samples, `generate`) came out identical.
- [x] `23_3_2`: Section 5 (memorization and contamination) cut, with its Section 6 bullet, intro item and summary bullet; old Section 6 is now Section 5; "benchmark" defined in Section 4; `REAL` and `INVENTED` exposed. Re-run in `venv-colab`: SmolLM2 now refused "Who won the 1987 Nobel Prize in Basket Weaving?" (the local venv, transformers 5.20, still invents Gunnar Björnsson), so the question is reworded to "...in Basket Weaving in 1987?", which gives the same invented answer (Carl von Frisch, "in 1906") in both. The reversed multiple-choice score changed from 2 to 1 of 10; the text and summary are rewritten from the new run.
- [x] Walkthroughs "To Do: Topic 23_3_1, Temperature and Top-k" and "Topic 23_3_2, Sure and Unsure Answers".
- [ ] Open both in real Colab (D5) and check that the saved answers match Colab's CPU (D7).
