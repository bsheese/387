"""Draw the two figures used in 22_0_1: one filter sliding over an image (Section 1)
and 2 x 2 max pooling (Section 5).

Run from the repo root with the local venv:
    venv/bin/python tools/make_convolution_figures.py

The arrays are the notebook's own (image, vertical_edge, fm). The results are
computed here and asserted against what the notebook prints.
Colors match the other tools/make_*_figure.py scripts.
"""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, Rectangle

DIR = '22_images/22_0_Convolution_and_CNNs/figures/'
INK, MUTED = '#222222', '#666666'
BLUE, ORANGE, GOLD = '#2f5d8a', '#c0621a', '#b08a1e'
DARK, LIGHT = '#5a5a5a', '#f7f7f7'

# ---- the notebook's numbers ----
image = np.array([[0, 0, 0, 1, 1, 1]] * 6, dtype=float)
vertical_edge = np.array([[-1, 0, 1]] * 3, dtype=float)


def convolve(img, filt):
    k = filt.shape[0]
    out = np.zeros((img.shape[0] - k + 1, img.shape[1] - k + 1))
    for i in range(out.shape[0]):
        for j in range(out.shape[1]):
            out[i, j] = (img[i:i + k, j:j + k] * filt).sum()
    return out


feature_map = convolve(image, vertical_edge)
assert (feature_map == np.array([[0, 3, 3, 0]] * 4)).all()
assert (image[0:3, 0:3] * vertical_edge).sum() == 0 and (image[0:3, 2:5] * vertical_edge).sum() == 3

fm = np.array([[1, 3, 0, 2], [4, 2, 1, 0], [0, 1, 5, 6], [2, 0, 7, 1]], dtype=float)
pooled = fm.reshape(2, 2, 2, 2).max(axis=(1, 3))
assert (pooled == np.array([[4, 2], [2, 7]])).all()


def grid(ax, values, x0, y0, cell, shade=None, fmt='{:g}', size=12):
    """Draw values as a grid with (x0, y0) the top-left corner; row 0 at the top."""
    rows, cols = values.shape
    for r in range(rows):
        for c in range(cols):
            v = values[r, c]
            face = shade(v) if shade else 'white'
            ax.add_patch(Rectangle((x0 + c * cell, y0 - (r + 1) * cell), cell, cell, fc=face, ec='#999999', lw=0.8))
            color = 'white' if face == DARK else INK
            ax.text(x0 + (c + 0.5) * cell, y0 - (r + 0.5) * cell, fmt.format(v).replace('-', '−'),
                    ha='center', va='center', fontsize=size, color=color)


def outline(ax, x0, y0, cell, r, c, h, w, color, lw=3):
    ax.add_patch(Rectangle((x0 + c * cell, y0 - (r + h) * cell), w * cell, h * cell, fc='none', ec=color,
                           lw=lw, zorder=5))


# ================= figure 1: convolution =================
fig, ax = plt.subplots(figsize=(13, 8.2))
ax.set_xlim(-1.5, 40)
ax.set_ylim(-11, 19)
ax.set_aspect('equal')
ax.axis('off')
C = 2.0

# the image
IX, IY = 0, 12
grid(ax, image, IX, IY, C, shade=lambda v: DARK if v == 0 else LIGHT)
ax.text(IX + 3 * C, IY - 6 * C - 0.7, 'the 6 × 6 image', ha='center', va='top', fontsize=13, weight='bold',
        color=INK)
ax.text(IX + 3 * C, IY - 6 * C - 2.3, 'dark (0) on the left, bright (1) on\nthe right: a vertical edge in the middle',
        ha='center', va='top', fontsize=10.5, color=MUTED)
outline(ax, IX, IY, C, 0, 0, 3, 3, BLUE)
outline(ax, IX, IY, C, 0, 2, 3, 3, ORANGE, lw=3.5)

# the filter
FX, FY = 16.5, 9
grid(ax, vertical_edge, FX, FY, C, size=12)
ax.text(FX + 1.5 * C, FY - 3 * C - 0.7, 'the 3 × 3 filter', ha='center', va='top', fontsize=13, weight='bold',
        color=INK)
ax.text(FX + 1.5 * C, FY - 3 * C - 2.3, 'nine weights, the same\nat every position', ha='center', va='top',
        fontsize=10.5, color=MUTED)

# the feature map
MX, MY = 29, 10
grid(ax, feature_map, MX, MY, C)
outline(ax, MX, MY, C, 0, 0, 1, 1, BLUE)
outline(ax, MX, MY, C, 0, 2, 1, 1, ORANGE, lw=3.5)
ax.text(MX + 2 * C, MY - 4 * C - 0.7, 'the 4 × 4 feature map', ha='center', va='top', fontsize=13, weight='bold',
        color=INK)
ax.text(MX + 2 * C, MY - 4 * C - 2.3, 'one number for each position of\nthe filter: 4 across and 4 down',
        ha='center', va='top', fontsize=10.5, color=MUTED)

