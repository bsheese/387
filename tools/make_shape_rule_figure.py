"""Draw the two matrix multiplication shape-rule figures: one photo (19_1_3 Section 4) and all 800 photos (19_1_4 Section 1).

Run from the repo root with the local venv:
    venv/bin/python tools/make_shape_rule_figure.py

The figures show shapes only (no data values), so they don't depend on data/.
Colors match tools/make_pets_pipeline_figure.py.
"""
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

OUT_ONE = '19_onramp/19_1_ML_Foundations/figures/19_1_3_shape_rule.png'
OUT_ALL = '19_onramp/19_1_ML_Foundations/figures/19_1_4_all_photos.png'

INNER = '#2f5d8a'      # inner sizes: must match
OUTER = '#c0621a'      # outer sizes: the result's shape
HILITE, HILITE_EDGE = '#f7e3a1', '#b08a1e'
HILITE_DARK = '#e8b93a'
PLAIN, EDGE = '#f2f2f2', '#666666'
INK, MUTED, BAD = '#222222', '#666666', '#b3261e'
BREEDS = ['Birman', 'Ragdoll', 'basset hound', 'beagle']


def canvas(xlim, ylim):
    """A blank figure at a fixed scale, so text has the same size relative to the shapes in both."""
    fig, ax = plt.subplots(figsize=((xlim[1] - xlim[0]) * 0.178, (ylim[1] - ylim[0]) * 0.178))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect('equal')
    ax.axis('off')
    return fig, ax


CELL = 1.3      # height of one row (or width of one column) for the size-4 sides
INNER_LEN = 16  # drawn length of every size-512 side, so matching sides look equal
TOP = 30


def rect(x, y, w, h, face=PLAIN, edge=EDGE, lw=1.3, z=1):
    ax.add_patch(Rectangle((x, y), w, h, fc=face, ec=edge, lw=lw, zorder=z))


def label(x, y, text, color=INK, size=11, **kw):
    kw.setdefault('ha', 'center')
    kw.setdefault('va', 'center')
    ax.text(x, y, text, color=color, fontsize=size, **kw)


def colored_line(x_center, y, pieces, size=15):
    """Draw text made of (string, color) pieces, centered at x_center."""
    fig.canvas.draw()
    renderer = fig.canvas.get_renderer()
    inv = ax.transData.inverted()
    texts, x = [], 0.0
    for s, color in pieces:
        t = ax.text(x, y, s, color=color, fontsize=size, family='monospace', va='center', ha='left',
                    weight='bold' if color in (INNER, OUTER, BAD) else 'normal')
        bb = t.get_window_extent(renderer)
        (x0, _), (x1, _) = inv.transform([(bb.x0, bb.y0), (bb.x1, bb.y1)])
        texts.append((t, x, x1 - x0))
        x += x1 - x0
    shift = x_center - x / 2
    spans = []
    for t, start, width in texts:
        t.set_x(start + shift)
        spans.append((start + shift, start + shift + width))
    return spans


def match_bracket(span_a, span_b, y, text, color):
    xa = (span_a[0] + span_a[1]) / 2
    xb = (span_b[0] + span_b[1]) / 2
    ax.plot([xa, xa, xb, xb], [y + 0.6, y, y, y + 0.6], color=color, lw=1.4)
    label((xa + xb) / 2, y - 0.9, text, color=color, size=10.5)


def legend(x_center, y):
    colored_line(x_center, y, [('blue', INNER), (': inner sizes, must be equal.   ', INK),
                               ('orange', OUTER), (": outer sizes, the result's shape.", INK)], size=10)


# ================= Figure 1: one photo, W @ x =================
fig, ax = canvas((-3, 45), (0, 37))
label(18, 35, 'One photo:  W @ x', size=14, weight='bold')

