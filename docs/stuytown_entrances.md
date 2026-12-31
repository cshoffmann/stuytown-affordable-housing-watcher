# Stuy Town: does the Peter Cooper Village entrance rule hold?

Research notes, December 2026. The rule (docs/pcv_entrances.md): C, D, E, F are on the
lobby-entrance side and A, B, G, H on the back.

**Short answer:** it holds for all of Peter Cooper Village and for the Stuy Town buildings whose
floor plans we have. Round the Oval it can't be used yet: it holds there only if those buildings
are lettered counter-clockwise, which nothing we have settles.

Each Stuy Town address is a cross, 8 apartments a floor, two per wing. In a straight chain of
crosses C, D, E, F are on one side of the building and A, B, G, H on the other, as in PCV. The
entrance is taken from StuyTown's own building point (listings API): when it's 3-8 m off the
middle it sits in the crook by the lobby. Further out it only marks the street, so it's ignored.

| Buildings | Test | Result |
| --- | --- | --- |
| 442, 444, 446, 448 and 400 E 20th; 274, 276 First Ave | CBRE floor plan | fits, 7 of 7 |
| 649, 651, 653 E 14th | same design as a CBRE plan, confirmed by listing sizes | fits, 3 of 3 |
| 430 / 440 E 20th | Empire State view tag (430, line G), with clockwise letters | fits |
| 1, 11, 12, 18 Stuyvesant Oval | Oval view tags, with clockwise letters | contradicts, 4 of 4 |
| 535 / 545 E 14th | listing sizes, with clockwise letters | contradicts |
| Corner crosses (330 First, 450 E 20th, 272 / 278 First ...) | CBRE floor plan | rule doesn't apply: letters start elsewhere |

Two explanations fit all of this, and they put the sunny side on opposite faces of the last two groups:

1. Letters always run clockwise (as in every CBRE plan), and in some buildings the entrance is on the A, B, G, H side.
2. The entrance is always on the C, D, E, F side, and some buildings are lettered counter-clockwise.

View tags can't separate them (they only tell the two ends of a chain apart), nor can StuyTown's
floorplans (each layout is drawn one way round only).

**What settles it:** in an Oval building, stand at the elevators and see whether the doors run A, B, C ...
clockwise or counter-clockwise; or check which way one A, D, E or H apartment faces
(`tools/sun_map/confirm.py`). 11 Stuyvesant Oval line A: SE + SW if (1), the NE wing if (2).

## In the sun map

- **430 / 440 E 20th:** now *likely*, C, D, E, F facing SSW.
- **505, 515, 535, 545 E 14th:** changed from *likely* to *either way*. The old answer assumed they
  stand the same way round as 435-445 E 14th; turned or mirrored fits are as good.
- **Round the Oval:** unchanged, so it still assumes explanation 1. Its *likely* labels depend on that.
- **2 Peter Cooper Road:** recorded as confirmed (C-F south, A, B, G, H north).
