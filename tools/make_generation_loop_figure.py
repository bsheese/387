"""Draw the generation loop figure used in 23_3_1 Section 3 (greedy decoding).

Run from the repo root with the local venv:
    venv/bin/python tools/make_generation_loop_figure.py

The tokens and probabilities are read from the notebook's saved Section 1 output
(23_3_1 keeps its outputs), so the figure matches what students see.
Colors match the other tools/make_*_figure.py scripts.
"""
import json
import re

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Rectangle

NB = '23_language/23_3_Generation_and_Limits/23_3_1_Text_Generation.ipynb'
OUT = '23_language/23_3_Generation_and_Limits/figures/23_3_1_generation_loop.png'
INK, MUTED = '#222222', '#666666'
BLUE, BLUE_FACE = '#2f5d8a', '#dde6f0'
ORANGE, ORANGE_FACE = '#c0621a', '#fde3c8'
GOLD, GOLD_FACE = '#b08a1e', '#f7e3a1'

# ---- read the saved Section 1 output ----
nb = json.load(open(NB))
out = next(''.join(o.get('text', '')) for c in nb['cells'] if c['cell_type'] == 'code'
           and "prompt = 'The best thing about a beagle is'" in ''.join(c['source'])
           for o in c['outputs'] if 'most likely next tokens' in ''.join(o.get('text', '')))
tokens = eval(re.search(r"tokens: (\[.*\])", out).group(1))
top = re.findall(r"^\s+'(.*?)'\s+([0-9.]+)$", out, flags=re.M)
assert tokens == ['The', 'Ġbest', 'Ġthing', 'Ġabout', 'Ġa', 'Ġbe', 'agle', 'Ġis']
assert top[0] == (' that', '0.455') and top[1] == (' it', '0.116') and top[2] == (' the', '0.068')
shown = tokens          # as the notebook prints them; Ġ marks a token that starts with a space

fig, ax = plt.subplots(figsize=(16, 8.4))
ax.set_xlim(-9, 110)
ax.set_ylim(-1.5, 45)
ax.axis('off')
LABEL_X = 59


def token_row(x0, y, toks, new=None):
    x = x0
    for t in toks + ([new] if new else []):
        w = 1.2 * len(t) + 1.6
        is_new = new is not None and t is new
        ax.add_patch(Rectangle((x, y), w, 3, fc=GOLD_FACE if is_new else 'white', ec=GOLD if is_new else '#888888',
                               lw=2.2 if is_new else 1))
        ax.text(x + w / 2, y + 1.5, t, ha='center', va='center', fontsize=11, family='monospace',
                weight='bold' if is_new else 'normal', color=INK)
        x += w + 0.4
    return x


def step(y, text, color=INK, note=None):
    ax.text(LABEL_X, y, text, fontsize=12, weight='bold', color=color, va='center')
    if note:
        ax.text(LABEL_X, y - 1.6, note, fontsize=10.5, color=INK, va='top', linespacing=1.5)


def down(x, y0, y1):
    ax.add_patch(FancyArrowPatch((x, y0), (x, y1), arrowstyle='-|>', mutation_scale=16, lw=1.6, color=INK))


MID = 22
# 1. the text so far
end1 = token_row(0, 39.5, shown)
step(41, '1. The text so far', note='the prompt, 8 tokens')
down(MID, 39.2, 34.8)

# 2. GPT-2
ax.add_patch(FancyBboxPatch((MID - 9, 29.6), 18, 4.6, boxstyle='round,pad=0.3,rounding_size=1',
                            fc=BLUE_FACE, ec=BLUE, lw=1.6))
ax.text(MID, 31.9, 'GPT-2', ha='center', va='center', fontsize=13, weight='bold', color=INK)
step(31.9, '2. Run the whole text through the model')
down(MID, 29.2, 25.2)

# 3. probabilities
BX, SCALE = 9, 52
for k, (tok, p) in enumerate(top[:5]):
    y = 23.3 - k * 2.5
    p = float(p)
    pick = k == 0
    ax.text(BX - 0.5, y, repr(tok), ha='right', va='center', fontsize=10.5, family='monospace', color=INK,
            weight='bold' if pick else 'normal')
    ax.add_patch(Rectangle((BX, y - 0.85), p * SCALE, 1.7, fc=GOLD_FACE if pick else ORANGE_FACE,
                           ec=GOLD if pick else ORANGE, lw=1.8 if pick else 1))
    ax.text(BX + p * SCALE + 0.5, y, f'{p:.3f}', va='center', fontsize=10.5, color=INK,
            weight='bold' if pick else 'normal')
ax.text(BX - 3.5, 23.3 - 5 * 2.5 + 0.3, '⋮', ha='center', va='center', fontsize=13, color=MUTED)
ax.text(BX, 23.3 - 5 * 2.5 + 0.1, '50,252 more tokens share the rest', va='center', fontsize=10, color=MUTED)
step(23.3, '3. A probability for every token that could come next',
     note='the model\'s last row of scores, through softmax:\n50,257 probabilities that add up to 1')

# 4. pick one
step(13.3, '4. Pick one token',
     note="Greedy decoding always takes the most likely: ' that' (0.455).\n"
          'Sampling, in Section 4, picks at random using the probabilities.')
down(MID, 9.2, 5.2)

# 5. add it and repeat
end2 = token_row(3.5, 1.6, shown[-3:], new='Ġthat')
ax.text(2.9, 3.1, '…', ha='right', va='center', fontsize=13, color=INK)
step(3.1, '5. Add it to the end of the text, now 9 tokens,', color=GOLD)
ax.text(LABEL_X, 1.0, 'and go back to step 2', fontsize=12, weight='bold', color=GOLD, va='center')

# the loop
ax.add_patch(FancyArrowPatch((1.0, 1.8), (MID - 9.6, 31.9), connectionstyle='arc3,rad=-0.45',
                             arrowstyle='-|>', mutation_scale=18, lw=2.2, color=GOLD))
ax.text(-8.6, 35.3, 'repeat (40 times\nin the loop below)', ha='left', va='center', fontsize=10.5, color=GOLD,
        weight='bold')

fig.savefig(OUT, dpi=150, bbox_inches='tight', facecolor='white')
print('wrote', OUT)
