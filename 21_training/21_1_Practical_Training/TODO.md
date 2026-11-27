# 21_1 Practical Training — TODO

**Status:** rewritten 2026-10-25 as two notebooks (no saved outputs); merged into one in step B; step D revision 2026-11-19 (see the end). **Days:** 2 of unit 21's 3. **Assumes:** 21_0_1.

**Restructured 2026-11-15 (`REVISION_PLAN.md` step B):** 21_1_2 was deleted. Its early stopping is now Section 6 of 21_1_1, rewritten to keep the best weights in memory with a patience of 5 on the 1,000-image run, followed by a shortened checklist. The schedule, checkpoint files and the full recipe went with 21_1_2. The cut of weight decay (21_1_1 Section 4) and the rewording from the five-seed check are step D work. Items below that mention 21_1_2 are historical.

Decided 2026-10-25: the five old notebooks (dropout, batch norm, LR schedules, checkpointing, full pipeline) and the exercise (21_1_9, wine) became two. Batch norm moved to 22_0; 21_1_1 only explains its train/eval behavior (and why 19_0 kept ResNet-18 in eval mode).

## Notebooks
- [x] `21_1_1_Overfitting_and_Regularization.ipynb`: big MLP (784-512-512-10, 670k weights) on 1,000 images for 60 epochs (train 0.997, val 0.803, val loss 0.578 at epoch 9 -> 0.979); `nn.Dropout` demo in train/eval mode; dropout 0.5 (val loss 0.678, acc 0.814); train vs. eval measurement demo; batch norm's running averages and the 19_0 connection; weight decay with AdamW 1.0 (val loss 0.732) and the Ridge connection; more data (10,000 images: best val acc 0.870); early stopping previewed.
- [x] `21_1_2_Training_a_Model_Well.ipynb`: `fit` with checkpointing and patience (stops at epoch 19, restores epoch 14); `torch.save` / `load_state_dict(torch.load(..., weights_only=True))`; the architecture-mismatch error; cosine annealing (plot of the rate; constant vs. cosine final val loss 0.408 vs. 0.384); the full recipe (dropout 0.3, AdamW 0.05, cosine, early stopping): **test accuracy 0.869, the MLP number 22_0 compares against**; a 7-step training checklist.
- [ ] `21_1_outline.md`, `21_1_glossary.md`: stale (old wine-based 20_1 content). Later pass.

## Runtime
- [x] Every training run fits in class: locally 8 s (21_0_1), 18 s (21_1_1) and 34 s (21_1_2) for whole notebooks on CPU. Still to time in Colab.

## Activities
- [x] Pair activity for 21_1_1: u21-a2 in `canvas/private/387_unit21/parts/u21_1_1.py`, with the walkthrough "Reading Training Curves" (2026-11-19), blind-reviewed and fixed.

## Exam
- [x] Timed on the Colab CPU (2026-11-02, session C). 21_1_1: 178 s in total; the 10,000-image run (30 epochs) is the slowest cell at 88 s. 21_1_2: 312 s in total; the constant-rate vs. cosine comparison (two models × 30 epochs) takes 213 s, the other training cells 46 s and 39 s. Both run in class on the CPU. For the pair activities, one 30-epoch run on 1,000 images costs roughly 40–50 s on the CPU, so a sweep of three or four settings fits; avoid sweeps on the 10,000-image set or 30-epoch pairs of runs.
- [x] Unit 21 exam: `canvas/private/387_unit21/exam.py` ("Exam: Unit 21, Training", 8 items, 75 points, 680 words of prompts), with the code list, 2026-11-19.

## Step D (2026-11-19)
- Cut: weight decay (old Section 4), the 377 Ridge/Lasso link, the batch-norm paragraph (one sentence remains). Sections are now 1 Overfitting, 2 Dropout, 3 train/eval, 4 More Data, 5 Early Stopping, then the Checklist.
- Reworded from the five-seed check: dropout clearly lowers validation loss (0.30 to 0.35 in every seed) but barely moves accuracy; ten times the data adds 4.8 to 6.1 points.
- Added: named settings `N_PER_CLASS`, `DROPOUT`, `runs`, `SHOW`; the best epoch marked on the plots; the counts now say "weights and biases" (669,706); `nn.Dropout` has no weights.
- Pair path is about 1,651 words (plan estimate 1,200); left as is, watch the reading-check scores. If it proves too long, take the checklist out of the Pair sections.
- [ ] Time on real Colab (CPU and T4) and open the notebook there (step D5/D6).
