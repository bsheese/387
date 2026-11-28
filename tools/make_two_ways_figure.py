"""Draw the feature extraction vs fine-tuning figure used in 22_1_1 Section 4.

Run from the repo root with the local venv:
    venv/bin/python tools/make_two_ways_figure.py

The weight counts are computed from torchvision's ResNet-18 with a 4-output last
layer, and asserted against the notebook's printed totals (8,395,780 of 11,178,564).
Colors match tools/make_pets_pipeline_figure.py: blue = frozen, orange = trained.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from torch import nn
from torchvision import models

OUT = '22_images/22_1_Transfer_Learning/figures/22_1_1_two_ways.png'
INK, MUTED = '#222222', '#666666'
FROZEN, FROZEN_EDGE = '#dde6f0', '#4a6a8a'
TRAINED, TRAINED_EDGE = '#fde3c8', '#c0621a'
GENTLE = '#fbeee0'

m = models.resnet18()
m.fc = nn.Linear(512, 4)
counts = {}
for name, p in m.named_parameters():
    part = name.split('.')[0]
    part = 'conv1' if part == 'bn1' else part          # draw conv1 and bn1 as one block
    counts[part] = counts.get(part, 0) + p.numel()
total = sum(counts.values())
assert total == 11_178_564 and counts['layer4'] + counts['fc'] == 8_395_780 and counts['fc'] == 2_052

PARTS = [('conv1', 'conv1 to\nmaxpool', '64 × 56 × 56'),
         ('layer1', 'layer1', '64 × 56 × 56'),
         ('layer2', 'layer2', '128 × 28 × 28'),
         ('layer3', 'layer3', '256 × 14 × 14'),
         ('layer4', 'layer4', '512 × 7 × 7'),
         ('avgpool', 'avgpool', '512 features'),
         ('fc', 'fc', '4 scores')]

fig, ax = plt.subplots(figsize=(17, 7.2))
ax.set_xlim(-14, 117)
ax.set_ylim(-8, 47)
ax.axis('off')
W, H, GAP = 13.6, 11, 2.6


def row(y, title, trained, lrs, total_text):
    ax.text(-13.5, y + H + 4.2, title, fontsize=13.5, weight='bold', color=INK, va='center')
    x = 0
    ax.text(-6.5, y + H / 2, 'a photo\n3 × 224 × 224', ha='center', va='center', fontsize=10, color=INK)
    ax.add_patch(FancyArrowPatch((-2.2, y + H / 2), (x - 0.3, y + H / 2), arrowstyle='-|>', mutation_scale=13,
                                 color=INK, lw=1.3))
    for key, label, shape in PARTS:
        is_trained = key in trained
        face, edge = (TRAINED, TRAINED_EDGE) if is_trained else (FROZEN, FROZEN_EDGE)
        if key == 'layer4' and is_trained:
            face = GENTLE
        if key == 'avgpool':
            face, edge = '#f2f2f2', '#888888'
        ax.add_patch(FancyBboxPatch((x, y), W, H, boxstyle='round,pad=0.2,rounding_size=0.8', fc=face, ec=edge,
                                    lw=2.2 if is_trained else 1.4))
        ax.text(x + W / 2, y + H - 2.3, label, ha='center', va='center', fontsize=11, weight='bold', color=INK,
                linespacing=1.15)
        n = counts.get(key, 0)
        weights_text = f'{n:,} weights' if n else 'no weights'
        ax.text(x + W / 2, y + 4.4, weights_text, ha='center', va='center', fontsize=9.5, color=INK)
        status = 'trained' if is_trained else ('frozen' if n else '')
        ax.text(x + W / 2, y + 2.6, status, ha='center', va='center', fontsize=9.5,
                color=TRAINED_EDGE if is_trained else FROZEN_EDGE, weight='bold' if is_trained else 'normal')
        if is_trained:
            ax.text(x + W / 2, y + 1.0, 'learning rate ' + lrs[key], ha='center', va='center', fontsize=9,
                    color=TRAINED_EDGE)
        ax.text(x + W / 2, y - 1.5, shape, ha='center', va='center', fontsize=9.5, color=MUTED)
        if key != 'fc':
            ax.add_patch(FancyArrowPatch((x + W + 0.3, y + H / 2), (x + W + GAP - 0.3, y + H / 2),
                                         arrowstyle='-|>', mutation_scale=13, color=INK, lw=1.3))
        x += W + GAP
    ax.text(-13.5, y + H + 1.6, total_text, fontsize=11, color=MUTED, va='center')


row(25, 'Feature extraction (19_0_1)', {'fc'}, {'fc': '0.001'},
    f"Only the new last layer is trained: {counts['fc']:,} of {total:,} weights.")
row(0, 'Fine-tuning layer4 (this section)', {'layer4', 'fc'}, {'layer4': '0.0001', 'fc': '0.001'},
    f"layer4 and the new last layer are trained: {counts['layer4'] + counts['fc']:,} of {total:,} weights."
    "  layer4 gets a learning rate 10 times smaller.")
ax.text(-13.5, -6.2, 'Every block starts from ImageNet\'s weights except fc, the new last layer, which starts random. '
        'The shape under each block is its output for one photo.', fontsize=10, color=MUTED, va='center')

fig.savefig(OUT, dpi=150, bbox_inches='tight', facecolor='white')
print('wrote', OUT)
