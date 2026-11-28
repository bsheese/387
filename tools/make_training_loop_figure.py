"""Draw the training loop figure used in 21_0_1 Section 4.

Run from the repo root with the local venv:
    venv/bin/python tools/make_training_loop_figure.py

The numbers (10,000 training images, batches of 64, 157 batches an epoch) are the
notebook's; the batch count is computed and asserted here.
Colors match the other tools/make_*_figure.py scripts.
"""
import math

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = '21_training/21_0_Training_Loop/figures/21_0_1_training_loop.png'
INK, MUTED = '#222222', '#666666'
BLUE, BLUE_FACE = '#2f5d8a', '#dde6f0'
ORANGE, ORANGE_FACE = '#c0621a', '#fde3c8'
GOLD = '#b08a1e'
N_TRAIN, BATCH = 10_000, 64
N_BATCHES = math.ceil(N_TRAIN / BATCH)
assert N_BATCHES == 157

fig, ax = plt.subplots(figsize=(16, 8.4))
ax.set_xlim(-2, 110)
ax.set_ylim(0, 55)
ax.axis('off')


def box(x, y, w, h, title, code, face, edge, title_size=11):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.3,rounding_size=1', fc=face, ec=edge, lw=1.6))
    ax.text(x + w / 2, y + h - 2.0, title, ha='center', va='center', fontsize=title_size, weight='bold', color=INK)
    ax.text(x + w / 2, y + 2.2, code, ha='center', va='center', fontsize=10, family='monospace', color=edge,
            linespacing=1.4)


def arrow(p0, p1, color=INK, rad=0.0, lw=1.6):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle='-|>', mutation_scale=16, lw=lw, color=color,
                                 connectionstyle=f'arc3,rad={rad}'))


# the epoch frame
ax.add_patch(FancyBboxPatch((0, 9), 76, 43, boxstyle='round,pad=0.4,rounding_size=1.5', fc='#fafafa',
                            ec='#999999', lw=1.3, linestyle=(0, (4, 3))))
ax.text(1.5, 49.5, f'One epoch: train_one_epoch, {N_BATCHES} batches', fontsize=13, weight='bold', color=INK,
        va='center')

# the batch source
ax.add_patch(FancyBboxPatch((2.5, 33), 16, 11, boxstyle='round,pad=0.3,rounding_size=1', fc='#f2f2f2',
                            ec='#666666', lw=1.6))
ax.text(10.5, 41.6, 'next batch', ha='center', va='center', fontsize=11, weight='bold', color=INK)
ax.text(10.5, 36.4, f'{BATCH} images, in a new\nrandom order each\nepoch', ha='center', va='center',
        fontsize=9.5, color=MUTED, linespacing=1.35)

# the four steps, clockwise
W, H = 22, 9
S1, S2, S3, S4 = (25, 37), (52, 37), (52, 16), (25, 16)
box(*S1, W, H, '1. clear the old slopes', 'optimizer.zero_grad()', BLUE_FACE, BLUE)
box(*S2, W, H, '2. forward pass and loss', 'loss_fn(model(x), y)', BLUE_FACE, BLUE)
box(*S3, W, H, '3. a slope for each weight', 'loss.backward()', BLUE_FACE, BLUE)
box(*S4, W, H, '4. move every weight', 'optimizer.step()', ORANGE_FACE, ORANGE)
arrow((19.0, 41.5), (S1[0] - 0.5, 41.5))
arrow((S1[0] + W + 0.5, 41.5), (S2[0] - 0.5, 41.5))
arrow((S2[0] + W / 2, S2[1] - 0.5), (S3[0] + W / 2, S3[1] + H + 0.5))
arrow((S3[0] - 0.5, 20.5), (S4[0] + W + 0.5, 20.5))
arrow((S4[0] - 0.5, 20.5), (10.5, 32.5), rad=-0.35, color=GOLD, lw=2)
ax.text(12, 13.5, f'repeat with the next batch,\nuntil all {N_TRAIN:,} images are used', ha='center',
        va='center', fontsize=10, color=GOLD, weight='bold')
ax.text(50, 12.5, 'each weight moves a little against its own slope', ha='center', fontsize=10, color=ORANGE)

# after the epoch: evaluate
EX, EY, EW, EH = 81, 29, 27, 14
arrow((76.8, 36), (EX - 0.5, 36))
ax.text(78.9, 37.2, 'then', ha='center', va='bottom', fontsize=10, color=INK)
ax.add_patch(FancyBboxPatch((EX, EY), EW, EH, boxstyle='round,pad=0.3,rounding_size=1', fc='#e3eed8',
                            ec='#4f7a32', lw=1.6))
ax.text(EX + EW / 2, EY + EH - 2.2, 'evaluate', ha='center', va='center', fontsize=12, weight='bold', color=INK)
ax.text(EX + EW / 2, EY + 6.8, 'loss and accuracy on the\ntraining and validation data',
        ha='center', va='center', fontsize=10, color=INK)
ax.text(EX + EW / 2, EY + 2.0, 'model.eval(), torch.no_grad()\nno weights change', ha='center', va='center',
        fontsize=9.5, color='#4f7a32', family='monospace')

# the outer loop
ax.add_patch(FancyArrowPatch((EX + EW / 2, EY - 0.5), (38, 8.4), connectionstyle='arc3,rad=-0.25',
                             arrowstyle='-|>', mutation_scale=18, lw=2, color=INK))
ax.text(90, 7, 'fit: record the results, then start\nthe next epoch (EPOCHS times in all)', ha='center',
        va='center', fontsize=10.5, color=INK, weight='bold')

fig.savefig(OUT, dpi=150, bbox_inches='tight', facecolor='white')
print('wrote', OUT)
