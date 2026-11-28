"""Draw the CNN shape-flow figure used in 22_0_2 Section 1.

Run from the repo root with the local venv:
    venv/bin/python tools/make_cnn_shapes_figure.py

The shapes are computed by building the notebook's make_cnn() network and passing
one 28 x 28 image through it, so they match the notebook's printed table.
Colors match the other tools/make_*_figure.py scripts.
"""
import matplotlib.pyplot as plt
import torch
from matplotlib.patches import FancyArrowPatch, Rectangle
from torch import nn

OUT = '22_images/22_0_Convolution_and_CNNs/figures/22_0_2_cnn_shapes.png'
INK, MUTED = '#222222', '#666666'
BLUE, BLUE_FACE = '#2f5d8a', '#dde6f0'
ORANGE, ORANGE_FACE = '#c0621a', '#fde3c8'
GRAY_FACE = '#f2f2f2'


def block(c_in, c_out):
    return [nn.Conv2d(c_in, c_out, kernel_size=3, padding=1), nn.ReLU(), nn.MaxPool2d(2)]


cnn = nn.Sequential(*block(1, 32), *block(32, 64), nn.Flatten(),
                    nn.Linear(64 * 7 * 7, 128), nn.ReLU(), nn.Dropout(0.3), nn.Linear(128, 10))
x = torch.zeros(1, 1, 28, 28)
shapes = [tuple(x.shape[1:])]
for layer in cnn:
    x = layer(x)
    shapes.append(tuple(x.shape[1:]))
# input, conv, relu, pool, conv, relu, pool, flatten, linear, relu, dropout, linear
assert shapes[0] == (1, 28, 28) and shapes[1] == (32, 28, 28) and shapes[3] == (32, 14, 14)
assert shapes[4] == (64, 14, 14) and shapes[6] == (64, 7, 7) and shapes[7] == (3136,)
assert shapes[8] == (128,) and shapes[11] == (10,)

fig, ax = plt.subplots(figsize=(20, 5.6))
ax.set_xlim(-1, 133)
ax.set_ylim(-8, 22)
ax.set_aspect('equal')
ax.axis('off')
SCALE = 0.55          # drawn size of one pixel
BASE = 0              # all stacks sit on this line


def stack(x0, channels, side, face, edge, sheets):
    """A stack of feature maps: `sheets` offset squares standing for `channels` maps of side x side."""
    s = side * SCALE
    dx, dy = 0.55, 0.45
    for k in reversed(range(sheets)):
        ax.add_patch(Rectangle((x0 + k * dx, BASE + k * dy), s, s, fc=face, ec=edge, lw=1.1))
    right = x0 + (sheets - 1) * dx + s
    top = BASE + (sheets - 1) * dy + s
    return right, top


def caption(xc, lines, top, color=INK):
    ax.text(xc, -1.2, lines[0], ha='center', va='top', fontsize=11.5, weight='bold', color=color)
    if len(lines) > 1:
        ax.text(xc, -3.0, lines[1], ha='center', va='top', fontsize=10, color=MUTED, linespacing=1.4)


def arrow(x0, x1, label, color, y=7):
    ax.add_patch(FancyArrowPatch((x0 + 0.4, y), (x1 - 0.4, y), arrowstyle='-|>', mutation_scale=15, lw=1.5,
                                 color=color))
    ax.text((x0 + x1) / 2, y + 1.0, label, ha='center', va='bottom', fontsize=9.5, color=color,
            linespacing=1.3)


# input
r, t = stack(0, 1, 28, GRAY_FACE, '#666666', 1)
caption(r / 2, ['1 × 28 × 28', 'the image:\n1 channel'], t)
x = r
# block 1: conv
arrow(x, x + 9, 'Conv2d\n3 × 3, pad 1\n+ ReLU', BLUE)
x0 = x + 9
r, t = stack(x0, 32, 28, BLUE_FACE, BLUE, 8)
caption((x0 + r) / 2, ['32 × 28 × 28', '32 feature maps,\nsame size'], t)
x = r
# pool
arrow(x, x + 8, 'MaxPool2d\n(2)', ORANGE)
x0 = x + 8
r, t = stack(x0, 32, 14, ORANGE_FACE, ORANGE, 8)
caption((x0 + r) / 2, ['32 × 14 × 14', 'half as wide\nand half as tall'], t)
x = r
# block 2: conv
arrow(x, x + 9, 'Conv2d\n3 × 3, pad 1\n+ ReLU', BLUE)
x0 = x + 9
r, t = stack(x0, 64, 14, BLUE_FACE, BLUE, 14)
caption((x0 + r) / 2, ['64 × 14 × 14', 'more channels,\nsame size'], t)
x = r
# pool
arrow(x, x + 8, 'MaxPool2d\n(2)', ORANGE)
x0 = x + 8
r, t = stack(x0, 64, 7, ORANGE_FACE, ORANGE, 14)
caption((x0 + r) / 2, ['64 × 7 × 7', 'half the size\nagain'], t)
x = r
# flatten
arrow(x, x + 7, 'Flatten', INK)
x0 = x + 7
ax.add_patch(Rectangle((x0, BASE), 1.3, 20, fc=GRAY_FACE, ec='#666666', lw=1.1))
caption(x0 + 0.65, ['3,136', 'one row:\n64 × 7 × 7'], 20)
x = x0 + 1.3
# linear 128
arrow(x, x + 8.5, 'Linear\n+ ReLU\n+ Dropout', INK)
x0 = x + 8.5
ax.add_patch(Rectangle((x0, BASE), 1.3, 8.5, fc=GRAY_FACE, ec='#666666', lw=1.1))
caption(x0 + 0.65, ['128', 'hidden\nneurons'], 8.5)
x = x0 + 1.3
# linear 10
arrow(x, x + 7, 'Linear', INK, y=1.5)
x0 = x + 7
ax.add_patch(Rectangle((x0, BASE), 1.3, 3, fc=GRAY_FACE, ec='#666666', lw=1.1))
caption(x0 + 0.65, ['10', 'scores,\none per class'], 1.2)

fig.savefig(OUT, dpi=150, bbox_inches='tight', facecolor='white')
print('wrote', OUT)
