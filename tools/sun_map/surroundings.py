"""
What stands around Stuy Town and Peter Cooper Village, for the sun map: writes
tools/sun_map/inputs/osm_surroundings.json, read by build.py. It also holds the
city's measured roof height and ground level for each of our own buildings. The buildings
across 14th St, First Ave, 23rd St and Avenue C shade the complex too; the
rest (trees, lawns, paths, streets, the river) is scenery for the 3D page.

    pip install -r tools/sun_map/requirements.txt
    python tools/sun_map/surroundings.py                 # fetches OpenStreetMap (8 requests) and NYC Open Data (1)
    python tools/sun_map/surroundings.py file.json ...   # or saved copies of those answers

Positions are metres east / north as in geo.to_xy. Ours: roof height and
ground level from New York City's Building Footprints (NYC Open Data
5zhs-2jue, surveyed from aerial photos). Around: OpenStreetMap's height tag
(mostly that same survey) or 3.2 m a storey, plus the newer buildings only the
city has; ground level from the city. Buildings with no height are left out. A tower mapped in parts uses its parts, so a low
base doesn't count as tall as the tower on it.
"""
import json
import math
import os
import re
import sys
import statistics
import urllib.parse
import urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import geo  # noqa: E402
from shapely.geometry import LineString, Point, Polygon, shape  # noqa: E402
from shapely.ops import unary_union  # noqa: E402
from shapely.strtree import STRtree  # noqa: E402

LONS, LATS = (-73.990, -73.984, -73.978, -73.972, -73.966), (40.7255, 40.7335, 40.7415)
OUT = os.path.join(HERE, "inputs", "osm_surroundings.json")
NEAR_M = 330    # every building this close to the complex ...
TALL_M = 45     # ... and further out only the tall ones: low sun reaches over the rest
SCENERY_M = 45  # lawns, paths and trees this close


def fetch():
    out = []
    for i in range(len(LONS) - 1):
        for j in range(len(LATS) - 1):
            url = f"https://api.openstreetmap.org/api/0.6/map.json?bbox={LONS[i]},{LATS[j]},{LONS[i + 1]},{LATS[j + 1]}"
            req = urllib.request.Request(url, headers={"User-Agent": "stuytown-sun-map/1.0 (building heights)"})
            with urllib.request.urlopen(req, timeout=120) as resp:
                out.append(json.load(resp))
    query = urllib.parse.urlencode({
        "$select": "the_geom,height_roof,ground_elevation,construction_year,doitt_id", "$limit": 20000,
        "$where": f"within_box(the_geom,{LATS[-1]},{LONS[0]},{LATS[0]},{LONS[-1]})"})
    with urllib.request.urlopen(f"https://data.cityofnewyork.us/resource/5zhs-2jue.json?{query}", timeout=120) as resp:
        out.append(json.load(resp))
    return out


def metres(text):
    m = re.match(r"\s*([\d.]+)\s*(m|ft|')?\s*$", str(text or ""))
    return float(m.group(1)) * (0.3048 if m.group(2) in ("ft", "'") else 1) if m else None


def height_of(tags):
    h = metres(tags.get("height"))
    levels = metres(tags.get("building:levels"))
    return h or (levels * 3.2 if levels else None)


def ring(poly, tol=0.4):
    return [[round(x, 1), round(y, 1)] for x, y in list(poly.simplify(tol).exterior.coords)[:-1]]


