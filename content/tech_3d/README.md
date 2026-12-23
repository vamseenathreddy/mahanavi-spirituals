# 3D explainer videos (Reddy Linux)

One JSON file = one video, 1920x1080, English voice, original music. Files named `sample*` are never posted by a push.
ONE video a day (owner, 23 Dec 2026), 4 to 5 minutes. No 2D videos and no Shorts on this channel.
Name it `YYYY-MM-DD.json`, with the date on which it goes public. Model to copy: `sample-dns.json`.
Program: `src/mahanavi/video/explainer_3d.py`. Scenes: `web3d/src/sets/`. Workflow: `.github/workflows/post-tech-3d.yml`.
Write names normally ("Reddy Linux"). Where the voice gets a name wrong, `SAY_AS` in the program gives the voice another spelling.
`replaces` (optional): the id of a not yet public video that this one corrects; it becomes private with no publish time.

## Next video: 24 Dec 2026 (picked 23 Dec from the week's news; delete this section once 2026-12-24.json is on main)
Topic: why your next phone or laptop costs more. AI data centres are buying up memory, so ordinary RAM got expensive. Follow ONE memory wafer in the factory: will it become AI memory or your phone's RAM?
It is the turn of AI, graphics cards, chips or computers. If the owner names another topic, his wins.
Leads seen on 23 Dec (read and check each page again, say from when a number is):
- PC memory contract price hit a record 28 dollars in November 2026 (8Gb DDR4, eighth monthly rise): https://shattered.io/nand-contract-price-falls-8-percent-first-drop-23-months-pc-dram-record-dec-3/
- TrendForce forecast: DRAM prices settle in the second half of 2027 and fall in 2028: https://www.tweaktown.com/news/114958/ram-prices-could-finally-start-falling-in-2028-according-to-a-new-forecast/index.html
- Micron says its AI memory (HBM) is sold out for 2027 (secondhand here, confirm on Micron's own earnings release): https://www.vlsi.kr/en/trendforce-2027-memory-demand-cut-en/
Backup topic: can an AI chip prove where it is? Congress passed a package with location tracking for exported AI chips on 21 Dec, not yet signed when read: https://www.nextgov.com/artificial-intelligence/2026/12/congress-passes-ai-chip-export-controls-package/417940/ Keep it about the technology, no country bashing.

## What the owner wants (22 Dec 2026)
"User should feel happy after knowing something, not just moving and shaking. Make it professionally rich every time. Use practical realistic images."
So: the viewer must LEARN something and enjoy it. Nothing moves without a reason. Real photos, real web pages, real terminal output.

## The story (write this first, as plain text)
1. Hook (first 8 seconds): a question about something the viewer does every day, with a surprise in it.
2. Take ONE concrete example and follow it from start to end (in the sample: opening nasa.gov on a phone). Do not list facts, tell what happens next.
3. Every chapter answers one question and ends with a payoff the viewer can repeat to a friend. Those payoffs are the `aha` acts: 3 to 6 in a short video, 5 to 8 in a long one.
4. Use comparisons from daily life (a pizza chain with one phone number), then show the real thing.
5. Explain at least one small mystery from the viewer's own life ("why does my friend see the new page and I see the old one?").
6. Let the viewer take a guess once (`quiz`) just before the biggest surprise.
7. Give something to try (a command, a setting, something to look for).
8. End by coming back to the first scene: the page opens. Then one warm sentence and a question for the comments.
Speak like a friendly teacher: short sentences, one idea each, everyday words. Numbers in words when spoken. Write "dot gov", not ".gov", in `say`.
Check every fact on a page you have read, and list it in `sources`. Never invent. Never use the em dash symbol. No private people, no photos of famous people.

## Top level
`title` (max 100, honest and searchable), `length`: `short` (4 to 5 minutes, about 600 to 740 words) or `long` (8 to 9 minutes, about 1200 to 1340 words; `check` prints the exact estimate),
`headline` (1 to 3 lines of 20) and `kicker` for the opening, `sub` (first line of the description), `category`, `ask`, `tags`,
`accent` and `warm` colours, `publish_at` (UTC ISO time, optional), `sources` [{fact, url}] (3 or more),
`thumb`: {scene, beat, at, text: 1 to 3 lines of 14 ("**13?**" = coloured; short words become huge), shot, side: left|right}.
`**words**` are coloured in every on-screen text.

## assets: real material, fetched when the video is made
- `photos`: {key: {"commons": "File:Name.jpg", "author": "Name", "depth": true, "crop": [l,t,r,b]}}. Only public domain, CC0 and CC BY are accepted. `depth: false` for maps, drawings and documents.
  Find photos: run the workflow with mode `photos` and search words, look at the sheets on branch `video-preview`, copy the file name. Use simple search words ("server room racks", "ARPANET").
- `pages`: {key: {"url", "find": ["exact words" or "/regular expression/"], "show": "address to display", "device": "desktop"|"phone", "wait": seconds, "close": ["css of a pop-up's close button"]}}. No login, no cookie wall. Refused so far: cloudflare.com, usgs.gov, jpl.nasa.gov.
- `terminals`: {key: {"run": "command", "show": "shorter form", "keep": [regex], "few": {regex: n}, "need": [text], "vars": {"ip": "regex with (group)"}}}. The command really runs. Use the value anywhere as `{{ip}}`.
- `data`: {key: [[lat, lon, size], ...]} or {"source": "root-servers"} for lights on the Earth.

## Scenes
{`set`, `title` (2 lines with \n, becomes a chapter; every second or third scene, not all), `data`, `beats`}
Beat: {`say` (4 to 62 words), `shot` (where the camera goes), `do` [acts], `pause` (extra seconds after)}. The camera glides to the shot once and then keeps pushing slowly. `from` + `hold` open on a wide view first.

| set | what you see | data | shots |
|---|---|---|---|
| `earth` | NASA Earth, city lights, true coordinates | `sun` [lat, lon] of noon, `points` [{id, lat, lon}] | {lat, lon, alt (1 = one Earth radius up), side -1..1} or {fit: [ids], pad} |
| `desk` | `device`: `phone`, `laptop`, `monitor` or `paper` on a wooden desk, `room`: hall, city, lobby, studio, apartment | phone: `url`, `page`, `waiting`; monitor: `page`; laptop: `terminal` {title, size}; paper: `image` | "wide", "device", {view: "screen", v, zoom}, {mark: n} = go to highlight n |
| `datacenter` | server aisle | `racks` [{id, label, side l/r, slot 1..18, color}] | {on: id} or {z, walk} to walk down the aisle |
| `photo` | a real photo with depth | `image` | {u, v (0..1, point of interest), zoom 1.12 to 2, slide} |
| `keys` | keyboard keys dropping into a case | `items` (letters or short words, up to 16), `caseText`, `rows` | "left", "front", "top", "low", {on: item} |

| `chip` | macro view of a processor with memory stacks on its circuit board | `cores` (16 or 32), `memory` (0 to 8 stacks) | "whole", "wide", "top", {view: "macro", on}, {on: die, memory, package, power, board} |
| `layers` | exploded view of a product: battery cell, phone screen, network layers | `layers` top first [{id, look, color, h}], look: metal, copper, gold, glass, plastic, rubber, carbon, crystal, pixels, circuit, light | "whole", "wide", "top", {on: id} |
| `compare` | glass tubes that fill with glowing liquid, for 2 to 5 real numbers | `items` [{id, label, value, color}], `max` | "front", "left", "low", {on: id} |
| `cards` | glass cards with an icon, linked by light: steps, choices, a tree | `items` [{id, icon, title, sub, color, level}], `layout`: row, vs, loop, tree, `links` | "front", "left", "low", "high", {on: id or [ids]} |

Earth also shows satellites: `sats` [{id, lat, lon, alt, size, speed}] with shot {sat: id}, and `swarm` {n, alt, planes} for a constellation.
Card icons (Lucide names): see `web3d/src/icons.js` (server, smartphone, database, lock, key-round, shield-check, satellite, router, battery-charging, brain, bug, user, globe, ...).

Use at least 4 different sets, at least 2 photos and at least 4 scenes with real material. Never 3 scenes of the same set in a row.

## Acts (`at` = words spoken in this beat; the action starts exactly on them)
- Words on screen: `key` {text, max 2 lines of 40}, `aha` {text, max 2 lines of 34, label}, `num` {value, from, prefix, suffix, label}, `talk` {on, name, text max 90, who: q question / a answer / y success, tail}, `label` {on, label, sub}, `list` {items}, `subscribe` (once, near the end).
- `quiz` {q (max 80), options (2 or 3 of 14 characters), answer (0 to 2), reveal: "words"}: the viewer guesses, a 3 second countdown runs, then the answer lights up when a LATER beat says the reveal words. Give the question beat `pause` 2.7. One in a short video, two in a long one: this is the most interactive moment, so ask something surprising.
- earth: `pin` {on, label, sub}, `arc` {from, to, dur, color}, `dots` {set: key in assets.data}
- desk: `type` {text or asset, dur}, `go`, `load`, `out` {asset, every}, `mark` {n} on a page or {find, good} in a terminal
- datacenter: `light` {on}, `packet` {from, to, dur}; keys: `drop` {dur}, `light` {on}
- chip: `light` {on: die or memory}, `flow` {from, to} (data racing between parts), `open` / `close` (parts lift apart); layers: `open`, `close`, `light` {on}
- compare: `grow` (all, or {on}); cards: `show` {on: id or [ids]}, `light` {on}, `link` {from, to}, `tick` {on}, `cross` {on}; earth: `swarm`, `arc` also between a satellite and a place
Texts leave when the beat ends (`hold`: "scene" keeps them, `until`: "words" ends them earlier). At most one text and one label at a time.

## Placement and common mistakes
- `shift` [x, y] in a shot moves the subject aside so words have free space: [0.17, 0] puts it right (texts `key`, `num`, `list` and titles stand on the left), [-0.17, 0] left. `dist` 1.2 = farther, 0.8 = closer. `angle` and `up` in degrees.
- `key` with `pos`: "left" stands in the middle left, "top" at the top. `talk` with `tail`: "right" stands left of its subject, "left" right of it, `dx` and `dy` in pixels.
- Do not cover what the voice talks about: if a caption would lie on the important part, use `shift` or start the caption later.
- One camera move per beat. Give a beat at least 4 seconds. The same view twice in a row is fine, the camera then just carries on inwards.
- `find` must be the page's own words (copy them from the page). Highlight few words: they are shown large.
- A photo must show exactly what is said in that moment. Say "machines like these", not "this is the server", unless it is.
- Vary the scenes: a video about chips lives in `chip`, `layers` and `compare`, one about networks in `datacenter` and `earth`, one about apps in `desk` and `cards`.
- Numbers on screen and in the voice must be the same number.

## Before publishing
1. `PYTHONPATH=src python -m mahanavi.video.explainer_3d check content/tech_3d/NAME.json`
2. Preview (mode `preview`), look at EVERY sheet: right page shown, nothing cut off or covered, text readable, photo fits the words, picture agrees with what is said. The log shows SECONDS: 240 to 300 or 480 to 540.
3. Fix and preview again. Only then publish.
