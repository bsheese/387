# 23_1 Attention — TODO

**Status:** drafted 2026-10-25 (one notebook, no saved outputs; runs in ~10 s after the DistilBERT download). **Days:** 1 of unit 23's 7. **Assumes:** 23_0.

## Notebooks
- [x] `23_1_1_Attention_by_Hand.ipynb`: four made-up tokens (river, bank, money, loan) with 4-number vectors; scores, softmax, weighted average for one token by hand, then all tokens with matrix multiplication and a heatmap; queries, keys and values with `nn.Linear`; why divide by sqrt(d) (averaged over 2,000 random trials: largest weight 0.49 / 0.87 / 0.95 for d = 4 / 64 / 512 unscaled, 0.31–0.32 scaled); `scaled_dot_product_attention` matches; padding and causal masks; attention ignores order, so position embeddings (512 in DistilBERT); heads, feed-forward, residuals, layer norm, printed from DistilBERT's layer; the n² cost; DistilBERT's real attention from "it" ("tired" vs. "wide": animal 0.22 / 0.13, street 0.03 / 0.05, `[SEP]` 0.32 / 0.38), so attention weights aren't explanations (Clark et al., 2019); link to Transformer Explainer.
- [ ] `23_1_outline.md`, `23_1_glossary.md`, practice quiz: later pass (not written in step D, by decision).

## Activities
- [ ] 3Blue1Brown "But what is a GPT?" and "Attention in transformers" (2024): a short clip in class, or optional (the only required reading is the class notebook)
- [x] Transformer Explainer: now the pre-class walkthrough (2026-11-27), not the pair activity; it skips the temperature and sampling controls, the Q/K/V vectors and the Scaling · Mask step
- [x] Timed on the Colab CPU (2026-11-02, session E): 23_1_1 runs in 32 s, so it works live on either runtime.

## Step D (2026-11-27)
- [x] `23_1_1` cut to five sections: 1 one token by hand (`WORD` exposed; the `np.float64` printing fixed), 2 every token at once, 3 what real models compare (new: the diagonal problem, queries and keys named in one sentence each, values in a parenthesis, heads), 4 why long texts are expensive, 5 the "it" experiment (`LAYER` 1 to 6 and `ENDINGS` exposed). Cut: Q/K/V matrices and `nn.Linear` code, sqrt(d) and its experiment, `scaled_dot_product_attention`, masks, position embeddings, the transformer-layer anatomy. The old text's claim that much weight goes to the final period was wrong for layer 5 (0.02) and is removed. One sentence at the end of Section 5 says GPT-2's attention tables are empty above the diagonal and that its output is next-token probabilities, so the explainer walkthrough uses no new idea.
- [x] Pair activity `u23-a3` and the Transformer Explainer walkthrough "To Do: Topic 23_1_1, Attention in the Browser", in `canvas/private/387_unit23/`. The walkthrough's control names come from the explainer's source on GitHub (June 2026), not from clicking through the site.
- [ ] Click through the Transformer Explainer walkthrough in a desktop browser; add screenshots as a fallback (plan, Risks).
- [ ] Open in real Colab (D5); laptop run in `venv-colab`: 7 s.
