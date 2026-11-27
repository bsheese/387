# 22_1 Transfer Learning — TODO

**Status:** drafted 2026-10-25 (two notebooks, both with saved outputs); step D revision 2026-11-19, blind-review fixes 2026-11-27. **Days:** 2 of unit 22's 4. **Assumes:** 22_0, 19_0.

**Note 2026-11-15:** 22_1_2 is now the last notebook of unit 22 (22_2 moved to `extras/`), and its "Next" line points to unit 23. Adversarial examples (22_1_2 Section 3) and batch norm in its small CNN are cut in step D.

Purpose: open up the 19_0 black box, then show how image models fail.

## Notebooks
- [x] `22_1_1_Transfer_Learning.ipynb` (~2.5 min on a laptop CPU): ResNet-18's path with shapes (224 → 7, 3 → 512 channels, global average pooling → the 512 features); residual blocks and why the `+ x` path helps (rates multiply); conv1's 64 filters as color images; layer1 vs. layer4 feature maps on a beagle; a CNN from scratch on the 400 Pets photos at 112 px with augmentation (**test 0.610**); feature extraction from 19_0 (**0.885**); fine-tuning layer4 (lr 1e-4 vs. 1e-3 for the head, frozen layers kept in eval mode, augmentation; batch norm is one sentence since 2026-11-27; **0.885**, the same as feature extraction, after the 2026-11-03 Pets split rebuild; it was 0.920 before), with the point that 1–2 points on 200 test photos can't be told from chance; a table for choosing an approach.
- [x] `22_1_2_What_CNNs_Get_Wrong.ipynb` (~1.5 min): shortcut learning with a class-coded 2×2 marker on Fashion-MNIST (marked 1.000, clean 0.508, wrong marker 0.464 and follows the marker 0.506), Zech et al. 2018 and the ruler example (Narla et al. 2018); distribution shift on the 19_0 model (original 0.885, grayscale 0.910, darker 0.855, zoomed out 0.795, upside down 0.670, blurred 0.605); adversarial examples cut in step D; bias: Gender Shades (Buolamwini and Gebru 2018) and the follow-up audit (Raji and Buolamwini 2019), tied to 19_0_2 and 19_1_2.
- [ ] `22_1_outline.md`, `22_1_glossary.md`: later pass.

## Runtime
- [x] Time both in Colab. T4 GPU (2026-10-27): both passed; slowest cell 31 to 38 s (the Pets transforms in 22_1_1). Colab CPU (2026-11-02, session D): 22_1_2 passed in 419 s (cells 7, 9 and 13 took 102, 141 and 156 s). **22_1_1 did not finish within the 15-minute cap.** Locally its from-scratch CNN (cell 13) takes 75 s and fine-tuning (cell 17) 67 s, so on Colab's CPU each would take roughly 8 to 14 minutes and the notebook 17 to 27 minutes.
- [x] CPU-only pairs (decided 2026-11-02): students use Colab's free GPU. The intro of 22_1_1 says the notebook needs a GPU, to switch to the partner's account if Colab refuses one, and otherwise to read the saved outputs for the two training cells. No CPU switch.
- [x] Pair activities u22-a3 and u22-a4 in `canvas/private/387_unit22/` (2026-11-19): u22-a3's required questions stay off the two training cells; u22-a4's reruns trimmed in the blind-review fixes (2026-11-27).
