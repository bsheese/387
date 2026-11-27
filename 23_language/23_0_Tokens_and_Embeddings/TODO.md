# 23_0 Tokens and Embeddings — TODO

**Status:** drafted 2026-10-25 (two notebooks, no saved outputs; each runs in under 20 s on a laptop CPU after the model downloads). **Days:** 2 of unit 23's 7. **Assumes:** 21, 22_1.

Data: `data/imdb_reviews.csv` (2,000 train / 1,000 val / 2,000 test, balanced), the unit's one dataset.

## Notebooks
- [x] `23_0_1_Tokens.ipynb`: the reviews; characters vs. words (49,708 different "words" in the training reviews, 30,423 seen once) vs. subwords; DistilBERT's WordPiece tokenizer (30,522 tokens, `##`, uncased); IDs and `[CLS]`/`[SEP]`; padding, truncation, attention mask, (batch, tokens) tensors; token lengths (median 220; 41% over 256, 14% over 512); GPT-2's tokenizer (50,257, `Ġ`, cased) and why IDs don't transfer; tokens per word (1.26) and English vs. Spanish (10 vs. 21 tokens).
- [x] `23_0_2_Embeddings.ipynb`: `nn.Embedding` as a lookup and as one-hot @ W; DistilBERT's (30522, 768) table (35% of its weights); cosine similarity (and why unrelated words still score ~0.4); nearest neighbors ("good" → "bad", "terrible" → "terrific": embeddings capture use, not meaning); a PCA plot (people separate, praise/criticism mixed); contextual embeddings for "bank" (money–loan 0.91 vs. money–river 0.65); MiniLM sentence embeddings with mean pooling and semantic search over 500 reviews (honestly uneven).
- [ ] `23_0_outline.md`, `23_0_glossary.md`, practice quiz: later pass (not written in step D, by decision).

## Notes
- RNNs/LSTMs: one historical slide only (decided). Not in the notebooks.
- MiniLM sentence embeddings + logistic regression get only 0.777 on IMDB sentiment (TF-IDF + logistic regression: 0.833), measured while building 23_0_2. Use that comparison in 23_2_2.
- Source: Hugging Face LLM course ch. 1–2 (free)
- [x] Timed on the Colab CPU (2026-11-02, session E): 23_0_1 49 s, 23_0_2 114 s (78 s of it is cell 19, which downloads and loads the sentence-transformer model). Both run fine live on either runtime.

## Step D (2026-11-27)
- [x] `23_0_1`: new opening, "Before We Start: Two Finished Models" (the SST-2 sentiment pipeline and DistilBERT fill-mask as black boxes, about 300 words and 2 cells; section numbers unchanged); `fetch()` with the `.part` download; `MAX_LENGTH` exposed in Section 5; the "23_1 shows how" mask reference removed; the second tokenizer warning (GPT-2, 57,667 > 1,024) explained; numbers quoted from the output (220 median, 296 mean, 41%, 1.26, 10 vs 21); "What's next".
- [x] `23_0_2`: the PCA picture is cut; `WORDS` exposed; a cell and paragraph on the "269" neighbor of "good" (0.463, just below "nice" 0.467; its own neighbors are numbers); the "bank" and search interpretations quote the outputs (0.910 vs 0.654; the search matches re-read); the closing promise of a 23_2 comparison replaced; "What's next".
- [x] Pair activities `u23-a1` (Tokens) and `u23-a2` (Embeddings), walkthroughs "To Do: Topic 23_0_1, Tokens and IDs" and "Topic 23_0_2, Neighbors and Context", in `canvas/private/387_unit23/`.
- [ ] Open both in real Colab and follow the walkthroughs (step D5); time on Colab's CPU and a T4 (D6). Laptop runs in `venv-colab`: 11 s and 14 s.
