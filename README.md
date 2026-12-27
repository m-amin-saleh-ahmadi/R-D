# M.A.S.A. RD — Engineering Intelligence

Static, bilingual (English/Persian) research workspace for multi-hazard risk assessment, resilience engineering, geospatial intelligence and engineering calculations.

## Deployment
- GitHub Pages project site: https://m-amin-saleh-ahmadi.github.io/R-D/
- Source branch: main
- Entry point: index.html
- Runtime: static HTML, CSS and JavaScript; no build step or server-side runtime is required.
- External dependencies: Google Fonts, Leaflet 1.9.4, OpenStreetMap tiles, USGS GeoJSON feed and NASA GIBS WMS layers.

## Included modules
- Bilingual EN/FA interface and responsive layout
- H × E × V × (1 − C) normalized screening index
- Scenario loss and explicitly labelled single-point AAL approximation
- 4R resilience summary and illustrative linear functionality-recovery AUC
- Deterministic CBA: NPV, BCR and simple payback
- Seeded Monte Carlo demonstration for hazard-intensity uncertainty
- Rational method, Manning flow, infinite-slope screening, hydrostatic pressure and return-period exceedance calculators
- Leaflet map with USGS 24-hour earthquake feed and NASA GIBS optional layers
- Open-source software catalogue and authoritative data gateways

## Scientific documentation
- [Interactive 15-module scientific framework](framework.html)
- [Complete 15-module technical specification](docs/FRAMEWORK_15_MODULES.md)
- [Integrated multi-hazard risk-to-action framework](docs/INTEGRATED_FRAMEWORK.md)
- [Methodology and equation register](docs/methodology.md)
- [MCDA / multi-objective optimization protocol](docs/mcdm-moo-protocol.md)
- [Interactive GIS Lab](open-source-gis/lab.html) — on-demand Leaflet, OpenLayers, MapLibre GL JS and CesiumJS comparison using a shared illustrative GeoJSON sample.\n- [Open-source geospatial architecture](docs/OPEN_SOURCE_GEOSPATIAL_STACK.md)
- [Multi-Hazard Risk Engine (MHRE)](engine/README.md)
- [Poldokhtar research lab](poldokhtar-research-lab.html)

## Scientific limitations
These are research-screening demonstrations, not certified design software or calibrated hazard models. The risk index is a normalized screening construct, not an absolute probability. AAL requires integration over a complete loss-exceedance representation; a single scenario multiplied by its AEP is only a labelled approximation. The Monte Carlo example varies hazard intensity only. The 4R mean uses equal weights and recovery AUC assumes linear recovery. Engineering calculators use simplified equations and require independent validation against applicable standards, boundary conditions and project data.

## Reproducibility and governance
For every research-grade module, record input dataset and licence, data timestamp, CRS and axis order, units, parameter source, model version, equations, assumptions, uncertainty treatment, random seed, validation dataset, test results and known limitations. Pin dependency versions before adding build tooling. Heavy Monte Carlo ensembles, PINN training and hydrodynamic simulations should run in a controlled research environment; publish validated outputs and provenance here.

## Open-source policy
The catalogue links to upstream projects. Listing a project does not mean it is bundled, installed, endorsed or executed by this static website. Review each project's current licence, maintenance status, compatibility and attribution requirements before integration.


## Fractal federation node

This repository is an autonomous specialist node in the M.A.S.A. fractal federation. Its machine-readable boundary and interfaces are documented in [`data/masa-node.json`](data/masa-node.json). The shared root architecture is [Fractal Federation Architecture](https://github.com/m-amin-saleh-ahmadi/m-amin-saleh-ahmadi.github.io/blob/main/docs/FRACTAL_FEDERATION_ARCHITECTURE.md), with the [network flow model](https://github.com/m-amin-saleh-ahmadi/m-amin-saleh-ahmadi.github.io/blob/main/data/fractal-flow-model.json).

The node keeps its specialist scope, local calculations, tests and deployment independent. Shared navigation is discovery-only; data transfers require an explicit adapter or a reviewed, provenance-preserving hand-off. No navigation link grants write access or publication approval.
