# M.A.S.A. RD — 15-module scientific framework

**Scope:** multi-hazard risk assessment, resilience engineering, geospatial intelligence and decision support.  
**Decision scale:** city, region, watershed and critical-infrastructure networks.  
**Planning horizon:** configurable; near-term 5–10 years is a research design option, not a universal model horizon.  
**Status:** scientific system specification. Listing a method does not mean it is implemented, calibrated, validated or operational.

The interactive companion is [framework.html](../framework.html).

## Module register

### 01. Study design, governance & decision framing

**Purpose.** Define the decision before selecting data or algorithms. Establish system boundaries, receptors, spatial units, temporal horizons, stakeholders, legal mandate and acceptable consequences.

**Methods.** Problem structuring; theory of change; stakeholder mapping; system-boundary analysis; risk governance; scenario planning.

**Core relation.** `Study = {boundary, receptors, hazards, horizon, decisions, constraints};  Δt and spatial unit must match the decision.`

**Workflow.** Specify decision → define spatial/temporal extent → identify receptors and stakeholders → register assumptions → approve analysis plan.

**Illustrative example.** For a 5–10 year municipal investment plan, define city districts and critical networks as units; distinguish annual operational decisions from long-lived infrastructure decisions.

**Quality checks.** Boundary completeness; scale compatibility; explicit decision owner; versioned assumptions; equity and distributional impacts.

**Validation.** Independent review of scope, stakeholder coverage and decision relevance.

**Limitations.** A technically correct model can still be irrelevant if the decision question or system boundary is wrong.

**References.** UNDRR Sendai Framework; UNDRR-ISC HIPs 2025.

### 02. Hazard ontology, inventory & event definition

**Purpose.** Build an extensible, non-exclusive hazard inventory and define events by process, intensity measure, footprint, duration, frequency and triggering relationships.

**Methods.** UNDRR-ISC Hazard Information Profiles; event catalogues; hazard matrices; event trees; causal graphs.

**Core relation.** `H_i = (IM_i, F_i, D_i, T_i, S_i); where IM=intensity measure, F=footprint, D=duration, T=temporal behaviour, S=severity.`

**Workflow.** Catalogue hazard families → identify local processes → define intensity measures → map data sources → classify concurrent, cumulative and triggered interactions.

**Illustrative example.** Flood depth and velocity; earthquake PGA/SA; landslide runout/depth; heatwave degree-hours; drought SPI/SPEI. These measures are not interchangeable.

**Quality checks.** No double counting of synonyms; event definition and threshold documented; local relevance assessed; hazard-specific model chosen.

**Validation.** Compare inventory against national catalogues, HIPs and local event records.

**Limitations.** A taxonomy is not a hazard model; inclusion does not imply a live feed or calibrated probability.

**References.** UNDRR-ISC Hazard Definition and Classification Review (2025); IPCC AR6 WGII.

### 03. Hazard frequency, intensity & spatial footprint

**Purpose.** Estimate hazard intensity and occurrence likelihood using methods appropriate to the generating process and available observations.

**Methods.** Event-based simulation; probabilistic seismic hazard analysis; hydrologic/hydraulic modelling; extreme-value theory; point processes; Bayesian frequency analysis; remote sensing.

**Core relation.** `P(IM > x in Δt) = 1 − exp[−λ_x Δt] (Poisson occurrence assumption); return period T=1/λ_x only under the stated model.`

**Workflow.** Quality-control events → fit/choose process model → estimate parameters → produce intensity-frequency curves → map uncertainty → benchmark.

**Illustrative example.** If the annual exceedance rate for a defined threshold is λ=0.02 yr⁻¹, the Poisson-model probability of at least one exceedance in 10 years is 1−e⁻⁰·² ≈ 18.1%.

**Quality checks.** Exposure period; censoring; declustering; stationarity; tail fit; spatial dependence; boundary conditions; model domain.

**Validation.** Holdout events, hindcasts, benchmark datasets, residual diagnostics and independent model comparison.

**Limitations.** Return periods are not schedules. Poisson assumptions may fail for clustered, time-varying or dependent events.

**References.** OpenQuake Engine documentation; FEMA Hazus technical manuals; IPCC AR6.

### 04. Compound, concurrent & cascading hazards

