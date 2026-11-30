"""Library props check (one still per item, in the library set):
    python bounce/run.py bounce/scenes/libtest.py --fps 24 --sheet-only --out <dir>
ITEMS=book_leo,page_leo env var picks the held items; the last frames show the wall clocks and the bookcase."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C, act as A, propinfo  # noqa

ITEMS = os.environ.get("ITEMS", "book,book_leo,book_glow,page_jax,page_pizza,page_leo,book_blank,banana,umbrella")
ITEMS = [i for i in ITEMS.split(",") if i]


def build():
    S = anim.Scene("libtest", duration=(len(ITEMS) + 2) / 24, set_name=os.environ.get("SET", "library"))
    leo = S.actor("leo", avatar="red", x=0.0, y=0.0, yaw=0)
    A.pose(leo, 0.0, {"rarm.swing": 90, "rarm.raise": -10})
    leo.held = []
    for k, item in enumerate(ITEMS):
        leo.held.append([item, k / 24, (k + 0.5) / 24])
        C.shot(S, k / 24, leo, size="close", height="chest", az=-20, move="hold", pose_t=S.duration)
    k = len(ITEMS)
    clock = dict(kind="lib", prop="clock_559", name="clock", pos=(-1.3, -13.45, 6.8), yaw=0,
                 size=propinfo.size("clock_559"))
    S.props.append(clock)
    C.shot(S, k / 24, dict(pos=(-1.3, -13.45, 8.4), size=(3.1, 0.4, 3.1)), size="medium", height="chest", az=0,
           move="hold")
    case = dict(kind="lib", prop="bookcase", name="bookcase", pos=(9.0, -1.0, 0.0), yaw=0,
                size=propinfo.size("bookcase"))
    S.props.append(case)
    C.shot(S, (k + 1) / 24, dict(pos=(9.0, -1.0, 4.5), size=(6.0, 2.0, 9.0)), size="wide", height="chest", az=10,
           move="hold")
    return S
