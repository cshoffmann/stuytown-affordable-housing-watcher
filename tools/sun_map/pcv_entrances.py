"""
Where each Peter Cooper Village building's front (lobby) entrance is, for the
sun map: writes tools/sun_map/inputs/pcv_entrances.json, read by build.py.

    pip install -r tools/sun_map/requirements.txt
    python tools/sun_map/pcv_entrances.py            # fetches OpenStreetMap (one request)
    python tools/sun_map/pcv_entrances.py map.json   # or uses a saved api.openstreetmap.org map.json

Every PCV building is the same slab: 8 apartments a floor, lettered A-H
clockwise, with C, D, E, F along one long side and A, B, G, H along the other
(CBRE's 2006 typical floor plan). The front entrance is in the middle of the
C/D/E/F side: all 15 PCV listings with an East River or Empire State view tag
fit that, and the reverse fits 2 (docs/pcv_entrances.md). So knowing which
long side the lobby door is on tells which way every line faces.

Two independent clues per building, each giving one of the two long sides:
    footpath        an OpenStreetMap footpath that ends at a long side, 4-10 m
                    from the middle (the lobby doors; doors on the narrow ends
                    are side doors with steps)
    stuytown_point  the building coordinate in StuyTown's listings API
                    (data/sun/market_seen.json), which sits just inside the
                    lobby wall
"""
import json
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)
import geo  # noqa: E402
from shapely.geometry import Point, Polygon  # noqa: E402

OSM_URL = "https://api.openstreetmap.org/api/0.6/map.json?bbox=-73.9825,40.7320,-73.9715,40.7380"
OUT = os.path.join(HERE, "inputs", "pcv_entrances.json")
DOOR_FROM_MIDDLE_M = (4, 10)  # how far along the building from its middle the lobby doors are
NEAR_WALL_M = 2.5


def bearing(v):
    return math.degrees(math.atan2(v[0], v[1])) % 360


def ang(a, b):
    return abs((a - b + 180) % 360 - 180)


def load_osm(path=None):
    if path:
        return json.load(open(path))
    req = urllib.request.Request(OSM_URL, headers={"User-Agent": "stuytown-sun-map/1.0 (building entrances)"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        return json.load(resp)


def main(argv):
    osm = load_osm(argv[1] if len(argv) > 1 else None)["elements"]
    nodes = {e["id"]: e for e in osm if e["type"] == "node"}
    paths = [e for e in osm if e["type"] == "way" and (e.get("tags") or {}).get("highway") in ("footway", "path", "pedestrian")]
    buildings = json.load(open(os.path.join(HERE, "inputs", "osm_buildings.json")))["footprints"]
    market = json.load(open(os.path.join(REPO, "data", "sun", "market_seen.json")))["units"]
    points = {u["address"]: geo.to_xy(u["lat"], u["lon"]) for u in market if u.get("lat")}
    out = {}
    for fp in [f for f in buildings if f["complex"] == "Peter Cooper Village"]:
        poly = Polygon([geo.to_xy(a, b) for a, b in fp["outline"]])
        c = poly.centroid
        cs = list(poly.minimum_rotated_rectangle.exterior.coords)[:4]
        e1 = (cs[1][0] - cs[0][0], cs[1][1] - cs[0][1])
        e2 = (cs[2][0] - cs[1][0], cs[2][1] - cs[1][1])
        axis = bearing(e1 if math.hypot(*e1) > math.hypot(*e2) else e2) % 180
        longs = [(axis + 90) % 360, (axis + 270) % 360]  # outward directions of the two long sides
        ends = [axis, (axis + 180) % 360]

        def side(x, y):
            return min(longs + ends, key=lambda t: ang(t, bearing((x - c.x, y - c.y))))

        footpath = None
        for w in paths:
            for n in (nodes.get(w["nodes"][0]), nodes.get(w["nodes"][-1])):
                if not n:
                    continue
                x, y = geo.to_xy(n["lat"], n["lon"])
                if Point(x, y).distance(poly.exterior) >= NEAR_WALL_M:
                    continue
                along = abs((x - c.x) * math.sin(math.radians(axis)) + (y - c.y) * math.cos(math.radians(axis)))
                s = side(x, y)
                if s in longs and DOOR_FROM_MIDDLE_M[0] <= along <= DOOR_FROM_MIDDLE_M[1]:
                    footpath = s
        point = None
        for a in fp["addresses"]:
            if a in points:
                x, y = points[a]
                point = min(longs, key=lambda t: ang(t, bearing((x - c.x, y - c.y))))
        out[fp["id"]] = {
            "addresses": fp["addresses"], "long_sides": [round(s, 1) for s in longs],
            "footpath": None if footpath is None else round(footpath, 1),
            "stuytown_point": None if point is None else round(point, 1),
            "summary": (f"footpath {geo.compass(footpath) if footpath is not None else '-'}, "
                        f"StuyTown point {geo.compass(point) if point is not None else '-'}"),
        }
    doc = {"about": ("Which long side each Peter Cooper Village building's lobby entrance is on, as the outward "
                     "compass bearing of that wall: from OpenStreetMap footpaths ((c) OpenStreetMap contributors, "
                     "ODbL) and StuyTown's listings API building coordinates. Made by tools/sun_map/pcv_entrances.py; "
                     "C, D, E, F face the entrance side (docs/pcv_entrances.md)."),
           "buildings": out}
    with open(OUT, "w") as f:
        json.dump(doc, f, indent=1, sort_keys=True)
        f.write("\n")
    for k, v in sorted(out.items(), key=lambda kv: kv[1]["addresses"][0]):
        print(f"{', '.join(v['addresses'])[:40]:40s} {v['summary']}")
    print(f"wrote {os.path.relpath(OUT, REPO)}")


if __name__ == "__main__":
    main(sys.argv)
