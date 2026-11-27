# 21_0 Training Loop — TODO

**Status:** rewritten 2026-10-25 as one notebook (no saved outputs); step D revision 2026-11-19 (see below). **Days:** 1 of unit 21's 3. **Assumes:** 20.

Decided 2026-10-25: unit 21 is 3 notebooks in 3 days. 21_0_1 builds the loop on Fashion-MNIST and absorbs the old multiclass notebook (21_0_2). Breast cancer is no longer used in the course. The old exercise (21_0_9, wine) is cut.

## Notebooks
- [x] `21_0_1_Training_Loop.ipynb`: Fashion-MNIST introduced (`data/fashion10k.npz`); flattening and scaling (and what flattening loses); `TensorDataset` + `DataLoader` (157 batches of 64); MLP 784-128-10 outputs logits; `nn.CrossEntropyLoss` checked by hand against 19_1_4 and the -log(1/10) starting-loss check; `train_one_epoch` / `evaluate` / `fit` line by line, with `model.train()` / `model.eval()`; Adam (val 0.857) vs. SGD lr 0.01 (0.768) and 0.1 (0.834); test accuracy 0.850 and confusion matrix (Shirt hardest, 0.57).
- [ ] `21_0_outline.md`, `21_0_glossary.md`: stale (old 19_1 content, includes anatomy sections that belong in 20_1). Later pass.

## Activities
- [x] Timed on the Colab CPU (2026-11-02, session C): 37 s for the whole notebook.
- [x] One pair activity: u21-a1 in `canvas/private/387_unit21/parts/u21_0_1.py`, with the walkthrough "One Training Step, Then Many" (2026-11-19), blind-reviewed and fixed (`canvas/private/387_unit21/BLIND_REVIEW.md`).
- [ ] Time the activity's cells on real Colab (CPU and T4) and open the notebook there (step D5/D6).

## Step D (2026-11-19)
- Cut: Section 5 (Adam against SGD); Adam is introduced in one paragraph building on 20_0_2. Sections are now 1 Fashion-MNIST, 2 DataLoader, 3 Model and Loss, 4 Training Loop, 5 Test Set.
- Added: a seeded first batch (starting loss 2.3040 every run), the parameter count (101,770), a one-step demo cell following `weight[3, 5]`, a per-epoch table with `EPOCHS` exposed, the newer `fetch()`, "What's next". `fit` now reads `train_loader` at call time, so a changed batch size takes effect.
- Pair path is about 1,444 words (plan estimate 700); left as is, watch the reading-check scores.
