#!/usr/bin/env python3
"""Pack the film's frames for the home page.

    pack.py <frames dir> [--out <site>/film] [--only tall|wide] [--jobs 10] [--part ring,seqs,hero,loops,stills]

<frames dir> is what the film rig wrote (README.md): <shape>/<name>/NNNN.png, clean
(not posterised: film.js posterises in the page, through the engine's own 4x4 cell).

Out, per shape:
    ring/NNN.avif        the hero's turn, every RING_STEP-th frame (the scroll unwinds it)
    <seq>/NNN.avif       every flight's frames, scrubbed by the scroll
    hero.mp4             the turning tower, one lap, loops
    <stop>.mp4           each stop alive on a still camera; its seam is a dither dissolve
                         Both are PLANES, not pictures: Y | Cb | Cr side by side as grey
                         (three frames wide), which film.js puts back together. H.264 on
                         the web is 4:2:0, and at one sample an art pixel that halves the
                         colour of every neon sign; packed, colour keeps every pixel, and
                         no browser's choice of colour matrix can shift it (grey has none).
                         Under every frame is a strip of CAL rows: a grey ramp, in
                         macroblocks of its own so the picture's noise stays out of it
                         (the frame is first padded to a multiple of 16 rows). Safari puts
                         its own curve on decoded video (grey 128 comes back 139, whatever
                         the file's colour tags say), so film.js reads the ramp and undoes
                         whatever curve it finds.
    still/<stop>.webp    one picture a stop, for browsers on the stills path
and film.json beside them, which film.js reads.

Needs ffmpeg (libaom-av1, libx264, libwebp), pillow and numpy.
"""
import argparse, glob, json, os, shutil, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image

RING_STEP = 12          # of the hero's 24 fps: a ring frame every half second, 3.75 degrees
HERO_FPS = 24
LOOP_FPS = 10
SEAM = 6                # frames of dissolve where a loop meets its own start
CRF_FLY = 50            # frames only ever seen moving
CRF_REST = 34           # every REST_EVERY-th frame: where film.js lets the camera come to rest
CRF_STOP = 30           # the frame a stop stands on
REST_EVERY = 4
CRF_HERO = 31
CRF_LOOP = 28
CRF_OUTRO = 31          # the last loop plays under a dither, behind the page's foot
CAL = 16                # rows of grey ramp under every video frame (film.js: calibrate)
CAL_PATCH = 16          # a patch every 16 pixels: grey 0, 4, 8 ... 252, then 255 to the edge

# Flights, in the order the page flies them, and the stop each one lands on.
SEQS = ["dive", "meet", "f1", "f2", "f3", "f4", "v0", "v1", "v2", "o0", "o1"]
LANDS = {"meet": "friends", "f1": "tables", "f2": "slots", "f3": "world", "v1": "vip", "o1": "outro"}
LOOPS = ["friends", "tables", "slots", "world", "vip", "outro"]

COLOR = ["-colorspace", "bt709", "-color_primaries", "bt709"]


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit("FAILED: " + " ".join(cmd) + "\n" + r.stderr[-2000:])


def avif(src, dst, crf):
    run(["ffmpeg", "-y", "-loglevel", "error", "-i", src,
         "-vf", "scale=out_color_matrix=bt709:out_range=full,format=yuv444p",
         "-c:v", "libaom-av1", "-still-picture", "1", "-crf", str(crf), "-b:v", "0", "-cpu-used", "4",
         "-color_range", "pc", "-color_trc", "iec61966-2-1", *COLOR, dst])


def planes(src, dst):
    """Y | Cb | Cr of a frame, side by side, as one grey picture (film.js undoes this)."""
    a = np.asarray(Image.open(src).convert("RGB")).astype(np.float64)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    y = 0.299 * r + 0.587 * g + 0.114 * b
    out = np.concatenate([y, 128 + (b - y) * 0.564, 128 + (r - y) * 0.713], axis=1)
    patch = np.arange(out.shape[1]) // CAL_PATCH
    ramp = np.where(patch >= 64, 255, patch * 4).astype(np.float64)
    pad = -out.shape[0] % 16        # the ramp starts on a macroblock row
    out = np.concatenate([out, np.repeat(out[-1:], pad, axis=0), np.tile(ramp, (CAL, 1))], axis=0)
    Image.fromarray(np.clip(np.rint(out), 0, 255).astype(np.uint8), "L").save(dst)


def reel(files, fps, dst, crf, jobs):
    with tempfile.TemporaryDirectory() as tmp:
        with ThreadPoolExecutor(jobs) as pool:
            list(pool.map(lambda t: planes(t[1], os.path.join(tmp, f"{t[0]:04d}.png")), enumerate(files)))
        h264(os.path.join(tmp, "%04d.png"), fps, dst, crf, fps * 2)


def h264(pattern, fps, dst, crf, gop):
    run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(fps), "-i", pattern,
         "-vf", "scale=out_range=tv,format=yuv420p",
         "-c:v", "libx264", "-preset", "veryslow", "-crf", str(crf), "-profile:v", "high",
         "-g", str(gop), "-bf", "2",
         # NO colour tags. A clip tagged bt709 is colour-managed by Chrome, which darkens
         # the three grey planes (-2 levels in the shadows = -6 in red and blue once
         # rebuilt). Untagged, the planes come back as written (measured: < 1 level).
         "-movflags", "+faststart", "-an", dst])


