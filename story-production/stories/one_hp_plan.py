"""Writes skills/town-story-engine/bounce/clips/one_hp/plan.json for "1 HP".

Kept in the repo (clips/ is gitignored) so the staging survives a fresh container:
    python story-production/stories/one_hp_plan.py
Characters: new mixes in story-production/stories/one_hp_cast.json (bounce/tools/mix_avatar.py).
"""
import json
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CLIP = os.path.join(ROOT, "skills", "town-story-engine", "bounce", "clips", "one_hp")

CAST = {"nico": "nico", "blaze": "blaze", "tikka": "tikka", "rook": "rook",
        "x1": "ohp_x1", "x2": "ohp_x2", "x3": "ohp_x3", "x4": "ohp_x4", "x5": "ohp_x5", "x6": "ohp_x6"}
AVOID = ["red", "jax", "mom", "teacher_f", "misshush", "ozzie", "wren", "coach_boulder", "trent", "kevin", "theo",
         "lily", "milo", "ivy", "dex", "ben", "zoe", "kai", "nora", "remy", "fogg", "mayor", "doctor", "rosa",
         "teacher", "principal"]
LOBBY, LAVA = "lobby", "lava_obby"
GREEN, RED, GOLD, CYAN = "#22c55e", "#ef4444", "#facc15", "#22d3ee"


def B(text, set_, place, do=(), **kw):
    b = {"text": text, "set": set_, "place": place, "do": list(do), "life": [0, 0]}
    b.update(kw)
    return b


def hp(who, text, color=GREEN, show=0, hide=None, flicker=None, size=0.45, z=6.6):
    s = {"text": text, "over": who, "show": show, "color": color, "size": size, "z": z, "sfx": None}
    if hide is not None:
        s["hide"] = hide
    if flicker:
        s["flicker"] = flicker
    return s


def glitch(who, show=0, size=0.17, z=5.75):
    return {"text": "1 HP PASSIVE: REFLECT x1000", "over": who, "show": show, "color": CYAN, "size": size, "z": z,
            "sfx": None}


def pixels(x, y, t, n=12, name="pixel", z=2.5):
    """A burst of glowing cubes flying out from (x, y, z) at t (seconds from the beat start or "wN")."""
    out = []
    for k in range(n):
        a = 2 * math.pi * k / n
        r = 3.0 + (k % 3)
        out.append({"prop": "pixel" if k % 2 else "pixel_blue", "name": "%s%d" % (name, k), "show": t,
                    "path": [[t, x, y, 0, z, 0], [_plus(t, 0.7), x + r * math.cos(a), y + 0.5 * r * math.sin(a), 90,
                                                  z + 1.5 + (k % 4), 90]]})
    return out


def _plus(t, d):
    if isinstance(t, (int, float)):
        return t + d
    return "%s+%s" % (t, d) if "+" not in t else "%s+%s" % (t.split("+")[0], float(t.split("+")[1]) + d)


def snow(name, x0, y0, x1, y1, t0, t1, z0=3.2, z1=3.0):
    return {"prop": "snowball", "name": name, "show": t0, "hide": t1,
            "path": [[t0, x0, y0, 0, z0, 0], [t1, x1, y1, 0, z1, 0]]}