def main(argv):
    docs = [json.load(open(p)) for p in argv[1:]] or fetch()
    el = {(e["type"], e["id"]): e for d in docs if isinstance(d, dict) for e in d["elements"]}
    city = []  # (outline, roof height above ground, ground above sea level), metres
    for r in {r["doitt_id"]: r for d in docs if isinstance(d, list) for r in d}.values():
        for g in getattr(shape(r["the_geom"]), "geoms", [shape(r["the_geom"])]):
            p = Polygon([geo.to_xy(lat, lon) for lon, lat in g.exterior.coords]).buffer(0)
            if r.get("height_roof") and r.get("ground_elevation") and p.area > 4:
                city.append((p, float(r["height_roof"]) * 0.3048, float(r["ground_elevation"]) * 0.3048))
    city_tree = STRtree([c[0] for c in city])

    def city_at(p):
        """The city's record with the most ground in common with this outline, or None."""
        hits = [(city[k][0].intersection(p).area, k) for k in city_tree.query(p)]
        return city[max(hits)[1]] if hits and max(hits)[0] > 0.2 * p.area else None

    def ground_at(p):
        return (city_at(p) or city[city_tree.nearest(p.centroid)])[2]
    xy = {i: geo.to_xy(e["lat"], e["lon"]) for (t, i), e in el.items() if t == "node"}

    def line(way):
        return [xy[n] for n in way["nodes"] if n in xy]

    def polys(e):
        """Outer rings of a way or multipolygon, as valid polygons."""
        if e["type"] == "way":
            rings = [line(e)] if e["nodes"][0] == e["nodes"][-1] else []
        else:
            ways = [el.get(("way", m["ref"])) for m in e["members"] if m["type"] == "way" and m["role"] in ("outer", "")]
            rings = [line(w) for w in ways if w and w["nodes"][0] == w["nodes"][-1]]
        for r in rings:
            if len(r) >= 4:
                p = Polygon(r).buffer(0)
                for q in getattr(p, "geoms", [p]):
                    if q.area > 4:
                        yield q

    fps = json.load(open(os.path.join(HERE, "inputs", "osm_buildings.json")))["footprints"]
    own = [Polygon([geo.to_xy(a, b) for a, b in f["outline"]]).buffer(0) for f in fps]
    own_ids = {f["id"] for f in fps}
    complex_all = unary_union(own)
    hull = complex_all.convex_hull
    ours = {}
    for name in {f["complex"] for f in fps}:
        found = {f["id"]: city_at(p) for f, p in zip(fps, own) if f["complex"] == name}
        usual = statistics.median(c[1] for c in found.values() if c)
        for i, c in found.items():
            odd = not c or abs(c[1] - usual) > 6  # the same blocks all over: one that's 40 ft off is a survey slip
            ours[i] = {"height": round(usual if odd else c[1], 1), "ground": round(ground_at(own[[f["id"] for f in fps].index(i)]), 1)} | ({"typical": True} if odd else {})

    whole, parts, roofs, no_height = [], [], [], 0
    for (t, i), e in el.items():
        tags = e.get("tags") or {}
        if t == "node" or not ("building" in tags or "building:part" in tags) or f"{t}/{i}" in own_ids:
            continue
        h = height_of(tags)
        for p in polys(e):
            if complex_all.intersection(p).area > 0.3 * p.area:
                if "building:part" in tags and p.area < 200:
                    roofs.append(ring(p, 0.2))  # a rooftop bulkhead on one of ours
                continue  # another outline of one of ours
            if not h:
                no_height += 1
            elif "building:part" in tags:
                parts.append((h, p))
            else:
                whole.append((h, p))
    tree = STRtree([p for _, p in parts])
    kept = list(parts)
    for h, p in whole:  # an outline mapped in parts gives way to them
        inside = unary_union([parts[k][1] for k in tree.query(p)]).intersection(p).area if parts else 0
        if inside < 0.5 * p.area:
            kept.append((h, p))
    known = STRtree([p for _, p in kept] + own)
    shapes = [p for _, p in kept] + own
    newer = [(h, p) for p, h, _ in city  # on the city's map but not OpenStreetMap's
             if h >= 3 and unary_union([shapes[k] for k in known.query(p)]).intersection(p).area < 0.2 * p.area]
    buildings = [[round(h, 1), ring(p), round(ground_at(p), 1)] for h, p in kept + newer
                 if p.distance(hull) <= NEAR_M or h >= TALL_M]

    area = hull.buffer(SCENERY_M)
    green, play, paths, roads, coast, stacks = [], [], [], [], [], []
    for (t, _), e in el.items():
        tags = e.get("tags") or {}
        if t != "way" or not tags:
            continue
        pts = line(e)
        if len(pts) < 2:
            continue
        if tags.get("natural") == "coastline":
            coast.append([[round(x, 1), round(y, 1)] for x, y in pts])
        elif tags.get("man_made") == "chimney" and height_of(tags):
            stacks += [[round(height_of(tags), 1), ring(p, 0.2), round(ground_at(p), 1)] for p in polys(e)]
        elif tags.get("landuse") == "grass" or tags.get("leisure") in ("garden", "park"):
            green += [ring(p) for p in polys(e) if area.contains(p.centroid) and p.area < 40000]
        elif tags.get("leisure") in ("playground", "pitch"):
            play += [ring(p) for p in polys(e) if area.contains(p.centroid)]
        elif tags.get("highway") in ("footway", "path", "pedestrian", "steps") and LineString(pts).within(area):
            paths.append([[round(x, 1), round(y, 1)] for x, y in LineString(pts).simplify(0.5).coords])
        elif tags.get("highway") in ("residential", "primary", "secondary", "tertiary", "motorway", "service", "unclassified"):
            if tags["highway"] != "service" or LineString(pts).distance(hull) < 5:
                if LineString(pts).distance(hull) < 260:
                    roads.append([tags.get("name", ""), tags["highway"],
                                  [[round(x, 1), round(y, 1)] for x, y in LineString(pts).simplify(0.7).coords]])
    trees = [[round(x, 1), round(y, 1)] for (t, i), e in el.items()
             if t == "node" and (e.get("tags") or {}).get("natural") == "tree"
             for x, y in [xy[i]] if area.contains(Point(x, y))]
    doc = {"about": ("What stands around Stuy Town and Peter Cooper Village, from OpenStreetMap ((c) OpenStreetMap "
                     "contributors, ODbL) and NYC Open Data's Building Footprints. Metres east / north as in "
                     "geo.to_xy. ours: each of the complex's own buildings (osm_buildings.json id), roof height above "
                     "its ground and ground above sea level; typical = the survey's height was off by 6 m or more, so "
                     "the usual one is used. buildings and chimneys: [height m, outline, ground m]; roofs: outlines of the bulkheads on the complex's own roofs; roads: [name, kind, line]. Made by tools/sun_map/surroundings.py."),
           "fetched_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "ours": dict(sorted(ours.items())), "buildings": sorted(buildings), "chimneys": stacks, "roofs": roofs, "trees": sorted(trees), "green": green, "play": play,
           "paths": paths, "roads": roads, "coast": coast}
    with open(OUT, "w") as f:
        json.dump(doc, f, separators=(",", ":"))
        f.write("\n")
    print({k: len(v) for k, v in doc.items() if isinstance(v, list)}, "| no height:", no_height,
          "| only on the city's map:", len(newer), "| odd heights:", [i for i, o in ours.items() if "typical" in o], "| kB:", os.path.getsize(OUT) // 1000)


if __name__ == "__main__":
    main(sys.argv)
