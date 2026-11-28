"""Draw the one-token attention figure used in 23_1_1 Section 1.

Run from the repo root with the local venv:
    venv/bin/python tools/make_attention_figure.py

The embeddings are the notebook's made-up X, and WORD is 'money' as in the
notebook. Scores, weights and the new vector are computed here exactly as the
notebook computes them and asserted against its printed values.
Colors match the other tools/make_*_figure.py scripts.
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Rectangle

OUT = '23_language/23_1_Attention/figures/23_1_1_attention_one_token.png'
INK, MUTED = '#222222', '#666666'
BLUE, ORANGE, GOLD = '#2f5d8a', '#c0621a', '#b08a1e'

tokens = ['river', 'bank', 'money', 'loan']
X = np.array([[1.0, 0.9, 0.0, 0.1], [0.6, 0.5, 0.6, 0.5], [0.0, 0.1, 1.0, 0.9], [0.1, 0.0, 0.9, 1.0]])
WORD = 'money'
i = tokens.index(WORD)
scores = X @ X[i]
exps = np.exp(scores - scores.max())
weights = exps / exps.sum()
scaled = weights[:, None] * X
new = weights @ X
assert np.allclose(scores.round(2), [0.18, 1.1, 1.82, 1.8])
assert np.allclose(weights.round(3), [0.073, 0.183, 0.376, 0.368])
assert np.allclose(new.round(3), [0.219, 0.195, 0.817, 0.805])

fig, ax = plt.subplots(figsize=(16, 7.2))
ax.set_xlim(-6, 79)
ax.set_ylim(-16, 15.5)
ax.axis('off')
ROW = 3.2           # row height
TOP = 10            # top of the first row
CW = 3.2            # width of one vector cell


def shade(v):
    """White for 0, blue for 1."""
    v = float(np.clip(v, 0, 1))
    base, full = np.array([1, 1, 1]), np.array([0x9d, 0xb8, 0xd3]) / 255
    return tuple(base + (full - base) * v)


def vector(x0, y_top, values, bold=False, edge='#999999', fmt='{:.3g}'):
    for k, v in enumerate(values):
        ax.add_patch(Rectangle((x0 + k * CW, y_top - ROW), CW, ROW, fc=shade(v), ec=edge, lw=0.8))
        ax.text(x0 + (k + 0.5) * CW, y_top - ROW / 2, fmt.format(v) if v else '0', ha='center', va='center',
                fontsize=10, color=INK, weight='bold' if bold else 'normal')


def header(xc, text, color=INK):
    ax.text(xc, TOP + 1.2, text, ha='center', va='bottom', fontsize=11, weight='bold', color=color,
            linespacing=1.3)


VX, SX, WX, PX = 0, 19, 35, 52
BAR_S, BAR_W = 5.0, 22.0      # drawn length per unit of score / weight
header(VX + 2 * CW, 'the token vectors\n(rows of X)')
header(SX + 5, '1. score:\ndot product with "money"', BLUE)
header(WX + 5, '2. weight:\nsoftmax of the scores', ORANGE)
header(PX + 2 * CW, '3. weight × vector', GOLD)

for r, tok in enumerate(tokens):
    y = TOP - r * ROW
    is_word = r == i
    ax.text(VX - 0.6, y - ROW / 2, f'"{tok}"', ha='right', va='center', fontsize=11.5,
            weight='bold' if is_word else 'normal', color=INK)
    vector(VX, y, X[r], bold=is_word)
    # score bar
    ax.add_patch(Rectangle((SX, y - ROW + 0.6), scores[r] * BAR_S, ROW - 1.2, fc='#dde6f0', ec=BLUE, lw=1))
    ax.text(SX + scores[r] * BAR_S + 0.4, y - ROW / 2, f'{scores[r]:.2f}', va='center', fontsize=10.5, color=BLUE)
    # weight bar
    ax.add_patch(Rectangle((WX, y - ROW + 0.6), weights[r] * BAR_W, ROW - 1.2, fc='#fde3c8', ec=ORANGE, lw=1))
    ax.text(WX + weights[r] * BAR_W + 0.4, y - ROW / 2, f'{weights[r]:.3f}', va='center', fontsize=10.5,
            color=ORANGE)
    # scaled vector
    vector(PX, y, scaled[r], fmt='{:.2f}')
    ax.text(PX + 4 * CW + 0.5, y - ROW / 2, f'= {weights[r]:.3f} × "{tok}"', va='center', fontsize=9.5,
            color=MUTED)

# outline the "money" row of X: it is the vector compared with every row
ax.add_patch(Rectangle((VX, TOP - (i + 1) * ROW), 4 * CW, ROW, fc='none', ec=GOLD, lw=2.6, zorder=5))
ax.text(WX + 5, TOP - 4 * ROW - 1.3, 'the four weights add up to 1', ha='center', va='center', fontsize=10,
        color=MUTED)

# the sum
y_sum = TOP - 4 * ROW - 3.2
ax.plot([PX, PX + 4 * CW], [y_sum + 0.9, y_sum + 0.9], color=INK, lw=1.4)
ax.text(PX - 0.6, y_sum - ROW / 2 + 0.3, 'add each column:\nnew "money"', ha='right', va='center', fontsize=10.5,
        weight='bold', color=INK)
vector(PX, y_sum + 0.3, new, bold=True, edge=GOLD, fmt='{:.3f}')
ax.text(PX - 0.6, y_sum - ROW - 1.6, 'old "money"', ha='right', va='center', fontsize=10.5, color=MUTED)
vector(PX, y_sum - ROW - 0.0, X[i])

ax.text(-5.5, -14.8, 'Darker cells hold larger numbers. "money" is most similar to itself and to "loan", so those two get '
        'the largest weights, and the new vector is mostly made of them.', fontsize=10.5, color=MUTED, va='center')

fig.savefig(OUT, dpi=150, bbox_inches='tight', facecolor='white')
print('wrote', OUT)
