"""Gym + space set check (one still per view):
    SET=gym python bounce/run.py bounce/scenes/gymtest.py --fps 24 --sheet-only --out <dir>
    SET=space ... (floating kid)."""
import os, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(B, "core"), os.path.join(B, "moves"), os.path.join(B, "camera")]
import anim, shots as C, act as A, propinfo  # noqa

SET = os.environ.get("SET", "gym")


def build():
    S = anim.Scene("gymtest", duration=6 / 24, set_name=SET)
    kid = S.actor("kid", avatar=os.environ.get("AV", "ben"), x=0.0, y={"lava_obby": -1.0, "lobby": -2.0}.get(SET, 0.0), yaw=0)
    A.pose(kid, 0.0, {"rarm.swing": 160, "larm.swing": 20})
    if SET == "space":
        @kid.layer
        def fl(a, t):
            return {"root.z": 6.0}
        C.shot(S, 0 / 24, kid, size="medium", height="chest", az=0, move="hold")
        C.shot(S, 1 / 24, kid, size="wide", height="chest", az=30, move="hold")
        C.shot(S, 2 / 24, kid, size="wide", height="high", az=-20, move="hold")
        C.shot(S, 3 / 24, kid, size="close", height="chest", az=-30, move="hold")
        C.shot(S, 4 / 24, kid, size="wide", height="ground", az=0, move="hold")
        C.shot(S, 5 / 24, kid, size="medium", height="chest", az=60, move="hold")
        return S
    for item in filter(None, os.environ.get("PROPS", "").split(";")):     # PROPS="zero_statue:0,-12,0;dummy:3,2,0"
        nm, xyz = item.split(":")
        S.props.append(dict(kind="lib", prop=nm, name=nm, pos=tuple(float(v) for v in xyz.split(",")), yaw=0,
                            size=propinfo.size(nm)))
    if SET != "gym":
        for k, (sz, h, az) in enumerate((("wide", "chest", 0), ("wide", "high", 35), ("medium", "chest", -25),
                                         ("wide", "ground", 20), ("medium", "high", -60), ("wide", "chest", 80))):
            C.shot(S, k / 24, kid, size=sz, height=h, az=az, move="hold")
        return S
    for name, pos in (("clock_258", (-2.0, -13.45, 8.9)), ("school_bell", (15.0, -13.3, 12.4))):
        S.props.append(dict(kind="lib", prop=name, name=name, pos=pos, yaw=0, size=propinfo.size(name)))
    C.shot(S, 0 / 24, kid, size="wide", height="chest", az=0, move="hold")
    C.shot(S, 1 / 24, kid, size="wide", height="high", az=35, move="hold")
    C.shot(S, 2 / 24, dict(pos=(-2.0, -13.45, 10.5), size=(3.1, 0.4, 3.1)), size="medium", height="chest", az=0,
           move="hold")
    C.shot(S, 3 / 24, dict(pos=(15.0, -13.0, 9.0), size=(5.0, 1.0, 9.0)), size="wide", height="chest", az=-15,
           move="hold")
    C.shot(S, 4 / 24, kid, size="medium", height="ground", az=-20, move="hold")
    C.shot(S, 5 / 24, kid, size="wide", height="chest", az=-60, move="hold")
    return S
