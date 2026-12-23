# M.A.S.A. MHRE — Multi-Hazard Risk Engine

MHRE (Multi-Hazard Risk Engine) is a static GitHub Pages interface for multi-view geospatial exploration.

## Live interface
https://m-amin-saleh-ahmadi.github.io/R-D/engine/

## Included
- MapLibre GL JS map with 3D camera view.
- CesiumJS globe.
- Leaflet 2D map.
- Browser-local GeoJSON and CSV point import/export.
- OpenStreetMap Overpass query adapter (building ways represented by centroids in this prototype).
- Copernicus Data Space STAC catalog search for Sentinel-1 GRD and Sentinel-2 L2A.
- No server-side storage of uploaded user files.

## Important limitations
This is a browser-based geospatial workbench, not a validated multi-hazard solver. It does not yet ingest and process DEM/GeoTIFF/COG, run HEC-RAS/FLOW-3D, perform FEM, calibrate flood models, or estimate validated losses. The Python research engine is a separate local application and is not hosted by GitHub Pages.

Map services and APIs are third-party services subject to their own terms, availability and rate limits. Attribute OpenStreetMap contributors. Mapbox and Esri are not required by this open stack; optional proprietary integrations should be implemented only with valid credentials and terms.

## Research integrity
Map display is not survey-grade engineering data. Verify coordinate reference system, vertical datum, units, temporal coverage, source lineage, licensing and quality before analysis. Synthetic or illustrative values must not be reported as observed results.

## Open-source ecosystem
MapLibre GL JS, CesiumJS, Leaflet, OpenStreetMap, Copernicus Data Space STAC, GeoJSON, OGC APIs, GeoPandas, GDAL, Rasterio, PROJ, Shapely, GRASS GIS, WhiteboxTools, PDAL, PyVista, Open3D, Turf.js, deck.gl, PMTiles and DuckDB Spatial are candidate components. Listing a component does not imply it is bundled or fully integrated.
