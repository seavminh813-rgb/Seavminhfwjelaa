"""gym: the school gym (saved set; metadata in gym.json). Built for "Picked Last" (2026-12-01).

Bright maple court with painted lines (centre line x 0, centre circle). Back wall (y -14): "GO TIGERS" banner, a
wall-clock pad at (-2, -13.7, 10.5) (props clock_255 / clock_258 / clock_300, pos z = centre - 1.6), a "PICK DAY:
FRIDAY" poster. Screen-right back corner: climbing wall bars (x 13..17, up to z 12.5) with the red school bell
above them at (15, -13.4, 13.4) (prop school_bell, pos z = centre - 1.0). Screen-left: bleachers (x -17..-5, y -12..-6)
and a stack of blue mats. Basketball hoops on the left and right walls. Ceiling: steel beams, hanging lights and a
ragged LAUNCH HOLE (6 x 6) right above centre court (0, -3), blue sky behind it. Indoor: walls and ceiling are
cutaways, so any angle works; the bleachers are an occluder.
"""
import math
import random

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, _noise_mat

X0, X1, Y0, Y1, H = -20.0, 20.0, -14.0, 10.0, 16.0
HOLE = (0.0, -3.0, 3.0)          # centre x, y and half size of the hole in the roof


def build(rng, lk):
    rng = random.Random(1201)
    try:
        floor = _noise_mat("gy_floor", "#e0b072", "#d3a265", scale=6.0, rough=0.25, bump=0.04)
    except Exception:
        floor = mat("gy_floor", "#e0b072", 0.25)
    plane("gy_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0, floor)
    wallc, low = mat("gy_wall", "#e8edf2", 0.8), mat("gy_low", "#1e3a8a", 0.6)
    trim = mat("gy_trim", "#facc15", 0.5)
    line = mat("gy_line", "#ffffff", 0.4)
    red = mat("gy_red", "#b91c1c", 0.5)
    steel = mat("gy_steel", "#64748b", 0.35)

    # court lines and centre circle (thin raised strips)
    L = Batch("gy_lines")
    L.box((0.0, -2.0, 0.02), (0.25, 22.0, 0.04), line)
    for k in range(36):
        a = 2 * math.pi * k / 36
        L.box((4.0 * math.cos(a), -2.0 + 4.0 * math.sin(a), 0.021), (0.25, 0.75, 0.04), line, yaw=math.degrees(a))
    L.box((0.0, -2.0, 0.022), (2.2, 2.2, 0.04), red)
    for x in (-16.0, 16.0):                                           # three-point keys
        L.box((x, -2.0, 0.02), (0.25, 10.0, 0.04), line)
        L.box((x + (2.0 if x < 0 else -2.0), 3.0, 0.02), (4.0, 0.25, 0.04), line)
        L.box((x + (2.0 if x < 0 else -2.0), -7.0, 0.02), (4.0, 0.25, 0.04), line)
    L.build()

    def wall_group(name, center, size, p, n, extra=None):
        B = Batch(name)
        cx, cy = center
        B.box((cx, cy, 2.0), (size[0], size[1], 4.0), low)
        B.box((cx, cy, 4.0 + (H - 4.0) / 2), (size[0], size[1], H - 4.0), wallc)
        if size[0] > size[1]:
            B.box((cx, cy + (0.3 if p[1] < 0 else -0.3), 4.05), (size[0], 0.12, 0.3), trim)
        else:
            B.box((cx + (0.3 if p[0] < 0 else -0.3), cy, 4.05), (0.12, size[1], 0.3), trim)
        if extra:
            extra(B)
        return cutaway(B.build(), p, n)

    def back(B):
        B.box((-2.0, Y0 + 0.35, 14.3), (16.0, 0.15, 2.0), mat("gy_banner", "#1e3a8a", 0.6))
        B.box((-2.0, Y0 + 0.32, 10.5), (3.8, 0.1, 3.8), mat("gy_clockpad", "#cbd5e1", 0.7))
        B.box((7.0, Y0 + 0.3, 8.0), (4.4, 0.1, 5.0), mat("gy_poster", "#facc15", 0.6))
        B.box((15.0, Y0 + 0.3, 13.4), (2.4, 0.1, 2.4), mat("gy_bellpad", "#cbd5e1", 0.7))
        cols = [mat("gy_pen%d" % i, c, 0.6) for i, c in enumerate(("#dc2626", "#facc15", "#2563eb", "#16a34a"))]
        for i, x in enumerate(range(-18, 12, 2)):                     # pennant flags under the banner
            B.cone((x + 1.0, Y0 + 0.55, 11.2), 0.01, 0.6, 1.4, cols[i % 4], sides=3, rot=math.pi / 2)

    def side(x, facing):
        def f(B):
            B.box((x + facing * 0.35, -3.0, 10.5), (0.15, 6.0, 4.0), mat("gy_board", "#f8fafc", 0.3))
            B.box((x + facing * 0.4, -3.0, 10.0), (0.12, 2.4, 1.8), mat("gy_board_in", "#b91c1c", 0.4))
            B.box((x + facing * 1.4, -3.0, 9.0), (2.0, 0.25, 0.25), steel)
            for (yy, c) in ((-9.5, "#dc2626"), (3.5, "#2563eb")):          # team banners
                B.box((x + facing * 0.32, yy, 9.0), (0.1, 3.6, 5.0), mat("gy_team" + c[1:], c, 0.6))
            for k in range(12):                                        # rim
                a = 2 * math.pi * k / 12
                B.box((x + facing * 2.6 + 0.9 * math.cos(a), -3.0 + 0.9 * math.sin(a), 9.0), (0.15, 0.5, 0.12),
                      mat("gy_rim", "#ea580c", 0.3), yaw=math.degrees(a))
        return f

    wall_group("gy_back", (0.0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), back)
    wall_group("gy_front", (0.0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))
    wall_group("gy_left", (X0 - 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0), side(X0, 1))
    wall_group("gy_right", (X1 + 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0), side(X1, -1))

    ink = "#fefce8"
    cutaway([K.text("GO TIGERS!", (-2.0, Y0 + 0.5, 14.3), 1.2, ink),
             K.text("PICK DAY", (7.0, Y0 + 0.42, 9.2), 0.8, "#1c1917"),
             K.text("FRIDAY", (7.0, Y0 + 0.42, 7.9), 0.8, "#b91c1c"),
             K.text("NO RUNNING", (7.0, Y0 + 0.42, 6.6), 0.45, "#1c1917")], (0, Y0, 0), (0, 1, 0))

    # wall bars (climbing ladder) up to the bell, screen-right back corner
    W = Batch("gy_wallbars")
    for x in (13.0, 15.0, 17.0):
        W.box((x, Y0 + 0.6, 6.4), (0.3, 0.3, 12.8), mat("gy_bar_post", "#92400e", 0.5))
    for i in range(16):
        W.box((15.0, Y0 + 0.75, 0.6 + i * 0.78), (4.3, 0.18, 0.18), mat("gy_rung", "#d97706", 0.45))
    cutaway(W.build(), (0, Y0 + 1.2, 0), (0, 1, 0))

    # bleachers + mats (screen-left)
    import proplib
    b = proplib.build("bleachers")
    b.location = (-11.0, -9.0, 0.0)
    bl = [b] + list(b.children_recursive)
    S.occluder(bl)
    M = Batch("gy_mats")
    for i in range(4):
        M.box((-17.0, 4.5, 0.3 + i * 0.6), (4.0, 3.0, 0.55), mat("gy_mat", "#2563eb" if i % 2 else "#1d4ed8", 0.7))
    S.occluder(M.build())
    R = Batch("gy_rack")                                               # ball rack (screen-right front)
    R.box((15.5, 4.0, 1.2), (4.0, 1.4, 0.15), steel)
    R.box((15.5, 4.0, 0.1), (4.0, 1.4, 0.15), steel)
    for x in (13.6, 17.4):
        R.box((x, 4.0, 1.2), (0.15, 1.4, 2.4), steel)
    S.occluder(R.build())
    for k in range(4):
        S.occluder([_ball((14.1 + k * 0.95, 4.0, 1.85))])

    # ceiling with the launch hole, beams, lights; sky through the hole
    hx, hy, hs = HOLE
    Cl = Batch("gy_ceiling")
    cm = mat("gy_ceiling", "#94a3b8", 0.7)
    big = 80.0
    Cl.box((hx, hy - hs - big / 2, H + 0.2), (big * 2, big, 0.4), cm)
    Cl.box((hx, hy + hs + big / 2, H + 0.2), (big * 2, big, 0.4), cm)
    Cl.box((hx - hs - big / 2, hy, H + 0.2), (big, hs * 2, 0.4), cm)
    Cl.box((hx + hs + big / 2, hy, H + 0.2), (big, hs * 2, 0.4), cm)
    for k in range(14):                                               # ragged broken edge
        a = 2 * math.pi * k / 14
        r = hs * rng.uniform(0.85, 1.05)
        Cl.box((hx + r * math.cos(a), hy + r * math.sin(a), H + 0.1), (1.2, 1.2, 0.5),
               mat("gy_broken", "#475569", 0.8), yaw=math.degrees(a) + rng.uniform(-25, 25))
    for y in (-11.0, -5.5, 2.0, 7.5):
        Cl.box((0.0, y, H - 0.6), (X1 - X0, 0.5, 1.0), steel)
    bulb = emit_mat("gy_bulb", "#f8fafc", 9.0)
    for (x, y) in ((-10.0, -8.0), (10.0, -8.0), (-10.0, 3.0), (10.0, 3.0)):
        Cl.box((x, y, H - 1.4), (0.1, 0.1, 2.4), mat("gy_cord", "#111111", 0.5))
        Cl.cone((x, y, H - 3.2), 1.4, 0.4, 0.9, mat("gy_shade", "#334155", 0.4), sides=14)
        Cl.box((x, y, H - 3.3), (0.6, 0.6, 0.25), bulb)
    cutaway(Cl.build(shadows=False), (0, 0, H), (0, 0, -1))
    Sky = Batch("gy_sky")
    Sky.box((hx, hy, H + 16.0), (hs * 12, hs * 12, 0.2), emit_mat("gy_skyhole", "#7dd3fc", 2.5))
    cutaway(Sky.build(shadows=False), (0, 0, H), (0, 0, -1))

    for (x, y) in ((-10.0, -8.0), (10.0, -8.0), (-10.0, 3.0), (10.0, 3.0)):
        S.point((x, y, H - 3.8), "#f1f5ff", 650.0, 0.6)
    K.area_light((0.0, 0.0, H - 0.5), (20.0, 14.0), 600.0, "#f5f7ff", shadow=False, square=True)
    S.point((0.0, 7.0, 7.0), "#ffffff", 160.0, 1.0)
    S.point((hx, hy, H - 1.0), "#bfe6ff", 300.0, 2.0)                 # daylight spilling through the hole


def _ball(loc):
    import bpy
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.45, location=loc, segments=20, ring_count=12)
    ob = bpy.context.active_object
    ob.data.materials.append(mat("gy_ball", "#dc2626", 0.45))
    for p in ob.data.polygons:
        p.use_smooth = True
    return ob
