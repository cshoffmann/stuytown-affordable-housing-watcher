# Peter Cooper Village: entrances and which way each apartment line faces

Research notes, December 2026. Now used by the sun map: `tools/sun_map/pcv_entrances.py`
writes `tools/sun_map/inputs/pcv_entrances.json`, and `tools/sun_map/build.py` turns
each building's plan so that C, D, E, F face its entrance side.

| Sun map label | When |
| --- | --- |
| *sure* | 13 buildings, where the footpath and StuyTown's point agree |
| *likely* | 6 with StuyTown's point only, and 8 Peter Cooper Rd, settled by its view tags |
| *either way* (70/30 toward the footpath) | 3 and 6 Peter Cooper Rd |

## The rule

Every Peter Cooper Village building is the same long, narrow slab. CBRE's
2006 offering memorandum shows one typical floor "representative of the 21
residential Peter Cooper Village buildings":

- **Floors:** Main (lobby) level, then floors 1-14, all identical above the Main level.
- **8 apartments per floor**, lettered A-H clockwise around the central corridor:

  | Position | Apartments | Size | Layout |
  | --- | --- | --- | --- |
  | One long side | B, A, H, G | | |
  | Other long side | C, D, E, F | | |
  | Corners, on the ends | B, C (one end); G, F (the other) | ~1,220 sq ft | 2BR, often listed as 3BR flex |
  | Middle | A, D, E, H | ~945 sq ft | 1BR, sometimes 2BR flex |
- **Main level: 7 apartments.** There is no D. C (1,412 sq ft) and E (1,338 sq ft) are larger.

The listings agree. Across 66 PCV listings in all 21 buildings, A/D/E/H are always 944 sq ft and
B/C/F/G 1,211 sq ft. E on the Main level is 1,341. No "0M-D" has ever been listed.

**The front entrance is on the C, D, E, F side.** A, B, G and H are on the
back. Seen from above, the letters run clockwise, so the B/C end is 90 degrees
clockwise from the A, B, G, H side.

This is the opposite of "A, B, G, H face the entrance". Each version of the rule
was tested against the 15 PCV listings that carry a view tag (East River or
Empire State Building):

| Rule | Listings that fit | Listings that contradict |
| --- | --- | --- |
| A, B, G, H on the entrance side | 2 | 13 |
| C, D, E, F on the entrance side | 15 | 0 |

For example, 7 Peter Cooper Rd's A, B and H lines are listed with East River
views. Its entrance is on the WSW side (away from the river), so A, B and H
must be on the ENE side, the back.

## 2 Peter Cooper Road

- **Front entrance: SSE long side, near the middle (lobby).** A footpath runs
  to it, and StuyTown's own building coordinate (in the listings API) sits just
  inside that wall. The doors OpenStreetMap marks on the narrow ENE and WSW ends
  are side doors, with steps.
- **C, D, E, F face SSE**, on the entrance side. That is the south side, so
  these are the sunny lines (south is 147 degrees here; the building is turned
  about 30 degrees from the street grid).
- **A, B, G, H face NNW**, the back. They get almost no direct sun.
- **B and C** are at the ENE end, and **G and F** at the WSW end. So C (SSE +
  ENE) gets the morning sun and F (SSE + WSW) the afternoon.

## All 21 buildings

Entrance from OpenStreetMap footpaths that reach the middle of a long side,
and StuyTown's building coordinate. The two agree in 12 of the 15 buildings
where both exist.

| Building | Front entrance faces | Evidence | C, D, E, F face | A, B, G, H face | B/C end | G/F end | Sun map today |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 Peter Cooper Rd | SSE | footpath + StuyTown point | **SSE** | NNW | ENE | WSW | either way |
| 3 Peter Cooper Rd | ENE | footpath (StuyTown point says the other side) | **ENE** | WSW | NNW | SSE | either way |
| 4 Peter Cooper Rd | SSE | footpath + StuyTown point | **SSE** | NNW | ENE | WSW | either way |
| 5 Peter Cooper Rd | WSW | footpath + StuyTown point | **WSW** | ENE | SSE | NNW | either way |
| 6 Peter Cooper Rd | NNW | footpath (StuyTown point says the other side) | **NNW** | SSE | WSW | ENE | either way |
| 7 Peter Cooper Rd | WSW | footpath + StuyTown point | **WSW** | ENE | SSE | NNW | likely |
| 8 Peter Cooper Rd | WSW | footpath (StuyTown point says the other side) | **WSW** | ENE | SSE | NNW | likely |
| 350 First Ave | ENE | StuyTown point | **ENE** | WSW | NNW | SSE | either way |
| 360 First Ave | SSE | StuyTown point | **SSE** | NNW | ENE | WSW | either way |
| 370 First Ave | WSW | StuyTown point | **WSW** | ENE | SSE | NNW | either way |
| 390 E 23rd / 390 First Ave | SSE | footpath + StuyTown point | **SSE** | NNW | ENE | WSW | likely |
| 420 E 23rd | WSW | footpath + StuyTown point | **WSW** | ENE | SSE | NNW | either way |
| 431 E 20th | ENE | footpath + StuyTown point | **ENE** | WSW | NNW | SSE | either way |
| 440 E 23rd | WSW | footpath + StuyTown point | **WSW** | ENE | SSE | NNW | either way |
| 441 E 20th | ENE | StuyTown point | **ENE** | WSW | NNW | SSE | either way |
| 510 E 23rd | WSW | footpath + StuyTown point | **WSW** | ENE | SSE | NNW | either way |
| 511 E 20th | ENE | StuyTown point | **ENE** | WSW | NNW | SSE | either way |
| 530 E 23rd | WSW | footpath + StuyTown point | **WSW** | ENE | SSE | NNW | likely |
| 531 E 20th | ENE | StuyTown point | **ENE** | WSW | NNW | SSE | either way |
| 541 E 20th | ENE | footpath + StuyTown point | **ENE** | WSW | NNW | SSE | either way |
| 601 E 20th | WSW | footpath + StuyTown point | **WSW** | ENE | SSE | NNW | likely |

"Sun map today" is the confidence these lines had in data/sun before the
entrance rule went in. Most were "either way", because the map couldn't tell
which long side the letters start from.

**Least certain:**
- **3 and 6 Peter Cooper Rd:** the footpath and StuyTown's point point to opposite sides.
  The footpath side is used, as at 8 Peter Cooper Rd, where its listings' views confirm the footpath.
- **350, 360, 370 First Ave and 441, 511, 531 E 20th:** StuyTown's point only, no footpath.
- **390 First / 390 E 23rd:** steps in the middle of the NNW side are a side door.
  The lobby path is on the SSE side, matching StuyTown's point and the Empire State views of A and B.

## Sources

- **CBRE Peter Cooper Village / Stuyvesant Town offering memorandum (2006),**
  pp. 12-13 and 36: the typical floor plan, units per floor and sizes.
- **OpenStreetMap** (api.openstreetmap.org), accessed Dec 27, 2026: building
  outlines, footpaths and entrance nodes. (c) OpenStreetMap contributors, ODbL.
- **units.stuytown.com listings** saved by the watcher (data/sun/market_seen.json, data/events.json):
  building coordinates, sizes and view tags.
- **NYC GeoSearch:** returned only building centroids for these addresses, so it is
  no help for entrances.