**Purpose.** Represent dependencies between hazards without assuming independence or multiplying marginal probabilities blindly.

**Methods.** Conditional probability; Bayesian networks; copulas; multivariate extreme-value theory; event trees; process-based trigger models; infrastructure dependency graphs.

**Core relation.** `P(A∩B)=P(A)P(B|A); independence is a special case only when P(B|A)=P(B).`

**Workflow.** Draw causal/dependency graph → distinguish concurrent, sequential, cumulative and triggered events → estimate conditional links → propagate uncertainty → test alternative dependence structures.

**Illustrative example.** Extreme rainfall may trigger river flooding and slope failure; floodwater may then disable substations, producing cascading service disruption.

**Quality checks.** Causal direction; lag structure; common-cause failure; conditional data sufficiency; tail dependence; avoid duplicated consequences.

**Validation.** Compare observed event sequences, conditional frequencies and expert-reviewed process chains.

**Limitations.** Copulas describe dependence, not physical causation. Sparse joint extremes create substantial epistemic uncertainty.

**References.** IPCC AR6 WGII Figure 1.4 and glossary; UNDRR-ISC HIPs 2025.

### 05. Exposure, assets & critical infrastructure

**Purpose.** Build a time-stamped inventory of people, buildings, lifelines, ecosystems and economic activities that can be affected.

**Methods.** GIS overlay; census and cadastral integration; building footprints; asset registers; network topology; remote sensing; field verification.

**Core relation.** `E_j(t) = {location, use, value, occupancy, attributes, dependencies, data_quality}; exposed assets satisfy spatial/temporal intersection with hazard footprint.`

**Workflow.** Acquire → harmonize → geocode → deduplicate → classify → attach value/occupancy/criticality → document missingness.

**Illustrative example.** Intersect a flood-depth raster with building footprints; retain depth at each asset, occupancy class, replacement value, and positional accuracy.

**Quality checks.** CRS and vertical datum; positional accuracy; asset completeness; valuation year; occupancy time; privacy; network connectivity.

**Validation.** Sample-based field checks, cadastral comparison, imagery review and inventory reconciliation.

**Limitations.** A visible footprint is not a complete exposure inventory; informal settlements and underground/hidden assets may be omitted.

**References.** FEMA Hazus Inventory Technical Manual; Copernicus EMS Risk & Recovery.

### 06. Vulnerability, fragility & coping capacity

**Purpose.** Translate hazard intensity into damage, injury, service loss or ecological impact while representing capacity and differential susceptibility.

**Methods.** Empirical vulnerability functions; fragility curves; damage-state models; engineering simulation; expert elicitation; social vulnerability indicators.

**Core relation.** `P(DS ≥ k | IM=x); E[L|x] = Σ_k P(DS=k|x)·L_k; keep physical fragility distinct from social vulnerability.`

**Workflow.** Define consequence metric → classify asset/population → select calibrated function → estimate damage-state probabilities → propagate uncertainty.

**Illustrative example.** For a building class, use a hazard-specific fragility curve to estimate probability of exceeding moderate damage at a specified spectral acceleration; do not transfer the curve to another typology without evidence.

**Quality checks.** Hazard-specific IM; building taxonomy; calibration population; transferability; capacity metric direction; avoid double counting adaptive capacity.

**Validation.** Observed damage datasets, post-event surveys, engineering inspection and out-of-sample performance.

**Limitations.** Expert scores and composite social indices are not physical fragility functions; transfer across regions requires justification.

**References.** FEMA Hazus technical manuals; OpenQuake risk documentation; IPCC AR6.

### 07. Geospatial data engineering & 2D/3D digital representation

**Purpose.** Create interoperable spatial layers with explicit coordinate systems, resolution, topology, temporal validity and provenance.

**Methods.** OGC standards; GeoPackage; GeoJSON; GeoTIFF/COG; STAC; GeoParquet; CityJSON; IFC; 3D Tiles; raster/vector analytics.

**Core relation.** `Area, distance and overlay operations are valid only after CRS, units, datum and geometry validity are controlled.`

**Workflow.** Ingest → validate schema/topology → transform CRS → align grids → preserve lineage → visualize → export interoperable products.

**Illustrative example.** Reproject local assets to an appropriate metric CRS before calculating area or distance; preserve original coordinates and transformation metadata.

