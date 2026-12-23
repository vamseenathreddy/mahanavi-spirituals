"""What every Instagram and Facebook video follows (owner, 2026-12-23).

1. No words under their buttons. On a 1080 x 1920 card: above TOP are their header and
   the part the 4:5 feed crop cuts, below BOTTOM the name and caption, and from
   BUTTONS_TOP down the buttons run along the right side.
2. Ask viewers to follow, nothing else, on the card and in the caption. Meta calls asking
   for likes, shares or comments "engagement bait", which cannot earn. "Subscribe and
   bell" is YouTube's.
"""
from __future__ import annotations

LEFT, TOP, RIGHT, BOTTOM = 34, 285, 1046, 1500
BUTTONS_LEFT, BUTTONS_TOP = 950, 900
SOLID = 200  # letters; panels and soft shadows are fainter
ASK = "మరిన్ని వీడియోల కోసం ఫాలో అవ్వండి"  # "follow for more videos"


def covered(words) -> list[str]:
    """What a layer holding the words (a 1080 x 1920 image) would lose on Instagram or Facebook; [] is safe."""
    import numpy as np

    alpha = np.asarray(words.convert("RGBA"))[..., 3]
    if alpha.shape != (1920, 1080):
        return [f"the words layer is {alpha.shape[1]}x{alpha.shape[0]}, not 1080x1920"]
    ys, xs = np.nonzero(alpha >= SOLID)
    if not len(ys):
        return []
    bad = []
    if ys.min() < TOP:
        bad.append(f"words start at y={ys.min()}, under the header or feed crop (keep below {TOP})")
    if ys.max() > BOTTOM:
        bad.append(f"words reach y={ys.max()}, under the name and caption (keep above {BOTTOM})")
    if xs.min() < LEFT or xs.max() > RIGHT:
        bad.append("words touch the sides, which tall phones cut")
    low = ys > BUTTONS_TOP
    if low.any() and xs[low].max() > BUTTONS_LEFT:
        bad.append(f"words reach x={xs[low].max()} under the buttons (keep left of {BUTTONS_LEFT})")
    return bad