beats = [
    # 0 hook: a player's bar hits 0 and he bursts into pixels in the first second
    B("In this world, if your HP hits zero, your account is deleted.", LOBBY,
      {"x2": [0.0, -2.0, 0], "x1": [-5.0, 0.5, 25]},
      [{"who": "x2", "do": "face", "face": "terror", "at": 0}, {"who": "x2", "do": "vanish", "at": 0.45},
       {"who": "x1", "do": "shock", "at": 0.6}],
      signs=[hp("x2", "0 HP", RED, show=0, hide=0.45)],
      props=pixels(0.0, -2.0, 0.45),
      sfx=[["ui_glitch", 0.45, 0.8]],
      shots=[{"at": 0, "on": "x2", "size": "medium", "height": "chest", "az": 0},
             {"at": "w6", "on": "x1", "size": "medium", "height": "chest", "az": -20}]),
    B("Forever.", LOBBY, {"x1": [-5.0, 0.5, 25]},
      [{"who": "x1", "do": "face", "face": "sad", "at": 0}],
      signs=[{"text": "ACCOUNT DELETED", "pos": [0.0, -2.0, 4.0], "show": 0, "color": RED, "size": 0.8, "sfx": "ui_error"}],
      frames=[{"name": "deleted", "pos": [0.0, -2.0, 4.0], "size": [12.0, 1.0, 2.5]}],
      shots=[{"at": 0, "on": "prop:deleted", "size": "medium", "height": "chest", "az": 0}]),
    # 2-4 the world
    B("Everyone spawns with HP floating over their head.", LOBBY,
      {"x3": [-6.0, -1.0, 15], "x4": [6.0, -1.0, -15], "x5": [0.0, -2.0, 0]},
      [{"who": "x5", "do": "pop", "at": "w1"}, {"who": "x5", "do": "wave", "at": "w4", "face": "happy"}],
      signs=[hp("x3", "10,000 HP"), hp("x4", "10,000 HP"), hp("x5", "10,000 HP", show="w1+0.2")],
      shots=[{"at": 0, "on": ["x3", "x4"], "size": "wide", "height": "chest", "az": 0}]),
    B("Most players get ten thousand.", LOBBY,
      {"x3": [-1.0, 0.0, 0]},
      [{"who": "x3", "do": "pose", "pose": "flex_r", "face": "grin", "at": "w2"}],
      signs=[hp("x3", "10,000 HP")],
      shots=[{"at": 0, "on": "x3", "size": "medium", "height": "chest", "az": 10}]),
    B("Rich kids buy extra hearts with Robux, so nothing can touch them.", LOBBY,
      {"blaze": [-13.0, -6.5, 0]},
      [{"who": "blaze", "do": "face", "face": "smug", "at": "w3"},
       {"who": "blaze", "do": "pose", "pose": "flex_l", "at": "w8"}],
      signs=[hp("blaze", "+50,000 HP", GOLD, show="w4")],
      sfx=[["ui_confirm", "w4", 0.6]],
      shots=[{"at": 0, "on": "blaze", "size": "medium", "height": "chest", "az": 15}]),
    # 5-6 zero = goodbye
    B("Zero HP isn't game over. It's goodbye.", LOBBY,
      {"x4": [2.0, 0.0, 0]},
      [{"who": "x4", "do": "face", "face": "worried", "at": 0}, {"who": "x4", "do": "vanish", "at": "w4"},
       ],
      signs=[hp("x4", "0 HP", RED, show=0, hide="w4")],
      props=pixels(2.0, 0.0, "w4"), sfx=[["ui_glitch", "w4", 0.8]],
      shots=[{"at": 0, "on": "x4", "size": "medium", "height": "chest", "az": -10}]),
    # 7-10 I spawn with 1 HP
    B("When I spawned in, the whole lobby went silent.", LOBBY,
      {"nico": [0.0, -2.0, 0], "x1": [-6.0, 1.0, 30], "x3": [6.0, 1.0, -30], "x5": [-3.0, 4.0, 10]},
      [{"who": "nico", "do": "pop", "at": "w2"},
       {"who": "x1", "do": "shock", "at": "w6"}, {"who": "x3", "do": "face", "face": "shock", "at": "w6"},
       {"who": "x5", "do": "face", "face": "shock", "at": "w7"}],
      signs=[hp("x1", "10,000 HP"), hp("x3", "10,000 HP")],
      shots=[{"at": 0, "on": "nico", "size": "medium", "height": "chest", "az": 10},
             {"at": "w5", "on": ["x1", "x3"], "size": "wide", "height": "chest", "az": 0}]),
    B("Above my head, in tiny flickering red, it said one HP.", LOBBY,
      {"nico": [0.0, -2.0, 0]},
      [{"who": "nico", "do": "look", "nod": -25, "at": "w1"}, {"who": "nico", "do": "face", "face": "worried", "at": "w8"}],
      signs=[hp("nico", "1 HP", RED, show=0, flicker=0.12, size=0.35)],
      shots=[{"at": 0, "on": "nico", "size": "medium", "height": "high", "az": 0}]),
    B("One.", LOBBY, {"nico": [0.0, -2.0, 0]},
      [{"who": "nico", "do": "face", "face": "terror", "at": 0}],
      signs=[hp("nico", "1 HP", RED, show=0, flicker=0.1, size=0.35)],
      shots=[{"at": 0, "on": "nico", "size": "close", "height": "chest", "az": -10}]),
    B("Under it was some glitchy little text, but nobody reads the small print.", LOBBY,
      {"nico": [0.0, -2.0, 0], "x1": [-5.0, 1.0, 25]},
      [{"who": "nico", "do": "face", "face": "sus", "at": "w4"}, {"who": "x1", "do": "pose", "pose": "shrug", "at": "w8"}],
      signs=[hp("nico", "1 HP", RED, show=0, flicker=0.12, size=0.35), glitch("nico")],
      shots=[{"at": 0, "on": "nico", "size": "close", "height": "high", "az": 0},
             {"at": "w8", "on": "x1", "size": "medium", "height": "chest", "az": -15}]),
    # 11-12 raindrop, tripping
    B("A single raindrop could delete me. Tripping could delete me.", LOBBY,
      {"nico": [0.0, -2.0, 0]},
      [{"who": "nico", "do": "face", "face": "terror", "at": "w2"}, {"who": "nico", "do": "shock", "at": "w3"},
       {"who": "nico", "do": "pose", "pose": "hands_on_head", "at": "w6", "face": "scream"}],
      props=[{"prop": "raindrop", "name": "raindrop", "path": [[0, 0.9, -1.5, 0, 14.0, 0], ["w3", 0.9, -1.5, 0, 0.0, 0]]}],
      signs=[hp("nico", "1 HP", RED, show=0, flicker=0.12, size=0.35)],
      sfx=[["hit_soft_light", "w3", 0.7]],
      shots=[{"at": 0, "on": "nico", "size": "medium", "height": "chest", "az": 20},
             {"at": "w6", "on": "nico", "size": "medium", "height": "ground", "az": -20}],
      not_shown={"tripping": "said as a fear; he freezes, hands on head"}),
    # 13-15 the squad
    B("I'm Nico, and my own squad thought it was hilarious.", LOBBY,
      {"nico": [-5.0, -1.0, -30], "blaze": [1.5, -2.0, 15], "tikka": [4.5, -1.0, 10], "rook": [7.5, -2.0, 0]},
      [{"who": "nico", "do": "wave", "at": "w0", "face": "worried"},
       {"who": "blaze", "do": "face", "face": "grin", "at": "w7"}, {"who": "tikka", "do": "face", "face": "joy", "at": "w7"},
       {"who": "rook", "do": "face", "face": "grin", "at": "w8"}],
      shots=[{"at": 0, "on": "nico", "size": "medium", "height": "chest", "az": 15},
             {"at": "w5", "on": ["blaze", "rook"], "size": "wide", "height": "chest", "az": -10}]),
    B("Blaze bought fifty thousand HP on day one.", LOBBY,
      {"blaze": [0.0, -2.0, 0]},
      [{"who": "blaze", "do": "pose", "pose": "flex_r", "face": "smug", "at": "w1"}],
      signs=[hp("blaze", "50,000 HP", GOLD, show=0)],
      shots=[{"at": 0, "on": "blaze", "size": "medium", "height": "ground", "az": -15}]),
    B("He picked up a snowball and smiled.", LOBBY,
      {"blaze": [0.0, -2.0, 0]},
      [{"who": "blaze", "do": "hold", "item": "snowball", "at": "w2"}, {"who": "blaze", "do": "face", "face": "evil", "at": "w6"}],
      signs=[hp("blaze", "50,000 HP", GOLD, show=0)],
      shots=[{"at": 0, "on": "blaze", "size": "close", "height": "chest", "az": 10}]),
    # 16-18 snowballs
    B("Tikka and Rook joined in. Snowballs everywhere. One missed my face by an inch.", LOBBY,
      {"tikka": [-3.0, 0.0, -60], "rook": [3.0, 0.0, 60], "nico": [-12.0, -5.0, -45]},
      [{"who": "tikka", "do": "hold", "item": "snowball", "at": 0, "until": "w5"},
       {"who": "rook", "do": "hold", "item": "snowball", "at": 0, "until": "w5"},
       {"who": "tikka", "do": "face", "face": "evil", "at": "w1"}, {"who": "rook", "do": "face", "face": "grin", "at": "w3"},
       {"who": "nico", "do": "face", "face": "terror", "at": "w7"}, {"who": "nico", "do": "shock", "at": "w8"}],
      props=[snow("s1", -3.0, 0.0, -12.0, -5.0, "w5", "w6"), snow("s2", 3.0, 0.0, -11.0, -6.0, "w5+0.15", "w6+0.2"),
             snow("s3", -3.0, 0.0, -13.0, -4.0, "w6", "w7"), snow("s4", 3.0, 0.0, -12.6, -5.2, "w7", "w8+0.1", z1=4.4)],
      shots=[{"at": 0, "on": ["tikka", "rook"], "size": "wide", "height": "chest", "az": 0},
             {"at": "w7", "on": "nico", "size": "close", "height": "chest", "az": 30}]),
    # 19 into the obby
    B("I ran straight into the Forbidden Obby,", LOBBY,
      {"nico": [3.0, 2.0, 120]},
      [{"who": "nico", "do": "run", "to": [13.0, -11.0], "at": 0, "face": "terror"}],
      shots=[{"at": 0, "on": "nico", "size": "wide", "height": "chest", "az": 20, "follow": True}]),
    B("where nobody goes, because the lava never stops boiling.", LAVA,
      {"nico": [-24.0, -1.0, -90]},
      [{"who": "nico", "do": "run", "to": [-16.0, -1.0], "at": 0}],
      frames=[{"name": "lava", "pos": [-6.0, -6.0, -15.0], "size": [30.0, 20.0, 2.0]}],
      shots=[{"at": 0, "on": "nico", "size": "wide", "height": "chest", "az": 25, "follow": True},
             {"at": "w5", "on": "prop:lava", "size": "wide", "height": "high", "az": 0}]),
    # 20-22 the bridge
    B("Halfway across the bridge, the planks started falling.", LAVA,
      {"nico": [-8.0, -1.0, -90]},
      [{"who": "nico", "do": "run", "to": [3.5, -1.0], "at": 0}, {"who": "nico", "do": "face", "face": "terror", "at": "w5"}],
      props=[{"prop": "plank", "name": "planks", "pos": [6.2, -1.0, -0.4],
              "path": [[0, 6.2, -1.0, 0, -0.4, 0], ["w6", 6.2, -1.0, 0, -0.4, 0], ["w6+1.2", 6.6, -1.2, 40, -16.0, 70]]},
             {"prop": "plank", "name": "plank2", "pos": [8.3, -1.0, -0.4],
              "path": [[0, 8.3, -1.0, 0, -0.4, 0], ["w5", 8.3, -1.0, 0, -0.4, 0], ["w5+1.2", 8.8, -0.6, -30, -16.0, -60]]}],
      sfx=[["wood_knock", "w5", 0.7], ["wood_knock", "w6", 0.7]],
      shots=[{"at": 0, "on": "nico", "size": "medium", "height": "chest", "az": 30, "follow": True},
             {"at": "w5", "on": "prop:planks", "size": "wide", "height": "high", "az": 10}]),
    B("Dead end. Below me, the lava bubbled like it was hungry.", LAVA,
      {"nico": [3.5, -1.0, 0]},
      [{"who": "nico", "do": "face", "face": "terror", "at": 0}, {"who": "nico", "do": "look", "nod": 30, "at": "w2"}],
      frames=[{"name": "lava", "pos": [5.0, -1.0, -15.0], "size": [16.0, 10.0, 2.0]}],
      signs=[hp("nico", "1 HP", RED, show=0, flicker=0.12, size=0.35)],
      shots=[{"at": 0, "on": "nico", "size": "medium", "height": "chest", "az": -15},
             {"at": "w2", "on": "prop:lava", "size": "medium", "height": "high", "az": 0}]),
    # 23-25 Blaze with the laser gun
    B("Behind me, Blaze stepped onto the bridge with a laser gun.", LAVA,
      {"blaze": [-16.0, -1.0, -90], "nico": [3.5, -1.0, 90]},
      [{"who": "blaze", "do": "walk", "to": [-6.0, -1.0], "at": 0},
       {"who": "blaze", "do": "hold", "item": "laser_gun", "at": "w6"},
       {"who": "nico", "do": "face", "face": "shock", "at": "w2"}],
      shots=[{"at": 0, "on": "blaze", "size": "medium", "height": "ground", "az": -30, "follow": True},
             {"at": "w6", "on": "blaze", "size": "medium", "height": "chest", "az": -40}]),
    B('"One shot," he said. "Bye, Nico."', LAVA,
      {"blaze": [-6.0, -1.0, -60]},
      [{"who": "blaze", "do": "hold", "item": "laser_gun", "at": 0},
       {"who": "blaze", "do": "face", "face": "talk", "at": 0}, {"who": "blaze", "do": "face", "face": "evil", "at": "w4"}],
      signs=[hp("blaze", "50,000 HP", GOLD, show=0)],
      shots=[{"at": 0, "on": "blaze", "size": "close", "height": "chest", "az": -30}]),
    # 26-29 flicker, shaking, Blaze laughs
    B('My HP bar flickered. My hands were shaking. Blaze laughed. "Nobody survives with one HP."', LAVA,
      {"nico": [3.5, -1.0, 60], "blaze": [-6.0, -1.0, -60]},
      [{"who": "nico", "do": "face", "face": "terror", "at": 0}, {"who": "nico", "do": "rumble", "at": "w4", "until": "w7", "amp": 0.05},
       {"who": "nico", "do": "pose", "pose": "cover", "at": "w4"},
       {"who": "blaze", "do": "hold", "item": "laser_gun", "at": 0},
       {"who": "blaze", "do": "face", "face": "grin", "at": "w7"}],
      signs=[hp("nico", "1 HP", RED, show=0, flicker=0.08, size=0.35)],
      shots=[{"at": 0, "on": "nico", "size": "close", "height": "high", "az": 20},
             {"at": "w7", "on": "blaze", "size": "medium", "height": "chest", "az": -30}],
      not_shown={"hands": "Nico shakes (rumble) with his arms up in front of him"}),
    # 30-32 the small print
    B("That's when I finally read the small print.", LAVA,
      {"nico": [3.5, -1.0, 30]},
      [{"who": "nico", "do": "look", "nod": -25, "at": "w2"}, {"who": "nico", "do": "face", "face": "sus", "at": "w4"}],
      signs=[hp("nico", "1 HP", RED, show=0, flicker=0.12, size=0.35), glitch("nico")],
      shots=[{"at": 0, "on": "nico", "size": "close", "height": "high", "az": 10}]),
    B("One HP Passive. Reflects one hundred percent of incoming damage, times a thousand.", LAVA,
      {"nico": [3.5, -1.0, 30]},
      [{"who": "nico", "do": "face", "face": "shock", "at": "w3"}, {"who": "nico", "do": "face", "face": "grin", "at": "w10"}],
      signs=[{"text": "1 HP PASSIVE", "pos": [3.5, -1.0, 7.4], "show": 0, "color": CYAN, "size": 0.7, "sfx": "ui_glitch"},
             {"text": "REFLECT 100% x1000", "pos": [3.5, -1.0, 5.9], "show": "w3", "color": CYAN, "size": 0.55,
              "sfx": "ui_maximize"}],
      shots=[{"at": 0, "on": "nico", "size": "medium", "height": "chest", "az": 0},
             {"at": "w9", "on": "nico", "size": "close", "height": "chest", "az": -15}]),
    # 33-35 the shot reflects
    B("Blaze pulled the trigger.", LAVA,
      {"blaze": [-6.0, -1.0, -90], "nico": [3.5, -1.0, 60]},
      [{"who": "blaze", "do": "hold", "item": "laser_gun", "at": 0}, {"who": "blaze", "do": "face", "face": "evil", "at": 0}],
      props=[{"prop": "laser_bolt", "name": "laser", "show": "w2",
              "path": [["w2", -4.0, -1.0, 90, 3.0, 0], ["w3+0.2", 2.5, -1.0, 90, 3.0, 0]]}],
      sfx=[["whoosh", "w2", 0.9], ["ui_maximize", "w2", 0.6]],
      shots=[{"at": 0, "on": "blaze", "size": "medium", "height": "chest", "az": -50},
             {"at": "w2", "on": ["blaze", "nico"], "size": "wide", "height": "chest", "az": 0}]),
    B("The laser hit my chest and bounced straight back.", LAVA,
      {"blaze": [-6.0, -1.0, -90], "nico": [3.5, -1.0, 60]},
      [{"who": "nico", "do": "pose", "pose": "both_arms_up", "face": "shock", "at": "w3"},
       {"who": "blaze", "do": "face", "face": "terror", "at": "w6"}],
      props=[{"prop": "laser_bolt", "name": "laser", "path": [[0, -1.0, -1.0, 90, 3.0, 0], ["w3", 2.6, -1.0, 90, 3.0, 0],
                                                               ["w6", -5.0, -1.0, 90, 3.2, 0]], "hide": "w6+0.1"}],
      sfx=[["metal_heavy", "w3", 0.8], ["whoosh", "w4", 0.9]],
      shots=[{"at": 0, "on": "nico", "size": "medium", "height": "chest", "az": 15},
             {"at": "w5", "on": "blaze", "size": "medium", "height": "chest", "az": -40}]),
    B("Fifty thousand HP, gone in one second.", LAVA,
      {"blaze": [-6.0, -1.0, 0]},
      [{"who": "blaze", "do": "shock", "at": 0}, {"who": "blaze", "do": "face", "face": "terror", "at": "w3"}],
      signs=[hp("blaze", "50,000 HP", GOLD, show=0, hide="w3"), hp("blaze", "0 HP", RED, show="w4")],
      sfx=[["ui_error", "w4", 0.8]],
      shots=[{"at": 0, "on": "blaze", "size": "close", "height": "chest", "az": 0}]),
    # 36-37 deleted
    B("Account deleted. His avatar burst into a million tiny pixels.", LAVA,
      {"blaze": [-6.0, -1.0, 0]},
      [{"who": "blaze", "do": "face", "face": "terror", "at": 0}, {"who": "blaze", "do": "vanish", "at": "w4"}],
      signs=[{"text": "ACCOUNT DELETED", "pos": [-6.0, -1.0, 7.2], "show": 0, "color": RED, "size": 0.7, "sfx": "ui_error"}],
      props=pixels(-6.0, -1.0, "w4", n=16), sfx=[["ui_glitch", "w4", 1.0]],
      shots=[{"at": 0, "on": "blaze", "size": "medium", "height": "chest", "az": 0}]),
    # 38 Tikka and Rook drop their snowballs (watching from the start platform)
    B("Tikka and Rook dropped their snowballs.", LAVA,
      {"tikka": [-24.0, -2.5, -10], "rook": [-20.5, 0.5, 15]},
      [{"who": "tikka", "do": "hold", "item": "snowball", "at": 0, "until": "w3"},
       {"who": "rook", "do": "hold", "item": "snowball", "at": 0, "until": "w3"},
       {"who": "tikka", "do": "face", "face": "shock", "at": "w3"}, {"who": "rook", "do": "face", "face": "shock", "at": "w3"}],
      props=[snow("d1", -23.0, -2.0, -23.0, -1.5, "w3", "w4", z0=3.0, z1=0.4),
             snow("d2", -19.5, 1.0, -19.5, 1.5, "w3", "w4", z0=3.0, z1=0.4)],
      shots=[{"at": 0, "on": ["tikka", "rook"], "size": "medium", "height": "chest", "az": 0}]),
    # 39-40 the server begs
    B("Now the whole server is begging to join my team.", LOBBY,
      {"nico": [0.0, -2.0, 0], "tikka": [-5.0, 2.0, -150], "rook": [5.0, 2.0, 150], "x1": [-8.0, 0.0, -120],
       "x3": [8.0, 0.0, 120], "x5": [-2.5, 4.0, 175], "x6": [2.5, 4.0, -175]},
      [{"who": "nico", "do": "pose", "pose": "arms_crossed", "face": "smug", "at": 0, "keep": True},
       {"who": "tikka", "do": "pose", "pose": "hold_forward", "face": "cry", "at": "w5", "keep": True},
       {"who": "rook", "do": "pose", "pose": "hold_forward", "face": "sob", "at": "w5", "keep": True},
       {"who": "x1", "do": "pose", "pose": "hold_forward", "face": "teary", "at": "w6", "keep": True},
       {"who": "x3", "do": "pose", "pose": "hold_forward", "face": "teary", "at": "w6", "keep": True}],
      signs=[hp("nico", "1 HP", RED, show=0, size=0.35)],
      shots=[{"at": 0, "on": "nico", "size": "wide", "height": "high", "az": 0},
             {"at": "w5", "on": "nico", "size": "medium", "height": "ground", "az": -10}]),
    B("Should I forgive them, or wipe the lobby?", LOBBY,
      {"nico": [0.0, -2.0, 0]},
      [{"who": "nico", "do": "pose", "pose": "arms_crossed", "face": "smug", "at": 0, "keep": True},
       {"who": "nico", "do": "face", "face": "evil", "at": "w5"}],
      signs=[hp("nico", "1 HP", RED, show=0, size=0.35), glitch("nico")],
      shots=[{"at": 0, "on": "nico", "size": "close", "height": "chest", "az": 0}]),
]