# W: 4 rows x 512 columns
wx, wy = 6, TOP - 4 * CELL
rect(wx, wy, INNER_LEN, 4 * CELL)
rect(wx, TOP - CELL, INNER_LEN, CELL, HILITE, HILITE_EDGE, z=2)
for i, name in enumerate(BREEDS):
    yy = TOP - (i + 0.5) * CELL
    label(wx - 0.5, yy, name, size=10, ha='right', weight='bold' if i == 0 else 'normal')
    if i:
        ax.plot([wx, wx + INNER_LEN], [TOP - i * CELL] * 2, color=EDGE, lw=0.6)
label(wx + INNER_LEN / 2, TOP + 1.0, '512 columns: one weight per feature', color=INNER, size=10.5)
label(wx + INNER_LEN / 2, wy - 2.5, '4 rows: one per breed', color=OUTER, size=10.5)
label(wx + INNER_LEN / 2, wy - 1.1, 'W', size=13, weight='bold')

# @ and x: 512 features in a column
label(23.5, TOP - 2 * CELL, '@', size=16)
xx = 25.5
rect(xx, TOP - INNER_LEN, CELL, INNER_LEN, HILITE, HILITE_EDGE, z=2)
label(xx + CELL / 2, TOP - INNER_LEN - 1.1, 'x', size=13, weight='bold')
label(xx + CELL + 0.9, TOP - INNER_LEN / 2, "512 features of one photo", color=INNER, size=10.5,
      rotation=90)

# = and the result: 4 numbers in a column
label(30.2, TOP - 2 * CELL, '=', size=16)
rx = 31.6
rect(rx, TOP - 4 * CELL, CELL, 4 * CELL)
rect(rx, TOP - CELL, CELL, CELL, HILITE_DARK, HILITE_EDGE, z=2)
for i in range(1, 4):
    ax.plot([rx, rx + CELL], [TOP - i * CELL] * 2, color=EDGE, lw=0.6)
label(rx + CELL / 2, TOP - 4 * CELL - 1.1, 'result', size=11.5, weight='bold')
label(rx + CELL + 0.4, TOP - 0.5 * CELL, "Birman's\nweighted sum", size=9.5, ha='left')
label(rx + CELL + 0.4, TOP - 2.7 * CELL, '4 rows', color=OUTER, size=10.5, ha='left')

# how the highlighted pieces combine
label(14, 18.3,
      "Birman's row of W and x line up\nweight by weight: multiply each pair\nand add up all 512 products",
      size=10, color=MUTED, ha='center')
ax.add_patch(FancyArrowPatch((22.4, TOP - 0.5 * CELL), (rx - 0.1, TOP - 0.5 * CELL),
                             connectionstyle='arc3,rad=-0.35', arrowstyle='-|>', mutation_scale=14,
                             color=HILITE_EDGE, lw=1.4, zorder=3))

spans = colored_line(18, 8.5, [('(', INK), ('4', OUTER), (', ', INK), ('512', INNER), (')  @  (', INK),
                               ('512', INNER), (',)  →  (', INK), ('4', OUTER), (',)', INK)])
match_bracket(spans[3], spans[5], 6.9, 'inner sizes match', INNER)
legend(18, 2.6)
fig.savefig(OUT_ONE, dpi=150, bbox_inches='tight', facecolor='white')
print('wrote', OUT_ONE)

# ================= Figure 2: 800 photos, features @ W.T =================
fig, ax = canvas((39, 93), (-8, 42))
label(64, 40, '800 photos at once:  features @ W.T', size=14, weight='bold')

fx, fh = 47, 22
rect(fx, TOP - fh, INNER_LEN, fh)
rect(fx, TOP - CELL, INNER_LEN, CELL, HILITE, HILITE_EDGE, z=2)
for k in range(1, 4):
    ax.plot([fx, fx + INNER_LEN], [TOP - k * CELL] * 2, color=EDGE, lw=0.6)