**Quality checks.** Axis order; horizontal/vertical datum; pixel size; nodata; geometry validity; topology; licence; temporal alignment.

**Validation.** Known control points, geometry tests, independent GIS comparison and metadata audit.

**Limitations.** 3D visualization is not a digital twin or engineering survey. Browser maps do not validate terrain or hazard physics.

**References.** OGC standards; Copernicus Data Space; GeoPackage specification.

### 08. Risk metrics, damage & loss estimation

**Purpose.** Transform hazard, exposure and vulnerability into transparent consequence and risk metrics at asset, community and network scales.

**Methods.** Scenario loss; event-based risk; loss-exceedance curves; expected annual loss; direct/indirect loss accounting; portfolio aggregation.

**Core relation.** `EAL = ∫₀∞ λ_L(>l) dl; scenario loss L_s = Σ_j V_j·DR_j(IM_j); AAL ≠ single-scenario loss × AEP except as an explicitly labelled approximation.`

**Workflow.** Generate event set → intersect exposure → apply vulnerability → calculate consequences → aggregate → construct loss exceedance → report uncertainty.

**Illustrative example.** For a single illustrative scenario, asset value €1,000,000 and damage ratio 0.20 yield €200,000 scenario loss. This alone is not an annualized loss estimate.

**Quality checks.** Currency/base year; direct vs indirect; replacement vs market value; event rates; loss correlation; tail truncation; denominator consistency.

**Validation.** Historical loss comparison, benchmark tools such as Hazus/CLIMADA, and independent event-set checks.

**Limitations.** A normalized screening score is not a probability. AAL needs a complete, defensible loss-frequency representation.

**References.** CLIMADA documentation; FEMA Hazus; OpenQuake risk calculations.

### 09. Uncertainty, sensitivity & model ensembles

**Purpose.** Separate aleatory variability from epistemic uncertainty and quantify how uncertainty affects outputs and decisions.

**Methods.** Monte Carlo; Latin hypercube; Bayesian posterior; global sensitivity (Sobol); variance decomposition; scenario ensembles; model averaging.

**Core relation.** `Y=f(X); Var(Y)=E[Var(Y|θ)]+Var(E[Y|θ]) (law of total variance); report distributions, not only point estimates.`

**Workflow.** Create uncertainty register → assign distributions/correlation → sample reproducibly → run model → diagnose convergence → rank sensitivities → communicate intervals.

**Illustrative example.** Sample flood depth, asset value and vulnerability parameters jointly; report median and 5th–95th percentiles alongside seed, sample size and convergence diagnostics.

**Quality checks.** Distribution support; parameter dependence; sample size; random seed; convergence; numerical stability; structural uncertainty.

**Validation.** Convergence plots, replicated seeds, analytical benchmarks and independent sensitivity implementation.

**Limitations.** More simulations do not correct biased inputs or a wrong model structure.

**References.** IPCC uncertainty guidance; CLIMADA; OpenQuake.

### 10. Climate change, non-stationarity & future scenarios

**Purpose.** Assess how hazard, exposure and vulnerability evolve over planning horizons, including deep uncertainty and socioeconomic pathways.

**Methods.** CMIP ensembles; downscaling; bias adjustment; extreme-value covariates; scenario analysis; SSP/RCP pathways; adaptive pathways.

**Core relation.** `F_X(x,t) ≠ F_X(x) under non-stationarity; scenario-conditioned risk R(t,s) must retain pathway, model and baseline metadata.`

**Workflow.** Choose decision horizon → select climate/socioeconomic scenarios → evaluate model spread → downscale/adjust with diagnostics → propagate to hazard and exposure → compare adaptation pathways.

**Illustrative example.** Compare baseline and future design-rainfall intensity under multiple climate models; preserve model spread rather than reporting one deterministic uplift.

**Quality checks.** Baseline period; emissions pathway; model ensemble; bias-adjustment validity; downscaling; socioeconomic assumptions; compound extremes.

**Validation.** Historical hindcast, cross-validation, multi-model consistency and sensitivity to scenario choice.

**Limitations.** Climate projections are conditional scenarios, not deterministic forecasts for a specific year.

**References.** IPCC AR6 WGII; Copernicus Climate Data Store.

