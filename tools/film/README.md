# The film behind the home page

The home page stands on one picture: the game's own engine (Hyper Pixel, 2.0), filmed
headless on the Mac and flown by the scroll. Nothing on it is a mock-up or a screen
recording: every frame is drawn by the renderer the app ships.

```
film.json   the shot list: scenes, camera moves, stops          (this folder)
   │  WebFilmDumpTests (CasinoBros repo) films it, frame by frame, to PNG
   ▼
pack.py     PNG → AVIF frames, looping videos, stills, film/film.json
   ▼
film.js     draws it: posterise, hard pixels, the scroll          (site root)
```

## Film it

In the app's repo (`~/dev/CasinoBros/CasinoCore`):

```sh
CFL_DUMP_HYPERPIXEL=/tmp/film \
CFL_WEB_FILM=$HOME/dev/casino-floor-live/tools/film/film.json \
swift test --filter WebFilmDumpTests/testWebFilm
```

About 15 minutes for both shapes (`wide` 640 × 360, `tall` 360 × 640). Narrow it with
`CFL_WEB_SIZE=tall`, `CFL_WEB_SCENE=main`, `CFL_WEB_ONLY=dive,f2` (ops by name).
`stills.json`, `stills-vip.json` and `dive-test.json` are the framing sheets the shots
were picked from; `WebFilmDumpTests/testWebSurvey` prints where everything stands on a
storey.

The frames come out CLEAN (not posterised). The page posterises them itself through the
engine's own 4 × 4 dither cell: a dither locked to the screen over a moving picture is
noise to every codec. `CFL_WEB_DITHER=1` bakes it in, for looking at a frame as the app
would show it.

## The shot list

A scene is a storey at an hour, a weather and a house-lights mood. Its ops run in order:

| op | what it does |
|---|---|
| `guests` | friends on the floor (`id` is the name tag); a second call walks them to new spots |
| `warm` | let the room run |
| `walk` | send YOU to a station or a point |
| `title` | the crown up, the camera on the home screen's orbit |
| `orbit` | one lap of the tower (the landing's video, and the ring frames) |
| `dive` | the app's own dive from the orbit down to the door |
| `fly` | the camera to a shot (`look`, `az`, `pitch`, `width` in world units, `fov`), over `frames`, while the room runs `seconds`; `arc` backs off mid-way, `rise` tips up; `shift: {wide: [x, y], tall: [x, y]}` moves the subject right/up by that share of the picture, so the page's card (at the side on a desktop, at the foot on a phone) is not over it |
| `loop` | the room alive on a still camera (filmed on a copy, so the next flight leaves from the arrival) |
| `still` | one picture |

A stop on the page is where a flight ends: its last frame is what the scroll rests on, and
the `loop` filmed there is what plays.

## Pack it

```sh
python3 -m venv /tmp/venv && /tmp/venv/bin/pip install pillow numpy
/tmp/venv/bin/python tools/film/pack.py /tmp/film            # → film/
/tmp/venv/bin/python tools/film/pack.py /tmp/film --only tall --part loops
```

Needs ffmpeg with libaom-av1, libx264 and `cwebp`. Then bump `data-v` on `.film` in
`index.html` (and the two preload links), or browsers keep the old frames.

## The page side

`index.html` names the film in its markup: `data-fly="dive,meet"` on a spacer is the
frames that scroll flies (a `~` between two names is a dither dissolve, for a change of
storey), `--fly` is its height in screen-heights × 100, and `data-loop="friends"` on the
section after it is the stop it lands on. Add a stop by adding its ops to `film.json`, its
names to `SEQS`/`LANDS`/`LOOPS` in `pack.py`, and a spacer + section to the page.

What the packer does with a frame depends on who sees it: the frame a stop stands on is
crf 30, every fourth frame crf 34, the rest crf 50. `film.js` lets the camera come to rest
only on the first two kinds (a scroll that stops mid-flight glides to the nearest one).
The videos are untagged on purpose: Chrome colour-manages a clip tagged bt709 and the
rebuilt colours come out dark.

Safari puts a curve of its own on every decoded video, tagged or not (grey 128 comes back
139; on the colour planes that is a purple wash over the whole picture). So each video
frame carries a grey ramp under it, 16 rows in macroblocks of their own, and `film.js`
reads it once a video and undoes whatever curve it finds (`calibrate`). In Chrome the
ramp comes back as written and nothing is changed. Check a new pack on an iPhone
simulator: `xcrun simctl openurl <udid> http://127.0.0.1:8765/` then a screenshot.

The Apple Vision Pro pictures in `vision/` are frames of a capture made on the headset
(1600 x 900). The Window one is levelled: the TV's four corners are mapped to a rectangle.

To re-film part of it: `CFL_WEB_ONLY=meet,friends,f1` (and `CFL_WEB_SIZE=tall`) into a
fresh folder, copy those folders over the full render, pack again. A flight leaves from
the shot before it, so re-film the flight after any stop you move.

`index.html?film=stills` shows the stills path on any machine; `tools/film/phone.html`
is the page in a phone's shape for a desktop browser.

Fallbacks, all in `film.js`: no AVIF, Reduce Motion or Save-Data shows one still a stop
(`film/<shape>/still/`) and dissolves between them; a slow line loads every other frame.
