# M.A.S.A. RD — Integrated Multi-Hazard Risk-to-Action Framework

**Document type:** scientific system specification  
**System boundary:** city, region, watershed and critical-infrastructure networks  
**Planning horizon:** near-term 5–10 years, with scenario horizons declared per study  
**Status:** architecture and research specification; modules marked planned are not deployed capabilities.

## 1. Purpose and decision users

The system is intended to connect multi-hazard evidence to transparent risk-reduction decisions for national institutions, municipal/regional managers and critical-infrastructure operators. Decision classes include land-use/development control, infrastructure investment, retrofit/protection, preparedness, monitoring and recovery planning.

The platform must preserve a traceable chain from data to model to consequence to decision. Every result must expose its provenance, assumptions, uncertainty, validation status and limitations.

## 2. Hazard ontology

The hazard catalogue is extensible and should cover, where relevant:

- **Geophysical:** earthquake, volcanic activity, tsunami, ground rupture, liquefaction and earthquake-induced slope failure.
- **Hydrometeorological and climate-related:** riverine/pluvial/flash flood, drought, heatwave, cold wave, tropical/extratropical cyclone, severe wind, hail, lightning, extreme precipitation, snow/ice and wildfire weather.
- **Geomorphological and cryospheric:** landslide, debris flow, rockfall, avalanche, erosion, subsidence, sinkhole, glacial lake outburst flood and permafrost-related instability.
- **Coastal and marine:** storm surge, coastal/estuarine flooding, wave impacts, shoreline erosion and salinity intrusion.
- **Environmental:** dust/sand storm, air pollution episodes, water contamination and ecosystem degradation, when within the study mandate.
- **Compound and cascading:** concurrent drivers, sequential triggering, Natech interactions and infrastructure/service domino effects.

The list is a taxonomy, not a claim that every hazard has a live data feed or validated model. Each hazard needs its own event definition, intensity measure, temporal frequency, footprint, vulnerability function and validation evidence.

## 3. System architecture

### Layer A — Data and provenance
- Catalogues for hazard, exposure, vulnerability, infrastructure, environment, socioeconomic context and monitoring observations.
- Metadata: source, licence, date/time, spatial/temporal resolution, CRS/datum, units, quality, uncertainty, transformations and immutable identifier/hash.
- Data quality controls: schema, topology, completeness, duplicate detection, coordinate bounds, temporal consistency and lineage.

### Layer B — Geospatial and 3D representation
- 2D vector/raster visualization and optional 3D scenes.
- Explicit coordinate transformations and vertical datum handling.
- City/building/infrastructure representations using open exchange formats where suitable (GeoJSON, GeoPackage, GeoTIFF/COG, GeoParquet, CityJSON, IFC and 3D Tiles).
- Distinguish visualization, geometric inspection, terrain analysis and physically based simulation.

### Layer C — Hazard models
- Event sets, frequency/severity distributions, intensity measures and spatial footprints.
- Process models where appropriate (hydrology/hydraulics, seismic ground motion, slope stability, fire spread, heat exposure, coastal processes).
- Compound-event and cascade models with explicit conditional dependence.
- Model ensembles and scenario perturbations for non-stationarity and climate-related change.

### Layer D — Exposure and vulnerability
- Asset inventory and occupancy, building typology, infrastructure topology, criticality and service dependencies.
- Hazard-specific fragility/vulnerability functions and damage-state transitions.
- Direct, indirect, service, social, environmental and economic consequences.

### Layer E — Probabilistic risk and resilience
- Event-based loss, loss-exceedance curves and expected annual loss where inputs support them.
- Uncertainty propagation and sensitivity.
- Recovery trajectories, service functionality, interdependency and resilience indicators.
- Explicit separation of screening indices from probabilistic risk metrics.

### Layer F — Decision intelligence
- Scenario comparison, MCDA, MOO/Pareto analysis, cost-benefit and cost-effectiveness.
- Spatial prioritization with equity and feasibility constraints.
- Robustness under uncertainty, regret, rank acceptability and sensitivity to stakeholder weights.
- Intervention portfolios, sequencing, budget allocation, implementation schedule and monitoring indicators.

### Layer G — Monitoring and early warning research
- Sensor/remote-sensing observations, quality control, data assimilation and state estimation.
- Physics-informed learning or surrogate models only after benchmark comparison.
- Hazard-specific threshold/probabilistic warning logic, lead-time and false-alarm evaluation.
- Operational warnings remain outside the static website unless an authorized, validated service is separately established.

## 4. Multi-hazard analytical sequence

1. Define study boundary, spatial units, receptors, time horizon and decision question.
2. Build the hazard inventory and event/scenario definitions.
3. Acquire and validate hazard, exposure, vulnerability and contextual datasets.
4. Harmonize CRS, datum, temporal reference, units and spatial resolution.
5. Estimate hazard intensity/frequency and quantify uncertainty.
6. Intersect hazard footprints with exposed assets and networks.
7. Apply hazard-specific fragility/vulnerability and consequence functions.
8. Model compound triggers, common-cause failures and cascading dependencies.
9. Aggregate losses at asset, neighborhood, city, region and network levels without losing scale information.
10. Estimate risk and resilience metrics with explicit uncertainty.
11. Compare interventions under engineering, budget, environmental, social and equity constraints.
12. Validate against historical evidence, independent datasets and expert review.
13. Publish reproducible maps, tables, model cards, assumptions, code versions and decision records.
14. Monitor outcomes and update the model only through versioned change control.

