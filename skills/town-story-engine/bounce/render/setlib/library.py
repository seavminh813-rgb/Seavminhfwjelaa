"""library: the town library (saved set; metadata in library.json and library_night.json).

Warm wood room. Back wall (y -14): a full row of tall bookshelves under a "QUIET PLEASE" banner and a big round wall
clock (prop "wall_clock", any time) at x -9. Screen-left: the librarian's front desk (top x -13..-5, y -6.6..-4.4,
z 3.4) with a stamp, a book pile and a green desk lamp. Screen-right: two wooden reading tables with chairs
(propinfo seats table_l1..table_r2) and two free-standing shelf aisles (x 13 / 16.5, "the very last shelf").
Green rug in the middle, plants, posters ("SHHH!", "DUE DATES MATTER", "READ!"), windows on the left wall.
Indoor: every wall and the ceiling are cutaways.
library_night (same room, look hall_night): lamps off, blue moonlight through the windows, a green exit sign,
only the desk lamp glowing. Built for "Library books tell the FUTURE!" (2026-11-29).
"""
import math
import random

import proplib
import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat, plane, cutaway, _noise_mat

X0, X1, Y0, Y1, H = -18.0, 20.0, -14.0, 10.0, 14.0
SPINES = ("#b91c1c", "#1d4ed8", "#15803d", "#ca8a04", "#7c3aed", "#0f766e", "#c2410c", "#be185d", "#334155",
          "#f5f5f4")


def _lib(name, x, y, z=0.0, yaw=0.0, scale=1.0):
    r = proplib.build(name)
    r.location = (x, y, z)
    r.rotation_euler = (0, 0, math.radians(yaw))
    r.scale = (scale, scale, scale)
    return r


def _shelf_unit(B, rng, x, y, w, h, depth, wood, spines, face=1):
    """A free-standing double-sided bookshelf centred on (x, y), books on both faces (face: +1 front toward +y)."""
    B.box((x, y, h / 2), (w, depth, h), wood)
    shelves = 5
    for i in range(shelves):
        z0 = 0.5 + i * (h - 0.8) / shelves
        for side in (1, -1):
            yy = y + side * (depth / 2 + 0.01)
            u = x - w / 2 + 0.3
            while u < x + w / 2 - 0.4:
                bw = rng.uniform(0.28, 0.5)
                bh = rng.uniform(1.1, 1.65)
                B.box((u + bw / 2, yy + side * 0.02, z0 + bh / 2), (bw, 0.5, bh), rng.choice(spines))
                u += bw + rng.uniform(0.0, 0.05)
            B.box((x, yy + side * 0.25, z0 - 0.08), (w, 0.55, 0.16), wood)


