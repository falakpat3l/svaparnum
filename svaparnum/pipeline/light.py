"""Light copies of the two big India files, so the map opens faster.

districts.geojson holds every number and every border point (about 3.4 MB).
The map needs the numbers first and the borders only for drawing, so each
file is also written in two parts:

  districts.json          the numbers, one row per district, plus its bbox
  districts-map.geojson   the borders with only the ids (drawn off the main thread)
  districts-low.geojson   the same borders with less detail, a quarter of the size,
                          for the opening view; zooming in brings the full ones
  states.json, states-map.geojson   the same for states

The full files stay as they are for the tools, the MCP server and anyone
downloading the data. Run after build.py, which calls it.

    python3 pipeline/light.py
"""
import json

import shapely
from config import OUT
from shapely.geometry import MultiPolygon, Polygon, mapping, shape

LOW_GAP = 0.01  # degrees: close the hairline gaps between neighbours first
LOW_DETAIL = 0.02  # degrees: about one pixel when all of India is on screen
LOW_SPECK = 2e-4  # square degrees: islands and holes smaller than this are left out


def bbox(coords, box=None):
    box = box or [180, 90, -180, -90]
    if isinstance(coords[0], (int, float)):
        return [min(box[0], coords[0]), min(box[1], coords[1]), max(box[2], coords[0]), max(box[3], coords[1])]
    for c in coords:
        box = bbox(c, box)
    return box


def split(name, keep):
    feats = json.loads((OUT / f"{name}.geojson").read_text())["features"]
    rows = [{**f["properties"], "bbox": [round(x, 3) for x in bbox(f["geometry"]["coordinates"])]} for f in feats]
    shapes = [{"type": "Feature", "properties": {k: f["properties"][k] for k in keep}, "geometry": f["geometry"]} for f in feats]
    (OUT / f"{name}.json").write_text(json.dumps({"rows": rows}, separators=(",", ":")))
    (OUT / f"{name}-map.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": shapes}, separators=(",", ":")))
    return len(rows)


def big_parts(geom, least):
    """The polygons of a shape without its specks, but never nothing."""
    found = [p for p in shapely.get_parts(shapely.get_parts(geom)) if p.geom_type == "Polygon"]
    found = [Polygon(p.exterior, [r for r in p.interiors if Polygon(r).area > least]) for p in found]
    return MultiPolygon([p for p in found if p.area > least] or [max(found, key=lambda p: p.area)])


def write_low():
    """Less detail for the opening view. Neighbours are thinned together, so no gaps open between them."""
    feats = json.loads((OUT / "districts-map.geojson").read_text())["features"]
    full = [shapely.make_valid(shape(f["geometry"])) for f in feats]
    whole = shapely.coverage_clean([big_parts(g, LOW_SPECK / 2) for g in full], gap_width=LOW_GAP)
    low = [big_parts(g, LOW_SPECK) for g in shapely.coverage_simplify(list(whole), LOW_DETAIL)]
    out = []
    for f, a, b in zip(feats, full, low, strict=True):
        if not 0.8 < b.area / max(a.area, 1e-12) < 1.25:
            out.append(f)  # a tiny district would lose its shape: keep it as it is
            continue
        g = shapely.transform(b, lambda xy: xy.round(3))
        out.append({**f, "geometry": mapping(g)})
    (OUT / "districts-low.geojson").write_text(json.dumps({"type": "FeatureCollection", "features": out}, separators=(",", ":")))
    return len(out)


def write_light():
    done = {"districts": split("districts", ("lgd",)), "states": split("states", ("slug",))}
    return {**done, "low": write_low()}


if __name__ == "__main__":
    print(write_light())