### 11. Monitoring, data assimilation & early-warning research

**Purpose.** Connect observations to evolving system states and probabilistic forecasts while keeping research prototypes distinct from operational warning services.

**Methods.** Sensor QA/QC; remote sensing; Kalman/ensemble Kalman filters; particle filters; variational assimilation; Bayesian updating; physics-informed ML/PINNs; surrogate models.

**Core relation.** `xₜ = M(xₜ₋₁)+wₜ; yₜ = H(xₜ)+vₜ; update p(xₜ|y₁:ₜ) using a stated state/observation model.`

**Workflow.** Define state and observations → quality-control sensors → characterize errors → assimilate → forecast ensembles → evaluate lead time/false alarms → issue only authorized warnings.

**Illustrative example.** Assimilate gauge observations into a rainfall-runoff state estimate; compare forecast skill against persistence and a calibrated physical baseline.

**Quality checks.** Sensor drift; latency; missing data; observation error covariance; data assimilation stability; warning thresholds; false alarm and missed-event costs.

**Validation.** Hindcast, independent sensor networks, reliability diagrams, Brier score, CRPS, POD/FAR and lead-time assessment.

**Limitations.** PINNs do not guarantee physical correctness or uncertainty calibration. Static GitHub Pages is not an operational early-warning system.

**References.** WMO early warning guidance; IPCC; PINN benchmark literature; Copernicus EMS.

### 12. Resilience, service continuity & recovery dynamics

**Purpose.** Measure the ability of systems to withstand, adapt, maintain critical functions and recover over time, including interdependencies.

**Methods.** 4R (robustness, redundancy, resourcefulness, rapidity); functionality curves; network flow; system dynamics; recovery modelling; social recovery indicators.

**Core relation.** `Resilience AUC = (1/T)∫₀ᵀ Q(t)/Q₀ dt; define Q, baseline, horizon and normalization before comparison.`

**Workflow.** Define service function → establish baseline → model damage and disruption → represent restoration resources/dependencies → calculate trajectory → test interventions.

**Illustrative example.** Compare two recovery trajectories with identical final restoration but different outage duration; the normalized area under the functionality curve distinguishes them.

**Quality checks.** Baseline function; service thresholds; recovery time origin; dependency graph; equity; normalization; avoid treating equal-weight 4R as universal.

**Validation.** Observed restoration times, outage records, service metrics and expert review.

**Limitations.** A single resilience index can hide distributional inequity and critical service bottlenecks.

**References.** Bruneau et al. (2003) resilience framework; IPCC AR6; UNDRR.

### 13. Multi-criteria decision analysis & stakeholder preferences

**Purpose.** Make trade-offs explicit across risk reduction, cost, equity, environment, feasibility and co-benefits without disguising value judgments as objective facts.

**Methods.** AHP; PROMETHEE; ELECTRE; TOPSIS; outranking; stakeholder elicitation; rank acceptability.

**Core relation.** `AHP: A·w=λmax·w; CR=(λmax−n)/[(n−1)·RI]. MCDA score depends on normalization, weights and method-specific assumptions.`

**Workflow.** Define alternatives/criteria → classify benefit/cost direction → normalize → elicit weights → run method → test rank stability → document dissent.

**Illustrative example.** Compare flood-retention, drainage-upgrade and building-retrofit portfolios using expected risk reduction, lifecycle cost, equity and ecological co-benefits.

**Quality checks.** Criterion redundancy; weight provenance; normalization; missing values; compensation assumptions; rank reversal; stakeholder representation.

**Validation.** Consistency checks, sensitivity analysis, alternative method comparison and participatory review.

**Limitations.** MCDA does not discover a uniquely correct decision; results are conditional on preferences and modelling choices.

**References.** PROMETHEE/ELECTRE foundational literature; OECD multi-criteria decision analysis guidance.

### 14. Multi-objective optimization, cost-benefit & investment portfolios

**Purpose.** Select feasible, robust intervention portfolios under budget, spatial, sequencing, equity and performance constraints.

**Methods.** Linear/mixed-integer optimization; evolutionary algorithms; Pareto fronts; cost-benefit analysis; cost-effectiveness; robust optimization; regret analysis.

