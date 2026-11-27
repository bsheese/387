# 22_0 Convolution and CNNs — TODO

**Status:** drafted 2026-10-25 (two notebooks); step D revision 2026-11-19, blind-review fixes 2026-11-27. **Days:** 2 of unit 22's 4. **Assumes:** 21 (Adam at 0.001 and the best-epoch restore from 21_1_1).

**Note 2026-11-15:** 21_1_2 no longer exists (merged into 21_1_1), and 22_2 moved to `extras/`. Step D (2026-11-19) rewrote 22_0_2 with Adam and the best epoch and without batch norm (five-seed check in `tools/seed_check_results.json`).

Decided 2026-10-25: augmentation is a section of 22_0_2, not its own notebook (unit 22 = 22_0_1, 22_0_2, 22_1_1, 22_1_2, 22_2_1, 22_2_2, one day each). Batch norm moved here from 21_1.

## Notebooks
- [x] `22_0_1_Convolution_by_Hand.ipynb` (no saved outputs; runs in seconds): a 6×6 edge image and a 3×3 vertical-edge filter by hand (feature map of 0s and 3s); `nn.Conv2d` gives the same; vertical/horizontal edge and blur filters on a Fashion-MNIST ankle boot; channels and weight shapes (ties to ResNet's (64, 3, 7, 7)); padding (26 vs 28; stride and the output-size formula cut in step D, 2026-11-19); max pooling; weight count Conv2d(1, 32, 3) = 320 vs. Linear = 19.7M; link to CNN Explainer.
- [x] `22_0_2_First_CNN.ipynb` (saved outputs, re-run 2026-11-27 in `venv-colab`, every number unchanged): two conv blocks (conv, ReLU, pool, no batch norm) + MLP head, 421,642 weights; layer-by-layer shape printout; 12 epochs, Adam at 0.001, best epoch 11 (validation loss 0.301, training loss 0.173 at epoch 12): **test 0.887 vs. MLP 0.856** (all 10,000 images, dropout 0.3, 30 epochs), most of the gain on T-shirts; learned first-layer filters and feature maps (filter 24 in the saved run); shift test (MLP 0.856 → 0.500 at 2 px; CNN 0.887 → 0.755 at 2 px, 0.480 at 3, 0.297 at 4); augmentation explained in text only (no run).
- [ ] `22_0_outline.md`, `22_0_glossary.md`: later pass.

## Activities
- [x] Pair activities u22-a1 and u22-a2 and the CNN Explainer walkthrough in `canvas/private/387_unit22/` (2026-11-19), blind-reviewed and fixed (2026-11-27).
- [ ] Click through the CNN Explainer walkthrough in a real browser before publishing (its control names were checked against the site's source only).
- [ ] Optional: Learn PyTorch ch. 03 (Computer Vision) as reference reading (Spring 2025 used it)

## Runtime
- [x] Time 22_0_2 in Colab. T4 GPU (2026-10-27): passed, no cell over 38 s. Colab CPU (2026-11-02, session D): **did not finish within the 15-minute cap**. Local M2 cell times are 53 s (cell 11, the 12-epoch CNN), 11 s (cell 13, the MLP), 40 s (cell 19, batch norm on/off) and 48 s (cell 23, augmentation), 160 s in all; Colab's CPU ran 7 to 11 times slower than the M2 in sessions B to D, so the whole notebook would take roughly 20 to 30 minutes there, with each of those three cells taking 5 to 10 minutes.
- [x] CPU-only pairs (decided 2026-11-02): students use Colab's free GPU. The intro of 22_0_2 says the notebook needs a GPU, to switch to the partner's account if Colab refuses one, and otherwise to read the saved outputs for the training cells. No CPU switch.
- [ ] ~~Pair activity: keep the required questions off cells 11, 19 and 23~~ done: u22-a2's required questions use only saved outputs (the long training cells), so a pair stuck on the CPU can still finish the required part.