# arrows from each filter position to its result
ax.add_patch(FancyArrowPatch((IX + 1.5 * C, IY + 0.2), (MX + 0.5 * C, MY + 0.2), connectionstyle='arc3,rad=-0.28',
                             arrowstyle='-|>', mutation_scale=16, color=BLUE, lw=1.7, zorder=6))
ax.add_patch(FancyArrowPatch((IX + 3.5 * C, IY + 0.2), (MX + 2.5 * C, MY + 0.2), connectionstyle='arc3,rad=-0.38',
                             arrowstyle='-|>', mutation_scale=16, color=ORANGE, lw=1.7, zorder=6))

# the two worked positions
ax.text(-1, -6.4, 'Blue, the top-left patch: every pixel is 0, so all nine products are 0. The result is 0.',
        fontsize=11, color=BLUE, va='center')
ax.text(-1, -8.0, 'Orange, the patch on the edge: each row gives 0 × (−1) + 1 × 0 + 1 × 1 = 1, and there are 3 rows.'
        ' The result is 3.', fontsize=11, color=ORANGE, va='center')
ax.text(-1, -9.9, 'The filter slides one pixel at a time, across and then down, and each position gives one weighted sum'
        ' of the 9 pixels under it.', fontsize=10.5, color=MUTED, va='center')

fig.savefig(DIR + '22_0_1_convolution.png', dpi=150, bbox_inches='tight', facecolor='white')
plt.close(fig)

# ================= figure 2: max pooling =================
fig, ax = plt.subplots(figsize=(10, 4.6))
ax.set_xlim(-1, 25)
ax.set_ylim(-1.5, 12)
ax.set_aspect('equal')
ax.axis('off')
BLOCKS = {(0, 0): '#dde6f0', (0, 1): '#fde3c8', (1, 0): '#e3eed8', (1, 1): '#efe0f0'}
EDGES = {(0, 0): BLUE, (0, 1): ORANGE, (1, 0): '#4f7a32', (1, 1): '#7a4f8a'}
C = 2.0
PX, PY = 0, 10
grid(ax, fm, PX, PY, C, shade=None)
for (br, bc), face in BLOCKS.items():
    ax.add_patch(Rectangle((PX + 2 * bc * C, PY - 2 * (br + 1) * C), 2 * C, 2 * C, fc=face, ec=EDGES[(br, bc)],
                           lw=2.5, zorder=0))
    for r in range(2):
        for c in range(2):
            rr, cc = 2 * br + r, 2 * bc + c
            v = fm[rr, cc]
            if v == pooled[br, bc]:
                ax.text(PX + (cc + 0.5) * C, PY - (rr + 0.5) * C, f'{v:g}', ha='center', va='center',
                        fontsize=12, weight='bold', color=EDGES[(br, bc)], zorder=6,
                        bbox=dict(boxstyle='circle,pad=0.25', fc='white', ec=EDGES[(br, bc)], lw=1.5))
# hide the grid's white cells so the block colors show
for p in list(ax.patches):
    if isinstance(p, Rectangle) and p.get_facecolor()[:3] == (1.0, 1.0, 1.0) and p.get_zorder() == 1:
        p.set_facecolor('none')
ax.text(PX + 2 * C, PY + 1.0, 'a 4 × 4 feature map', ha='center', fontsize=13, weight='bold', color=INK)

OX, OY = 19, 8
for (br, bc), face in BLOCKS.items():
    ax.add_patch(Rectangle((OX + bc * C, OY - (br + 1) * C), C, C, fc=face, ec=EDGES[(br, bc)], lw=2.5))
    ax.text(OX + (bc + 0.5) * C, OY - (br + 0.5) * C, f'{pooled[br, bc]:g}', ha='center', va='center',
            fontsize=13, weight='bold', color=EDGES[(br, bc)])
ax.text(OX + C, OY + 1.0, 'after 2 × 2 max pooling', ha='center', fontsize=13, weight='bold', color=INK)
ax.add_patch(FancyArrowPatch((PX + 4 * C + 1, PY - 2 * C), (OX - 1, OY - C), arrowstyle='-|>',
                             mutation_scale=18, lw=1.7, color=INK))
ax.text((PX + 4 * C + OX) / 2, PY - 2 * C + 1.6, 'keep the largest\nvalue in each block', ha='center',
        fontsize=10.5, color=INK)
ax.text(12, -0.6, 'Each colored 2 × 2 block becomes one number, so the height and width are halved: 4 × 4 becomes 2 × 2.',
        ha='center', fontsize=10.5, color=MUTED)
fig.savefig(DIR + '22_0_1_max_pooling.png', dpi=150, bbox_inches='tight', facecolor='white')
print('wrote', DIR + '22_0_1_convolution.png', 'and', DIR + '22_0_1_max_pooling.png')
