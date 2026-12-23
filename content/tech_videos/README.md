RETIRED 23 Dec 2026: the owner wants 3D videos only (content/tech_3d). Do not add new files here.

One JSON file per date (YYYY-MM-DD.json) = one Reddy Linux explainer video, posted by .github/workflows/post-tech-explainer.yml.
No voice, so the text on screen must carry the story. Aim for 10 to 16 slides (4 to 6 minutes).

Fields: title (max 100), headline (up to 3 lines of 22), sub, accent [r,g,b], category, ask, tags, recap (up to 6 lines of 60),
slides: each {heading (max 44), points (1 to 4 lines of 90), visual, optional chapter (starts a YouTube chapter; 10 s apart or more)}.

visual is one of
- {"type": "shot", "url": "https://...", "wait": 5, "scroll": 0, "click": "css selector"}: screenshot of a public page (official docs, open demos).
  A page that fails to load leaves a text-only slide. Never use login pages or pages about private people.
- {"type": "net", "layers": [4,6,6,3], "labels": ["input","hidden layers","output"], "backward": false}
- {"type": "flow", "steps": ["2 to 5 short box names"]}
- {"type": "code", "lines": ["up to 12 lines of 52"]}