**Core relation.** `minimize (Risk(x), Cost(x), Inequity(x)) subject to Budget(x)≤B and feasibility constraints; NPV=−C₀+Σₜ(Bₜ−Cₜ)/(1+r)^t.`

**Workflow.** Encode interventions → define objective functions → impose constraints → solve → inspect Pareto set → stress-test → select with transparent governance.

**Illustrative example.** A Pareto frontier shows portfolios for which no objective can improve without worsening at least one other objective; it is not itself a final policy choice.

**Quality checks.** Lifecycle cost; discount rate; asset life; double counting benefits; budget timing; feasibility; equity constraints; algorithm convergence.

**Validation.** Small exact benchmark cases, independent solver comparison, constraint audit and robustness under scenario ensembles.

**Limitations.** Optimization quality is bounded by objective quality, data and assumptions; a mathematically optimal portfolio may be socially unacceptable.

**References.** World Bank cost-benefit analysis guidance; OECD resilience and infrastructure appraisal resources.

### 15. Validation, reproducibility, governance & decision-support delivery

**Purpose.** Make every result traceable, testable, interpretable and fit for its declared use; maintain a clear boundary between prototype, verified, validated and operational.

**Methods.** Verification & validation; benchmark tests; model cards; data cards; provenance graphs; CI; versioning; FAIR principles; independent review.

**Core relation.** `Verification: implementation solves the specified model. Validation: model is adequate for the intended real-world use. These are separate acceptance questions.`

**Workflow.** Version inputs/code → run unit/integration tests → benchmark → validate independently → quantify uncertainty → publish model card → approve intended use.

**Illustrative example.** A flood module may pass numerical unit tests (verified) but remain unvalidated until compared with independent observed water levels and extents.

**Quality checks.** Reproducible environment; licence; provenance; units; test coverage; model version; uncertainty; failure modes; responsible owner.

**Validation.** Independent datasets, blind benchmarks, expert review, reproducible CI and documented acceptance gates.

**Limitations.** Passing software tests is not proof of scientific validity or regulatory approval. Public dashboards must not imply operational authority.

**References.** FAIR principles (Wilkinson et al., 2016); UNDRR Sendai Framework; FEMA Hazus; OpenQuake.

## Reference gateways

- [UNDRR–ISC Hazard Definition and Classification Review (2025)](https://www.undrr.org/publication/documents-and-publications/hazard-definition-and-classification-review-technical-report)
- [UNDRR Sendai Framework 2015–2030](https://www.undrr.org/publication/sendai-framework-disaster-risk-reduction-2015-2030)
- [IPCC AR6 WGII](https://www.ipcc.ch/report/ar6/wg2/)
- [FEMA Hazus](https://www.fema.gov/flood-maps/tools-resources/flood-map-products/hazus)
- [GEM OpenQuake documentation](https://docs.openquake.org/oq-engine/manual/latest/)
- [CLIMADA documentation](https://climada-python.readthedocs.io/en/stable/)
- [Copernicus EMS Risk & Recovery](https://mapping.emergency.copernicus.eu/about/risk-and-recovery-manual/service-overview/)
- [FAIR principles](https://www.go-fair.org/fair-principles/)

## Acceptance gates

1. **Conceptualized:** scope, equations, data needs, assumptions and limitations documented.
2. **Prototyped:** runnable implementation, input/output contract and unit tests.
3. **Verified:** dimensional checks, benchmark cases and independent implementation comparison.
4. **Validated:** independent observations, calibration/validation separation and performance metrics.
5. **Research decision-ready:** uncertainty, sensitivity, robustness, provenance and expert review documented.
6. **Operational:** separate authorization, monitoring, fail-safe design, accountable agency and service commitments.

## Non-negotiable scientific controls

- Do not interpret normalized indices as probabilities.
- Do not estimate AAL from one scenario multiplied by its AEP unless explicitly labelled as a crude approximation.
- Do not assume hazard independence without testing it.
- Do not transfer vulnerability functions across asset classes or regions without justification.
- Do not describe a map viewer as a validated hazard model or digital twin.
- Do not describe a PINN as physically correct without benchmark and residual validation.
- Do not describe browser-local demonstrations as operational early-warning services.
- Keep data licences, CRS, datum, units, timestamps, version, uncertainty and lineage with every output.
- Keep the R&D scope separate from the independent coating QA/QC project.
