"""Picked Last cast check: python bounce/run.py bounce/scenes/castpick.py --fps 24 --sheet-only --out <dir>"""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C  # noqa

CAST = os.environ.get("CAST", "ozzie,wren,coach_boulder,trent,kevin").split(",")


def build():
    S = anim.Scene("castpick", duration=3 / 24, set_name=os.environ.get("SET", "gym"))
    xs = [(-8 + 4 * i) for i in range(len(CAST))]
    acts = [S.actor(n, avatar=n, x=x, y=0.0, yaw=0) for n, x in zip(CAST, xs)]
    C.shot(S, 0, dict(pos=(0, 0, 3.0), size=(22, 2, 6)), size="wide", height="chest", az=0, move="hold")
    C.shot(S, 1 / 24, acts[0], size="medium", height="chest", az=15, move="hold")
    C.shot(S, 2 / 24, acts[2], size="medium", height="chest", az=-15, move="hold")
    return S