def build(rng, lk):
    rng = random.Random(2029)
    night = bool(lk.get("night"))
    try:
        floor = _noise_mat("lb_floor", "#a8723f", "#93623a", scale=5.0, rough=0.55, bump=0.08)
    except Exception:
        floor = mat("lb_floor", "#a8723f", 0.55)
    plane("lb_floor", X0 - 30, Y0 - 30, X1 + 30, Y1 + 30, 0.0, floor)
    wallc, low = mat("lb_wall", "#e9dcc3", 0.85), mat("lb_low", "#6b4423", 0.6)
    trim = mat("lb_trim", "#4a2e17", 0.6)
    wood, dark = mat("lb_wood", "#8b5a2b", 0.55), mat("lb_wood_dark", "#5c3a1c", 0.6)
    spines = [mat("lb_spine%d" % i, c, 0.65) for i, c in enumerate(SPINES)]
    sky = emit_mat("lb_window", "#3b5bdb" if night else "#d6ecff", 2.2 if night else 1.6)

    def wall_group(name, center, size, p, n, extra=None):
        B = Batch(name)
        cx, cy = center
        B.box((cx, cy, 1.6), (size[0], size[1], 3.2), low)
        B.box((cx, cy, 3.2 + (H - 3.2) / 2), (size[0], size[1], H - 3.2), wallc)
        if size[0] > size[1]:
            B.box((cx, cy + (0.3 if p[1] < 0 else -0.3), 3.25), (size[0], 0.12, 0.25), trim)
        if extra:
            extra(B)
        return cutaway(B.build(), p, n)

    def back(B):
        B.box((-1.0, Y0 + 0.35, 12.4), (12.0, 0.15, 1.5), mat("lb_banner", "#14532d", 0.6))     # banner board

    def left(B):                                                   # windows on x = X0
        for y in (-7.0, 2.0):
            B.box((X0 + 0.3, y, 7.6), (0.2, 5.4, 6.0), trim)
            B.box((X0 + 0.42, y, 7.6), (0.1, 4.8, 5.4), sky)
            B.box((X0 + 0.5, y, 7.6), (0.1, 0.2, 5.4), trim)
            B.box((X0 + 0.5, y, 7.6), (0.1, 4.8, 0.2), trim)

    def right(B):                                                  # posters on x = X1
        for (y, z, c) in ((-6.0, 7.5, "#fde047"), (3.0, 7.0, "#93c5fd")):
            B.box((X1 - 0.3, y, z), (0.1, 3.4, 4.2), mat("lb_post_" + c[1:], c, 0.6))

    wall_group("lb_back", (1.0, Y0 - 0.25), (X1 - X0, 0.5), (0, Y0, 0), (0, 1, 0), back)
    wall_group("lb_front", (1.0, Y1 + 0.25), (X1 - X0, 0.5), (0, Y1, 0), (0, -1, 0))
    wall_group("lb_left", (X0 - 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X0, 0, 0), (1, 0, 0), left)
    wall_group("lb_right", (X1 + 0.25, (Y0 + Y1) / 2), (0.5, Y1 - Y0), (X1, 0, 0), (-1, 0, 0), right)

    # wall text (in-world signs carry jokes and the loophole)
    ink, cream = "#fefce8", "#1c1917"
    cutaway([K.text("QUIET PLEASE", (-1.0, Y0 + 0.5, 12.4), 1.0, ink)], (0, Y0, 0), (0, 1, 0))
    cutaway([K.text("SHHH!", (X1 - 0.4, -6.0, 8.2), 0.95, cream, rot=(math.radians(90), 0, math.radians(90))),
             K.text("DUE DATES", (X1 - 0.4, 3.0, 7.8), 0.62, cream, rot=(math.radians(90), 0, math.radians(90))),
             K.text("MATTER", (X1 - 0.4, 3.0, 6.9), 0.62, cream, rot=(math.radians(90), 0, math.radians(90)))],
            (X1, 0, 0), (-1, 0, 0))

    # back wall: a row of tall catalogue bookshelves (6 x 2 x 9 studs, scaled to the ceiling line)
    # own cutaway at their front face: a camera pushed against the back wall sees through them, not into them
    shelves = [K.place("bookshelf", (x, Y0 + 1.25, 0.0), yaw=0, scale=1.25) for x in (-15.0, -7.6, 5.0, 12.4, 17.6)]
    cutaway(shelves, (0, Y0 + 2.6, 0), (0, 1, 0))
    # the clock lives on the back wall between shelves (time set per shot with a wall_clock prop); here a frame
    C = Batch("lb_clockwall")
    C.box((-1.3, Y0 + 0.32, 8.4), (3.6, 0.1, 3.6), mat("lb_clockpad", "#d6c4a3", 0.8))
    cutaway(C.build(), (0, Y0, 0), (0, 1, 0))

    # librarian's front desk (screen-left, facing the camera)
    D = Batch("lb_desk")
    D.box((-9.0, -5.5, 3.25), (8.4, 2.6, 0.3), wood)
    D.box((-9.0, -4.25, 1.6), (8.4, 0.2, 3.2), dark)                 # front panel toward the camera
    D.box((-13.1, -5.5, 1.6), (0.2, 2.6, 3.2), dark)
    D.box((-4.9, -5.5, 1.6), (0.2, 2.6, 3.2), dark)
    D.box((-9.0, -4.1, 2.0), (6.0, 0.06, 0.9), mat("lb_desk_sign", "#14532d", 0.6))
    for i in range(5):                                               # book pile on the desk
        D.box((-11.6 + rng.uniform(-0.1, 0.1), -5.4, 3.55 + i * 0.32), (1.6, 1.2, 0.3), rng.choice(spines))
    D.box((-7.0, -5.6, 3.6), (0.6, 0.4, 0.4), mat("lb_stamp", "#7f1d1d", 0.5))              # date stamp
    D.box((-7.0, -5.6, 3.95), (0.18, 0.18, 0.4), mat("lb_stamp_h", "#1c1917", 0.5))
    D.box((-5.8, -6.0, 3.45), (0.7, 0.7, 0.1), mat("lb_lampbase", "#14532d", 0.4))          # banker's lamp
    D.box((-5.8, -6.0, 3.9), (0.12, 0.12, 0.9), mat("lb_lamppole", "#ca8a04", 0.3))
    D.box((-5.8, -5.8, 4.4), (1.3, 0.55, 0.35), mat("lb_lampshade", "#15803d", 0.35))
    desk = D.build() + [K.text("RETURNS", (-9.0, -4.02, 2.0), 0.45, ink)]
    S.occluder(desk)                                                 # hidden when it blocks the subject
    D2 = Batch("lb_desklamp_glow")
    D2.box((-5.8, -5.8, 4.2), (1.0, 0.4, 0.06), emit_mat("lb_lampglow", "#fff3c4", 6.0))
    S.occluder(D2.build(shadows=False))

    # reading tables (screen-right) + chairs
    for (x, y) in ((4.5, -3.0), (4.5, 4.5)):
        T = Batch("lb_table%d" % int(y))                             # one occluder per table (tight hide boxes)
        T.box((x, y, 3.0), (6.0, 3.0, 0.25), wood)
        for (dx, dy) in ((-2.7, -1.3), (2.7, -1.3), (-2.7, 1.3), (2.7, 1.3)):
            T.box((x + dx, y + dy, 1.45), (0.3, 0.3, 2.9), dark)
        for dx in (-1.6, 1.6):
            for side in (-1, 1):
                cy = y + side * 2.3
                T.box((x + dx, cy, 1.5), (1.6, 1.4, 0.2), wood)
                for (ex, ey) in ((-0.65, -0.55), (0.65, -0.55), (-0.65, 0.55), (0.65, 0.55)):
                    T.box((x + dx + ex, cy + ey, 0.75), (0.18, 0.18, 1.5), dark)
                T.box((x + dx, cy + side * 0.65, 2.6), (1.6, 0.15, 2.0), wood)
        for i in range(3):                                           # open books on the tables
            T.box((x - 1.5 + i * 1.5, y + rng.uniform(-0.5, 0.5), 3.17), (1.0, 0.75, 0.08), mat("lb_page", "#fafaf9", 0.8))
        S.occluder(T.build())

    # two free-standing shelf aisles at the far right ("the very last shelf")
    for x in (12.5, 16.0):                                          # one occluder per unit (tight boxes)
        A = Batch("lb_aisle%d" % int(x))
        _shelf_unit(A, rng, x, -4.0, 1.6, 9.5, 1.6, dark, spines)
        S.occluder(A.build())

    # rug, plants
    R = Batch("lb_rug")
    R.box((-1.0, 0.5, 0.03), (12.0, 8.0, 0.06), mat("lb_rug", "#166534", 0.95))
    R.box((-1.0, 0.5, 0.05), (11.0, 7.0, 0.06), mat("lb_rug_in", "#15803d", 0.95))
    R.build()
    for (x, y) in ((-16.3, -11.5), (9.0, -11.8), (-16.0, 7.0)):
        P = Batch("lb_plant")
        P.cone((x, y, 0.0), 0.9, 1.1, 1.6, mat("lb_pot", "#b45309", 0.6), sides=12)
        for k in range(7):
            a = 2 * math.pi * k / 7
            P.cone((x + 0.35 * math.cos(a), y + 0.35 * math.sin(a), 1.5), 0.55, 0.0, 2.6 + rng.uniform(-0.4, 0.6),
                   mat("lb_leaf", "#16a34a", 0.6), sides=5, rot=a)
        P.build()

    # ceiling, hanging lamps, light
    Cl = Batch("lb_ceiling")
    Cl.box((1.0, -2.0, H + 0.2), (X1 - X0 + 60, Y1 - Y0 + 60, 0.4), mat("lb_ceiling", "#d9c9a6", 0.8))
    bulb = emit_mat("lb_bulb", "#fff1c1", 0.3 if night else 8.0)
    for (x, y) in ((-9.0, -4.0), (4.5, -3.0), (4.5, 4.5)):
        Cl.box((x, y, H - 1.2), (0.1, 0.1, 2.4), mat("lb_cord", "#111111", 0.5))
        Cl.cone((x, y, H - 3.0), 1.2, 0.35, 0.8, mat("lb_shade", "#166534", 0.5), sides=14)
        Cl.box((x, y, H - 3.1), (0.55, 0.55, 0.25), bulb)
    cutaway(Cl.build(shadows=False), (0, 0, H), (0, 0, -1))
    if night:
        # moonlight through the left windows, a cold fill, the desk lamp and a green exit sign
        K.area_light((X0 + 2.0, -2.5, 8.0), (4.0, 12.0), 3200.0, "#9db4ff", shadow=True,
                     rot=(0.0, math.radians(90), 0.0))
        K.area_light((1.0, 4.0, H - 0.5), (16.0, 10.0), 900.0, "#8a9ce0", shadow=False, square=True)   # faces readable (PC review)
        S.point((-5.8, -5.7, 3.9), "#ffd98a", 160.0, 0.3)
        E = Batch("lb_exit")
        E.box((X1 - 0.35, 7.0, 10.5), (0.1, 2.2, 0.9), emit_mat("lb_exitsign", "#22c55e", 4.0))
        cutaway(E.build(shadows=False), (X1, 0, 0), (-1, 0, 0))
        S.point((X1 - 1.5, 7.0, 10.0), "#22c55e", 60.0, 0.5)
    else:
        for (x, y) in ((-9.0, -4.0), (4.5, -3.0), (4.5, 4.5)):
            S.point((x, y, H - 3.6), "#ffd9a0", 700.0, 0.6)
        K.area_light((1.0, 4.0, H - 0.4), (14.0, 10.0), 420.0, "#fff1dc", shadow=False, square=True)
        S.point((0, 7.0, 7.0), "#ffffff", 140.0, 1.0)
