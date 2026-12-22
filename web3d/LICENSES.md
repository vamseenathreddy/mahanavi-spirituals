# What the 3D engine is made of

| Part | Source | Licence |
|---|---|---|
| Engine code (`src/`), scenes, music and sound (`explainer_3d_sound.py`) | made for this channel | own work |
| three.js | threejs.org | MIT |
| Earth day, night, height, water and cloud maps (`assets/earth`) | NASA imagery, as packaged in three-globe | public domain imagery, package MIT |
| Room lighting (`assets/hdri`), surface maps (`assets/normals`) | pmndrs assets | CC0 (`assets/CC0_LICENSE`) |
| Fonts Inter, Figtree, JetBrains Mono (`assets/fonts`) | Fontsource | SIL Open Font License 1.1 |
| Card icons (`src/icons.js`) | Lucide | ISC |
| Depth maps for photos | Depth Anything V2 Small, downloaded when a video is made | Apache 2.0 |
| Photos | Wikimedia Commons, only public domain, CC0 and CC BY, credited in the picture and the description | per photo |

Build: `cd web3d && npm ci && npm run build` (writes `dist/engine.js`, which is committed so the video machines need no build step).
