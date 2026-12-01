"""lava_obby: the Forbidden Obby (saved set; metadata in lava_obby.json). Built for "1 HP" (2026-12-01).

A wooden plank bridge along x (y -1, deck top z 0) from a stone start platform (x -30..-18, with the "FORBIDDEN
OBBY" sign) to a DEAD END at x 5 (the planks past it have fallen; loose planks are props "plank" on paths).
Boiling glowing lava far below (z -16) with bubbles; floating coloured obby blocks around; dark red sky.
Lava light from below (warm), a cool rim from above, so faces still read on a phone.
"""
import math
import random

import proplib
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat

BRIDGE_Y = -1.0
END_X = 5.0


def build(rng, lk):
    import bpy
    rng = random.Random(1302)
    # lava sea
    lava = Batch("lv_lava")
    lava.box((0.0, -10.0, -16.5), (400.0, 300.0, 1.0), emit_mat("lv_lava", "#e8461a", 1.4))
    hot = emit_mat("lv_hot", "#ffb020", 3.0)
    for _ in range(140):                                  # bright crust streaks and bubbles
        x, y = rng.uniform(-80, 80), rng.uniform(-80, 14)
        if rng.random() < 0.6:
            lava.box((x, y, -15.95), (rng.uniform(2, 7), rng.uniform(0.5, 1.5), 0.12), hot, yaw=rng.uniform(0, 180))
        else:
            r = rng.uniform(0.4, 1.2)
            lava.cone((x, y, -16.0), r, r * 0.6, r * 0.8, hot, sides=8)
    lava.build(shadows=False)
    dark = Batch("lv_crust")
    for _ in range(60):
        x, y = rng.uniform(-80, 80), rng.uniform(-80, 14)
        dark.box((x, y, -15.9), (rng.uniform(3, 9), rng.uniform(2, 6), 0.2), mat("lv_crust", "#3f1d0b", 0.9),
                 yaw=rng.uniform(0, 180))
    dark.build()

    # start platform + sign
    st = Batch("lv_start")
    st.box((-24.0, BRIDGE_Y, -2.0), (12.0, 10.0, 4.0), mat("lv_stone", "#57534e", 0.85))
    st.box((-24.0, BRIDGE_Y, -0.05), (12.0, 10.0, 0.1), mat("lv_stone_top", "#78716c", 0.8))
    st.box((-24.0, BRIDGE_Y - 4.6, 4.0), (0.5, 0.5, 8.0), mat("lv_post", "#292524", 0.6))
    st.box((-24.0, BRIDGE_Y - 4.6, 7.5), (9.0, 0.3, 2.0), mat("lv_signboard", "#111827", 0.5))
    st.build()
    K.text("FORBIDDEN OBBY", (-24.0, BRIDGE_Y - 4.4, 7.5), 0.75, "#f97316", emit=2.5)

    # the bridge: planks with gaps and rope rails, ending at a dead end
    br = Batch("lv_bridge")
    wood, dkw = mat("lv_plank", "#a16207", 0.7), mat("lv_plank_d", "#713f12", 0.7)
    x = -18.0
    i = 0
    while x < END_X:
        if not (i in (4, 9) and rng.random() < 1.0):       # a couple of missing planks on the way
            br.box((x + 1.0, BRIDGE_Y, -0.2), (1.9, 4.2, 0.4), wood if i % 2 else dkw, yaw=rng.uniform(-3, 3))
        x += 2.1
        i += 1
    for side in (-1, 1):
        br.box(((-18.0 + END_X) / 2, BRIDGE_Y + side * 2.3, 1.6), (END_X + 18.0, 0.12, 0.12),
               mat("lv_rope", "#d6b98c", 0.8))
        for px in range(-18, int(END_X) + 1, 4):
            br.box((px, BRIDGE_Y + side * 2.3, 0.8), (0.25, 0.25, 1.6), dkw)
    br.box((END_X + 0.4, BRIDGE_Y + 1.2, -0.35), (0.8, 0.6, 0.5), dkw, yaw=25)          # broken stubs
    br.box((END_X + 0.3, BRIDGE_Y - 1.4, -0.4), (0.7, 0.5, 0.5), dkw, yaw=-20)
    br.build()
    far = Batch("lv_far")                                  # the far side, out of reach
    far.box((30.0, BRIDGE_Y, -2.0), (12.0, 10.0, 4.0), mat("lv_stone", "#57534e", 0.85))
    far.build()

    # floating obby blocks
    cols = ["#ef4444", "#3b82f6", "#22c55e", "#eab308", "#a855f7"]
    fb = Batch("lv_blocks")
    for _ in range(26):
        x, y, z = rng.uniform(-45, 45), rng.uniform(-45, -8), rng.uniform(-8, 14)
        s = rng.uniform(2.0, 4.5)
        fb.box((x, y, z), (s, s, s * 0.4), mat("lv_blk%d" % rng.randint(0, 4), rng.choice(cols), 0.4))
    fb.build()

    # light: lava from below, cool rim from above, a soft front fill
    K.area_light((0.0, 2.0, -12.0), (60.0, 40.0), 3500.0, "#ff7a2e", shadow=False, square=True)
    K.area_light((-6.0, -14.0, 22.0), (20.0, 20.0), 2500.0, "#8fb4ff", shadow=True,
                 rot=(math.radians(-35), 0.0, 0.0), square=True)
    S.point((-4.0, 10.0, 6.0), "#ffd7b0", 1500.0, 2.0)
    S.point((4.0, BRIDGE_Y + 1.0, -4.0), "#ff6a00", 800.0, 2.0)
