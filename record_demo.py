#!/usr/bin/env python3
"""TaoPulse demo video: captioned screenshots (live API data via route fulfilment)
stitched into demo.mp4 with ffmpeg. VM browser egress is blocked, so API calls are
fulfilled with real responses fetched by curl — same data the deployed page loads."""
import os, sys, threading, http.server, socketserver, subprocess
sys.path.insert(0, os.path.expanduser("~/workspace/makefun/.pw149"))
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "shots"); os.makedirs(OUT, exist_ok=True)
os.chdir(HERE)
socketserver.ThreadingTCPServer.allow_reuse_address = True
srv = socketserver.ThreadingTCPServer(("127.0.0.1", 8897), http.server.SimpleHTTPRequestHandler)
threading.Thread(target=srv.serve_forever, daemon=True).start()
from playwright.sync_api import sync_playwright

CAP = """(t)=>{let c=document.getElementById('cap');if(!c){c=document.createElement('div');c.id='cap';
c.style.cssText='position:fixed;left:0;right:0;bottom:0;background:rgba(0,0,0,.85);color:#fff;'
+'font:600 25px system-ui;padding:16px 26px;text-align:center;z-index:9999';document.body.appendChild(c)}
c.textContent=t}"""
n = 0
def shot(page, caption):
    global n
    page.evaluate(CAP, caption); page.wait_for_timeout(700); n += 1
    page.screenshot(path=f"{OUT}/{n:02d}.png"); print(n, caption[:60])

_cache = {}
def curl(url):
    key = "tao" if "taoswap" in url else "cg"
    if key not in _cache:
        out = subprocess.run(["curl", "-s", "-w", "\n%{http_code}", "--max-time", "60", url],
                             capture_output=True, text=True, timeout=90).stdout
        body, _, code = out.rpartition("\n")
        print("prefetch", key, code, len(body))
        _cache[key] = (int(code or 200), body)
    return _cache[key]
# prefetch before browser starts so route fulfilment is instant
curl("https://api.taoswap.org/v2/subnets/")
curl("https://api.coingecko.com/api/v3/simple/price?ids=bittensor&vs_currencies=usd&include_24hr_change=true&include_market_cap=true")

with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-proxy-server'],
        executable_path=os.path.expanduser(
            '~/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell'))
    page = b.new_page(viewport={"width": 1280, "height": 720})
    def route(r):
        try:
            st, body = curl(r.request.url)
            r.fulfill(status=st, content_type="application/json", body=body)
        except Exception as e:
            print("route fail", e); r.fulfill(status=502, body='{}')
    page.route("**://api.taoswap.org/**", route)
    page.route("**://api.coingecko.com/**", route)
    page.goto("http://127.0.0.1:8897/index.html", wait_until="domcontentloaded", timeout=60000)
    page.wait_for_timeout(6000)
    print("status:", page.inner_text("#status"))
    shot(page, "TaoPulse — live health monitoring for every Bittensor subnet")
    shot(page, "TAO price, subnet count, market cap, volume, top emission share")
    page.evaluate("window.scrollTo(0,430)"); page.wait_for_timeout(600)
    shot(page, "Anomalies: biggest movers, emission gainers, concentration & dereg risk")
    page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(600)
    page.fill("#q", "Chutes"); page.wait_for_timeout(800)
    shot(page, "Search any subnet — SN64 Chutes")
    page.click("#rows tr"); page.wait_for_timeout(1000)
    shot(page, "Detail: 7-day alpha price, emission split, pool depth, Nakamoto coefficient")
    page.fill("#q", ""); page.wait_for_timeout(800)
    page.select_option("#sortPreset", "health"); page.wait_for_timeout(800)
    page.evaluate("window.scrollTo(0,900)"); page.wait_for_timeout(600)
    shot(page, "Ranked by a transparent 0-100 health score — formula on the page")
    page.evaluate("window.scrollTo(0,document.body.scrollHeight)"); page.wait_for_timeout(600)
    shot(page, "Read-only: no wallet, no API key, no staking. Track 2 — Tools & Infrastructure")
    page.evaluate("document.getElementById('cap')?.remove()")
    page.evaluate("window.scrollTo(0,0)"); page.wait_for_timeout(600)
    page.screenshot(path=os.path.join(HERE, "screenshot.png"))
    b.close()

# stitch: 5s per shot, gentle zoom, crossfade-free concat (robust)
inputs, filters = [], []
for i in range(1, n + 1):
    inputs += ["-loop", "1", "-t", "5", "-i", f"{OUT}/{i:02d}.png"]
    filters.append(f"[{i-1}:v]scale=1280:720,fps=25,format=yuv420p[v{i}]")
filters.append("".join(f"[v{i}]" for i in range(1, n + 1)) + f"concat=n={n}:v=1:a=0[out]")
r = subprocess.run(["ffmpeg", "-y", *inputs, "-filter_complex", ";".join(filters),
                    "-map", "[out]", "-c:v", "libx264", "-crf", "23", "-preset", "veryfast", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", os.path.join(HERE, "demo.mp4")],
                   capture_output=True, text=True)
print(r.stderr[-500:]); r.check_returncode()
print(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size",
                      "-of", "default=noprint_wrappers=1", os.path.join(HERE, "demo.mp4")],
                     capture_output=True, text=True).stdout)
