One JSON file per 3D video, posted by .github/workflows/post-tech-3d.yml (renderer: src/mahanavi/video/explainer_3d.py, scenes: web3d/engine.js).
English voice (edge-tts), a 3D camera that flies to whatever the voice is explaining. Files named sample-* are never posted by a push.
Name files YYYY-MM-DD-a.json and YYYY-MM-DD-b.json for the two videos of a day.

Top level: title (max 100), length ("short" = 4 to 5 minutes, 560 to 720 narration words; "long" = 8 to 9 minutes, 1150 to 1450 words),
headline (up to 3 lines of 22), sub, accent [r,g,b], category, ask, tags, recap (for humans), voice (optional, default en-US-AndrewNeural),
publish_at (UTC ISO 8601, e.g. 2026-12-23T09:30:00Z: uploaded private, YouTube makes it public then), scenes.

scene: {layout, title, chapter (optional, at least 4 in total, first scene must have one), headline (true on the first scene only), items (1 to 8), beats}
- layout: line, ring, stack, grid, bars, arc.
- item: {label (max 26), sub (max 34), shape, color "#rrggbb", value (bars), shot "https://..."}
  shape: box, sphere, globe, cylinder, disc, torus, cone, octa, server, cloud, chip, slab (stack uses slab).
  shot shows a screenshot of a public page as a floating panel (no login, no donation banner; some sites such as cloudflare.com refuse the screenshot).
- beat: {say (max 70 words, one spoken passage), focus (item number the camera flies to, -1 = overview), caption (max 70, shown on screen), cam (optional: wide, top, low, dolly)}
Items appear when the beat that focuses them starts, so order the beats the way the story builds. Links with moving packets join neighbouring items (line, ring, stack, arc).
Never use the em dash symbol.
