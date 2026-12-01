"""zero_zone: the forbidden Zero Zone (saved set; metadata in zero_zone.json). Built for "Level Zero" (2026-12-01).

A dead, colour-drained old server area: cracked grey flagstone floor (x -30..30, y -30..24), cold fog, dead trees,
broken grey walls. Entrance gate at y 14 (posts at x -5 / 5, "ZERO ZONE - KEEP OUT" board, chains); players
walk in toward -y. Inside: the statue spot at (0, -12) (plan prop "zero_statue"), broken spawn pads are plan props
("spawn_cracked"). Look "zero" (grey-blue haze); one cold key from above and a soft white glow at the statue.
"""
import math
import random

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat


def build(rng, lk):
    import bpy
    rng = random.Random(1402)
    X0, X1, Y0, Y1 = -30.0, 30.0, -30.0, 24.0
    g = Batch("zz_ground")
    g.box(((X0 + X1) / 2, (Y0 + Y1) / 2, -1.0), (X1 - X0, Y1 - Y0, 2.0), mat("zz_side", "#374151", 0.9))
    g.build()
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=((X0 + X1) / 2, (Y0 + Y1) / 2, 0.001))
    fl = bpy.context.active_object
    fl.scale = (X1 - X0, Y1 - Y0, 1)
    fl.data.materials.append(K.checker_mat("zz_floor", "#6b7280", "#5b616c", 3.0, rough=0.9))
    cr = Batch("zz_cracks")
    dk = mat("zz_crack", "#272b33", 0.9)
    for _ in range(70):
        x, y = rng.uniform(-28, 28), rng.uniform(-28, 22)
        cr.box((x, y, 0.012), (rng.uniform(1.5, 5), 0.12, 0.01), dk, yaw=rng.uniform(0, 180))
    for _ in range(26):                                    # rubble
        x, y = rng.uniform(-28, 28), rng.uniform(-28, 10)
        if abs(x) < 9 and -20 < y < 6:
            continue
        s = rng.uniform(0.5, 1.6)
        cr.box((x, y, s / 3), (s, s * 0.8, s * 0.6), mat("zz_rub", "#4b5563", 0.9), yaw=rng.uniform(0, 90))
    cr.build()

    # gate
    gt = Batch("zz_gate")
    post = mat("zz_post", "#1f2937", 0.7)
    gt.box((-5.5, 14.0, 4.5), (1.4, 1.4, 9.0), post)
    gt.box((5.5, 14.0, 4.5), (1.4, 1.4, 9.0), post)
    gt.box((0.0, 14.0, 9.6), (13.0, 1.2, 2.4), mat("zz_board", "#111827", 0.5))
    gt.box((0.0, 14.62, 9.6), (12.4, 0.05, 2.0), emit_mat("zz_board_rim", "#ef4444", 0.6))
    for z in (2.0, 3.4):
        gt.box((-2.7, 14.0, z), (5.0, 0.15, 0.15), mat("zz_chain", "#9ca3af", 0.3), yaw=0)
    S.occluder(gt.build())
    S.occluder([K.text("ZERO ZONE - KEEP OUT", (0.0, 14.7, 9.6), 0.75, "#ffffff", emit=1.5)])

    # broken walls around
    wl = Batch("zz_walls")
    wm = mat("zz_wall", "#4b5563", 0.9)
    for (x, y, w, h, yaw) in ((-14, 14, 14, 5, 0), (14, 14, 14, 3.5, 0), (-24, -4, 30, 6, 90), (24, -6, 30, 4, 90),
                              (-8, -27, 20, 7, 0), (12, -27, 14, 3, 0)):
        wl.box((x, y, h / 2), (w, 1.2, h), wm, yaw=yaw)
        for k in range(4):
            wl.box((x + rng.uniform(-w / 2, w / 2) * (0 if yaw else 1), y + rng.uniform(-w / 2, w / 2) * (1 if yaw else 0),
                    h + 0.5), (1.2, 1.2, 1.0), wm, yaw=yaw)
    wl.build()

    # dead trees
    tb = Batch("zz_trees")
    bark = mat("zz_bark", "#3f3f46", 0.9)
    for (x, y) in ((-17, 6), (16, 4), (-19, -16), (18, -18), (-12, -22)):
        tb.box((x, y, 2.5), (0.7, 0.7, 5.0), bark)
        tb.box((x + 0.9, y, 4.2), (2.0, 0.4, 0.4), bark, yaw=0)
        tb.box((x - 0.7, y, 5.0), (1.6, 0.4, 0.4), bark, yaw=40)
    tb.build()

    K.area_light((0.0, 6.0, 22.0), (34.0, 28.0), 1300.0, "#dbe4f5", shadow=False, square=True)
    S.point((0.0, -9.0, 9.0), "#f8fafc", 900.0, 3.0)                   # cold glow from the statue's zero