label(fx + INNER_LEN / 2, TOP - 4.6 * CELL, '⋮', size=14, color=MUTED)
label(fx - 0.5, TOP - 0.5 * CELL, 'photo 0', size=10, ha='right', weight='bold')
label(fx + INNER_LEN / 2, TOP + 1.0, '512 columns: one per feature', color=INNER, size=10.5)
label(fx - 1.0, TOP - fh / 2 - 2, '800 rows: one per photo', color=OUTER, size=10.5, rotation=90)
label(fx + INNER_LEN / 2, TOP - fh - 1.1, 'features', size=13, weight='bold')

label(64.6, TOP - 2 * CELL, '@', size=16)

# W.T: 512 rows x 4 columns
tx = 66.3
rect(tx, TOP - INNER_LEN, 4 * CELL, INNER_LEN)
rect(tx, TOP - INNER_LEN, CELL, INNER_LEN, HILITE, HILITE_EDGE, z=2)
for k in range(1, 4):
    ax.plot([tx + k * CELL] * 2, [TOP - INNER_LEN, TOP], color=EDGE, lw=0.6)
for k, name in enumerate(BREEDS):
    ax.text(tx + (k + 0.5) * CELL, TOP + 0.4, name, rotation=60, fontsize=9.5, ha='left', va='bottom',
            color=INK, weight='bold' if k == 0 else 'normal')
label(tx + 2 * CELL, TOP - INNER_LEN - 1.1, 'W.T', size=13, weight='bold')
label(tx - 0.8, TOP - INNER_LEN / 2 - 2, '512 rows', color=INNER, size=10.5, rotation=90)
label(tx + 2 * CELL, TOP - INNER_LEN - 2.6, '4 columns', color=OUTER, size=10.5)

label(73.2, TOP - 2 * CELL, '=', size=16)

# result: 800 rows x 4 columns
ox = 74.6
rect(ox, TOP - fh, 4 * CELL, fh)
rect(ox, TOP - CELL, CELL, CELL, HILITE_DARK, HILITE_EDGE, z=2)
for k in range(1, 4):
    ax.plot([ox + k * CELL] * 2, [TOP - fh, TOP], color=EDGE, lw=0.6)
    ax.plot([ox, ox + 4 * CELL], [TOP - k * CELL] * 2, color=EDGE, lw=0.6)
for k, name in enumerate(BREEDS):
    ax.text(ox + (k + 0.5) * CELL, TOP + 0.4, name, rotation=60, fontsize=9.5, ha='left', va='bottom',
            color=INK, weight='bold' if k == 0 else 'normal')
label(ox + 2 * CELL, TOP - fh - 1.1, 'result', size=11.5, weight='bold')
label(ox + 4 * CELL + 1.1, TOP - fh / 2, '800 rows, 4 columns', color=OUTER, size=10.5, rotation=90)
label(ox + 4 * CELL + 0.6, TOP - 0.5 * CELL, "← photo 0's\n    Birman score", size=9.5, ha='left')

label(fx + INNER_LEN / 2, 17,
      "each cell of the result\ncombines one row\nof features with one\ncolumn of W.T",
      size=10, color=MUTED)

spans = colored_line(64, 3.0, [('(', INK), ('800', OUTER), (', ', INK), ('512', INNER), (')  @  (', INK),
                               ('512', INNER), (', ', INK), ('4', OUTER), (')  →  (', INK), ('800', OUTER),
                               (', ', INK), ('4', OUTER), (')', INK)])
match_bracket(spans[3], spans[5], 1.4, 'inner sizes match', INNER)

# the failing order
colored_line(64, -3.2, [('features @ W:  (800, ', INK), ('512', BAD), (')  @  (', INK),
                        ('4', BAD), (', 512)  →  ', INK), ('error: 512 and 4 differ', BAD)], size=12)
legend(64, -6.4)

fig.savefig(OUT_ALL, dpi=150, bbox_inches='tight', facecolor='white')
print('wrote', OUT_ALL)
