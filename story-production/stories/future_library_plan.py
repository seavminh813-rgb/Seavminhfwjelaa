"""Writes skills/town-story-engine/bounce/clips/future_library/plan.json for "Library books tell the FUTURE!".

Kept in the repo (clips/ is gitignored) so the staging survives a fresh container:
    python story-production/stories/future_library_plan.py
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CLIP = os.path.join(ROOT, "skills", "town-story-engine", "bounce", "clips", "future_library")

CAST = {"leo": "red", "jax": "jax", "mom": "mom", "teacher": "teacher_f", "hush": "misshush"}
CLOCK = [-1.3, -13.45, 6.8]                      # wall clock on the library back wall (centre z 8.4)


def clock(kind, name="clock"):
    return {"prop": kind, "name": name, "pos": CLOCK, "yaw": 0}


def B(text, set_, place, do=(), **kw):
    b = {"text": text, "set": set_, "place": place, "do": list(do)}
    b.update(kw)
    return b


LIB, NIGHT, BED, DRIVE, FRONT = "library", "library_night", "bedroom", "driveway", "school_front"
beats = [
    # 0 hook: a glowing book drops off the top shelf onto the reading table, frame 1
    B("In this town, library books tell the future, and they're never wrong.", LIB,
      {"leo": [-2.5, 1.5, 15], "jax": [1.0, 1.0, -15]},
      [{"who": "leo", "do": "shock", "at": "w1"}, {"who": "jax", "do": "face", "face": "shock", "at": "w1"},
       {"who": "jax", "do": "point", "xy": [3.5, -3.0], "at": "w5"}],
      props=[{"prop": "book_glow", "name": "book", "path": [[0, 3.5, -11.0, 0, 9.0, 0], ["w1", 3.5, -3.0, 0, 3.12, 0]]}],
      sfx=[["sparkle", 0, 0.7], ["boing", "w1", 0.5]],
      shots=[{"at": 0, "on": "prop:book", "size": "medium", "height": "ground", "az": 25},
             {"at": "w5", "on": ["leo", "jax"], "size": "medium", "height": "chest", "az": -20}],
      life=[2, 1]),
    # 1-2 Jax reads it, then slips
    B('My friend Jax read one out loud: "Jax slips on a banana."', LIB,
      {"jax": [0.5, 1.0, 0], "leo": [-3.5, 1.5, 30]},
      [{"who": "jax", "do": "hold", "item": "page_jax", "at": 0}, {"who": "jax", "do": "face", "face": "talk", "at": "w2"},
       {"who": "leo", "do": "face", "face": "sus", "at": "w6"}],
      props=[{"prop": "banana_peel", "name": "banana", "pos": [2.0, 3.0, 0], "yaw": 20}],
      shots=[{"at": 0, "on": "jax", "size": "close", "height": "chest", "az": -15},
             {"at": "w6", "on": "prop:banana", "size": "medium", "height": "high", "az": 10}],
      life=[2, 1]),
    B("He hit the floor before he finished the word.", LIB,
      {"jax": [0.5, 1.0, 0], "leo": [-3.5, 1.5, 30]},
      [{"who": "jax", "do": "walk", "to": [2.0, 2.6], "at": 0},
       {"who": "jax", "do": "fall", "face": "shock", "direction": -1, "at": "w2"},
       {"who": "leo", "do": "face", "face": "shock", "at": "w3"}],
      props=[{"prop": "banana_peel", "name": "banana", "pos": [2.0, 3.0, 0], "yaw": 20}],
      life=[2, 1]),
    # 3-4 the teacher and the pizza rain
    B('My teacher read, "On Tuesday, it rains pizza."', LIB,
      {"teacher": [0.0, 0.5, 0], "leo": [-4.0, 2.0, 25]},
      [{"who": "teacher", "do": "hold", "item": "page_pizza", "at": 0}, {"who": "teacher", "do": "face", "face": "talk", "at": "w2"}],
      shots=[{"at": 0, "on": "teacher", "size": "close", "height": "chest", "az": 15}], life=[2, 1],
      not_shown={"pizza": "read off the page (page_pizza says IT RAINS PIZZA); the pizza falls in the next line"}),
    B("On Tuesday, she needed an umbrella.", FRONT,
      {"teacher": [0.0, 1.0, 0]},
      [{"who": "teacher", "do": "hold", "item": "umbrella", "at": 0}, {"who": "teacher", "do": "face", "face": "worried", "at": "w2"}],
      props=[{"prop": "pizza_slice", "name": "pizza%d" % i,
              "path": [[0.15 * i, x, y, 30 * i, 22.0, 0], [0.15 * i + 1.0, x, y, 30 * i + 90, 0.1, 0]]}
             for i, (x, y) in enumerate(((-3, 2), (2.5, 1.5), (-1, 3.5), (4, 3), (-4.5, 0), (1, -1)))],
      sfx=[["boing", "w3", 0.4]], life=[3, 1]),
    # 5-7 me
    B("I'm Leo, and I never read.", BED, {"leo": [0.0, 0.5, 0]},
      [{"who": "leo", "do": "pose", "pose": "arms_crossed", "face": "smug", "at": 0}], life=[0, 0]),
    B("Books are boring.", BED, {"leo": [-5.9, -3.0, -90]},
      [{"who": "leo", "do": "sleep", "on": "bed", "at": 0}], life=[0, 0]),
    B("Then one fell and bonked me on the head.", LIB, {"leo": [0.0, 0.5, 0]},
      [{"who": "leo", "do": "face", "face": "dizzy", "at": "w4"}, {"who": "leo", "do": "pose", "pose": "hands_on_head", "at": "w4"}],
      props=[{"prop": "book_leo", "name": "book", "path": [[0, 0.0, 0.5, 0, 14.0, 0], ["w4", 0.0, 0.5, 0, 5.8, 90],
                                                            ["w4+0.4", 0.9, 1.6, 40, 0.05, 90]]}],
      sfx=[["thud", "w4", 0.7]], not_shown={"fell": "the BOOK falls (prop path from the ceiling onto his head)"},
      shots=[{"at": 0, "on": "leo", "size": "medium", "height": "ground", "az": 10}], life=[2, 1]),
    # 8-11 the book about me
    B("It had my name on the cover.", LIB, {"leo": [0.0, 0.5, 0]},
      [{"who": "leo", "do": "hold", "item": "book_leo", "at": 0}, {"who": "leo", "do": "face", "face": "shock", "at": "w3"}],
      shots=[{"at": 0, "on": "leo", "size": "close", "height": "chest", "az": -10}], life=[1, 1]),
    B('Page one said, "Leo finds this book."', LIB, {"leo": [0.0, 0.5, 0]},
      [{"who": "leo", "do": "hold", "item": "page_leo", "at": 0}, {"who": "leo", "do": "face", "face": "sus", "at": "w3"}],
      shots=[{"at": 0, "on": "leo", "size": "close", "height": "chest", "az": 0}], life=[1, 1]),
    B('Page two said, "At six o\'clock, Mom disappears."', LIB, {"leo": [0.0, 0.5, 0]},
      [{"who": "leo", "do": "hold", "item": "page_leo", "at": 0}, {"who": "leo", "do": "face", "face": "terror", "at": "w6"}],
      sfx=[["rise", "w6", 0.5]],
      shots=[{"at": 0, "on": "leo", "size": "close", "height": "chest", "az": 15},
             {"at": "w6", "on": "leo", "size": "xclose", "height": "chest", "az": 0}], life=[1, 1]),
    B("The clock said five fifteen.", LIB, {"leo": [0.0, 0.5, 180]},
      [], props=[clock("clock_515")],
      shots=[{"at": 0, "on": "prop:clock", "size": "medium", "height": "chest", "az": 0}], life=[1, 1]),
    # 12-14 the loophole and the villain
    B("Weird fact about our library: If a book comes back late, its story never happens.", LIB,
      {"leo": [-1.0, 1.0, 10], "hush": [-9.0, -5.8, 0]},
      [{"who": "leo", "do": "face", "face": "talk", "at": 0}, {"who": "leo", "do": "point", "xy": [-9.0, -5.0], "at": "w5"},
       {"who": "hush", "do": "face", "face": "angry", "at": "w5"}],
      props=[{"prop": "due_stamp", "name": "stamp", "on": "front_desk", "x": -7.5}],
      shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 15},
             {"at": "w5", "on": "prop:stamp", "size": "close", "height": "chest", "az": 0},
             {"at": "w10", "on": "leo", "size": "close", "height": "chest", "az": -15}], life=[2, 1]),
    B("That's why nobody is scarier than Miss Hush, the librarian.", LIB,
      {"hush": [-9.0, -2.5, 0], "leo": [-1.0, 1.5, -30]},
      [{"who": "hush", "do": "pose", "pose": "arms_crossed", "face": "evil", "at": "w4"},
       {"who": "leo", "do": "face", "face": "worried", "at": "w2"}],
      shots=[{"at": 0, "on": "hush", "size": "medium", "height": "ground", "az": 10}], life=[3, 0]),
    B("She has never let one book go overdue.", LIB, {"hush": [-9.0, -2.5, 0]},
      [{"who": "hush", "do": "point", "xy": [0.0, 8.0], "face": "furious", "at": "w2"}],
      props=[{"prop": "due_stamp", "name": "stamp", "on": "front_desk", "x": -7.5}],
      shots=[{"at": 0, "on": "hush", "size": "close", "height": "chest", "az": -10}], life=[2, 0]),
    # 15-21 at home
    B("My book was due at six.", BED, {"leo": [0.0, 0.5, 0]},
      [{"who": "leo", "do": "hold", "item": "book_leo", "at": 0}, {"who": "leo", "do": "face", "face": "worried", "at": "w3"}],
      life=[0, 0]),
    B("So I just had to keep it.", BED, {"leo": [0.0, 0.5, 0]},
      [{"who": "leo", "do": "hold", "item": "book_leo", "at": 0}, {"who": "leo", "do": "face", "face": "smug", "at": "w3"}],
      life=[0, 0]),
    B("At five forty, Miss Hush kicked open my front door.", BED,
      {"leo": [-1.5, 0.5, 30], "hush": [9.0, 3.0, -90]},
      [{"who": "hush", "do": "run", "to": [2.5, 1.5], "at": "w2"}, {"who": "hush", "do": "face", "face": "furious", "at": "w2"},
       {"who": "leo", "do": "shock", "at": "w6"}],
      sfx=[["thud", "w5", 0.9]], not_shown={"door": "the bedroom set has no front door; she bursts in on 'kicked'"},
      life=[0, 0]),
    B("I hid the book under my bed.", BED, {"leo": [-4.0, 0.0, -60], "hush": [3.0, 1.5, -90]},
      [{"who": "leo", "do": "pose", "pose": "point", "face": "worried", "at": 0}],
      props=[{"prop": "book_leo", "name": "book", "path": [[0, -4.5, -0.5, 0, 2.0, 0], ["w3", -6.5, -3.0, 0, 0.1, 90]]}],
      life=[0, 0]),
    B("She found it in two seconds.", BED, {"hush": [-3.5, -1.0, 0], "leo": [1.5, 1.0, -30]},
      [{"who": "hush", "do": "hold", "item": "book_leo", "at": "w2"}, {"who": "hush", "do": "face", "face": "evil", "at": "w2"},
       {"who": "leo", "do": "face", "face": "shock", "at": "w3"}], life=[0, 0]),
    B("I threw it to Jax.", BED, {"leo": [-3.0, 0.5, 60], "jax": [4.0, 0.5, -60], "hush": [-0.5, -2.5, 0]},
      [{"who": "leo", "do": "pose", "pose": "point", "at": 0}, {"who": "jax", "do": "face", "face": "shock", "at": "w2"}],
      props=[{"prop": "book_leo", "name": "book", "path": [[0, -2.5, 0.8, 0, 4.5, 0], ["w3", 0.5, 0.5, 180, 8.0, 180],
                                                            ["w3+0.3", 0.5, 0.5, 200, 7.0, 220]]}],
      life=[0, 0]),
    B("She caught it with one hand.", BED, {"hush": [0.5, -0.5, 0], "jax": [4.0, 0.5, -60], "leo": [-3.0, 0.5, 60]},
      [{"who": "hush", "do": "jump", "height": 2.0, "at": 0}, {"who": "hush", "do": "hold", "item": "book_leo", "at": "w2"},
       {"who": "hush", "do": "face", "face": "smug", "at": "w3"}, {"who": "jax", "do": "face", "face": "sad", "at": "w4"}],
      life=[0, 0]),
    # 22-23 dragged out
    B("She dragged us both to the library, shushing the whole way.", DRIVE,
      {"hush": [-2.0, 4.0, 0], "leo": [-4.5, 5.5, 0], "jax": [0.5, 5.5, 0]},
      [{"who": "hush", "do": "walk", "to": [-2.0, 12.0], "at": 0}, {"who": "leo", "do": "walk", "to": [-4.5, 13.5], "at": 0},
       {"who": "jax", "do": "walk", "to": [0.5, 13.5], "at": 0}, {"who": "hush", "do": "face", "face": "angry", "at": "w7"},
       {"who": "leo", "do": "face", "face": "sad", "at": "w3"}], life=[1, 0]),
    B("Mom waved goodbye from the driveway.", DRIVE, {"mom": [0.0, 1.0, 0]},
      [{"who": "mom", "do": "wave", "face": "happy", "at": "w1"}], life=[0, 0]),
    # 24-34 the dark library
    B("That's when I realized it's late if it's off the shelf.", NIGHT, {"leo": [0.0, 1.0, 0]},
      [{"who": "leo", "do": "pose", "pose": "hands_on_head", "face": "shock", "at": "w2"}],
      sfx=[["sparkle", "w2", 0.4]], life=[0, 0]),
    B("Miss Hush walked it to the very last shelf.", NIGHT, {"hush": [2.0, 0.0, -90]},
      [{"who": "hush", "do": "hold", "item": "book_leo", "at": 0}, {"who": "hush", "do": "walk", "to": [10.0, -1.0], "at": 0}],
      life=[0, 0]),
    B("Five fifty-nine.", NIGHT, {"leo": [0.0, 1.0, 180]}, [], props=[clock("clock_559")],
      shots=[{"at": 0, "on": "prop:clock", "size": "close", "height": "chest", "az": 0}], life=[0, 0]),
    B("I jumped and grabbed it out of her hands.", NIGHT, {"hush": [10.0, -1.0, -90], "leo": [6.0, -0.5, 90]},
      [{"who": "leo", "do": "jump", "dx": 2.0, "at": "w1"},
       {"who": "hush", "do": "give", "to": "leo", "item": "book_leo", "at": "w3"},
       {"who": "hush", "do": "face", "face": "shock", "at": "w5"}],
      life=[0, 0]),
    B("She chased me through the dark library.", NIGHT, {"leo": [6.0, 2.0, -90], "hush": [10.0, 2.0, -90]},
      [{"who": "leo", "do": "run", "to": [-8.0, 2.5], "at": 0}, {"who": "hush", "do": "run", "to": [-3.0, 2.5], "at": "w1"},
       {"who": "leo", "do": "face", "face": "terror", "at": 0}, {"who": "hush", "do": "face", "face": "furious", "at": "w1"}],
      life=[0, 0]),
    B("Jax knocked over a whole bookcase to slow her down.", NIGHT,
      {"jax": [-1.0, -3.0, 0], "hush": [5.0, 2.0, 90]},
      [{"who": "jax", "do": "pose", "pose": "hold_forward", "face": "angry", "at": "w1"},
       {"who": "hush", "do": "face", "face": "scream", "at": "w5"}],
      props=[{"prop": "bookcase", "name": "bookcase", "pos": [1.5, -2.0, 0],
              "path": [["w1", 1.5, -2.0, 0, 0.0, 0], ["w3", 1.5, -2.0, 0, 0.0, -90]]}],
      sfx=[["thud", "w3", 1.0]], life=[0, 0]),
    B("Ten seconds.", NIGHT, {"leo": [0.0, 1.0, 180]}, [], props=[clock("clock_559")],
      shots=[{"at": 0, "on": "prop:clock", "size": "xclose", "height": "chest", "az": 0}], life=[0, 0]),
    B("Five.", NIGHT, {"leo": [-4.0, 1.0, 0]}, [{"who": "leo", "do": "face", "face": "terror", "at": 0}],
      shots=[{"at": 0, "on": "leo", "size": "xclose", "height": "chest", "az": 0}], life=[0, 0]),
    B("I dove under a table and hugged the book.", NIGHT, {"leo": [1.0, 0.5, 0]},
      [{"who": "leo", "do": "jump", "dy": -2.0, "height": 1.0, "at": 0},
       {"who": "leo", "do": "hold", "item": "book_leo", "at": "w5"}, {"who": "leo", "do": "face", "face": "worried", "at": "w5"}],
      shots=[{"at": 0, "on": "leo", "size": "medium", "height": "ground", "az": 20}], life=[0, 0],
      not_shown={"table": "the library set's reading table (built into the set, not a named prop)",
                 "hugged": "hugging a book: hold pose (the hug verb needs a person)"}),
    B("The clock struck six.", NIGHT, {"leo": [0.0, 1.0, 180]}, [], props=[clock("clock_600")],
      sfx=[["ding", "w3", 0.9]],
      shots=[{"at": 0, "on": "prop:clock", "size": "close", "height": "chest", "az": 0}], life=[0, 0]),
    B("Every page went blank.", NIGHT, {"leo": [0.0, 0.5, 0]},
      [{"who": "leo", "do": "hold", "item": "book_blank", "at": 0}, {"who": "leo", "do": "face", "face": "joy", "at": "w3"}],
      sfx=[["sparkle", "w3", 0.7]],
      shots=[{"at": 0, "on": "leo", "size": "close", "height": "chest", "az": 0}], life=[0, 0]),
    # 35-37 the comeback
    B('Miss Hush yelled, "Give it back!"', NIGHT, {"hush": [0.0, 0.0, 0]},
      [{"who": "hush", "do": "point", "xy": [0.0, 8.0], "face": "furious", "at": "w2"}],
      shots=[{"at": 0, "on": "hush", "size": "close", "height": "ground", "az": 0}], life=[0, 0],
      not_shown={"give": "spoken by Miss Hush, not an action"}),
    B('I said, "Shh, Miss Hush.', NIGHT, {"leo": [0.0, 0.5, 0]},
      [{"who": "leo", "do": "pose", "pose": "point", "face": "smug", "at": "w2"}],
      shots=[{"at": 0, "on": "leo", "size": "close", "height": "chest", "az": -10}], life=[0, 0]),
    B('This is a library."', NIGHT, {"hush": [0.0, 0.0, 0]},
      [{"who": "hush", "do": "pose", "pose": "hands_on_face", "face": "sob", "at": "w1"}], life=[0, 0]),
    # 38 home, Mom is safe
    B("I ran home, and Mom was still there, eating a cookie.", DRIVE,
      {"leo": [-6.0, 6.0, 90], "mom": [1.0, 1.0, 0]},
      [{"who": "leo", "do": "run", "to": [-2.0, 2.0], "at": 0}, {"who": "mom", "do": "eat", "item": "cookie", "at": "w5"},
       {"who": "leo", "do": "face", "face": "joy", "at": "w5"}], life=[0, 0]),
    # 39-43 next day: the callback and the question
    B("The next day, I checked out one more book.", LIB, {"leo": [-8.0, -2.5, 0], "hush": [-9.0, -6.0, 0]},
      [{"who": "leo", "do": "hold", "item": "book", "at": "w5"}, {"who": "leo", "do": "face", "face": "smug", "at": "w5"},
       {"who": "hush", "do": "face", "face": "angry", "at": 0}], life=[2, 1]),
    B("I read it out loud.", LIB, {"leo": [-1.0, 1.0, 20], "jax": [2.0, 1.0, -20]},
      [{"who": "leo", "do": "hold", "item": "page_jax", "at": 0}, {"who": "leo", "do": "face", "face": "talk", "at": "w2"}],
      props=[{"prop": "banana_peel", "name": "banana", "pos": [3.0, 2.5, 0], "yaw": 30}],
      shots=[{"at": 0, "on": "leo", "size": "close", "height": "chest", "az": -10}], life=[2, 1]),
    B("Jax hit the floor.", LIB, {"jax": [2.0, 1.0, -20], "leo": [-1.0, 1.0, 20]},
      [{"who": "jax", "do": "walk", "to": [3.0, 2.2], "at": 0}, {"who": "jax", "do": "fall", "face": "shock", "direction": -1, "at": "w2"}],
      props=[{"prop": "banana_peel", "name": "banana", "pos": [3.0, 2.5, 0], "yaw": 30}], life=[2, 1]),
    B("What would your book say?", LIB, {"leo": [0.0, 1.0, 0]},
      [{"who": "leo", "do": "face", "face": "grin", "at": 0}],
      shots=[{"at": 0, "on": "leo", "size": "close", "height": "chest", "az": 0}], life=[2, 1]),
    B("Comment it.", LIB, {"leo": [0.0, 1.0, 0]},
      [{"who": "leo", "do": "point", "xy": [0.0, 12.0], "face": "smug", "at": 0}],
      shots=[{"at": 0, "on": "leo", "size": "close", "height": "chest", "az": 0}], life=[2, 1]),
]


# ---- check fixes (2026-11-30): explicit shots where auto coverage saw the back of a head, spacing, fewer extras
def _fix(i, **kw):
    for k, v in kw.items():
        if k == "place":
            beats[i]["place"].update(v)
        else:
            beats[i][k] = v


_fix(1, life=[2, 0])
_fix(2, place={"leo": [-5.0, 2.0, 30]}, life=[0, 0])
_fix(4, shots=[{"at": 0, "on": "teacher", "size": "medium", "height": "chest", "az": 0},
               {"at": "w3", "on": "teacher", "size": "wide", "height": "ground", "az": 20}])
_fix(6, shots=[{"at": 0, "on": "leo", "size": "wide", "height": "high", "az": 0}])
_fix(7, shots=[{"at": 0, "on": "leo", "size": "medium", "height": "ground", "az": 40}], life=[1, 0])
_fix(12, life=[1, 0])
_fix(13, life=[1, 0])
_fix(17, shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0},
                {"at": "w5", "on": "hush", "size": "medium", "height": "ground", "az": 0, "follow": True}])
_fix(18, place={"leo": [-4.0, 0.0, 0]},
     shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0},
            {"at": "w3", "on": "prop:book", "size": "medium", "height": "high", "az": 20}])
_fix(20, shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0},
                {"at": "w3", "on": "jax", "size": "medium", "height": "chest", "az": 0}])
_fix(21, shots=[{"at": 0, "on": "hush", "size": "medium", "height": "ground", "az": 0}])
_fix(22, place={"hush": [-2.0, 3.0, 0], "leo": [-5.5, 5.5, 0], "jax": [1.5, 5.5, 0]},
     shots=[{"at": 0, "on": ["hush", "leo", "jax"], "size": "wide", "height": "chest", "az": 0, "follow": True},
            {"at": "w5", "on": "hush", "size": "close", "height": "chest", "az": 0, "follow": True}])
_fix(25, shots=[{"at": 0, "on": "hush", "size": "medium", "height": "chest", "az": 0, "follow": True}])
_fix(27, place={"hush": [10.5, -1.0, -90], "leo": [6.5, -1.0, 90]},
     shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0},
            {"at": "w3", "on": ["leo", "hush"], "size": "medium", "height": "chest", "az": 0}])
beats[27]["do"][0]["dx"] = 1.2
_fix(28, shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0, "follow": True}])
_fix(29, shots=[{"at": 0, "on": "jax", "size": "medium", "height": "chest", "az": 0},
                {"at": "w3", "on": "prop:bookcase", "size": "wide", "height": "chest", "az": 35}])
_fix(38, shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0, "follow": True},
                {"at": "w5", "on": "mom", "size": "medium", "height": "chest", "az": 0}])
beats[38]["do"][0]["to"] = [-3.5, 2.5]
_fix(39, shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0}])
_fix(40, place={"leo": [-2.5, 1.0, 20], "jax": [3.0, 1.0, -20]}, life=[1, 0])
_fix(41, place={"leo": [-2.5, 1.0, 20], "jax": [3.0, 1.0, -20]}, life=[1, 0])
beats[41]["do"][0]["to"] = [3.5, 2.2]
for i in (40, 41):
    beats[i]["props"][0]["pos"] = [3.5, 2.6, 0]
_fix(42, life=[1, 0])
_fix(43, life=[1, 0])


# ---- check fixes, round 2
_fix(0, place={"leo": [-3.5, 1.5, 15], "jax": [1.5, 1.0, -15]}, life=[1, 0])
_fix(1, life=[1, 0])
_fix(27, place={"hush": [10.0, -1.0, 0], "leo": [6.5, -0.5, 0]},
     shots=[{"at": 0, "on": ["leo", "hush"], "size": "medium", "height": "chest", "az": 0},
            {"at": "w4", "on": "leo", "size": "close", "height": "chest", "az": 0}])
_fix(28, shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0, "follow": True, "pose_at": "w2"}])
_fix(29, shots=[{"at": 0, "on": "jax", "size": "medium", "height": "chest", "az": -60},
                {"at": "w3", "on": "prop:bookcase", "size": "wide", "height": "chest", "az": 35}])
_fix(38, shots=[{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0, "follow": True, "pose_at": "w2"},
                {"at": "w5", "on": "mom", "size": "medium", "height": "chest", "az": 0}])
_fix(41, shots=[{"at": 0, "on": "jax", "size": "wide", "height": "chest", "az": 0, "pose_at": "w1"}])


# ---- check fixes, round 3
beats[0]["shots"] = [{"at": 0, "on": "prop:book", "size": "medium", "height": "ground", "az": 25},
                     {"at": "w2", "on": "prop:book", "size": "close", "height": "chest", "az": 0},
                     {"at": "w6", "on": ["leo", "jax"], "size": "medium", "height": "chest", "az": -20}]
_fix(27, place={"hush": [10.5, -1.0, 0], "leo": [7.0, -0.5, 0]},
     do=[{"who": "leo", "do": "jump", "height": 1.5, "at": "w1"},
         {"who": "hush", "do": "give", "to": "leo", "item": "book_leo", "at": "w3"},
         {"who": "hush", "do": "face", "face": "shock", "at": "w5"}],
     shots=[{"at": 0, "on": ["leo", "hush"], "size": "medium", "height": "chest", "az": 0, "world_az": True},
            {"at": "w4", "on": "leo", "size": "close", "height": "chest", "az": 0, "world_az": True}])
_fix(29, place={"jax": [-2.4, -2.0, 0], "hush": [5.5, 2.5, 90]},
     shots=[{"at": 0, "on": "jax", "size": "medium", "height": "chest", "az": 0, "world_az": True},
            {"at": "w3", "on": "prop:bookcase", "size": "wide", "height": "chest", "az": 35}])


# ---- check fixes, round 4
beats[0]["props"] = [
    {"prop": "book_glow", "name": "falling book", "hide": "w1",
     "path": [[0, 3.5, -11.0, 0, 9.0, 0], ["w1", 3.5, -3.0, 0, 3.12, 0]]},
    {"prop": "book_glow", "name": "book", "pos": [3.5, -3.0, 3.12], "yaw": 0, "show": "w1"}]
beats[0]["shots"][0]["on"] = "prop:falling book"
beats[27]["do"][0] = {"who": "leo", "do": "jump", "dx": 0.6, "height": 1.5, "at": "w1"}


# ---- check fixes, round 5: grab as a handover facing the camera (give turns both sideways)
beats[27]["do"] = [{"who": "hush", "do": "hold", "item": "book_leo", "at": 0, "until": "w3"},
                   {"who": "leo", "do": "jump", "dy": 0.6, "height": 1.5, "at": "w1"},
                   {"who": "leo", "do": "hold", "item": "book_leo", "at": "w3"},
                   {"who": "leo", "do": "face", "face": "smug", "at": "w4"},
                   {"who": "hush", "do": "face", "face": "shock", "at": "w5"}]
beats[27]["place"] = {"hush": [9.5, -1.0, -15], "leo": [5.0, -1.0, 15]}
beats[27]["not_shown"] = {"hands": "the book jumps from her hand to his on 'grabbed' (handover, both facing camera)"}


# ---- preview review fixes (PC preview 2026-11-30): framing, empty shots, camera inside Leo, dark night shots
beats[0]["shots"] = [{"at": 0, "on": "prop:book", "size": "medium", "height": "chest", "az": 20},   # book falls INTO frame
                     {"at": "w2", "on": "prop:book", "size": "close", "height": "chest", "az": 0},
                     {"at": "w6", "on": ["leo", "jax"], "size": "medium", "height": "chest", "az": -20}]
beats[1]["shots"] = [{"at": 0, "on": "jax", "size": "medium", "height": "chest", "az": -15},
                     {"at": "w6", "on": ["jax", "prop:banana"], "size": "medium", "height": "chest", "az": 10}]
beats[2]["shots"] = [{"at": 0, "on": "jax", "size": "medium", "height": "ground", "az": 20, "follow": True}]
beats[5]["shots"] = [{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0}]
beats[6]["shots"] = [{"at": 0, "on": "leo", "size": "medium", "height": "high", "az": 0}]
for i in (8, 9, 10):                              # held book/page sits in the right hand: medium, centred
    beats[i]["shots"] = [{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0}]
beats[10]["shots"].append({"at": "w6", "on": "leo", "size": "close", "height": "chest", "az": 0})
beats[12]["shots"] = [{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 15},
                      {"at": "w5", "on": "hush", "size": "medium", "height": "chest", "az": 0},     # desk + stamp + villain
                      {"at": "w10", "on": "leo", "size": "close", "height": "chest", "az": -15}]
beats[18]["props"] = [
    {"prop": "book_leo", "name": "thrown book", "hide": "w3",
     "path": [[0, -5.0, -1.0, 0, 2.0, 0], ["w3", -6.5, -3.0, 0, 0.1, 90]]},
    {"prop": "book_leo", "name": "book", "pos": [-6.5, -3.0, 0.1], "yaw": 0, "show": "w3"}]
beats[18]["shots"] = [{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0},
                      {"at": "w3", "on": "prop:book", "size": "medium", "height": "high", "az": 35}]
beats[19]["shots"] = [{"at": 0, "on": "hush", "size": "medium", "height": "chest", "az": 0}]
beats[29]["shots"] = [{"at": 0, "on": "jax", "size": "medium", "height": "chest", "az": 0, "world_az": True},
                      {"at": "w2", "on": "prop:bookcase", "size": "medium", "height": "chest", "az": 25},
                      {"at": "w6", "on": "hush", "size": "medium", "height": "chest", "az": 0}]
for i in (26, 30, 33):                            # clocks: whole face in frame
    beats[i]["shots"] = [{"at": 0, "on": "prop:clock", "size": "medium", "height": "chest", "az": 0}]
beats[41]["shots"] = [{"at": 0, "on": "jax", "size": "medium", "height": "chest", "az": 0, "pose_at": "w1"}]


# ---- preview round 2 fixes (diagnosed from cloud test renders of beats 0, 18, 41)
# beat 0: Jax's hoodie filled the first frames, and the close shot only saw the book's top edge
beats[0]["place"] = {"leo": [-5.0, 1.5, 25], "jax": [-1.8, 1.0, 10]}
beats[0]["props"][0]["path"] = [[0, 3.5, -11.0, 0, 9.0, 0], ["w2", 3.5, -3.0, 0, 3.12, 0]]
beats[0]["props"][0]["hide"] = "w2"
beats[0]["props"][1]["show"] = "w2"
beats[0]["do"][2] = {"who": "jax", "do": "point", "xy": [3.5, -3.0], "at": "w4"}
beats[0]["shots"] = [{"at": 0, "on": "prop:book", "size": "wide", "height": "chest", "az": 30},
                     {"at": "w3", "on": "prop:book", "size": "medium", "height": "chest", "az": 10},
                     {"at": "w7", "on": ["leo", "jax"], "size": "medium", "height": "chest", "az": -10}]
# beat 18: the book landed under the bed and the camera followed it in; land it by the bed, lying flat
beats[18]["props"] = [
    {"prop": "book_leo", "name": "thrown book", "hide": "w3",
     "path": [[0, -4.6, -0.6, 0, 2.0, 0], ["w3", -5.0, -1.2, 30, 0.1, 90]]},
    {"prop": "book_leo", "name": "book", "pos": [-5.0, -1.2, 0.1], "show": "w3",
     "path": [["w3", -5.0, -1.2, 30, 0.1, 90]]}]
beats[18]["shots"] = [{"at": 0, "on": "leo", "size": "medium", "height": "chest", "az": 0},
                      {"at": "w3", "on": ["leo", "prop:book"], "size": "medium", "height": "high", "az": 25}]
# beats 40-41: play the banana gag on the left of the rug, away from the right reading table's chairs
for i in (40, 41):
    beats[i]["place"] = {"leo": [-6.5, 1.0, 20], "jax": [-2.5, 1.0, -20]}
    beats[i]["props"][0]["pos"] = [-1.8, 2.4, 0]
beats[41]["do"][0]["to"] = [-2.0, 2.0]


# ---- round 2b: spacing
beats[0]["place"] = {"leo": [-6.0, 1.5, 25], "jax": [-1.5, 1.0, 10]}
beats[41]["do"][1]["direction"] = 1               # fall away from Leo


# ---- round 2c (cloud test render): camera away from Jax in the hook; side view of the callback fall
beats[0]["shots"][0]["az"] = -30
beats[41]["shots"] = [{"at": 0, "on": "jax", "size": "medium", "height": "chest", "az": 65, "pose_at": "w1"}]


# ---- round 2d: beat 41 head hit the frame edge with the PC's voice timings: wider side shot, framed on both
beats[41]["shots"] = [{"at": 0, "on": ["jax", "leo"], "size": "wide", "height": "chest", "az": 40, "pose_at": "w1"}]

for b in beats:                                  # moving props start where their path starts
    for pr in b.get("props", []):
        if pr.get("path") and "pos" not in pr:
            k = pr["path"][0]
            pr["pos"] = [k[1], k[2], k[4] if len(k) > 4 else 0.0]

plan = {"cast": CAST, "captions": "caps_high", "beats": beats}
old = json.load(open(os.path.join(CLIP, "plan.json"), encoding="utf8"))
assert [b["text"] for b in old["beats"]] == [b["text"] for b in beats], "beat texts must match script.txt"
json.dump(plan, open(os.path.join(CLIP, "plan.json"), "w", encoding="utf8"), indent=1)
print("wrote", len(beats), "beats")
