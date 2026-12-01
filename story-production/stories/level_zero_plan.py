"""Writes skills/town-story-engine/bounce/clips/level_zero/plan.json for "Never Hit LEVEL 0".

Kept in the repo (clips/ is gitignored) so the staging survives a fresh container:
    python story-production/stories/level_zero_plan.py
Characters: new mixes in story-production/stories/level_zero_cast.json (bounce/tools/mix_avatar.py).
Sets: plaza (spawn (0, 0), BANK front y 4 at x 23, training yard x -24..-12 y 2..10, shop (-16, -12),
arena (14, -15)) and zero_zone (gate y 14, statue prop at (0, -13)).
"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CLIP = os.path.join(ROOT, "skills", "town-story-engine", "bounce", "clips", "level_zero")

CAST = {"pax": "pax", "brick": "brick", "juno": "juno", "juno2": "juno", "vexa": "vexa", "moss": "moss",
        "x1": "lz_x1", "x2": "lz_x2", "x3": "lz_x3", "x4": "lz_x4", "x5": "lz_x5", "x6": "lz_x6"}
AVOID = ["red", "jax", "mom", "teacher_f", "misshush", "ozzie", "wren", "coach_boulder", "trent", "kevin", "theo",
         "lily", "milo", "ivy", "dex", "nico", "blaze", "tikka", "rook", "ohp_x1", "ohp_x2", "ohp_x3", "ohp_x4",
         "ohp_x5", "ohp_x6", "ben", "zoe", "kai", "nora", "remy", "fogg", "mayor", "doctor", "rosa", "teacher",
         "principal", "mia", "tess", "gary", "skye"]
PLAZA, ZONE = "plaza", "zero_zone"
GOLD, GREY, WHITE, PURPLE, GREEN, CYAN, RED = "#facc15", "#9ca3af", "#f8fafc", "#a855f7", "#22c55e", "#22d3ee", "#ef4444"


def B(text, set_, place, do=(), **kw):
    b = {"text": text, "set": set_, "place": place, "do": list(do), "life": [0, 0]}
    b.update(kw)
    return b


def lv(who, n, color=GOLD, show=0, hide=None, flicker=None, size=0.42, z=6.9, path=None):
    s = {"text": "LEVEL %s" % n, "over": who, "show": show, "color": color, "size": size, "z": z, "sfx": None}
    if hide is not None:
        s["hide"] = hide
    if flicker:
        s["flicker"] = flicker
    if path:
        s["path"] = path
    return s


def msg(text, pos, show=0, hide=None, size=0.5, sfx="ui_glitch", flicker=None):
    s = {"text": text, "pos": list(pos), "show": show, "color": CYAN, "size": size, "sfx": sfx}
    if hide is not None:
        s["hide"] = hide
    if flicker:
        s["flicker"] = flicker
    return s


def _plus(t, d):
    if isinstance(t, (int, float)):
        return t + d
    if "+" in t:
        w, o = t.split("+")
        return "%s+%s" % (w, round(float(o) + d, 3))
    return "%s+%s" % (t, d)


def burst(prop, x, y, z, t, n=10, name="br", up=1.0, out=6.0, fall=True, dir_y=1.0):
    """Debris flying out of (x, y, z) at t toward +y (the camera side), then dropping to the floor."""
    out_ = []
    for k in range(n):
        a = math.pi * (k + 0.5) / n
        dx, dy = out * math.cos(a), dir_y * (2.0 + out * 0.6 * math.sin(a))
        zt = z + up * (1 + k % 3)
        keys = [[t, x, y, 0, z, 0], [_plus(t, 0.35), x + dx * 0.6, y + dy * 0.6, 40 * k, zt, 60 * k]]
        if fall:
            keys.append([_plus(t, 0.9), x + dx, y + dy, 80 * k, 0.0, 120 * k])
        out_.append({"prop": prop, "name": "%s%d" % (name, k), "show": t, "path": keys})
    return out_


def coin_throw(name, x0, y0, x1, y1, t0, t1):
    return {"prop": "coin", "name": name, "show": t0, "hide": _plus(t1, 0.4),
            "path": [[t0, x0, y0, 0, 3.4, 0], [t1, x1, y1, 0, 2.2, 360], [_plus(t1, 0.4), x1 + 0.6, y1, 0, 0.0, 540]]}


P0, BR0, J0 = (0.0, -7.0), (0.0, -3.0), (4.5, -1.5)        # Zero Zone marks: Pax, Brick, Juno

beats = [
    # 0-2 the rule, frame 1: a Level 100 punches a building and it bursts
    B("In this world, the number over your head decides if you survive.", PLAZA,
      {"x1": [23.0, 7.0, 180]},
      [{"who": "x1", "do": "punch", "to": [23.0, 4.5], "at": 0.05, "face": "angry", "radius": 3.0, "flash": 0.45},
       {"who": "x1", "do": "face", "face": "smug", "at": "w6"}],
      props=[{"prop": "brick_wall", "name": "building", "pos": [23.0, 4.6, 0.0], "hide": 0.26}]
            + burst("brick", 23.0, 4.8, 3.5, 0.26, n=12),
      signs=[lv("x1", 100)],
      sfx=[["metal_heavy", 0.26, 0.9], ["wood_knock", 0.5, 0.7]],
      frames=[{"name": "hit", "pos": [23.0, 6.0, 3.5], "size": [8.0, 5.0, 7.5]}],
      shots=[{"at": 0, "on": "prop:hit", "size": "medium", "height": "chest", "az": 55},
             {"at": "w6", "on": "x1", "size": "medium", "height": "ground", "az": -40}]),
    B("Level 100s punch through buildings.", PLAZA,
      {"x1": [23.0, 7.0, 0]},
      [{"who": "x1", "do": "pose", "pose": "flex_r", "face": "grin", "at": "w1"}],
      props=[{"prop": "brick", "name": "br_a%d" % k, "pos": [20.0 + 1.3 * k, 9.0 + (k % 3), 0.0], "yaw": 30 * k}
             for k in range(6)],
      signs=[lv("x1", 100)],
      frames=[{"name": "buildings", "pos": [23.0, 2.0, 6.0], "size": [12.0, 10.0, 14.0]}],
      shots=[{"at": 0, "on": "prop:buildings", "size": "wide", "height": "ground", "az": 25},
             {"at": "w2", "on": "x1", "size": "medium", "height": "chest", "az": 15}]),
    B("Level 1s can't even lift a sword.", PLAZA,
      {"x4": [-4.0, 6.0, 0]},
      [{"who": "x4", "do": "pose", "pose": "hold_forward", "face": "pain", "at": "w2"},
       {"who": "x4", "do": "rumble", "at": "w3", "until": "w6+0.4", "amp": 0.06}],
      props=[{"prop": "sword_floor", "name": "sword", "pos": [-4.0, 8.0, 0.0], "yaw": 0}],
      signs=[lv("x4", 1, WHITE)],
      shots=[{"at": 0, "on": "x4", "size": "medium", "height": "chest", "az": 20}]),
    # 3-6 I spawn at Level 0
    B("So when I spawned, the whole server went quiet.", PLAZA,
      {"pax": [0.0, 0.0, 0], "x1": [-7.0, 4.0, 120], "x2": [7.0, 4.0, -120], "x3": [-6.0, -6.0, 40],
       "x5": [6.0, -6.0, -40]},
      [{"who": "pax", "do": "pop", "at": "w3"},
       {"who": "x1", "do": "shock", "at": "w6"}, {"who": "x2", "do": "face", "face": "shock", "at": "w6"},
       {"who": "x3", "do": "face", "face": "shock", "at": "w7"}, {"who": "x5", "do": "face", "face": "sus", "at": "w7"}],
      signs=[lv("x1", 72, GREEN, size=0.36), lv("x2", 55, GREEN, size=0.36), lv("x3", 90, PURPLE, size=0.36),
             lv("x5", 41, GREEN, size=0.36)],
      shots=[{"at": 0, "on": "pax", "size": "wide", "height": "high", "az": 0},
             {"at": "w6", "on": ["x1", "x2"], "size": "wide", "height": "chest", "az": 0}]),
    B("Above my head: Level 0.", PLAZA,
      {"pax": [0.0, 0.0, 0]},
      [{"who": "pax", "do": "look", "nod": -25, "at": "w1"}, {"who": "pax", "do": "face", "face": "worried", "at": "w3"}],
      signs=[lv("pax", 0, GREY, flicker=0.14)],
      shots=[{"at": 0, "on": "pax", "size": "medium", "height": "high", "az": 0}]),
    B("Not one. Zero.", PLAZA,
      {"pax": [0.0, 0.0, 0]},
      [{"who": "pax", "do": "face", "face": "terror", "at": "w2"}, {"who": "pax", "do": "shock", "at": "w2"}],
      signs=[lv("pax", 0, GREY, flicker=0.1)],
      sfx=[["ui_scratch", "w2", 0.7]],
      shots=[{"at": 0, "on": "pax", "size": "close", "height": "chest", "az": -10}]),
    B('"Bro is a glitch!"', PLAZA,
      {"x3": [-3.0, -3.0, 20], "x5": [3.0, -4.0, -20]},
      [{"who": "x3", "do": "point", "at": 0, "face": "joy"}, {"who": "x5", "do": "pose", "pose": "hands_on_face", "face": "joy", "at": "w1"}],
      signs=[lv("x3", 90, PURPLE, size=0.36), lv("x5", 41, GREEN, size=0.36)],
      shots=[{"at": 0, "on": "x3", "size": "medium", "height": "chest", "az": 15}]),
    # 7-8 Brick, the flick
    B("Then Brick walked over. Level 100. The strongest player in the server.", PLAZA,
      {"brick": [10.0, -8.0, 50], "pax": [0.0, 0.0, -60]},
      [{"who": "brick", "do": "walk", "to": [4.0, -2.5], "at": 0},
       {"who": "brick", "do": "face", "face": "smug", "at": "w5"},
       {"who": "pax", "do": "face", "face": "worried", "at": "w3"}],
      signs=[lv("brick", 100, GOLD, z=8.0, show="w4"), lv("pax", 0, GREY, flicker=0.14)],
      sfx=[["ui_confirm", "w4", 0.5]],
      shots=[{"at": 0, "on": "brick", "size": "medium", "height": "ground", "az": -20, "follow": True},
             {"at": "w6", "on": "brick", "size": "medium", "height": "ground", "az": 30}]),
    B("He flicked me with one finger, and I flew across the whole map.", PLAZA,
      {"brick": [3.5, -2.5, 55], "pax": [0.0, 0.0, -125]},
      [{"who": "brick", "do": "point", "at": "w1", "face": "evil"},
       {"who": "pax", "do": "knock", "to": [-45.0, 8.0], "h": 12.0, "dur": 1.4, "at": "w2", "face": "scream"}],
      signs=[lv("brick", 100, GOLD, z=8.0)],
      sfx=[["punch_light", "w2", 0.9]],
      frames=[{"name": "map", "pos": [-18.0, 3.0, 7.0], "size": [44.0, 12.0, 16.0]}],
      shots=[{"at": 0, "on": ["brick", "pax"], "size": "medium", "height": "chest", "az": -60},
             {"at": "w7", "on": "prop:map", "size": "wide", "height": "high", "az": 0}]),
    # 9-10 coins
    B("His squad threw coins at me.", PLAZA,
      {"pax": [-26.0, -4.0, -70], "vexa": [-17.0, -1.0, 105], "moss": [-17.5, -6.5, 75]},
      [{"who": "pax", "do": "pose", "pose": "cover", "face": "sad", "at": 0},
       {"who": "vexa", "do": "face", "face": "joy", "at": 0}, {"who": "moss", "do": "face", "face": "grin", "at": 0}],
      props=[coin_throw("coins", -17.6, -1.2, -25.4, -3.8, "w2", "w3+0.1"),
             coin_throw("coin2", -18.0, -6.2, -25.6, -4.4, "w3", "w4+0.1"),
             coin_throw("coin3", -17.6, -1.2, -25.2, -4.2, "w4", "w5")],
      signs=[lv("vexa", 87, PURPLE, size=0.36), lv("moss", 64, GREEN, size=0.36)],
      sfx=[["metal", "w3", 0.5], ["metal", "w4+0.1", 0.5], ["metal", "w5", 0.5]],
      shots=[{"at": 0, "on": ["vexa", "moss"], "size": "wide", "height": "chest", "az": -30},
             {"at": "w3", "on": "pax", "size": "medium", "height": "chest", "az": 20}]),
    B('"Level up, zero!"', PLAZA,
      {"vexa": [-17.0, -1.0, 105]},
      [{"who": "vexa", "do": "point", "at": 0, "face": "joy"}],
      signs=[lv("vexa", 87, PURPLE, size=0.36)],
      shots=[{"at": 0, "on": "vexa", "size": "close", "height": "chest", "az": 20}]),
    # 11-14 training dummy, Juno, Brick grabs her
    B("I tried the training dummy.", PLAZA,
      {"pax": [-16.0, 9.5, 180]},
      [{"who": "pax", "do": "punch", "to": [-16.0, 7.0], "at": "w1", "face": "angry", "radius": 1.0, "flash": 0.0}],
      props=[{"prop": "dummy", "name": "dummy", "pos": [-16.0, 6.8, 0.0], "yaw": 0}],
      signs=[lv("pax", 0, GREY, flicker=0.14)],
      shots=[{"at": 0, "on": "pax", "size": "medium", "height": "chest", "az": 80}]),
    B("The dummy beat me.", PLAZA,
      {"pax": [-16.0, 9.5, 180]},
      [{"who": "pax", "do": "fall_back", "at": "w2", "face": "dizzy"}],
      props=[{"prop": "dummy", "name": "dummy", "pos": [-16.0, 6.8, 0.0],
              "path": [[0, -16.0, 6.8, 0, 0.0, 0], ["w1", -16.0, 6.8, 0, 0.0, -18], ["w2", -16.0, 6.9, 0, 0.0, 26],
                       ["w3", -16.0, 6.8, 0, 0.0, -8], ["w3+0.4", -16.0, 6.8, 0, 0.0, 0]]}],
      sfx=[["hit_soft", "w2", 0.8]],
      shots=[{"at": 0, "on": "pax", "size": "wide", "height": "chest", "az": 70}]),
    B("The only one who helped me up was Juno, a Level 3 kid.", PLAZA,
      {"pax": [-16.0, 11.0, 180], "juno": [-13.0, 12.0, 120]},
      [{"who": "pax", "do": "lie", "x": -16.0, "y": 11.0, "z": 0.0, "yaw": 90, "at": 0},
       {"who": "juno", "do": "help_up", "target": "pax", "at": "w4"},
       {"who": "juno", "do": "face", "face": "happy", "at": "w7"}],
      signs=[lv("juno", 3, WHITE, size=0.36, z=5.6, show="w8")],
      shots=[{"at": 0, "on": "juno", "size": "medium", "height": "chest", "az": 10},
             {"at": "w7", "on": "juno", "size": "close", "height": "chest", "az": -10}]),
    B("So Brick grabbed her instead.", PLAZA,
      {"brick": [-10.0, 10.0, 90], "juno": [-14.0, 10.0, -90], "pax": [-19.0, 9.0, -90]},
      [{"who": "brick", "do": "scoop", "target": "juno", "at": "w2", "face": "evil"},
       {"who": "juno", "do": "face", "face": "scream", "at": "w2"},
       {"who": "pax", "do": "shock", "at": "w3"}],
      signs=[lv("brick", 100, GOLD, z=8.0)],
      shots=[{"at": 0, "on": "brick", "size": "medium", "height": "ground", "az": 35}]),
    # 15-17 the run to the Zero Zone
    B("I ran.", PLAZA,
      {"pax": [-12.0, 12.0, 90]},
      [{"who": "pax", "do": "run", "to": [-30.0, 12.0], "at": 0, "face": "terror"}],
      shots=[{"at": 0, "on": "pax", "size": "medium", "height": "chest", "az": 0, "follow": True}]),
    B("Past the shops, past the arena,", PLAZA,
      {"pax": [-22.0, -7.5, -90]},
      [{"who": "pax", "do": "run", "to": [16.0, -8.0], "at": 0, "face": "terror"}],
      frames=[{"name": "shops", "pos": [-16.0, -12.0, 4.0], "size": [10.0, 3.0, 8.0]},
              {"name": "arena", "pos": [14.0, -15.0, 6.0], "size": [13.0, 2.0, 12.0]}],
      shots=[{"at": 0, "on": "prop:shops", "size": "wide", "height": "chest", "az": 20},
             {"at": "w3", "on": "prop:arena", "size": "wide", "height": "chest", "az": -20}]),
    B("into the one place even Level 100s won't go: the Zero Zone.", ZONE,
      {"pax": [0.0, 23.0, 180]},
      [{"who": "pax", "do": "run", "to": [0.0, 16.5], "at": 0}],
      frames=[{"name": "zone", "pos": [0.0, 14.0, 6.0], "size": [14.0, 2.0, 12.0]}],
      shots=[{"at": 0, "on": "prop:zone", "size": "wide", "height": "ground", "az": 0}]),
    # 18-22 inside: gray, pads, statue, the message
    B("Inside, everything was gray.", ZONE,
      {"pax": [0.0, 9.0, 180]},
      [{"who": "pax", "do": "walk", "to": [0.0, 3.0], "at": 0}, {"who": "pax", "do": "face", "face": "worried", "at": 0}],
      shots=[{"at": 0, "on": "pax", "size": "wide", "height": "high", "az": 160, "follow": True}]),
    B("Broken spawn pads.", ZONE,
      {"pax": [0.0, 3.0, 180]},
      [{"who": "pax", "do": "look", "turn": 30, "at": 0}],
      props=[{"prop": "spawn_cracked", "name": "pads", "pos": [-7.0, -2.0, 0.0], "yaw": 15},
             {"prop": "spawn_cracked", "name": "pad2", "pos": [8.0, -4.0, 0.0], "yaw": -20},
             {"prop": "spawn_cracked", "name": "pad3", "pos": [-9.0, -11.0, 0.0], "yaw": 40}],
      shots=[{"at": 0, "on": "prop:pads", "size": "wide", "height": "high", "az": 0}]),
    B("And a statue holding a giant zero.", ZONE,
      {"pax": [0.0, -4.0, 180]},
      [{"who": "pax", "do": "face", "face": "shock", "at": "w3"}],
      props=[{"prop": "zero_statue", "name": "statue", "pos": [0.0, -13.0, 0.0], "yaw": 0}],
      sfx=[["ui_maximize", "w3", 0.6]],
      shots=[{"at": 0, "on": "prop:statue", "size": "wide", "height": "ground", "az": 0}]),
    B('I touched it. A message popped up: "LEVEL 0 PASSIVE: unlocked."', ZONE,
      {"pax": [0.0, -8.6, 180]},
      [{"who": "pax", "do": "point", "at": "w0", "face": "sus"}, {"who": "pax", "do": "shock", "at": "w4"}],
      props=[{"prop": "zero_statue", "name": "statue", "pos": [0.0, -13.0, 0.0], "yaw": 0}],
      signs=[msg("LEVEL 0 PASSIVE: UNLOCKED", (0.0, -7.0, 7.6), show="w4", size=0.5)],
      shots=[{"at": 0, "on": "pax", "size": "medium", "height": "chest", "az": 90},
             {"at": "w4", "on": "pax", "size": "medium", "height": "chest", "az": 140}]),
    B("It vanished before I could read the rest.", ZONE,
      {"pax": [0.0, -8.6, 0]},
      [{"who": "pax", "do": "face", "face": "sus", "at": "w3"}],
      props=[{"prop": "zero_statue", "name": "statue", "pos": [0.0, -13.0, 0.0], "yaw": 0}],
      signs=[msg("LEVEL 0 PASSIVE: WHOEVER HI_", (0.0, -8.6, 7.4), show=0, hide="w2", size=0.42, sfx=None,
                 flicker=0.08)],
      sfx=[["ui_glitch", "w2", 0.8]],
      shots=[{"at": 0, "on": "pax", "size": "medium", "height": "chest", "az": 0}]),
    # 23-27 Brick comes in, the punch, the passive
    B("Then the ground shook. Brick had followed me in, dragging Juno.", ZONE,
      {"pax": [0.0, -7.0, 0], "brick": [0.0, 12.0, 180], "juno": [3.0, 12.5, 180]},
      [{"who": "pax", "do": "rumble", "at": 0, "until": "w4", "amp": 0.08},
       {"who": "pax", "do": "face", "face": "terror", "at": "w3"},
       {"who": "brick", "do": "walk", "to": [0.0, 2.0], "at": "w4"},
       {"who": "juno", "do": "walk", "to": [3.0, 2.5], "at": "w4", "face": "cry"},
       {"who": "brick", "do": "face", "face": "evil", "at": "w4"}],
      contacts=[["brick", "juno", "w4", "end"]],
      signs=[lv("brick", 100, GOLD, z=8.0, show="w4")],
      shots=[{"at": 0, "on": "pax", "size": "medium", "height": "ground", "az": 30},
             {"at": "w4", "on": "brick", "size": "wide", "height": "chest", "az": 10, "follow": True}]),
    B('"Nobody needs a Level 0."', ZONE,
      {"brick": [BR0[0], BR0[1], 180], "juno": [J0[0], J0[1], 200]},
      [{"who": "brick", "do": "face", "face": "talk", "at": 0}, {"who": "brick", "do": "face", "face": "evil", "at": "w4"},
       {"who": "juno", "do": "face", "face": "cry", "at": 0}],
      signs=[lv("brick", 100, GOLD, z=8.0)],
      shots=[{"at": 0, "on": "brick", "size": "close", "height": "chest", "az": -35}]),
    B("He threw the hardest punch in the server, right into my face.", ZONE,
      {"brick": [BR0[0], BR0[1], 180], "pax": [P0[0], P0[1], 0], "juno": [J0[0], J0[1], 200]},
      [{"who": "brick", "do": "punch", "to": "pax", "at": "w1", "face": "furious", "radius": 2.6, "flash": 0.5},
       {"who": "pax", "do": "face", "face": "terror", "at": 0},
       {"who": "pax", "do": "face", "face": "blank", "at": "w1+0.3"},
       {"who": "juno", "do": "pose", "pose": "hands_on_face", "face": "terror", "at": "w2"}],
      signs=[lv("brick", 100, GOLD, z=8.0), lv("pax", 0, GREY, flicker=0.14)],
      shots=[{"at": 0, "on": ["brick", "pax"], "size": "medium", "height": "chest", "az": 90},
             {"at": "w8", "on": "pax", "size": "close", "height": "chest", "az": 45}]),
    B("It didn't hurt. The message came back:", ZONE,
      {"pax": [P0[0], P0[1], 0]},
      [{"who": "pax", "do": "face", "face": "blank", "at": 0}, {"who": "pax", "do": "look", "nod": -25, "at": "w3"}],
      signs=[lv("pax", 0, GREY), msg("LEVEL 0 PASSIVE", (P0[0], P0[1], 8.3), show="w3", size=0.55)],
      shots=[{"at": 0, "on": "pax", "size": "close", "height": "chest", "az": -40},
             {"at": "w3", "on": "pax", "size": "medium", "height": "high", "az": -30}]),
    B('"Whoever hits you swaps levels with you."', ZONE,
      {"pax": [P0[0], P0[1], 0]},
      [{"who": "pax", "do": "face", "face": "shock", "at": "w2"}, {"who": "pax", "do": "face", "face": "grin", "at": "w5"}],
      signs=[msg("WHOEVER HITS YOU", (P0[0], P0[1], 8.6), show=0, size=0.5, sfx="ui_glitch"),
             msg("SWAPS LEVELS WITH YOU", (P0[0], P0[1], 7.3), show="w3", size=0.5, sfx="ui_maximize")],
      shots=[{"at": 0, "on": "pax", "size": "medium", "height": "chest", "az": -35}]),
    # 28 the swap (replay moment)
    B("The 100 flew off his head and slammed onto mine. My zero landed on his.", ZONE,
      {"brick": [BR0[0], BR0[1], 180], "pax": [P0[0], P0[1], 0]},
      [{"who": "brick", "do": "face", "face": "shock", "at": "w2"}, {"who": "brick", "do": "face", "face": "terror", "at": "w12"},
       {"who": "pax", "do": "face", "face": "shock", "at": "w7"}, {"who": "pax", "do": "face", "face": "grin", "at": "w10"}],
      signs=[lv("brick", 100, GOLD, z=8.0, path=[["w1", BR0[0], BR0[1], 8.0], ["w4", 1.2, -5.0, 11.5],
                                                 ["w7", P0[0], P0[1], 8.2], ["w12", P0[0], P0[1], 6.9]]),
             lv("pax", 0, GREY, z=6.9, path=[["w7", P0[0], P0[1], 6.9], ["w11", -1.2, -5.0, 9.5],
                                             ["w13", BR0[0], BR0[1], 8.0]])],
      sfx=[["whoosh", "w1", 0.9], ["metal_heavy", "w7", 0.9], ["whoosh", "w10", 0.7], ["ui_error", "w13", 0.7]],
      shots=[{"at": 0, "on": ["brick", "pax"], "size": "wide", "height": "chest", "az": 90},
             {"at": "w7", "on": "pax", "size": "medium", "height": "chest", "az": 50},
             {"at": "w11", "on": "brick", "size": "medium", "height": "chest", "az": -50}]),
    # 29 Brick can't lift his sword
    B("Brick tried to lift his own sword. He couldn't.", ZONE,
      {"brick": [BR0[0], BR0[1], 0]},
      [{"who": "brick", "do": "pose", "pose": "hold_forward", "face": "pain", "at": "w2"},
       {"who": "brick", "do": "rumble", "at": "w3", "until": "w8", "amp": 0.06},
       {"who": "brick", "do": "face", "face": "sob", "at": "w7"}],
      props=[{"prop": "sword_floor", "name": "sword", "pos": [BR0[0], BR0[1] + 2.0, 0.0], "yaw": 0}],
      signs=[lv("brick", 0, GREY, z=8.0)],
      sfx=[["metal", "w7", 0.6]],
      shots=[{"at": 0, "on": "brick", "size": "medium", "height": "chest", "az": 15}]),
    # 30 set Juno down, flick
    B("I set Juno down and flicked him once. He's still flying.", ZONE,
      {"pax": [P0[0], P0[1], 0], "brick": [BR0[0], BR0[1], 180], "juno": [P0[0] + 0.5, P0[1] + 1.5, 0],
       "juno2": [-4.0, -8.0, 30]},
      [{"who": "pax", "do": "scoop", "target": "juno", "at": 0},
       {"who": "juno", "do": "hide", "at": "w3"}, {"who": "juno2", "do": "hide", "at": 0},
       {"who": "juno2", "do": "show", "at": "w3"}, {"who": "juno2", "do": "face", "face": "happy", "at": "w3"},
       {"who": "pax", "do": "point", "at": "w5", "face": "smug"},
       {"who": "brick", "do": "knock", "to": [6.0, 70.0], "h": 30.0, "dur": 1.6, "at": "w5+0.15", "face": "scream"}],
      signs=[lv("pax", 100, GOLD, z=6.9), lv("brick", 0, GREY, z=8.0, hide="w5+0.15")],
      sfx=[["punch_light", "w5+0.15", 1.0]],
      shots=[{"at": 0, "on": "pax", "size": "medium", "height": "chest", "az": -40},
             {"at": "w5", "on": ["pax", "brick"], "size": "wide", "height": "ground", "az": 90}],
      not_shown={"flying": "Brick is knocked off into the sky (knock verb)"}),
    # 31-33 the twist
    B('But then one more message popped up over Brick: "LEVEL 0 PASSIVE: transferred."', ZONE,
      {"brick": [BR0[0], BR0[1] + 2.0, 180]},
      [{"who": "brick", "do": "drop", "at": "w1", "height": 10.0},
       {"who": "brick", "do": "get_up", "at": "w4"}],
      signs=[lv("brick", 0, GREY, z=8.0, show="w5"),
             msg("PASSIVE: TRANSFERRED", (BR0[0], BR0[1] + 2.0, 9.6), show="w8", size=0.5)],
      shots=[{"at": 0, "on": "brick", "size": "wide", "height": "chest", "az": -20},
             {"at": "w7", "on": "brick", "size": "medium", "height": "chest", "az": -10}]),
    B("So if I touch him again, I'm zero.", ZONE,
      {"pax": [P0[0], P0[1], 0]},
      [{"who": "pax", "do": "pose", "pose": "point", "at": "w2", "face": "worried"},
       {"who": "pax", "do": "pose", "pose": "cover", "face": "terror", "at": "w5"}],
      signs=[lv("pax", 100, GOLD)],
      shots=[{"at": 0, "on": "pax", "size": "close", "height": "chest", "az": -30}]),
    B("And now he's smiling. Do I hit him, or run?", ZONE,
      {"brick": [BR0[0], BR0[1], 180]},
      [{"who": "brick", "do": "face", "face": "grin", "at": "w2"}, {"who": "brick", "do": "face", "face": "evil", "at": "w5"}],
      signs=[lv("brick", 0, GREY, z=8.0)],
      sfx=[["ui_glitch", "w2", 0.5]],
      shots=[{"at": 0, "on": "brick", "size": "medium", "height": "chest", "az": -15, "move": "push"},
             {"at": "w5", "on": "brick", "size": "close", "height": "chest", "az": -10}]),
]

# ---- round 1 (check): cheat faces toward the lens (+y), two-shots on framing boxes, waivers
def frame_shot(b, name, pos, size, at=0, sz="medium", h="chest", az=0, keep=False):
    b.setdefault("frames", []).append({"name": name, "pos": list(pos), "size": list(size)})
    s = {"at": at, "on": "prop:" + name, "size": sz, "height": h, "az": az}
    if keep:
        b["shots"].append(s)
    return s


# ---- round 2 (cloud test renders): Level 100 turns to the lens after the punch, closer flight and swap shots
beats[0]["do"].insert(1, {"who": "x1", "do": "turn", "yaw": 20, "at": "w4"})
beats[0]["shots"][1] = {"at": "w6", "on": "x1", "size": "medium", "height": "ground", "az": 0}
beats[8]["shots"][1]["height"] = "chest"
beats[2]["shots"].append({"at": "w5", "on": "prop:sword", "size": "medium", "height": "high", "az": 0})
beats[3]["place"].update({"x1": [-5.0, -7.0, 15], "x2": [5.0, -7.0, -15], "x3": [-10.0, -4.5, 40], "x5": [10.0, -4.5, -40]})
beats[3]["shots"][1] = frame_shot(beats[3], "crowd", (0.0, -6.5, 3.0), (24.0, 4.0, 6.0), at="w6", sz="wide", h="high")
del beats[7]["place"]["pax"]
beats[7]["do"] = [d for d in beats[7]["do"] if d["who"] != "pax"]
beats[7]["signs"] = beats[7]["signs"][:1]
beats[8]["place"] = {"brick": [4.0, 0.0, 60], "pax": [0.0, 0.0, -60]}
beats[8]["shots"][0] = frame_shot(beats[8], "flick", (2.0, 0.0, 3.2), (9.0, 3.0, 6.5))
beats[8]["not_shown"] = {"flew": "Pax is flicked flying across the plaza (knock verb)",
                         "map": "the whole map = the plaza seen wide as he flies over it"}
beats[9]["place"].update({"vexa": [-17.0, -1.0, 60], "moss": [-17.5, -6.5, 50]})
beats[9]["shots"][0] = frame_shot(beats[9], "squad", (-17.3, -3.8, 3.0), (5.0, 8.0, 6.0), sz="wide")
beats[10]["place"]["vexa"] = [-17.0, -1.0, 60]
DUM = (-16.0 + 2.6 * 0.866, 9.5 + 2.6 * 0.5)
for k in (11, 12):
    beats[k]["place"]["pax"] = [-16.0, 9.5, -60]
beats[11]["do"][0]["to"] = list(DUM)
beats[11]["props"][0].update(pos=[DUM[0], DUM[1], 0.0], yaw=120)
beats[11]["shots"] = [frame_shot(beats[11], "yard", (-14.9, 10.2, 2.6), (6.5, 3.5, 5.5))]
beats[12]["props"][0].update(pos=[DUM[0], DUM[1], 0.0],
                             path=[[0, DUM[0], DUM[1], 120, 0.0, 0], ["w1", DUM[0], DUM[1], 120, 0.0, -18],
                                   ["w2", DUM[0], DUM[1], 120, 0.0, 26], ["w3", DUM[0], DUM[1], 120, 0.0, -8],
                                   ["w3+0.4", DUM[0], DUM[1], 120, 0.0, 0]])
beats[12]["shots"] = [frame_shot(beats[12], "yard", (-14.9, 10.2, 2.6), (7.0, 4.0, 5.5), sz="wide")]
beats[13]["place"] = {"pax": [-17.0, 11.0, 180], "juno": [-13.0, 12.0, 45]}
beats[13]["do"][0].update(x=-17.0, y=11.0, yaw=180)
beats[18]["shots"][0]["az"] = 20
beats[20]["not_shown"] = {"statue": "the zero_statue prop"}
beats[21]["shots"] = [{"at": 0, "on": "pax", "size": "medium", "height": "chest", "az": 55},
                      {"at": "w4", "on": "pax", "size": "medium", "height": "chest", "az": -55}]
beats[21]["not_shown"] = {"popped": "the message sign pops in"}

# Zero Zone two-shots: Pax screen-left, Brick screen-right, both cheated 45 deg toward the lens
P0, BR0, J0 = (-2.2, -7.0), (2.2, -7.0), (6.5, -4.5)
for k in range(23, 34):
    pl = beats[k]["place"]
    if "pax" in pl and k != 23:
        pl["pax"] = [P0[0], P0[1], -45]
    if "brick" in pl and k not in (23, 29, 31):
        pl["brick"] = [BR0[0], BR0[1], 45]
    if "juno" in pl and k != 23:
        pl["juno"] = [J0[0], J0[1], 30]
beats[23]["place"] = {"pax": [P0[0], P0[1], 0], "brick": [2.2, 12.0, 180], "juno": [5.2, 12.5, 180]}
beats[23]["do"][2]["to"] = [2.2, 1.0]
beats[23]["do"][3]["to"] = [5.2, 1.5]
beats[23]["shots"][1] = {"at": "w4", "on": "brick", "size": "wide", "height": "chest", "az": 0, "follow": True}
two = ((0.0, -7.0, 3.2), (9.5, 3.0, 6.5))
beats[25]["shots"][0] = frame_shot(beats[25], "fight", *two)
beats[28]["shots"][0] = frame_shot(beats[28], "swap", (0.0, -7.0, 6.0), (9.0, 3.0, 7.0), sz="medium")
beats[28]["not_shown"] = {"flew": "the LEVEL 100 tag flies from his head to mine (moving sign)"}
beats[28]["signs"][0]["path"] = [["w1", BR0[0], BR0[1], 8.0], ["w4", 0.0, -6.0, 11.5], ["w7", P0[0], P0[1], 8.2],
                                 ["w12", P0[0], P0[1], 6.9]]
beats[28]["signs"][1]["path"] = [["w7", P0[0], P0[1], 6.9], ["w11", 0.0, -6.0, 9.5], ["w13", BR0[0], BR0[1], 8.0]]
beats[29]["place"]["brick"] = [BR0[0], BR0[1], 0]
beats[29]["props"][0]["pos"] = [BR0[0], BR0[1] + 2.0, 0.0]
beats[29]["shots"].append({"at": "w4", "on": "prop:sword", "size": "medium", "height": "high", "az": 0})
beats[30]["place"]["juno"] = [P0[0] + 0.6, P0[1] + 1.4, -45]
beats[30]["place"]["juno2"] = [-6.5, -10.0, 30]
beats[30]["shots"][1] = frame_shot(beats[30], "flick2", (0.5, -7.0, 4.0), (10.0, 3.0, 8.0), at="w5", sz="wide")
beats[31]["place"]["brick"] = [BR0[0], BR0[1] + 2.0, 0]
beats[31]["signs"][1]["pos"] = [BR0[0], BR0[1] + 2.0, 9.6]
beats[31]["shots"][0] = frame_shot(beats[31], "fallin", (BR0[0], BR0[1] + 2.0, 6.0), (6.0, 3.0, 13.0), sz="wide")
beats[31]["not_shown"] = {"popped": "the message sign pops in over Brick"}
beats[33]["not_shown"] = {"run": "asked as the final question"}

for b in beats:                                  # moving props start where their path starts
    for pr in b.get("props", []):
        if pr.get("path") and "pos" not in pr:
            k = pr["path"][0]
            pr["pos"] = [k[1], k[2], k[4] if len(k) > 4 else 0.0]

plan = {"cast": CAST, "captions": "caps_high", "avoid_extras": AVOID, "beats": beats}
script = open(os.path.join(CLIP, "script.txt"), encoding="utf8").read().split()
words = [w for b in beats for w in b["text"].split()]
if words != script:
    for i, (a, c) in enumerate(zip(words, script)):
        if a != c:
            raise SystemExit("word %d differs: plan %r vs script %r" % (i, a, c))
    raise SystemExit("length differs: plan %d vs script %d" % (len(words), len(script)))
json.dump(plan, open(os.path.join(CLIP, "plan.json"), "w", encoding="utf8"), indent=1)
print("wrote", len(beats), "beats")
