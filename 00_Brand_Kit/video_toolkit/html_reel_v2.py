"""html_reel_v2.py — render an HTML page with a deterministic window.render(t) to MP4 (Blacksail toolkit).

v2 (W49, 30 Nov 2026): adds  - stills(html, times, out_pattern) for contact sheets / QA
                             - deliver(master, audio_wav, outdir, stem) -> 9:16, 4:5 (crop y190), 1:1 (padded) cuts,
                               2-pass ~3.8 Mbps H.264 + AAC loudnorm -14 LUFS / -1.5 dBTP, faststart, < 9.5 MB check.
Usage:
  from html_reel_v2 import render, stills, deliver
  render('reel.html', 12.0, 'master.mp4')            # silent 1080x1920 master, 30 fps
  deliver('master.mp4', 'audio.wav', 'out', 'w49_clocks')
"""
import subprocess, os, pathlib, json
from playwright.sync_api import sync_playwright

W, H, FPS = 1080, 1920, 30

def _page(p, html, w=W, h=H):
    b = p.chromium.launch()
    pg = b.new_page(viewport={'width': w, 'height': h}, device_scale_factor=1)
    pg.goto(pathlib.Path(html).resolve().as_uri())
    pg.wait_for_function('typeof window.render === "function"')
    pg.evaluate('document.fonts.ready')
    return b, pg

def render(html, dur, out, w=W, h=H, fps=FPS):
    n = int(round(dur * fps))
    ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(fps),
                           '-i', '-', '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', out],
                          stdin=subprocess.PIPE)
    with sync_playwright() as p:
        b, pg = _page(p, html, w, h)
        for i in range(n):
            pg.evaluate(f'window.render({i / fps})')
            ff.stdin.write(pg.screenshot(type='jpeg', quality=95))
        b.close()
    ff.stdin.close(); ff.wait()
    return out

def stills(html, times, pattern, w=W, h=H):
    outs = []
    with sync_playwright() as p:
        b, pg = _page(p, html, w, h)
        for t in times:
            pg.evaluate(f'window.render({t})')
            o = pattern.format(t=f'{t:05.2f}')
            pg.screenshot(path=o, type='jpeg', quality=95); outs.append(o)
        b.close()
    return outs

def _enc(src, vf, out, kbps=3800):
    base = ['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-vf', vf, '-c:v', 'libx264', '-b:v', f'{kbps}k',
            '-preset', 'slow', '-pix_fmt', 'yuv420p', '-r', '30']
    log = out + '.log'
    subprocess.run(base + ['-pass', '1', '-passlogfile', log, '-an', '-f', 'mp4', '/dev/null'], check=True)
    subprocess.run(base + ['-pass', '2', '-passlogfile', log, '-c:a', 'aac', '-b:a', '128k',
                           '-movflags', '+faststart', out], check=True)
    for f in pathlib.Path(out).parent.glob(pathlib.Path(log).name + '*'):
        f.unlink()

def deliver(master, audio, outdir, stem, kbps=3800):
    os.makedirs(outdir, exist_ok=True)
    mixed = f'{outdir}/{stem}_mix.mp4'
    pre = 'acompressor=threshold=-18dB:ratio=3'
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', audio, '-af', pre + ',loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json',
                        '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(r[r.rfind('{'):r.rfind('}') + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
          f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', master, '-i', audio, '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-af', pre + ',' + ln + ',alimiter=limit=0.84:level=false',
                    '-ar', '48000', '-c:a', 'pcm_s16le', '-shortest', mixed.replace('.mp4', '.mov')], check=True)
    src = mixed.replace('.mp4', '.mov')
    outs = {
        '1080x1920': 'scale=1080:1920',
        '1080x1350': 'crop=1080:1350:0:190',
        '1080x1080': 'crop=1080:1350:0:190,scale=864:1080,pad=1080:1080:108:0:color=0x0A1124',
    }
    res = {}
    for k, vf in outs.items():
        o = f'{outdir}/{stem}_{k}.mp4'
        _enc(src, vf, o, kbps)
        res[k] = (o, os.path.getsize(o))
        assert os.path.getsize(o) < 9.5e6, (o, os.path.getsize(o))
    os.remove(src)
    return res

def loudness(path):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-i', path, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr
    tail = r[r.rfind('Summary:'):]
    return ' '.join(tail.split())