# ---- round 1 (check)
beats[6]["place"]["x5"] = [-2.5, -7.0, 0]
beats[14]["place"]["tikka"] = [-3.0, 0.0, 60]
beats[14]["place"]["rook"] = [2.5, 1.5, 50]
beats[14]["shots"][0] = {"at": 0, "on": ["tikka", "rook"], "size": "wide", "height": "chest", "az": -20}
beats[15]["frames"] = [{"name": "arch", "pos": [13.0, -12.0, 4.5], "size": [8.0, 1.5, 9.0]}]
beats[15]["shots"] = [{"at": 0, "on": "prop:arch", "size": "wide", "height": "chest", "az": 0}]
beats[17]["not_shown"] = {"falling": "the planks fall (prop paths into the lava)"}
beats[24]["shots"][1] = {"at": "w2", "on": "blaze", "size": "wide", "height": "chest", "az": -60}
beats[29]["place"].update({"tikka": [-4.5, 3.0, -150], "rook": [4.5, 3.0, 150], "x1": [-9.0, -0.5, -120],
                           "x3": [9.0, -0.5, 120], "x5": [-3.0, -6.5, 10], "x6": [3.0, -6.5, -10]})

# ---- round 2 (cloud test renders): shot az is relative to the subject's facing, so Nico faces the camera on the
# bridge (yaw 20) and Blaze stays out of his shots; the "hungry lava" shot looks down past Nico
for k in (21, 22, 23, 24, 25):
    beats[k]["place"]["nico"][2] = 20
beats[18]["shots"][1] = {"at": "w2", "on": "nico", "size": "wide", "height": "high", "az": 10}
beats[18]["frames"] = []

for b in beats:                                  # moving props start where their path starts
    for pr in b.get("props", []):
        if pr.get("path") and "pos" not in pr:
            k = pr["path"][0]
            pr["pos"] = [k[1], k[2], k[4] if len(k) > 4 else 0.0]

plan = {"cast": CAST, "captions": "caps_high", "avoid_extras": AVOID, "beats": beats}
script = open(os.path.join(CLIP, "script.txt"), encoding="utf8").read().split()
words = [w for b in beats for w in b["text"].split()]
assert words == script, "beat texts must match script.txt word for word"
json.dump(plan, open(os.path.join(CLIP, "plan.json"), "w", encoding="utf8"), indent=1)
print("wrote", len(beats), "beats")
