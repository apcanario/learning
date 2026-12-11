import subprocess, sys, time
from playwright.sync_api import sync_playwright
root, out = sys.argv[1], sys.argv[2]
routes = sys.argv[3:]
srv = subprocess.Popen([sys.executable, "-m", "http.server", "4197", "--directory", root], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(1)
try:
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        ctx = b.new_context(viewport={"width": 360, "height": 800}, device_scale_factor=2, color_scheme="dark", reduced_motion="reduce")
        page = ctx.new_page()
        for r in routes:
            name, _, h = r.partition("=")
            page.goto("http://localhost:4197/index.html#" + h); page.reload(); time.sleep(2.5)
            page.screenshot(path=f"{out}/{name}.png")
        b.close()
finally:
    srv.terminate()