def frames(root, shape, name):
    return sorted(glob.glob(os.path.join(root, shape, name, "*.png")))


def cell(w, h):
    """The engine's 4x4 ordered-dither cell (Shaders.swift, bayer4), 0 ... 15/16."""
    def b2(x, y):
        v = np.floor(x) / 2 + np.floor(y) ** 2 * 0.75
        return v - np.floor(v)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float64)
    yy = h - 1 - yy
    return b2(0.5 * xx, 0.5 * yy) * 0.25 + b2(xx, yy)


def seam(files, tmp):
    """A loop that meets its own start: the last SEAM frames dissolve into the first
    through the dither cell, a few more pixels a frame. The page starts it SEAM frames
    in, on a frame that is the take's own."""
    first = np.asarray(Image.open(files[0]).convert("RGB"))
    h, w, _ = first.shape
    c = cell(w, h)[..., None]
    n = len(files)
    for p in range(n - SEAM):
        if p < SEAM:
            head = np.asarray(Image.open(files[p]).convert("RGB"))
            tail = np.asarray(Image.open(files[n - SEAM + p]).convert("RGB"))
            out = np.where(c < (p + 1) / (SEAM + 1), head, tail)
            Image.fromarray(out.astype(np.uint8)).save(os.path.join(tmp, f"{p:04d}.png"))
        else:
            shutil.copyfile(files[p], os.path.join(tmp, f"{p:04d}.png"))
    return n - SEAM


def pack(root, out, shape, jobs, parts):
    dst = os.path.join(out, shape)
    os.makedirs(dst, exist_ok=True)
    hero = frames(root, shape, "hero")
    if not hero:
        sys.exit(f"no hero frames under {root}/{shape}")
    w, h = Image.open(hero[0]).size
    info = {"w": w, "h": h, "ring": len(hero) // RING_STEP, "hero": len(hero) / HERO_FPS, "seqs": {}, "loops": {}}
    todo = []

    if "ring" in parts:
        shutil.rmtree(os.path.join(dst, "ring"), ignore_errors=True)
    os.makedirs(os.path.join(dst, "ring"), exist_ok=True)
    for i in range(info["ring"]):
        todo.append((hero[i * RING_STEP], os.path.join(dst, "ring", f"{i:03d}.avif"), CRF_STOP if i == 0 else CRF_REST if i % REST_EVERY == 0 else CRF_FLY, "ring"))

    for name in SEQS:
        files = frames(root, shape, name)
        if not files:
            sys.exit(f"no frames for {name} ({shape})")
        info["seqs"][name] = len(files)
        if "seqs" in parts:
            shutil.rmtree(os.path.join(dst, name), ignore_errors=True)
        os.makedirs(os.path.join(dst, name), exist_ok=True)
        for i, f in enumerate(files):
            stop = len(files) == 1 or (name in LANDS and i == len(files) - 1)
            crf = CRF_STOP if stop else CRF_REST if i % REST_EVERY == 0 else CRF_FLY
            todo.append((f, os.path.join(dst, name, f"{i:03d}.avif"), crf, "seqs"))

    todo = [t for t in todo if t[3] in parts]
    with ThreadPoolExecutor(jobs) as pool:
        list(pool.map(lambda t: avif(t[0], t[1], t[2]), todo))

    if "hero" in parts:
        reel(hero, HERO_FPS, os.path.join(dst, "hero.mp4"), CRF_HERO, jobs)

    for name in LOOPS:
        files = frames(root, shape, name)
        if not files:
            sys.exit(f"no frames for the {name} loop ({shape})")
        info["loops"][name] = {"seconds": (len(files) - SEAM) / LOOP_FPS, "start": SEAM / LOOP_FPS}
        if "loops" in parts:
            with tempfile.TemporaryDirectory() as tmp:
                n = seam(files, tmp)
                reel([os.path.join(tmp, f"{p:04d}.png") for p in range(n)], LOOP_FPS, os.path.join(dst, name + ".mp4"),
                     CRF_OUTRO if name == "outro" else CRF_LOOP, jobs)

    if "stills" in parts:
        os.makedirs(os.path.join(dst, "still"), exist_ok=True)
        stills = {"hero": hero[0]}
        for seq, stop in LANDS.items():
            stills[stop] = frames(root, shape, seq)[-1]
        for stop, f in stills.items():
            run(["cwebp", "-quiet", "-q", "82", "-m", "6", "-sharp_yuv", f, "-o", os.path.join(dst, "still", stop + ".webp")])
    return info


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frames")
    ap.add_argument("--out", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "film"))
    ap.add_argument("--only")
    ap.add_argument("--jobs", type=int, default=10)
    ap.add_argument("--part", default="ring,seqs,hero,loops,stills")
    a = ap.parse_args()
    out = os.path.abspath(a.out)
    os.makedirs(out, exist_ok=True)
    manifest = os.path.join(out, "film.json")
    data = json.load(open(manifest)) if os.path.exists(manifest) else {"shapes": {}}
    for shape in ([a.only] if a.only else ["tall", "wide"]):
        data["shapes"][shape] = pack(a.frames, out, shape, a.jobs, set(a.part.split(",")))
    data["rest"] = REST_EVERY
    data["cal"] = CAL
    json.dump(data, open(manifest, "w"), indent=1)
    print("packed to", out)


if __name__ == "__main__":
    main()
