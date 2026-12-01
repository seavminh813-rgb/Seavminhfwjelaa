"""lobby: a bright Roblox-style spawn lobby (saved set; metadata in lobby.json). Built for "1 HP" (2026-12-01).

Grey checkered baseplate platform (x -24..24, y -18..12) floating in blue sky. Centre (0, -2): the SPAWN pad
(grey with a light rim and a bright logo disc). Screen-left back (x -13, y -10): the "HEARTS - 99 ROBUX" shop stall
with a red awning and two big hearts. Screen-right back: colourful block towers and an obby start arch with a
"FORBIDDEN OBBY ->" sign (x 13, y -11). Back edge: a "WELCOME!" arch. Day look; open sky (no walls).
"""
import math
import random

import proplib
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat


def _lib(name, x, y, z=0.0, yaw=0.0, scale=1.0):
    r = proplib.build(name)
    r.location = (x, y, z)
    r.rotation_euler = (0, 0, math.radians(yaw))
    r.scale = (scale, scale, scale)
    return r


def build(rng, lk):
    rng = random.Random(1301)
    X0, X1, Y0, Y1 = -24.0, 24.0, -18.0, 12.0
    P = Batch("lb_platform")
    P.box(((X0 + X1) / 2, (Y0 + Y1) / 2, -1.0), (X1 - X0, Y1 - Y0, 2.0), mat("lob_side", "#6b7280", 0.6))
    P.build()
    import bpy
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=((X0 + X1) / 2, (Y0 + Y1) / 2, 0.001))
    fl = bpy.context.active_object
    fl.scale = (X1 - X0, Y1 - Y0, 1)
    fl.data.materials.append(K.checker_mat("lob_floor", "#a3a3a3", "#8f8f8f", 4.0, rough=0.5))

    # spawn pad
    sp = Batch("lob_spawn")
    sp.box((0.0, -2.0, 0.15), (7.0, 7.0, 0.3), mat("lob_spawn", "#4b5563", 0.4))
    sp.box((0.0, -2.0, 0.2), (6.2, 6.2, 0.3), mat("lob_spawn_in", "#9ca3af", 0.35))
    sp.cone((0.0, -2.0, 0.36), 2.0, 2.0, 0.04, emit_mat("lob_spawn_logo", "#e5e7eb", 0.8), sides=4, rot=math.pi / 4)
    sp.build()

    # shop stall (screen-left back)
    st = Batch("lob_stall")
    wood, red, white = mat("lob_wood", "#b45309", 0.6), mat("lob_red", "#dc2626", 0.5), mat("lob_white", "#f8fafc", 0.5)
    st.box((-13.0, -10.0, 1.5), (9.0, 3.0, 3.0), wood)
    for x in (-17.2, -8.8):
        st.box((x, -11.0, 3.8), (0.4, 0.4, 7.6), wood)
    for i in range(6):
        st.box((-16.25 + i * 1.5 + 0.375, -9.6, 7.8), (1.5, 3.6, 0.3), red if i % 2 == 0 else white)
    st.box((-13.0, -11.3, 6.3), (8.0, 0.2, 1.4), mat("lob_board", "#111827", 0.5))
    S.occluder(st.build())
    S.occluder([K.text("HEARTS - 99 ROBUX", (-13.0, -11.1, 6.3), 0.6, "#fde047", emit=1.5)])
    S.occluder([_lib("heart", -14.8, -9.6, 3.0, 0, 0.9), _lib("heart", -11.2, -9.6, 3.0, 0, 0.9)])

    # block towers + obby arch (screen-right back)
    cols = ["#ef4444", "#3b82f6", "#22c55e", "#eab308", "#a855f7", "#f97316"]
    bt = Batch("lob_blocks")
    for i, (x, y) in enumerate(((19.0, -14.0), (21.0, -9.0), (17.0, -16.0), (22.0, -15.5))):
        for k in range(rng.randint(2, 5)):
            bt.box((x, y, 1.0 + 2.0 * k), (2.0, 2.0, 2.0), mat("lob_blk%d" % ((i + k) % 6), cols[(i + k) % 6], 0.4))
    bt.build()
    ar = Batch("lob_arch")
    blk = mat("lob_arch", "#7f1d1d", 0.5)
    ar.box((10.0, -12.0, 4.0), (1.2, 1.2, 8.0), blk)
    ar.box((16.0, -12.0, 4.0), (1.2, 1.2, 8.0), blk)
    ar.box((13.0, -12.0, 8.5), (7.6, 1.2, 1.4), mat("lob_arch_top", "#111827", 0.5))
    ar.box((13.0, -12.0, 0.05), (4.8, 1.2, 0.1), emit_mat("lob_arch_floor", "#f97316", 2.0))
    S.occluder(ar.build())
    S.occluder([K.text("FORBIDDEN OBBY", (13.0, -11.35, 8.5), 0.55, "#f97316", emit=2.0)])

    # welcome arch at the back
    wa = Batch("lob_welcome")
    wa.box((-2.0, -17.0, 5.0), (1.0, 1.0, 10.0), mat("lob_wpost", "#2563eb", 0.4))
    wa.box((6.0, -17.0, 5.0), (1.0, 1.0, 10.0), mat("lob_wpost", "#2563eb", 0.4))
    wa.box((2.0, -17.0, 10.5), (10.0, 1.0, 2.0), mat("lob_wtop", "#1d4ed8", 0.4))
    wa.build()
    K.text("WELCOME!", (2.0, -16.4, 10.5), 1.0, "#ffffff", emit=1.0)

    K.area_light((0.0, 6.0, 18.0), (30.0, 20.0), 1500.0, "#fff7ea", shadow=False, square=True)
    S.point((0.0, 9.0, 7.0), "#ffffff", 200.0, 1.0)
