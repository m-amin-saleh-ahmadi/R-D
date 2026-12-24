#!/usr/bin/env python3
"""Structural checks for the browser GIS integration lab."""
from html.parser import HTMLParser
from pathlib import Path
import re, sys
ROOT=Path(__file__).resolve().parents[1]
PAGE=ROOT/"open-source-gis"/"lab.html"
ATLAS=ROOT/"open-source-gis"/"index.html"
class Audit(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.scripts=[]; self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "id" in a:self.ids.append(a["id"])
        if tag=="script" and a.get("src"):self.scripts.append(a["src"])
        if tag=="a" and a.get("href"):self.links.append(a["href"])
def fail(s):
    print("FAIL:",s);sys.exit(1)
if not PAGE.is_file() or not ATLAS.is_file():fail("GIS lab or atlas page missing")
html=PAGE.read_text(encoding="utf-8"); atlas=ATLAS.read_text(encoding="utf-8")
a=Audit();a.feed(html)
if len(a.ids)!=len(set(a.ids)):fail("duplicate HTML ids in GIS lab")
for required in ('id="engine"','id="load"','id="reset"','id="map"','id="status"',
                 'leaflet','openlayers','maplibre','cesium','FeatureCollection',
                 'OpenStreetMap contributors','Illustrative sample'):
    if required.lower() not in html.lower():fail("missing GIS lab requirement: "+required)
for required in ("GeoLibre","RustGIS","Cesium","QGIS","MapLibre","OpenLayers"):
    if required.lower() not in atlas.lower():fail("atlas entry missing: "+required)
if "lab.html" not in atlas:fail("atlas does not link to interactive lab")
if "https://" not in html:fail("external libraries and tile sources must use HTTPS")
if "CESIUM_BASE_URL" not in html:fail("Cesium worker asset base URL is not configured")
if "role=\"status\"" not in html:fail("accessible loading status missing")
print("PASS: GIS lab structure, four browser engines, shared GeoJSON, attribution, accessibility and atlas integration.")
