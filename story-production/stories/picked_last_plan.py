"""Writes skills/town-story-engine/bounce/clips/picked_last/plan.json for "Picked LAST = Launched into SPACE".

Kept in the repo (clips/ is gitignored) so the staging survives a fresh container:
    python story-production/stories/picked_last_plan.py
Characters are new mixes (story-production/stories/picked_last_cast.json, bounce/tools/mix_avatar.py).
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CLIP = os.path.join(ROOT, "skills", "town-story-engine", "bounce", "clips", "picked_last")

CAST = {"ozzie": "ozzie", "wren": "wren", "coach": "coach_boulder", "trent": "trent", "kevin": "kevin",
        "cap2": "theo", "k1": "lily", "k2": "milo", "k3": "ivy", "k4": "dex"}
# faces already used in earlier stories (or the heads our new mixes are built on): never as background extras
AVOID = ["red", "jax", "mom", "teacher_f", "misshush", "nora", "remy", "zoe", "fogg", "kai", "ben", "tess",
         "lily", "dad", "principal", "mia"]
CLOCK = [-2.0, -13.45, 8.9]                       # gym wall clock (centre z 10.5)
BELL = [15.0, -13.3, 12.4]                        # school bell (centre z 13.4)
GYM, SPACE = "gym", "space"


def B(text, set_, place, do=(), **kw):
    b = {"text": text, "set": set_, "place": place, "do": list(do), "life": [0, 0]}
    b.update(kw)
    return b


def clock(kind):
    return {"prop": kind, "name": "clock", "pos": CLOCK, "yaw": 0}


def bell():
    return {"prop": "school_bell", "name": "bell", "pos": BELL, "yaw": 0}


# the line-up for picking (y -5, facing the camera) and Trent's team corner (screen-left)
LINE = {"k1": [-6.0, -5.0, 0], "k2": [-3.0, -5.0, 0], "ozzie": [0.0, -5.0, 0], "k3": [3.0, -5.0, 0],
        "wren": [6.0, -5.0, 0]}
TRENT = [-10.0, -1.0, -55]
COACH = [9.0, 0.0, 55]
TEAM = [[-13.5, -3.0], [-12.0, -5.0], [-14.5, -6.0], [-11.0, -3.5]]


def line(*who):
    return {w: LINE[w] for w in who}


beats = [
    # 0 hook: a kid alone in the centre circle rockets through the roof in the first second
    B("In this town, whoever's picked last in gym gets launched into space.", GYM,
      {"k4": [0.0, -3.0, 0], "k1": [-5.5, -1.0, 25], "trent": [5.5, -1.0, -25]},
      [{"who": "k4", "do": "face", "face": "terror", "at": 0},
       {"who": "k4", "do": "launch", "at": 0.35},
       {"who": "k1", "do": "shock", "at": 0.6}, {"who": "trent", "do": "face", "face": "smug", "at": "w5"},
       {"who": "k1", "do": "look", "nod": -25, "at": "w8"}],
      shots=[{"at": 0, "on": "k4", "size": "medium", "height": "ground", "az": 0},
             {"at": "w4", "on": ["k1", "trent"], "size": "wide", "height": "ground", "az": -15}],
      sfx=[["whoosh", "w9", 0.6]]),
    # 1 captains pick
    B("Every Friday, two captains pick teams.", GYM,
      dict(line("k1", "k2", "ozzie", "k3"), trent=TRENT, cap2=[10.0, -1.0, 55]),
      [{"who": "trent", "do": "point", "xy": [-3.0, -5.0], "at": "w3"},
       {"who": "cap2", "do": "point", "xy": [3.0, -5.0], "at": "w4"}],
      shots=[{"at": 0, "on": ["k1", "k3"], "size": "wide", "height": "high", "az": 0},
             {"at": "w3", "on": "trent", "size": "medium", "height": "chest", "az": -25}]),
    # 2 last kid standing, whoosh, roof
    B("Last kid standing? Whoosh. Straight through the roof.", GYM,
      {"k2": [0.0, -3.0, 0]},
      [{"who": "k2", "do": "face", "face": "worried", "at": 0},
       {"who": "k2", "do": "rumble", "at": "w1", "until": "w3"},
       {"who": "k2", "do": "launch", "at": "w3"}],
      shots=[{"at": 0, "on": "k2", "size": "medium", "height": "chest", "az": 10},
             {"at": "w3", "on": "k2", "size": "wide", "height": "ground", "az": -10}]),
    # 3 the hole
    B("That's why our gym has a hole in it.", GYM,
      {"ozzie": [2.0, 1.0, 0]},
      [{"who": "ozzie", "do": "point", "xy": [0.0, -3.0], "at": "w2"}, {"who": "ozzie", "do": "look", "nod": -30, "at": "w2"}],
      frames=[{"name": "hole", "pos": [0.0, -3.0, 16.0], "size": [7.0, 7.0, 1.0]}],
      shots=[{"at": 0, "on": "prop:hole", "size": "medium", "height": "ground", "az": 0}]),
    # 4 Kevin in space
    B("And why nobody has seen Kevin since third grade.", SPACE,
      {"kevin": [0.0, 0.0, 0]},
      [{"who": "kevin", "do": "wave", "at": "w4", "face": "happy"}],
      flying={"kevin": 6.0},
      shots=[{"at": 0, "on": "kevin", "size": "medium", "height": "chest", "az": 15}]),
    # 5-6 me, the slowest
    B("I'm Ozzie, the slowest kid in school.", GYM,
      {"ozzie": [-12.0, 3.0, -90], "k1": [-14.0, 1.0, -90], "k3": [-15.0, 4.0, -90]},
      [{"who": "k1", "do": "run", "to": [12.0, 1.0], "at": 0}, {"who": "k3", "do": "run", "to": [12.0, 4.0], "at": 0.2},
       {"who": "ozzie", "do": "walk", "to": [-5.0, 3.0], "at": 0.3}, {"who": "ozzie", "do": "face", "face": "pain", "at": "w2"}],
      shots=[{"at": 0, "on": "ozzie", "size": "medium", "height": "chest", "az": 20, "follow": True}]),
    B("I've been picked second to last nine weeks in a row.", GYM,
      line("k1", "ozzie", "k3"),
      [{"who": "ozzie", "do": "face", "face": "sad", "at": 0}, {"who": "ozzie", "do": "pose", "pose": "shrug", "at": "w5"}],
      signs=[{"text": "9 WEEKS", "over": "ozzie", "show": "w6", "color": "#facc15"}],
      shots=[{"at": 0, "on": "ozzie", "size": "close", "height": "chest", "az": -15}]),
    # 7-8 Coach
    B("Coach Boulder loves Fridays.", GYM,
      {"coach": [3.0, 0.0, 0]},
      [{"who": "coach", "do": "hold", "item": "clipboard", "at": 0}, {"who": "coach", "do": "face", "face": "grin", "at": "w1"}],
      shots=[{"at": 0, "on": "coach", "size": "medium", "height": "ground", "az": 20}]),
    B("He polishes his whistle and counts down with a smile.", GYM,
      {"coach": [3.0, 0.0, 0]},
      [{"who": "coach", "do": "hold", "item": "whistle", "at": 0, "until": "w4"},
       {"who": "coach", "do": "loop", "kind": "scrub", "at": 0, "until": "w4"},
       {"who": "coach", "do": "face", "face": "evil", "at": "w5"}],
      signs=[{"text": "3", "over": "coach", "show": "w4", "hide": "w5", "color": "#ef4444"},
             {"text": "2", "over": "coach", "show": "w5", "hide": "w7", "color": "#ef4444"},
             {"text": "1", "over": "coach", "show": "w7", "color": "#ef4444"}],
      shots=[{"at": 0, "on": "coach", "size": "close", "height": "chest", "az": -20}]),
    # 9-10 the forgotten rule (the loophole, said like trivia)
    B("But there's one rule nobody remembers.", GYM,
      {"ozzie": [5.0, -9.0, 20]},
      [{"who": "ozzie", "do": "point", "xy": [7.0, -13.5], "at": "w2", "face": "sus"}],
      shots=[{"at": 0, "on": ["ozzie"], "size": "medium", "height": "chest", "az": -30}]),
    B("If the school bell rings before the last pick, the captain goes up instead.", GYM,
      {"trent": [9.0, -6.0, 0]},
      [{"who": "trent", "do": "face", "face": "shock", "at": "w10"}, {"who": "trent", "do": "fly", "h": 3.0, "at": "w11"},
       {"who": "trent", "do": "land", "at": "w13"}],
      props=[bell()],
      sfx=[["fire_alarm", "w3", 0.35]],
      shots=[{"at": 0, "on": "prop:bell", "size": "medium", "height": "chest", "az": 0},
             {"at": "w9", "on": "trent", "size": "medium", "height": "chest", "az": 15}]),
    # 11-12 never happened, 3:00 sharp
    B("Coach says it's never happened.", GYM,
      {"coach": [3.0, 0.0, 0]},
      [{"who": "coach", "do": "pose", "pose": "arms_crossed", "face": "smug", "at": 0},
       {"who": "coach", "do": "look", "turn": 25, "at": "w3"}],
      shots=[{"at": 0, "on": "coach", "size": "medium", "height": "chest", "az": 15}]),
    B("The bell rings at three o'clock sharp.", GYM,
      {},
      props=[clock("clock_300")],
      sfx=[["fire_alarm", "w5", 0.3]],
      shots=[{"at": 0, "on": "prop:clock", "size": "medium", "height": "chest", "az": 0}]),
    # 13-15 Wren, tiny
    B("This Friday, my little sister Wren joined big kid gym.", GYM,
      {"wren": [-12.0, 3.0, -90], "ozzie": [2.0, 0.0, 30]},
      [{"who": "wren", "do": "walk", "to": [-2.0, 1.0], "at": 0}, {"who": "wren", "do": "wave", "at": "w6", "face": "joy"},
       {"who": "ozzie", "do": "face", "face": "worried", "at": "w6"}],
      shots=[{"at": 0, "on": "wren", "size": "medium", "height": "chest", "az": 20, "follow": True},
             {"at": "w6", "on": ["wren", "ozzie"], "size": "medium", "height": "chest", "az": 0}]),
    B("She's tiny. She trips over her own shoelaces.", GYM,
      {"wren": [0.0, 0.0, 0], "k3": [-2.2, -0.5, 10], "k1": [2.2, -0.5, -10]},
      [{"who": "wren", "do": "walk", "to": [0.0, 2.0], "at": "w2"},
       {"who": "wren", "do": "fall", "face": "shock", "at": "w4"}],
      shots=[{"at": 0, "on": ["k3", "k1"], "size": "wide", "height": "chest", "az": 0},
             {"at": "w2", "on": "wren", "size": "medium", "height": "ground", "az": 25}]),
    B("And the captain was Trent.", GYM,
      {"trent": [0.0, 0.0, 0]},
      [{"who": "trent", "do": "pose", "pose": "arms_crossed", "face": "smug", "at": "w2", "keep": True}],
      shots=[{"at": 0, "on": "trent", "size": "medium", "height": "ground", "az": -15}]),
    # 16 picks
    B("Trent picked his friends. Then their friends. Then a kid who was asleep.", GYM,
      dict(line("k1", "k2", "ozzie", "k3", "wren"), trent=TRENT),
      [{"who": "trent", "do": "point", "xy": [-6.0, -5.0], "at": "w1"},
       {"who": "k1", "do": "walk", "to": TEAM[0], "at": "w2"},
       {"who": "trent", "do": "point", "xy": [3.0, -5.0], "at": "w4"},
       {"who": "k3", "do": "walk", "to": TEAM[1], "at": "w5"},
       {"who": "k2", "do": "sleep", "x": -3.0, "y": -5.0, "yaw": 90, "at": 0},
       {"who": "trent", "do": "point", "xy": [-3.0, -5.0], "at": "w9", "face": "smug"}],
      shots=[{"at": 0, "on": "trent", "size": "medium", "height": "chest", "az": -25},
             {"at": "w4", "on": ["k3", "trent"], "size": "wide", "height": "high", "az": 10},
             {"at": "w8", "on": "k2", "size": "medium", "height": "high", "az": 20}],
      not_shown={"friends": "the kids Trent points at walk over to his side"}),
    # 17 five left, three
    B("Five left. Three.", GYM,
      line("ozzie", "wren", "k3"),
      [{"who": "k3", "do": "walk", "to": [-12.0, -5.0], "at": "w2"}],
      signs=[{"text": "5 LEFT", "pos": [0.0, -5.0, 9.0], "show": 0, "hide": "w2", "color": "#facc15"},
             {"text": "3 LEFT", "pos": [0.0, -5.0, 9.0], "show": "w2", "color": "#f97316"}],
      shots=[{"at": 0, "on": ["ozzie", "wren"], "size": "wide", "height": "chest", "az": 0}]),
    # 18 just me and Wren
    B("Then it was just me and Wren.", GYM,
      {"ozzie": [-1.5, -5.0, 0], "wren": [1.5, -5.0, 0]},
      [{"who": "ozzie", "do": "face", "face": "worried", "at": "w3"}, {"who": "wren", "do": "face", "face": "teary", "at": "w5"}],
      shots=[{"at": 0, "on": ["ozzie", "wren"], "size": "wide", "height": "high", "az": 0},
             {"at": "w4", "on": ["ozzie", "wren"], "size": "medium", "height": "chest", "az": 10}]),
    # 19 Trent picks me
    B('Trent pointed at me. "Fine. Ozzie."', GYM,
      {"ozzie": [-1.5, -5.0, 0], "wren": [1.5, -5.0, 0], "trent": TRENT},
      [{"who": "trent", "do": "point", "xy": [-1.5, -5.0], "at": "w1", "face": "talk"},
       {"who": "trent", "do": "face", "face": "smug", "at": "w5"},
       {"who": "ozzie", "do": "walk", "to": [-8.5, -3.0], "at": "w5"}],
      shots=[{"at": 0, "on": "trent", "size": "medium", "height": "chest", "az": -30},
             {"at": "w5", "on": "ozzie", "size": "medium", "height": "chest", "az": 15}]),
    # 20-22 Wren alone, the floor rumbles, Coach raises the whistle
    B("Wren stood alone.", GYM,
      {"wren": [0.0, -3.0, 0]},
      [{"who": "wren", "do": "face", "face": "cry", "at": "w1"}],
      shots=[{"at": 0, "on": "wren", "size": "wide", "height": "high", "az": 0}]),
    B("The floor under her started to rumble.", GYM,
      {"wren": [0.0, -3.0, 0]},
      [{"who": "wren", "do": "rumble", "at": "w2", "until": "w6+0.6"}, {"who": "wren", "do": "face", "face": "terror", "at": "w4"}],
      shots=[{"at": 0, "on": "wren", "size": "medium", "height": "ground", "az": 10}]),
    B("Coach raised his whistle.", GYM,
      {"coach": [3.0, 0.0, 0]},
      [{"who": "coach", "do": "hold", "item": "whistle", "at": 0},
       {"who": "coach", "do": "face", "face": "evil", "at": "w1"}],
      shots=[{"at": 0, "on": "coach", "size": "close", "height": "ground", "az": -15}]),
    # 23 the clock, 2:58
    B("I looked at the clock. Two fifty eight. Oh shit.", GYM,
      {"ozzie": [-8.5, -3.0, 20]},
      [{"who": "ozzie", "do": "look", "nod": -20, "turn": -20, "at": "w1"},
       {"who": "ozzie", "do": "face", "face": "shock", "at": "w8"}],
      props=[clock("clock_258")],
      shots=[{"at": 0, "on": "ozzie", "size": "medium", "height": "chest", "az": 20},
             {"at": "w5", "on": "prop:clock", "size": "medium", "height": "chest", "az": 0},
             {"at": "w8", "on": "ozzie", "size": "close", "height": "chest", "az": -10}]),
    # 24-26 the run
    B("So I ran. The slowest kid in school, running faster than ever.", GYM,
      {"ozzie": [-12.0, -7.0, -90]},
      [{"who": "ozzie", "do": "run", "to": [-2.0, -7.0], "at": "w1"}, {"who": "ozzie", "do": "face", "face": "furious", "at": "w1"}],
      shots=[{"at": 0, "on": "ozzie", "size": "medium", "height": "chest", "az": 40, "follow": True},
             {"at": "w6", "on": "ozzie", "size": "close", "height": "ground", "az": -30, "follow": True}]),
    B("Past the bleachers.", GYM,
      {"ozzie": [-16.0, -4.0, -90]},
      [{"who": "ozzie", "do": "run", "to": [-4.0, -4.0], "at": 0, "face": "furious"}],
      shots=[{"at": 0, "on": "ozzie", "size": "wide", "height": "chest", "az": 30, "follow": True}]),
    B("Up the wall bars.", GYM,
      {"ozzie": [15.0, -12.4, 0]},
      [{"who": "ozzie", "do": "fly", "h": 7.5, "dur": 1.1, "at": 0},
       {"who": "ozzie", "do": "pose", "pose": "both_arms_up", "face": "furious", "at": 0}],
      props=[bell()],
      shots=[{"at": 0, "on": "ozzie", "size": "wide", "height": "chest", "az": -20, "follow": True}]),
    # 27-28 Coach yells, Trent laughs; I don't care
    B("Coach yelled. Trent laughed.", GYM,
      {"coach": [3.0, 0.0, -30], "trent": [-9.0, -1.0, -40]},
      [{"who": "coach", "do": "point", "xy": [15.0, -12.0], "face": "furious", "at": 0},
       {"who": "trent", "do": "face", "face": "grin", "at": "w2"}, {"who": "trent", "do": "pose", "pose": "hips", "at": "w2"}],
      shots=[{"at": 0, "on": "coach", "size": "medium", "height": "chest", "az": 10},
             {"at": "w2", "on": "trent", "size": "medium", "height": "chest", "az": -15}]),
    B("I didn't give a shit.", GYM,
      {"ozzie": [15.0, -12.4, 0]},
      [{"who": "ozzie", "do": "face", "face": "smug", "at": "w1"}],
      flying={"ozzie": 7.5}, props=[bell()],
      shots=[{"at": 0, "on": "ozzie", "size": "close", "height": "chest", "az": -15}]),
    # 29 ring the bell
    B("I grabbed the bell and rang it with both hands.", GYM,
      {"ozzie": [15.0, -12.4, 0]},
      [{"who": "ozzie", "do": "pose", "pose": "both_arms_up", "face": "grin", "at": "w1"},
       {"who": "ozzie", "do": "shock", "at": "w5"}],
      flying={"ozzie": 7.5}, props=[bell()],
      sfx=[["metal_heavy", "w1", 0.6], ["fire_alarm", "w5", 0.8]],
      shots=[{"at": 0, "on": ["ozzie", "prop:bell"], "size": "medium", "height": "chest", "az": -10}]),
    # 30-32 the rule fires on Trent
    B("The floor under Trent rumbled.", GYM,
      {"trent": [-9.0, -1.0, 0], "k1": [-12.5, -3.0, -20]},
      [{"who": "trent", "do": "rumble", "at": "w2", "until": "w4+0.6"}, {"who": "trent", "do": "face", "face": "shock", "at": "w3"}],
      shots=[{"at": 0, "on": "trent", "size": "medium", "height": "ground", "az": 10}]),
    B('"Wait, what the fuck?"', GYM,
      {"trent": [-9.0, -1.0, 0]},
      [{"who": "trent", "do": "rumble", "at": 0}, {"who": "trent", "do": "face", "face": "terror", "at": 0},
       {"who": "trent", "do": "pose", "pose": "hands_on_head", "at": "w1"}],
      shots=[{"at": 0, "on": "trent", "size": "close", "height": "chest", "az": -10}]),
    B("Whoosh. Straight through the roof.", GYM,
      {"trent": [0.0, -3.0, 0], "wren": [5.0, -1.0, -30]},
      [{"who": "trent", "do": "launch", "at": 0.1}, {"who": "wren", "do": "face", "face": "joy", "at": "w2"}],
      shots=[{"at": 0, "on": "trent", "size": "wide", "height": "ground", "az": 0},
             {"at": "w2", "on": "prop:hole", "size": "medium", "height": "ground", "az": 0}],
      frames=[{"name": "hole", "pos": [0.0, -3.0, 16.0], "size": [7.0, 7.0, 1.0]}]),
    # 33 the hug
    B("Wren hugged me so hard I couldn't breathe.", GYM,
      {"ozzie": [-1.6, 0.0, -60], "wren": [1.4, 0.0, 60]},
      [{"who": "wren", "do": "hug", "to": "ozzie", "at": "w1", "until": "w7", "face": "joy"},
       {"who": "ozzie", "do": "face", "face": "pain", "at": "w5"}],
      shots=[{"at": 0, "on": ["ozzie", "wren"], "size": "medium", "height": "chest", "az": 0}]),
    # 34-35 the kids pick the coach
    B("Next Friday, the kids got to pick the coach.", GYM,
      {"coach": [0.0, -4.0, 0], "wren": [-6.0, 1.0, -40], "ozzie": [-9.0, 0.5, -45], "k1": [6.0, 1.0, 40],
       "k3": [9.0, 0.5, 45]},
      [{"who": "wren", "do": "hold", "item": "clipboard", "at": 0}, {"who": "wren", "do": "face", "face": "smug", "at": "w5"},
       {"who": "coach", "do": "face", "face": "worried", "at": "w6"}],
      shots=[{"at": 0, "on": ["wren", "ozzie"], "size": "medium", "height": "chest", "az": -20},
             {"at": "w6", "on": "coach", "size": "medium", "height": "chest", "az": 10}]),
    B("Nobody picked Coach fucking Boulder.", GYM,
      {"coach": [0.0, -3.0, 0], "wren": [-6.0, 1.0, -40], "k1": [6.0, 1.0, 40]},
      [{"who": "coach", "do": "face", "face": "terror", "at": 0}, {"who": "coach", "do": "rumble", "at": 0.1, "until": "w4"},
       {"who": "coach", "do": "launch", "at": "w4"}],
      shots=[{"at": 0, "on": "coach", "size": "medium", "height": "chest", "az": 10},
             {"at": "w4", "on": "coach", "size": "wide", "height": "ground", "az": 0}]),
    # 36-37 the callback: Coach in space, waving through the hole
    B("Now he waves at us", SPACE,
      {"coach": [0.0, 0.0, 0], "trent": [-5.0, -3.0, 20], "kevin": [5.0, -4.0, -20]},
      [{"who": "coach", "do": "wave", "at": "w2", "face": "cry"}, {"who": "trent", "do": "face", "face": "sad", "at": 0},
       {"who": "kevin", "do": "wave", "at": "w1", "face": "happy"}],
      flying={"coach": 6.0, "trent": 7.0, "kevin": 8.0},
      shots=[{"at": 0, "on": ["coach", "trent", "kevin"], "size": "wide", "height": "chest", "az": 0}]),
    B("through the hole in the roof.", GYM,
      {"ozzie": [-2.0, 2.0, 0], "wren": [1.5, 2.0, 0]},
      [{"who": "ozzie", "do": "wave", "at": "w1", "face": "grin"}, {"who": "wren", "do": "wave", "at": "w2", "face": "joy"},
       {"who": "ozzie", "do": "look", "nod": -25, "at": 0}],
      frames=[{"name": "hole", "pos": [0.0, -3.0, 16.0], "size": [7.0, 7.0, 1.0]}],
      shots=[{"at": 0, "on": "prop:hole", "size": "medium", "height": "ground", "az": 0},
             {"at": "w3", "on": ["ozzie", "wren"], "size": "medium", "height": "chest", "az": 0}]),
]

# ---- round 1 (check): spacing, waivers, shots
LINE = {"k3": [-6.3, -5.0, 0], "k1": [-2.1, -5.0, 0], "ozzie": [2.1, -5.0, 0], "wren": [6.3, -5.0, 0],
        "k2": [-10.5, -5.0, 0]}
beats[1]["place"] = dict(line("k3", "k1", "ozzie", "wren"), trent=[-12.0, -1.0, -55], cap2=[12.0, -1.0, 55])
beats[1]["do"] = [{"who": "trent", "do": "point", "xy": [-6.3, -5.0], "at": "w3"},
                  {"who": "cap2", "do": "point", "xy": [6.3, -5.0], "at": "w4"}]
beats[1]["shots"][0]["on"] = ["k3", "wren"]
beats[2]["shots"][1] = {"at": "w3", "on": "prop:hole", "size": "medium", "height": "ground", "az": 0}
beats[2]["frames"] = [{"name": "hole", "pos": [0.0, -3.0, 16.0], "size": [7.0, 7.0, 1.0]}]
beats[5]["place"] = {"ozzie": [-12.0, 3.5, -90], "k1": [-14.0, 0.0, -90], "k3": [-15.0, -2.5, -90]}
beats[5]["do"][0]["to"] = [12.0, 0.0]
beats[5]["do"][1]["to"] = [12.0, -2.5]
beats[5]["do"][2]["to"] = [-5.0, 3.5]
beats[6]["place"] = line("k1", "ozzie", "wren")
beats[6]["place"]["wren"] = [6.3, -5.0, 0]
beats[13]["place"] = {"wren": [-12.0, 3.0, -90], "ozzie": [3.5, -1.0, 20]}
beats[13]["do"][0]["to"] = [-1.5, 0.5]
beats[13]["shots"][1]["az"] = -15
beats[14]["place"] = {"wren": [0.0, 0.0, 0], "k3": [-3.8, -0.5, 10], "k1": [3.8, -0.5, -10]}
beats[14]["shots"][1]["height"] = "chest"
beats[16]["place"] = dict(line("k3", "k1", "ozzie", "wren"), trent=[-12.0, -1.0, -55], k2=[-4.0, -9.5, 0])
beats[16]["do"] = [
    {"who": "trent", "do": "point", "xy": [-6.3, -5.0], "at": "w1"},
    {"who": "k3", "do": "walk", "to": [-14.0, -4.0], "at": "w2"},
    {"who": "trent", "do": "point", "xy": [-2.1, -5.0], "at": "w4"},
    {"who": "k1", "do": "walk", "to": [-11.0, -7.0], "at": "w5"},
    {"who": "k2", "do": "sleep", "x": -4.0, "y": -9.5, "yaw": 90, "at": 0},
    {"who": "trent", "do": "point", "xy": [-4.0, -9.5], "at": "w9", "face": "smug"}]
beats[16]["shots"] = [{"at": 0, "on": "trent", "size": "medium", "height": "chest", "az": -25},
                      {"at": "w4", "on": "trent", "size": "wide", "height": "high", "az": 15},
                      {"at": "w8", "on": "k2", "size": "medium", "height": "high", "az": 20}]
beats[17]["place"] = line("k1", "ozzie", "wren")
beats[17]["do"] = [{"who": "k1", "do": "walk", "to": [-12.0, -6.0], "at": "w1"}]
beats[18]["place"] = {"ozzie": [-2.1, -5.0, 0], "wren": [2.1, -5.0, 0]}
beats[19]["place"] = {"ozzie": [-2.1, -5.0, 0], "wren": [2.1, -5.0, 0], "trent": [-12.0, -1.0, -55]}
beats[19]["do"][0]["xy"] = [-2.1, -5.0]
beats[25]["not_shown"] = {"bleachers": "the gym set's bleachers (screen-left), he runs along them"}
beats[26]["not_shown"] = {"wall": "the gym set's wall bars he climbs (fly up beside them)"}
beats[28]["not_shown"] = {"give": "figure of speech (give a shit)"}
beats[29]["not_shown"] = {"hands": "both arms up on the bell (pose both_arms_up)"}
beats[33]["shots"][0]["az"] = -35
beats[34]["place"]["ozzie"] = [-9.5, 2.5, -45]
beats[34]["place"]["wren"] = [-5.5, 0.5, -40]
beats[37]["place"] = {"ozzie": [-2.3, 2.0, 0], "wren": [2.3, 2.0, 0]}

# ---- round 2 (check)
beats[5]["place"]["k3"] = [-15.0, -4.5, -90]
beats[5]["do"][1]["to"] = [12.0, -4.5]
beats[13]["shots"] = [{"at": 0, "on": "wren", "size": "medium", "height": "chest", "az": 20, "follow": True},
                      {"at": "w6", "on": "wren", "size": "medium", "height": "chest", "az": 10},
                      {"at": "w8", "on": "ozzie", "size": "close", "height": "chest", "az": -10}]
beats[14]["shots"][1]["size"] = "wide"
beats[16]["place"]["trent"] = [-12.0, 1.5, -55]
beats[33]["shots"] = [{"at": 0, "on": "wren", "size": "medium", "height": "chest", "az": 45}]

# ---- round 3 (cloud test renders): hook second shot, hole shots wider, bell above Ozzie's hands, space closer
beats[0]["shots"][1] = {"at": "w4", "on": "k1", "size": "medium", "height": "chest", "az": -15}
for k in (2, 32, 37):
    for sh in beats[k]["shots"]:
        if sh["on"] == "prop:hole":
            sh["size"] = "wide"
beats[26]["do"][0]["h"] = 5.5
for k in (28, 29):
    beats[k]["flying"] = {"ozzie": 5.5}
beats[29]["shots"][0]["az"] = 15
beats[4]["shots"][0]["size"] = "close"
beats[36]["shots"][0]["size"] = "medium"

beats[36]["place"] = {"coach": [0.0, 0.0, 0], "trent": [-3.4, -1.5, 15], "kevin": [3.4, -2.0, -15]}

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
