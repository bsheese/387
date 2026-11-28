"""Draw the Pets model pipeline figure used in 19_0_2 Section 2.

Run from the repo root with the local venv:
    venv/bin/python tools/make_pets_pipeline_figure.py

The numbers come from the frozen Pets course copy in data/ (the first photo
in the features file, Birman_11.jpg), so they match 19_0_2's saved outputs.
If the course copy is ever regenerated, re-run this script.
"""
import io
import zipfile

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from PIL import Image

OUT = '19_onramp/19_0_Whole_Game/figures/19_0_2_pets_pipeline.png'
PHOTO = 'Birman_11.jpg'
BREEDS = ['Birman', 'Ragdoll', 'basset_hound', 'beagle']

# ---- data ----
feats = np.load('data/pets4_features.npz')
row = list(feats['filename']).index(PHOTO)
assert row == 0, 'the figure describes the first photo, as 19_0_2 prints it'
first_features = feats['features'][row]

pred = pd.read_csv('data/pets4_predictions.csv').set_index('file').loc[PHOTO]
scores = [pred[f'score_{b}'] for b in BREEDS]
probs = [pred[f'prob_{b}'] for b in BREEDS]

with zipfile.ZipFile('data/pets4.zip') as z:
    photo = Image.open(io.BytesIO(z.read(f'pets4/train/Birman/{PHOTO}'))).convert('RGB')
w, h = photo.size
side = min(w, h)
photo = photo.crop(((w - side) // 2, (h - side) // 2, (w + side) // 2, (h + side) // 2))

# ---- colors ----
FROZEN, FROZEN_EDGE = '#dde6f0', '#4a6a8a'
TRAINED, TRAINED_EDGE = '#fde3c8', '#c0621a'
PLAIN, PLAIN_EDGE = '#f2f2f2', '#666666'
INK, MUTED = '#222222', '#666666'

fig, ax = plt.subplots(figsize=(17, 5.6))
ax.set_xlim(0, 166)
ax.set_ylim(3, 56)
ax.axis('off')


def box(x, y, w, h, face, edge, lw=1.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.4,rounding_size=1.2',
                                fc=face, ec=edge, lw=lw))


def arrow(x0, x1, y=30):
    ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle='-|>', mutation_scale=18,
                                 lw=1.6, color=INK))


def column(x, w, values, title, bold_max=False):
    """A box listing the four breeds with one number each."""
    box(x, 20, w, 21, PLAIN, PLAIN_EDGE)
    ax.text(x + w / 2, 42.8, title, ha='center', fontsize=11.5, weight='bold', color=INK)
    for name, v, yy in zip(NAMES, values, np.linspace(37, 23, 4)):
        weight = 'bold' if bold_max and v == max(values) else 'normal'
        ax.text(x + 1.2, yy, name, ha='left', va='center', fontsize=10.5, weight=weight, color=INK)
        ax.text(x + w - 1.2, yy, f'{v:.{3 if bold_max else 2}f}', ha='right', va='center',
                fontsize=10.5, family='monospace', weight=weight, color=INK)


NAMES = ['Birman', 'Ragdoll', 'basset hound', 'beagle']

# 1. the photo
ax.imshow(photo, extent=(2, 20, 21, 39), zorder=2)
ax.text(11, 18.5, 'a photo\n3 × 224 × 224 numbers', ha='center', va='top', fontsize=10.5, color=INK)
arrow(21, 24.3)

# 2. the frozen network
box(25, 20, 34, 20, FROZEN, FROZEN_EDGE)
ax.text(42, 34.5, "ResNet-18's first 17 layers", ha='center', fontsize=12, weight='bold', color=INK)
ax.text(42, 28.2, 'pretrained on ImageNet\nabout 11.2 million weights\nfrozen during training',
        ha='center', va='center', fontsize=10, color=INK, linespacing=1.5)
arrow(60, 63)

# 3. the 512 features
box(64, 13, 10, 34, PLAIN, PLAIN_EDGE)
ax.text(69, 48.8, '512 features', ha='center', fontsize=11.5, weight='bold', color=INK)
for v, yy in zip(first_features[:6], np.linspace(43.5, 23, 6)):
    ax.text(69, yy, f'{v:.2f}', ha='center', va='center', fontsize=10.5, family='monospace', color=INK)
ax.text(69, 19.5, '⋮', ha='center', va='center', fontsize=14, color=INK)
ax.text(69, 15, f'{first_features[-1]:.2f}', ha='center', va='center', fontsize=10.5,
        family='monospace', color=INK)

# where nn.Identity() stops the model
ax.annotate('with nn.Identity() in place of the last layer,\nthe model stops here and outputs the features',
            xy=(63.2, 46), xytext=(42, 54.5), ha='center', va='top', fontsize=10, color=FROZEN_EDGE,
            arrowprops=dict(arrowstyle='-|>', color=FROZEN_EDGE, lw=1.3, connectionstyle='arc3,rad=-0.2'))
arrow(75, 79)

# 4. the trained last layer
box(80, 21, 23, 18, TRAINED, TRAINED_EDGE)
ax.text(91.5, 34, 'the last layer', ha='center', fontsize=12, weight='bold', color=INK)
ax.text(91.5, 27.5, 'nn.Linear(512, 4)\n2,052 numbers\ntrained in 19_0_1',
        ha='center', va='center', fontsize=10, color=INK, linespacing=1.5)
arrow(104, 107)

# 5. scores, softmax, probabilities
column(108, 22, scores, '4 scores')
arrow(131, 140)
ax.text(135.5, 31.3, 'softmax', ha='center', va='bottom', fontsize=10.5, style='italic', color=INK)
column(141, 22, probs, '4 probabilities', bold_max=True)
ax.text(152, 17.5, 'prediction: Birman (the highest)', ha='center', va='top', fontsize=10.5, color=INK)


# brackets underneath: the two jobs
def bracket(x0, x1, y, text, color):
    ax.plot([x0, x0, x1, x1], [y + 1.2, y, y, y + 1.2], color=color, lw=1.4)
    ax.text((x0 + x1) / 2, y - 1.5, text, ha='center', va='top', fontsize=10.5, color=color)


bracket(2, 74, 8.5, 'the rest of the network: turns a photo into 512 features', FROZEN_EDGE)
bracket(80, 163, 8.5, 'the last layer and softmax: turn the 512 features into four probabilities', TRAINED_EDGE)

fig.savefig(OUT, dpi=150, bbox_inches='tight', facecolor='white')
print('wrote', OUT)
