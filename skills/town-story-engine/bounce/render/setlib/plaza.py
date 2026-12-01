"""plaza: a bright Roblox city server spawn (saved set; metadata in plaza.json). Built for "Level Zero" (2026-12-01).

Green baseplate (x -34..34, y -30..20) with a grey stone plaza. Centre (0, 0): the SPAWN pad. Back row (y -22):
blocky coloured buildings with windows. Right side (x 23, y 0): the red-brick BANK block whose front face is at
y 4 (beat 1 puts a "brick_wall" prop there and bursts it). Left back (x -16, y -12): "SHOP" stall. Right back
(x 14, y -15): the "ARENA" gate. Left front (x -18, y 8): sandy TRAINING yard (dummies are plan props). A street
runs along y 12 toward the far "ZERO ZONE ->" signpost at (-28, 12). Day look.
"""
import math
import random

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat


def build(rng, lk):
    import bpy
    rng = random.Random(1401)
    X0, X1, Y0, Y1 = -34.0, 34.0, -30.0, 20.0
    g = Batch("pz_ground")
    g.box(((X0 + X1) / 2, (Y0 + Y1) / 2, -1.0), (X1 - X0, Y1 - Y0, 2.0), mat("pz_side", "#4d7c0f", 0.8))
    g.build()
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=((X0 + X1) / 2, (Y0 + Y1) / 2, 0.001))
    gr = bpy.context.active_object
    gr.scale = (X1 - X0, Y1 - Y0, 1)
    gr.data.materials.append(S.grass_mat("pz_grass"))
    pl = Batch("pz_plaza")
    pl.box((0.0, -4.0, 0.02), (44.0, 30.0, 0.04), mat("pz_stone", "#c7c2b8", 0.7))
    pl.box((0.0, 12.0, 0.03), (68.0, 5.0, 0.06), mat("pz_road", "#6b7280", 0.8))
    for x in range(-32, 33, 6):
        pl.box((x, 12.0, 0.07), (2.5, 0.3, 0.02), mat("pz_line", "#f8fafc", 0.6))
    pl.build()
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(-18.0, 6.0, 0.05))
    sd = bpy.context.active_object
    sd.scale = (12.0, 8.0, 1)
    sd.data.materials.append(mat("pz_sand", "#e7c98f", 0.9))

    # spawn pad
    sp = Batch("pz_spawn")
    sp.box((0.0, 0.0, 0.15), (7.0, 7.0, 0.3), mat("pz_spawn", "#334155", 0.4))
    sp.box((0.0, 0.0, 0.2), (6.2, 6.2, 0.3), mat("pz_spawn_in", "#94a3b8", 0.35))
    sp.cone((0.0, 0.0, 0.36), 2.0, 2.0, 0.04, emit_mat("pz_spawn_logo", "#f1f5f9", 0.8), sides=4, rot=math.pi / 4)
    sp.build()

    # back row of buildings
    cols = ["#3b82f6", "#f59e0b", "#10b981", "#8b5cf6", "#ef4444", "#14b8a6", "#f97316"]
    bb = Batch("pz_buildings")
    win = emit_mat("pz_win", "#bfe3ff", 0.6)
    x = -32.0
    i = 0
    while x < 32.0:
        w, h = rng.uniform(7, 10), rng.uniform(10, 22)
        bb.box((x + w / 2, -24.0, h / 2), (w - 0.6, 8.0, h), mat("pz_b%d" % (i % 7), cols[i % 7], 0.6))
        for wz in range(3, int(h) - 1, 3):
            for wx in (-w / 4, w / 4):
                bb.box((x + w / 2 + wx, -19.95, wz), (1.4, 0.1, 1.6), win)
        x += w
        i += 1
    S.occluder(bb.build())

    # the BANK (red brick block, right side), its front face at y 4
    bk = Batch("pz_bank")
    bk.box((23.0, 0.0, 7.0), (10.0, 8.0, 14.0), mat("pz_brick", "#b91c1c", 0.85))
    bk.box((23.0, 0.0, 14.3), (10.6, 8.6, 0.6), mat("pz_trim", "#f5f5f4", 0.6))
    for wx in (19.5, 26.5):
        for wz in (9.0, 12.0):
            bk.box((wx, 4.03, wz), (1.6, 0.1, 1.8), win)
    S.occluder(bk.build())
    S.occluder([K.text("BANK", (23.0, 4.1, 12.6), 1.2, "#fde047", emit=1.2)])

    # SHOP stall (left back)
    st = Batch("pz_shop")
    wood, blue, white = mat("pz_wood", "#b45309", 0.6), mat("pz_blue", "#2563eb", 0.5), mat("pz_white", "#f8fafc", 0.5)
    st.box((-16.0, -12.0, 1.5), (9.0, 3.0, 3.0), wood)
    for xx in (-20.2, -11.8):
        st.box((xx, -13.0, 3.8), (0.4, 0.4, 7.6), wood)
    for k in range(6):
        st.box((-19.25 + k * 1.5 + 0.375, -11.6, 7.8), (1.5, 3.6, 0.3), blue if k % 2 == 0 else white)
    st.box((-16.0, -13.3, 6.3), (7.0, 0.2, 1.4), mat("pz_board", "#111827", 0.5))
    S.occluder(st.build())
    S.occluder([K.text("LEVEL BOOSTS", (-16.0, -13.1, 6.3), 0.6, "#fde047", emit=1.5)])

    # ARENA gate (right back)
    ar = Batch("pz_arena")
    stone = mat("pz_arena", "#78716c", 0.8)
    ar.box((9.0, -15.0, 5.0), (2.0, 2.0, 10.0), stone)
    ar.box((19.0, -15.0, 5.0), (2.0, 2.0, 10.0), stone)
    ar.box((14.0, -15.0, 10.8), (12.0, 2.2, 2.0), mat("pz_arena_top", "#1f2937", 0.5))
    for xx in (8.0, 20.0):
        ar.cone((xx, -15.0, 10.0), 1.4, 0.0, 2.4, mat("pz_flag", "#dc2626", 0.5), sides=4)
    S.occluder(ar.build())
    S.occluder([K.text("ARENA", (14.0, -13.85, 10.8), 1.1, "#f97316", emit=2.0)])

    # TRAINING yard fence + sign (left front)
    tr = Batch("pz_train")
    for xx in range(-24, -11, 3):
        tr.box((xx, 2.0, 0.6), (0.25, 0.25, 1.2), wood)
    tr.box((-18.0, 2.0, 1.0), (12.0, 0.15, 0.2), wood)
    tr.box((-24.0, 4.0, 2.0), (0.3, 0.3, 4.0), wood)
    tr.box((-24.0, 4.2, 3.8), (4.6, 0.2, 1.2), mat("pz_tboard", "#111827", 0.5))
    tr.build()
    K.text("TRAINING", (-24.0, 4.35, 3.8), 0.55, "#ffffff", emit=1.2)

    # street signpost to the Zero Zone + lamp posts + trees
    zp = Batch("pz_post")
    zp.box((-28.0, 15.5, 2.5), (0.35, 0.35, 5.0), mat("pz_pole", "#374151", 0.5))
    zp.box((-27.0, 15.5, 4.6), (4.0, 0.2, 1.0), mat("pz_zsign", "#111827", 0.5))
    for xx in (-20.0, -6.0, 8.0, 22.0):
        zp.box((xx, 15.0, 3.0), (0.3, 0.3, 6.0), mat("pz_pole", "#374151", 0.5))
        zp.box((xx, 15.0, 6.2), (0.9, 0.9, 0.5), emit_mat("pz_lamp", "#fff7d6", 1.0))
    zp.build()
    K.text("ZERO ZONE", (-27.0, 15.65, 4.6), 0.45, "#e5e7eb", emit=1.0)
    tb = Batch("pz_trees")
    for (xx, yy) in ((-31.0, -8.0), (-30.0, 4.0), (31.0, -10.0), (30.0, 8.0), (-8.0, 18.0), (12.0, 18.5)):
        tb.box((xx, yy, 1.5), (0.8, 0.8, 3.0), mat("pz_trunk", "#78350f", 0.8))
        tb.cone((xx, yy, 2.6), 2.6, 0.0, 4.6, mat("pz_leaf", "#16a34a", 0.7), sides=6)
    tb.build()

    K.area_light((0.0, 8.0, 20.0), (34.0, 24.0), 1500.0, "#fff7ea", shadow=False, square=True)