## 5. Model and method selection

| Problem | Candidate methods | Required evidence |
|---|---|---|
| Event frequency and extremes | EVT, point processes, Bayesian frequency analysis | Stationarity diagnostics, exposure period, tail fit, uncertainty |
| Spatial hazard fields | Physics-based models, geostatistics, remote sensing | Calibration, resolution, boundary conditions, independent observations |
| Compound dependence | Copulas, multivariate EVT, Bayesian networks, event trees | Dependence diagnostics, conditional structure, sensitivity |
| Exposure | GIS overlay, asset registers, network models | Completeness, positional accuracy, date, validation |
| Vulnerability | Fragility/damage functions, empirical regression, expert elicitation | Hazard-specific calibration, transferability and uncertainty |
| Loss | Event-based risk, loss exceedance, portfolio aggregation | Event rates, vulnerability, asset values and tail treatment |
| Recovery | Dynamic functionality models, system dynamics, network flow | Observed recovery data, service dependencies and time resolution |
| Data assimilation | EnKF, particle filters, variational methods | State/observation model, error covariance and independent verification |
| Physics-informed learning | PINNs and constrained surrogate models | Governing equations, residual checks, baselines, generalization and uncertainty |
| Prioritization | AHP, PROMETHEE, ELECTRE, TOPSIS | Exact variant, criteria, weights, consistency and sensitivity |
| Intervention portfolio | Multi-objective optimization, Pareto analysis | Feasible constraints, reproducibility, robustness and equity analysis |

No method should be included merely because it is fashionable. Select it based on the physical process, data availability, decision scale, identifiability, computational cost and validation evidence.

## 6. Validation and acceptance gates

A module may be labelled **implemented** only when source code, input/output contract, tests and reproducible examples exist. It may be labelled **validated** only when benchmark and independent validation evidence are published.

- **Gate 0 — Concept:** scope, equations, data requirements and limitations documented.
- **Gate 1 — Prototype:** runnable implementation with input validation and unit tests.
- **Gate 2 — Verified:** benchmark cases, dimensional checks and independent implementation comparison.
- **Gate 3 — Validated:** calibration/validation separation, independent observations and performance metrics.
- **Gate 4 — Decision-ready research output:** uncertainty, sensitivity, robustness, provenance and expert review documented.
- **Operational use:** separate authorization, monitoring, fail-safe design, service-level commitments and accountable agency approval.

## 7. Reproducibility and model cards

Every model release should publish: purpose, intended users, prohibited uses, spatial/temporal domain, data lineage, equations/algorithm, parameter table, software versions, calibration data, validation data, metrics, uncertainty, known failure modes, licence, maintainer and version history.

Every map should include title, date, scale, legend, north arrow where appropriate, CRS, data source, resolution and uncertainty/quality notes. Every chart should include units, sample size, period, uncertainty intervals and transformation notes.

## 8. Open-source technology policy

The current portal links selected open-source tools, but a link is not an integration. Review licence, version, maintenance, security, browser compatibility, performance and attribution before bundling any dependency. Prefer open standards and lazy loading. Never expose API secrets in client-side source.

## 9. GitHub Pages deployment boundary

The public site is a static GitHub Pages application. Browser-local processing can support small demonstrations and user-provided files. PostgreSQL/PostGIS, FastAPI services, private datasets, long-running hydrodynamic simulations, large Monte Carlo ensembles and PINN training are not hosted by GitHub Pages. They must remain labelled planned/local research capabilities until actually deployed and independently tested. No external hosting infrastructure is part of this deployment scope.

## 10. Scope exclusions

The R&D portal is for disaster risk, geospatial science, resilience engineering and decision support. Coating inspection, paint-system calculations and tank coating QA/QC belong to the separate QC project and must not be mixed into this site's calculators, taxonomy or navigation.

## 11. Detailed module specification

The complete interactive module catalogue and equations are published in [framework.html](../framework.html), with a source-controlled technical register in [FRAMEWORK_15_MODULES.md](FRAMEWORK_15_MODULES.md). The module catalogue is a research specification; it does not imply that every method is implemented, calibrated, validated or operational.

## 12. Project naming

- Repository slug: `R-D` (short, URL-safe GitHub repository identifier).
- Public project label: `M.A.S.A. RD`.
- Engine label: `MHRE` — Multi-Hazard Risk Engine.
- GitHub Pages path: `/R-D/`; engine path: `/R-D/engine/`.

A GitHub repository rename changes the project Pages URL; GitHub's repository rename documentation explicitly excludes project-site URLs from automatic redirects. Keep the current slug until a coordinated migration and URL validation can be performed.