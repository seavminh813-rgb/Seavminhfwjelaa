"""space: outer space above the town (saved set; metadata in space.json). Built for "Picked Last" (2026-12-01).

Deep blue-black sky full of stars, the big blue-green Earth filling the bottom of frame, a moon at screen-right.
People here float: start beats with "flying": {"who": 6} and use fly/land for bobbing. Lit by a hard white sun
from screen-left plus a blue rim, so blocky faces still read on a phone.
"""
import math
import random

import sets as S
import sets_school as K
from sets import Batch, mat, emit_mat


def build(rng, lk):
    import bpy
    rng = random.Random(1202)
    st = Batch("sp_stars")
    star = emit_mat("sp_star", "#ffffff", 6.0)
    star2 = emit_mat("sp_star2", "#bfdbfe", 4.0)
    for _ in range(900):                                  # stars on a big shell around the stage
        th, ph = rng.uniform(0, 2 * math.pi), rng.uniform(-0.2, 1.4)
        r = rng.uniform(110, 140)
        x, y, z = r * math.cos(th) * math.cos(ph), r * math.sin(th) * math.cos(ph), r * math.sin(ph) + 4.0
        sz = rng.uniform(0.25, 0.7)
        st.box((x, y, z), (sz, sz, sz), star if rng.random() < 0.7 else star2)
    st.build(shadows=False)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=160.0, location=(0, 0, 0), segments=32, ring_count=16)
    shell = bpy.context.active_object
    shell.data.materials.append(emit_mat("sp_void", "#060a1f", 1.0))
    for p in shell.data.polygons:
        p.use_smooth = True

    def ball(name, r, loc, col, emit=0.0, col2=None):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=64, ring_count=32)
        ob = bpy.context.active_object
        ob.name = name
        ob.data.materials.append(emit_mat(name, col, emit) if emit else mat(name, col, 0.6))
        for p in ob.data.polygons:
            p.use_smooth = True
        return ob

    ball("sp_earth", 60.0, (0.0, -40.0, -64.0), "#2563eb")
    land = Batch("sp_land")                                # blocky continents on the Earth's top
    g = mat("sp_green", "#16a34a", 0.7)
    for _ in range(40):
        a, b = rng.uniform(-0.8, 0.8), rng.uniform(-0.7, 0.5)
        x, y = 60.0 * math.sin(a), -40.0 + 60.0 * math.sin(b)
        z = -64.0 + math.sqrt(max(0.0, 60.0 ** 2 - (x) ** 2 - (y + 40.0) ** 2)) + 0.3
        s = rng.uniform(4.0, 10.0)
        land.box((x, y, z), (s, s * rng.uniform(0.5, 1.2), 0.8), g, yaw=rng.uniform(0, 90))
    land.build()
    ball("sp_moon", 7.0, (34.0, -60.0, 22.0), "#e5e7eb")
    K.area_light((-30.0, 20.0, 30.0), (10.0, 10.0), 16000.0, "#ffffff", shadow=True,
                 rot=(math.radians(55), 0.0, math.radians(-125)))
    K.area_light((20.0, -20.0, 10.0), (14.0, 14.0), 3000.0, "#60a5fa", shadow=False,
                 rot=(math.radians(80), 0.0, math.radians(45)))
    S.point((0.0, 10.0, 8.0), "#ffffff", 900.0, 2.0)
