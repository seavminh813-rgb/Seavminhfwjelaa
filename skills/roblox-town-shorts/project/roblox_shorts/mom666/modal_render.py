"""Render the three.js short on Modal GPUs: each container runs headless Chromium (real GPU via ANGLE/EGL) on its frame range.
  modal run modal_render.py --out preview --w 360 --h 640 --gpus 4
  modal run modal_render.py --out final --w 1080 --h 1920 --gpus 10
Frames land in Volume "mom666-vol" under /<out>/ ; download with:  modal volume get mom666-vol <out> <local_dir>
"""
import os
import modal

HERE = os.path.dirname(os.path.abspath(__file__))
RS = os.path.dirname(HERE)                      # roblox_shorts
SKIP = ["frames*", "stills", "mom_test*", "**/*.mp4", "**/*.wav", "**/*.mp3", "voice", "__pycache__", "*.blend*"]
image = (modal.Image.from_registry("mcr.microsoft.com/playwright/python:v1.48.0-jammy", add_python="3.11")
         .pip_install("playwright==1.48.0")
         .env({"NVIDIA_DRIVER_CAPABILITIES": "all"})
         .add_local_dir(os.path.join(RS, "three"), "/srv/roblox_shorts/three", ignore=SKIP)
         .add_local_dir(HERE, "/srv/roblox_shorts/mom666", ignore=SKIP)
         .add_local_dir(os.path.join(RS, "characters", "benny", "tex", "faces_rb"), "/srv/roblox_shorts/characters/benny/tex/faces_rb")
         .add_local_dir(os.path.join(RS, "characters", "max", "tex", "faces_rb"), "/srv/roblox_shorts/characters/max/tex/faces_rb"))
vol = modal.Volume.from_name("mom666-vol", create_if_missing=True)
app = modal.App("mom666-render", image=image)


@app.function(gpu=os.environ.get("GPU", "T4"), timeout=3600, volumes={"/vol": vol})
def render(a: int, b: int, out: str, w: int, h: int):
    import threading, time, http.server, urllib.parse, functools
    from playwright.sync_api import sync_playwright
    os.makedirs(f"/vol/{out}", exist_ok=True)

    class H(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *a): pass
        def do_POST(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            n = int(self.headers.get("Content-Length", 0)); data = self.rfile.read(n)
            with open(f"/vol/{out}/" + os.path.basename(q["name"][0]), "wb") as f: f.write(data)
            self.send_response(200); self.end_headers(); self.wfile.write(b"ok")
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(H, directory="/srv")); port = srv.server_address[1]
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    t0 = time.time()
    with sync_playwright() as p:
        br = p.chromium.launch(headless=True, args=["--headless=new", "--no-sandbox", "--use-angle=gl-egl", "--ignore-gpu-blocklist", "--enable-gpu"])
        pg = br.new_page()
        msgs = []; pg.on("console", lambda m: msgs.append(m.text) if m.type == "error" else None)
        pg.goto(f"http://127.0.0.1:{port}/roblox_shorts/three/index.html?app=mom&from={a}&to={b}&dir={out}&w={w}&h={h}")
        while True:
            title = pg.title()
            if title in ("DONE", "ERROR"): break
            if time.time() - t0 > 3400: break
            time.sleep(2)
        if title != "DONE": print("FAILED", title, pg.inner_text("#log"), msgs[:5])
        br.close()
    srv.shutdown(); vol.commit()
    return a, b, title, round(time.time() - t0, 1)


@app.local_entrypoint()
def main(out: str = "preview", w: int = 360, h: int = 640, gpus: int = 4, start: int = 0, end: int = 1679):
    n = end - start + 1; per = -(-n // gpus)
    jobs = [(start + i * per, min(end, start + (i + 1) * per - 1), out, w, h) for i in range(gpus) if start + i * per <= end]
    for r in render.starmap(jobs):
        print("chunk", r)
