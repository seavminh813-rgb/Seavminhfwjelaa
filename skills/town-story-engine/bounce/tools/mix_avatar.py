"""Make a new character by mixing bundled R6 avatars (no Roblox install or API key needed).

    python bounce/tools/mix_avatar.py recipes.json

recipes.json: {"ozzie": {"head": "remy", "torso": "jax", "arms": "jax", "legs": "mia",
                         "shirt_hue": "#f97316", "pants_hue": null, "height": 0.95,
                         "acc": "remy", "skin": "remy"}, ...}
- head: avatar folder for face.png + head colour (skin); acc: folder whose accessories (hair, hats) are copied
  (default = head; "none" = no accessories).
- torso / arms / legs: folders whose body.png regions are pasted (all bundled avatars share one UV layout).
- shirt_hue / pants_hue: recolour those regions to this colour's hue (keeps shading; skin-coloured pixels are left
  alone so short sleeves keep their skin).
- skin: folder whose skin tone the bare skin on the body is shifted to (default = head).
Writes assets/avatars_classic/<name>/ (avatar.json, body.png, face.png, accessory textures).
"""
import colorsys
import json
import os
import shutil
import sys

from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
AV = os.path.join(os.path.dirname(os.path.dirname(HERE)), "assets", "avatars_classic")


def part_mask(avatar, parts, size):
    m = Image.new("L", size, 0)
    d = ImageDraw.Draw(m)
    W, H = size
    for pn in parts:
        p = avatar["parts"][pn]
        for f in p["faces"]:
            pts = [(p["uvs"][i][0] * W, p["uvs"][i][1] * H) for i in f]
            d.polygon(pts, fill=255)
    return m


def is_skin(r, g, b, ref):
    return abs(r - ref[0]) + abs(g - ref[1]) + abs(b - ref[2]) < 60


def recolor(img, mask, hex_col, skin_ref):
    tr, tg, tb = (int(hex_col[i:i + 2], 16) / 255 for i in (1, 3, 5))
    th, ts, tv = colorsys.rgb_to_hsv(tr, tg, tb)
    px, mk = img.load(), mask.load()
    W, H = img.size
    for y in range(H):
        for x in range(W):
            if not mk[x, y]:
                continue
            r, g, b, a = px[x, y]
            if a == 0 or is_skin(r, g, b, skin_ref):
                continue
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            v2 = min(1.0, max(0.0, tv * (0.55 + 0.9 * v)))          # keep the cloth's shading, move to target
            r2, g2, b2 = colorsys.hsv_to_rgb(th, max(ts * 0.85, min(1.0, s * 0.3 + ts * 0.7)), v2)
            px[x, y] = (int(r2 * 255), int(g2 * 255), int(b2 * 255), a)


def head_skin(name):
    c = json.load(open(os.path.join(AV, name, "avatar.json")))["parts"]["Head"].get("color", [0.88, 0.67, 0.52])
    return tuple(int(v * 255) for v in c[:3])


def make(name, r):
    head = r["head"]
    out = os.path.join(AV, name)
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(out)
    base = json.load(open(os.path.join(AV, head, "avatar.json")))
    acc_src = r.get("acc", head)
    accs = []
    if acc_src != "none":
        aj = json.load(open(os.path.join(AV, acc_src, "avatar.json")))
        for a in aj.get("accessories", []):
            shutil.copyfile(os.path.join(AV, acc_src, a["texture"]), os.path.join(out, a["texture"]))
            accs.append(a)
    base["accessories"] = accs
    base["name"] = name
    if "height" in r:
        base["height"] = r["height"]
    shutil.copyfile(os.path.join(AV, head, "face.png"), os.path.join(out, "face.png"))
    body = Image.open(os.path.join(AV, r.get("skin", head), "body.png")).convert("RGBA")
    size = body.size
    skin = head_skin(r.get("skin", head))
    groups = {"torso": ["Torso"], "arms": ["Left Arm", "Right Arm"], "legs": ["Left Leg", "Right Leg"]}
    shirt_mask = Image.new("L", size, 0)
    pants_mask = Image.new("L", size, 0)
    for g, parts in groups.items():
        src = r.get(g, head)
        m = part_mask(base, parts, size)
        img = Image.open(os.path.join(AV, src, "body.png")).convert("RGBA")
        src_skin = head_skin(src)
        if src_skin != skin:                                        # bare skin on this piece -> the new skin tone
            px, mk = img.load(), m.load()
            for y in range(size[1]):
                for x in range(size[0]):
                    if mk[x, y]:
                        pr, pg, pb, pa = px[x, y]
                        if is_skin(pr, pg, pb, src_skin):
                            px[x, y] = (skin[0], skin[1], skin[2], pa)
        body.paste(img, (0, 0), m)
        (pants_mask if g == "legs" else shirt_mask).paste(m, (0, 0), m)
    if r.get("shirt_hue"):
        recolor(body, shirt_mask, r["shirt_hue"], skin)
    if r.get("pants_hue"):
        recolor(body, pants_mask, r["pants_hue"], skin)
    body.save(os.path.join(out, "body.png"))
    json.dump(base, open(os.path.join(out, "avatar.json"), "w"))
    print("made", name)


if __name__ == "__main__":
    recipes = json.load(open(sys.argv[1]))
    only = sys.argv[2:]
    for n, r in recipes.items():
        if not only or n in only:
            make(n, r)
