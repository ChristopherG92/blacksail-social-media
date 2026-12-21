"""html_reel_v3.py — html_reel_v2 plus WebGL (three.js) pages (Blacksail toolkit, W52, 21 Dec 2026).

New vs v2: pages are served over a local HTTP server (ES modules + importmap work), Chromium runs with software WebGL,
render() can split the timeline over N workers and joins the parts without re-encoding, and stills() takes any canvas size.
The page must expose window.render(t) (deterministic) and may set window.ready = true when textures and fonts have loaded.
deliver() and loudness() are v2's, plus truepeak() = the W51 post-pass applied to every delivered cut.
"""
import subprocess, os, pathlib, threading, functools, http.server, socketserver, multiprocessing as mp
from playwright.sync_api import sync_playwright
from html_reel_v2 import deliver as _deliver, loudness
FPS = 30
GL = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-webgl', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader']

def _serve(root):
    H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
    H.func.log_message = lambda *a, **k: None
    s = socketserver.ThreadingTCPServer(('127.0.0.1', 0), H); s.daemon_threads = True
    threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, s.server_address[1]

def _open(p, port, page, w, h):
    b = p.chromium.launch(args=GL)
    pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
    pg.on('pageerror', lambda e: print('PAGE ERROR', e)); pg.on('console', lambda m: print('console', m.text) if m.type == 'error' else None)
    pg.goto(f'http://127.0.0.1:{port}/{page}'); pg.wait_for_function('typeof window.render==="function" && window.ready!==false', timeout=120000)
    pg.evaluate('document.fonts.ready'); return b, pg

def stills(page, times, pattern, w=1080, h=1920, root='.', q=92):
    s, port = _serve(root); outs = []
    with sync_playwright() as p:
        b, pg = _open(p, port, page, w, h)
        for t in times:
            pg.evaluate(f'window.render({t})'); o = pattern.format(t=f'{t:05.2f}')
            pg.screenshot(path=o, type='jpeg' if o.endswith('jpg') else 'png', **({'quality': q} if o.endswith('jpg') else {})); outs.append(o)
        b.close()
    s.shutdown(); return outs

def _part(a):
    page, root, i0, i1, out, w, h = a
    s, port = _serve(root); tmp = out.replace('.mp4', f'.{os.getpid()}.tmp.mp4')
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS), '-i', '-', '-c:v', 'libx264',
                           '-crf', '13', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b, pg = _open(p, port, page, w, h)
        for i in range(i0, i1):
            pg.evaluate(f'window.render({i / FPS})'); ff.stdin.write(pg.screenshot(type='jpeg', quality=94))
        b.close()
    ff.stdin.close(); ff.wait(); assert ff.returncode == 0; os.replace(tmp, out); s.shutdown(); return out

def render(page, dur, out, w=1080, h=1920, root='.', workers=2):
    n = int(round(dur * FPS)); cut = [round(n * k / workers) for k in range(workers + 1)]
    jobs = [(page, root, cut[k], cut[k + 1], f'{out[:-4]}_p{k}.mp4', w, h) for k in range(workers)]
    with mp.get_context('spawn').Pool(workers) as pool: parts = pool.map(_part, jobs)
    lst = out + '.txt'; pathlib.Path(lst).write_text(''.join(f"file '{os.path.abspath(x)}'\n" for x in parts))
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', out], check=True)
    for x in parts + [lst]: os.remove(x)
    return out

def truepeak(path, gain='-0.8dB', limit=0.8):
    tmp = path.replace('.mp4', '.tp.mp4')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-c:v', 'copy', '-af', f'volume={gain},alimiter=limit={limit}:level=false',
                    '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', tmp], check=True); os.replace(tmp, path); return loudness(path)

def deliver(master, audio, outdir, stem, kbps=3800):
    r = _deliver(master, audio, outdir, stem, kbps)
    return {k: (v[0], os.path.getsize(v[0]), truepeak(v[0])[:0] + loudness(v[0])) for k, v in r.items()}
