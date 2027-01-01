# Stuy Town: entrances, and which way the letters run

Research notes, December 2026. Used by `tools/sun_map/build.py`.

**Seen in person:** 14 Stuyvesant Oval 08-A faces south. The main entrance is on the south side,
A, B, G, H are on that side and C, D, E, F at the back. (Peter Cooper Village is the other way
round: C, D, E, F are on the entrance side, docs/pcv_entrances.md.)

## What the map uses

1. **Each side:** in a straight chain of crosses C, D, E, F are on one long side, A, B, G, H on the other.
2. **Letters run clockwise, seen from above, in every building:**
   - every CBRE floor plan;
   - with A, B, G, H on the entrance side, clockwise letters fit the Oval view tags at 1, 11, 12 and
     18 Stuyvesant Oval, 4 of 4. Counter-clockwise fits none;
   - 447-455 E 14th is a mirror image of 442-450 E 20th, and the listing sizes fit clockwise
     letters better there too (15.0 against 13.6, 15 clues).

   (The visit to 14 Stuyvesant Oval noted "counter-clockwise from the main entrance". Its sides don't
   depend on this, only whether A or H is at the east end; the view tags decide for clockwise.)
3. **Round the Oval, A, B, G, H are on the entrance side.** The entrance side is StuyTown's building
   point (listings API), which for 14 Stuyvesant Oval matches the visit.
4. **A building of a planned design is turned, not mirrored,** when a turn fits its outline.

| Oval buildings | Entrance, and A, B, G, H | C, D, E, F |
| --- | --- | --- |
| 1, 3 | SSE | NNW |
| 2, 4 | WSW | ENE |
| 5, 7, 9 | NNE | SSW |
| 6, 8, 10 | NE | SW |
| 11, 15, 17 | SW | NE |
| 12, 14, 16 | SSW | NNE |
| 18, 20 | NNW | SSE |
| 19, 21 | not known | not known |

Elsewhere the entrance alone isn't enough: A, B, G, H are on its side round the Oval and at
535 / 545 E 14th, but at the back at 442-448 E 20th, 649-653 E 14th, 274 / 276 First Ave and in PCV.

## Still to find

One apartment settles most or all of a building: its letter, and every direction
its windows face. Record it with `tools/sun_map/confirm.py ... --only`. The sun
map's "Still to check in person" table lists them with the possible answers.

| Buildings | Why |
| --- | --- |
| 605, 615, 625 E 14th | no plan, no clue which side A is on |
| 521, 523, 525 E 14th; 522, 524, 526 E 20th | only weak hints from layouts |
| 622, 624, 626, 628 E 20th | no plan |
| 505, 515 E 14th | same design as 435-445 E 14th, but no listings to say which way it's turned |
| 19, 21 Stuyvesant Oval | no entrance point: which side is the main entrance on? |
| 3, 6 Peter Cooper Rd | clues disagree: which side is the main entrance on? |
| 270, 310 First Ave; 271, 277–279, 309, 315–319 Ave C | single crosses, and a design with no plan |
