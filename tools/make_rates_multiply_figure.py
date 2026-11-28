"""Draw the forward/backward pass figure used in 20_0_1 Section 3 ("Rates multiply").

Run from the repo root with the local venv:
    venv/bin/python tools/make_rates_multiply_figure.py

The numbers are the notebook's example: a = 2, b = 1, x = 3, u = a*x + b = 7,
z = u**2 = 49. The slopes are computed here with autograd and asserted, so the
figure can't drift from what the notebook prints.
Colors match tools/make_pets_pipeline_figure.py.
"""
import matplotlib.pyplot as plt
import torch
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

OUT = '20_how_networks_learn/20_0_PyTorch_Basics/figures/20_0_1_rates_multiply.png'

# ---- the numbers ----
a = torch.tensor(2.0, requires_grad=True)
b = torch.tensor(1.0, requires_grad=True)
x = 3.0
u = a * x + b
u.retain_grad()
z = u ** 2
z.backward()
assert (u.item(), z.item()) == (7.0, 49.0)
assert (u.grad.item(), a.grad.item(), b.grad.item()) == (14.0, 42.0, 14.0)

INK, MUTED = '#222222', '#666666'
FWD, FWD_FACE = '#2f5d8a', '#dde6f0'
BWD, BWD_FACE = '#c0621a', '#fde3c8'
NODE_FACE, NODE_EDGE = '#f2f2f2', '#666666'

fig, ax = plt.subplots(figsize=(15, 8.2))
ax.set_xlim(-2, 100)
ax.set_ylim(-3, 56)
ax.axis('off')


def box(cx, cy, w, h, text, face, edge, size=11.5, weight='normal', color=INK):
    ax.add_patch(FancyBboxPatch((cx - w / 2, cy - h / 2), w, h, boxstyle='round,pad=0.3,rounding_size=1',
                                fc=face, ec=edge, lw=1.5))
    ax.text(cx, cy, text, ha='center', va='center', fontsize=size, weight=weight, color=color,
            linespacing=1.45)


def arrow(p0, p1, color, label=None, label_xy=None, rad=0.0, size=10.5):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle='-|>', mutation_scale=17, lw=1.7, color=color,
                                 connectionstyle=f'arc3,rad={rad}', shrinkA=2, shrinkB=2))
    if label:
        ax.text(*label_xy, label, ha='center', va='center', fontsize=size, color=color, weight='bold')


# x positions shared by both rows
X_IN, X_S1, X_U, X_S2, X_Z = 8, 30, 50, 68, 87

# ================= forward pass =================
ax.text(-1, 54, 'Forward pass: compute each value, left to right', fontsize=13.5, weight='bold',
        color=FWD, va='center')
FY = 41
box(X_IN, FY + 7, 9, 3.6, 'a = 2', NODE_FACE, NODE_EDGE, weight='bold')
box(X_IN, FY, 9, 3.6, 'b = 1', NODE_FACE, NODE_EDGE, weight='bold')
box(X_IN, FY - 7, 9, 3.6, 'x = 3', 'white', '#aaaaaa', color=MUTED)
ax.text(X_IN, FY - 10.2, 'an input, not a weight', ha='center', fontsize=9.5, color=MUTED)
box(X_S1, FY, 15, 7, 'step 1\nu = a · x + b', FWD_FACE, FWD)
box(X_U, FY, 9, 3.6, 'u = 7', NODE_FACE, NODE_EDGE, weight='bold')
box(X_S2, FY, 12, 7, 'step 2\nz = u²', FWD_FACE, FWD)
box(X_Z, FY, 10, 3.6, 'z = 49', NODE_FACE, NODE_EDGE, weight='bold')

arrow((X_IN + 4.8, FY + 7), (X_S1 - 7.8, FY + 2), FWD)
arrow((X_IN + 4.8, FY), (X_S1 - 7.8, FY), FWD)
arrow((X_IN + 4.8, FY - 7), (X_S1 - 7.8, FY - 2), '#aaaaaa')
arrow((X_S1 + 7.8, FY), (X_U - 4.8, FY), FWD, '2 · 3 + 1', (41.2, FY + 2.6))
arrow((X_U + 4.8, FY), (X_S2 - 6.3, FY), FWD)
arrow((X_S2 + 6.3, FY), (X_Z - 5.3, FY), FWD, '7²', (X_S2 + 10, FY + 2.2))

ax.plot([-1, 99], [26.5, 26.5], color='#dddddd', lw=1)

# ================= backward pass =================
ax.text(-1, 23.5, 'Backward pass: multiply the slopes, right to left', fontsize=13.5, weight='bold',
        color=BWD, va='center')
ax.text(-1, 20.5, 'Each orange number is how many times as much z moves as that value, for a small nudge.',
        fontsize=10.5, color=MUTED, va='center')
BY = 10
box(X_Z, BY, 10, 3.6, 'z: start here', NODE_FACE, NODE_EDGE)
box(X_S2, BY, 15, 7, "step 2's slope\nz moves 14× as\nmuch as u", BWD_FACE, BWD, size=10.5)
box(X_U, BY, 11, 3.6, 'u: 14', NODE_FACE, BWD, weight='bold')
box(X_S1, BY, 18.5, 8.4, "step 1's slopes\nu moves 3× as much as a\nand 1× as much as b",
    BWD_FACE, BWD, size=10.5)
box(X_IN, BY + 7, 13, 3.6, 'a: 14 × 3 = 42', NODE_FACE, BWD, weight='bold')
box(X_IN, BY - 1, 13, 3.6, 'b: 14 × 1 = 14', NODE_FACE, BWD, weight='bold')

arrow((X_Z - 5.3, BY), (X_S2 + 7.8, BY), BWD)
arrow((X_S2 - 7.8, BY), (X_U + 5.8, BY), BWD, '× 14', (58, BY + 3.2))
arrow((X_U - 5.8, BY), (X_S1 + 9.6, BY), BWD)
arrow((X_S1 - 9.6, BY + 2), (X_IN + 6.8, BY + 7), BWD, '× 3', (X_S1 - 13, BY + 6.6))
arrow((X_S1 - 9.6, BY - 1), (X_IN + 6.8, BY - 1), BWD, '× 1', (X_S1 - 13, BY + 0.6))

ax.annotate('the 14 is worked out once\nand used for both a and b', xy=(X_U, BY - 2), xytext=(X_U, BY - 9),
            ha='center', va='center', fontsize=10.5, color=BWD,
            arrowprops=dict(arrowstyle='-|>', color=BWD, lw=1.3))

fig.savefig(OUT, dpi=150, bbox_inches='tight', facecolor='white')
print('wrote', OUT)
