# Sun map builder

Works out which way every StuyTown / Peter Cooper Village apartment line
faces and how much direct sun it gets on each floor, and writes `data/sun/`
(read by `unit_sun.py`; the map is `data/sun/sun_map.html`, the 3D view
`data/sun/sun_3d.html`).

    pip install -r tools/sun_map/requirements.txt
    python tools/sun_map/build.py          # about a minute

Or run the **Rebuild sun map** workflow from the Actions tab (it also runs
every Sunday). Record a line you've confirmed with
`python tools/sun_map/confirm.py "1 Stuyvesant Oval" 07-F --faces ENE --oval yes`.

## Inputs

| File | What |
| --- | --- |
| `inputs/osm_buildings.json` | Building outlines and walls from OpenStreetMap (© OpenStreetMap contributors, ODbL), with each wall's direction and whether it faces a street or the Oval |
| `inputs/osm_surroundings.json` | What stands around the complex, from OpenStreetMap: about 1,500 buildings and the Con Ed chimneys with their heights (they shade too), and scenery for the 3D view. Also the roof height and ground level of each of our own buildings, from New York City's Building Footprints survey (NYC Open Data `5zhs-2jue`). Remake with `python tools/sun_map/surroundings.py` (eight OpenStreetMap requests, one to NYC Open Data) |
| `inputs/pcv_entrances.json` | Which long side each Peter Cooper Village building's lobby entrance is on, from OpenStreetMap footpaths and StuyTown's building coordinates. Remake with `python tools/sun_map/pcv_entrances.py` (one OpenStreetMap request) |
| `inputs/cbre_plans.json` | Apartment labels and 2006 sizes read off the typical-floor plans in CBRE's 2006 offering memorandum (pp. 36–39): 272–280 and 330 First Ave, 400–410 and 442–450 E 20th, 435–445 E 14th, and the Peter Cooper Village typical floor. Each apartment's window directions are in `build.py` (`EXPO`) |
| `inputs/line_notes.json` | Lines you've confirmed yourself. Strongest evidence there is: one confirmed line fixes every letter in its building |
| `data/sun/market_seen.json` | Market-rate listings the watcher saves each morning (view tags, layouts, sizes) |
| `data/events.json` | Affordable listings the watcher has seen |
| `geo.py` | Positions, NOAA sun positions, compass (no dependencies) |
| `template.html`, `template_3d.html` | The map page and the 3D page |
| `vendor/` | three.js r128 and its OrbitControls (MIT licence), put inside the 3D page so that one file opens in any browser, offline too |

## Method

1. **Plans.** Each CBRE plan is laid onto its building's outline. The labels
   give the apartments' positions, and `EXPO` gives their window walls.
1b. **Peter Cooper Village.** All 21 buildings share one plan: 8 apartments a
   floor (7 on the Main level, with no D), lettered A–H clockwise, with C, D,
   E, F along one long side and A, B, G, H along the other. The front entrance
   is in the middle of the C/D/E/F side, so the lobby door's side
   (`inputs/pcv_entrances.json`) decides which way every line faces.
   - **sure:** the footpath and StuyTown's point agree.
   - **likely:** only one of the two, or view tags decide.
   - **either way (70/30):** the two disagree and no view tag settles it.

   See `docs/pcv_entrances.md`.
2. **Same design.** Other buildings whose outline matches a planned one after
   turning or mirroring get the same plan. When several ways round fit, the
   listings decide: sizes per letter, and Oval (`VBOV`), East River (`VBRV`)
   and Empire State (`VBESV`) view tags. 647–655 E 14th, 281–287 Ave C and
   245 Ave C / 635–645 E 14th are settled this way.
3. **No plan.** Every floor is 8 apartments round the elevator core, two per
   wing, lettered clockwise. That holds in every plan, and checked against
   the plans this placement matches 70% of lines exactly. Each address's
   core is found from its entrance (the listings API's coordinates) and the
   outline. The evidence then scores each possible spot for A, pooled across
   buildings of the same design:
   - view tags,
   - whether the listed layout is one-sided or two-sided,
   - a prior that in a chain of crosses B/C and F/G sit on the chain wings.

   The result is a probability per spot, not one guess. Round the Oval the
   building's main entrance decides instead: A, B, G, H are on that side
   (`docs/stuytown_entrances.md`).
4. **Sun.** For every wall piece and floor, the sun is checked every 10
   minutes on the 21st of each month, blocked by every building within 600 m:
   its own wings, the rest of the complex, and the blocks across 14th St,
   First Ave, 23rd St and Avenue C. An apartment is in sun when any of its windows is.
   - Heights: the city's surveyed roof and ground levels. Floors hang from the
     roof, 2.8 m apart, which fits the buildings whose top floor the listings
     give. One building (11–17 Stuyvesant Oval) is 13 m off the rest in the
     survey, so it gets the usual height.
   - Hours: plain hours in sun.
   - Trees: floors 1–5 keep only part of their sun, by floor. In leaf
     (May–October) floor 1 keeps 35% and floor 5 keeps 90%; bare, floor 1
     keeps 80%.
5. **Score.** Each 10 minutes counts by how squarely the sun hits the window
   (cos of the angle; the best-lit window counts). October–March count 1.5×,
   and the tree factor applies. Then:
   - raw = morning + 0.75 × afternoon + 0.5 × min(morning, afternoon, 1.5)
   - score = raw scaled so the sunniest 0.5% of lines and floors = 100

   An uncertain line's score is the odds-weighted average over its possible
   spots. Its percentile is among every line on the same floor.
6. **South-facing.** `p_south` is the chance a line has a window looking SE,
   SSE, S, SSW or SW.

The 3D page works out the light in the browser with the same rule, using the
sun's exact direction where `build.py` rounds it to 3°. The two agree to
within about 4 to 7 minutes of sun a day per window on average.

## How accurate it is

- **Heights:** Stuy Town's roofs are 34–39 m and Peter Cooper Village's about
  43 m in the city's survey. Before January 2027 the map used OpenStreetMap's
  floor counts, about 3 m too tall. Neighbours' heights come from the
  same survey by way of OpenStreetMap.
- **Outlines** match the city's to about a metre.
- **Ground:** the sun sums use each building's surveyed level. The 3D page draws
  one even slope, within a metre for 9 buildings in 10.
- **Directions:** hiding each listing's view tag and predicting it from the rest
  gets 22 of the 25 confident calls right (chance: about half). The 3 misses are
  Empire State Building views nearly in line with the wall, which a window on
  either side only gets by looking sideways.
- **Not surveyed:** trees, where each window sits along its wall, and clouds.
