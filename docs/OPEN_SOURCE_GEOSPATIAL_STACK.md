# M.A.S.A. RD — Open-source geospatial technology architecture

## Purpose and implementation boundary

The academic site is a static GitHub Pages research portal. Its geospatial workspace is a browser-side visualization and basic geometry-inspection tool. It must not be presented as a validated multi-hazard risk engine, an operational early-warning system, or a substitute for QGIS, HEC-RAS, a calibrated numerical model, or a regulated engineering workflow.

The initial browser workspace is implemented in `geospatial.html`. It uses MapLibre GL JS for rendering and Turf.js for transparent geodesic geometry operations. GeoJSON files are parsed and processed in the user's browser session; no application server or upload endpoint is used.

## Recommended open-source stack

| Layer | Project | Role in M.A.S.A. RD | Integration status |
|---|---|---|---|
| GIS desktop / browser workspace | [GeoLibre](https://github.com/opengeos/GeoLibre) | Full GIS companion for inspection, editing, cloud-native formats and advanced geoprocessing | Linked as companion; do not misrepresent it as embedded |
| 2D vector map renderer | [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js) | Interactive maps, vector/raster overlays, feature selection | Implemented in `geospatial.html` |
| Geospatial operations | [Turf.js](https://github.com/Turfjs/turf) | Area, length, bbox, buffer and GeoJSON transformations | Implemented for geometry inspection and buffer |
| Advanced visualization | [deck.gl](https://github.com/visgl/deck.gl) | Large point clouds, raster grids, hexagon aggregation and 3D overlays | Planned module; load only when needed |
| Spatial SQL | [DuckDB-WASM + Spatial](https://github.com/duckdb/duckdb-wasm) | Browser-side spatial joins, filtering and GeoParquet workflows | Planned module; benchmark before enabling |
| Coordinate operations | [PROJ](https://github.com/OSGeo/PROJ) / [proj4js](https://github.com/proj4js/proj4js) | CRS transformations; explicit axis order and datum handling | Planned; must validate EPSG definitions |
| Raster processing | [geotiff.js](https://github.com/geotiffjs/geotiff.js) | Read GeoTIFF/COG in browser for raster visualization and selected operations | Planned |
| Scientific geospatial data | [GeoPandas](https://github.com/geopandas/geopandas), [Shapely](https://github.com/shapely/shapely), [Rasterio](https://github.com/rasterio/rasterio), [xarray](https://github.com/pydata/xarray) | Reproducible Python preprocessing, vector/raster analysis and multidimensional climate data | Research pipeline; run locally or in a separately provisioned research environment |
| Spatial database | [PostGIS](https://github.com/postgis/postgis) | Spatial indexing, topology, joins and auditable data management | Optional future backend; not part of static Pages |
| GIS services | [GeoServer](https://github.com/geoserver/geoserver) | OGC WMS/WFS/WMTS publication | Optional; requires a separately operated service and is not deployed by this site |
| Hydrology / terrain | [WhiteboxTools](https://github.com/jblindsay/whitebox-tools), [GRASS GIS](https://github.com/OSGeo/grass), [SAGA GIS](https://github.com/saga-gis/saga-gis) | Terrain derivatives, watershed and hydrological geoprocessing | Research workflow; outputs require provenance and validation |
| Charts | [Apache ECharts](https://github.com/apache/echarts) or [Plotly.js](https://github.com/plotly/plotly.js) | Time series, uncertainty bands, sensitivity and scenario comparisons | Select per visualization, avoid loading both globally |
| Reproducible notebooks | [Jupyter](https://github.com/jupyter/notebook), [JupyterLite](https://github.com/jupyterlite/jupyterlite) | Publish reproducible demonstrations and teaching notebooks | Planned |

## 2D / 3D mapping ecosystem and licensing distinction

| Technology | Primary role | Classification | Appropriate use / boundary |
|---|---|---|---|
| [GeoLibre](https://github.com/opengeos/GeoLibre) | Integrated GIS workspace | Open-source project | Companion GIS and geospatial analysis; linked, not bundled as the full application |
| [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js) | WebGL vector maps | Open source (BSD-3-Clause) | Current browser map renderer; style, tiles and data services have separate terms |
| [CesiumJS](https://github.com/CesiumGS/cesium) | 3D globe, terrain, 3D Tiles | Open source (Apache-2.0) | 3D globe and streamed geospatial scenes; hosted ion assets/services may have separate terms |
| [Leaflet](https://github.com/Leaflet/Leaflet) | Lightweight 2D maps | Open source (BSD-2-Clause) | Efficient 2D maps and raster/vector overlays |
| [OpenStreetMap](https://www.openstreetmap.org/) | Collaborative geographic dataset | Open data under ODbL | Data source, not a rendering library; attribution and ODbL obligations apply |
| [Mapbox GL JS / Mapbox services](https://www.mapbox.com/) | Maps, styles, geocoding and hosted tiles | Proprietary service / licence terms | Optional provider adapter only; do not describe as open source or assume unrestricted use |
| [Esri ArcGIS Maps SDK for JavaScript](https://developers.arcgis.com/javascript/latest/) | GIS web applications and 3D scenes | Proprietary SDK / service terms | Optional interoperability target; licensing, API keys, service terms and usage limits apply |
| [Copernicus Data Space](https://dataspace.copernicus.eu/) | Sentinel and Earth-observation data access | Data platform / service, not a map library | Use STAC/API and product-specific terms; record collection, processing level, date and licence |
| [OGC API / STAC](https://stacspec.org/) | Interoperable discovery and geospatial APIs | Open specifications | Prefer standards-based discovery and metadata exchange across providers |

**Architecture rule:** separate the renderer, basemap/style, data provider, analysis library and hosted service. An open-source renderer does not make its tiles, imagery, geocoding or cloud service open or free. Do not mix Mapbox or Esri products into the open-source dependency list without clearly labelling their proprietary terms. For production, pin exact SDK versions and verify the current upstream licence and provider usage policy.

## Scientific data pipeline

1. **Acquire:** record source URL, licence, access date, temporal coverage, spatial resolution, scale, CRS, units and version/hash.
2. **Validate:** check geometry validity, missing values, duplicate IDs, topology, temporal consistency, coordinate ranges and metadata.
3. **Normalize:** transform to an explicitly declared analysis CRS; do not calculate planar area or distance in geographic degrees.
4. **Process:** preserve input datasets; store processing parameters, software versions, random seeds and intermediate outputs.
5. **Model:** keep hazard, exposure, vulnerability, coping/adaptive capacity and consequence models distinct. Document dependence assumptions and uncertainty.
6. **Validate:** compare with historical observations, independent datasets and expert review; report calibration and validation separately.
7. **Publish:** provide data dictionary, source attribution, licence, method, uncertainty, limitations and reproducibility instructions.

## Multi-hazard and resilience modules

The following are planned as distinct analytical modules, not a single unqualified risk score:

- Hazard: event frequency / intensity / duration / footprint, scenario and return-period definition.
- Exposure: population, buildings, lifelines, land use and critical facilities, with reference date and completeness.
- Vulnerability: hazard-specific fragility or vulnerability functions, damage states and uncertainty.
- Consequences: direct and indirect impacts, service disruption, cascading dependencies and recovery trajectories.
- Capacity and resilience: coping, adaptive and transformative capacity; service performance and recovery metrics.
- Compound / cascading hazards: temporal-spatial dependence, conditional probability, event trees and network propagation.
- Decision support: multi-criteria and multi-objective alternatives, Pareto analysis, sensitivity, robustness and cost-benefit analysis.

Do not multiply arbitrary normalized scores and label the result "probabilistic risk". A probabilistic model requires explicit random variables, distributions, dependence structure, exposure and vulnerability functions, and a defined loss or consequence measure.

## GIS–BIM and engineering integration

Use open exchange formats where practical: GeoJSON / GeoPackage for vector data, GeoTIFF / COG for rasters, GeoParquet for columnar geospatial data, PMTiles for static vector tiles, CityJSON / IFC for built assets, and 3D Tiles for streamed 3D content. Every integration must define CRS, vertical datum, units, coordinate epoch where relevant, level of detail and object identifiers.

## Governance, licensing and performance

- Prefer permissive, well-maintained libraries, but review each dependency's exact licence and transitive dependencies before redistribution.
- Keep attribution for OpenStreetMap and basemap providers visible. A library being open-source does not make every basemap, dataset or hosted tile service unrestricted.
- Pin dependency versions for production and test upgrades in a separate commit.
- Lazy-load heavy modules (deck.gl, DuckDB-WASM, raster readers) only on the pages that need them.
- Use Web Workers / WebAssembly for expensive client-side processing; impose file-size and memory limits.
- Do not place API keys or secrets in GitHub Pages source.
- Static GitHub Pages cannot host PostGIS, GeoServer, Python APIs, private datasets or long-running model jobs. Such capabilities must remain local/browser-side or be explicitly treated as a future separately hosted service; this project is constrained to GitHub Pages only.
- Provide accessible controls, mobile layouts, keyboard operation and bilingual English / Persian labels.

## Current implementation

- `geospatial.html`: MapLibre map, OpenFreeMap style, GeoJSON file import, feature count and geometry type summary, Turf.js area/length, buffer generation and GeoJSON export.
- Synthetic sample geometries are clearly labelled as synthetic.
- The interface warns that it is not an authoritative hazard map, calibrated risk model or engineering design tool.
- GeoLibre is linked as an external companion application. Its architecture uses MapLibre GL JS, deck.gl and DuckDB-WASM Spatial; the full GeoLibre application is not copied into this repository.

## Primary references

- [GeoLibre repository](https://github.com/opengeos/GeoLibre)
- [GeoLibre architecture](https://github.com/opengeos/GeoLibre/blob/main/docs/architecture.md)
- [MapLibre GL JS](https://maplibre.org/maplibre-gl-js/docs/)
- [Turf.js](https://turfjs.org/)
- [deck.gl](https://deck.gl/)
- [DuckDB Spatial](https://duckdb.org/docs/stable/core_extensions/spatial/overview)
- [OGC standards](https://www.ogc.org/standards/)
