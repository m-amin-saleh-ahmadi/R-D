# M.A.S.A. RD — Methodology and equation register

**Scope.** Multi-hazard risk assessment, resilience engineering, geospatial evidence, scenario modelling and decision support. This register distinguishes screening equations from fully probabilistic models. No result is an operational warning or certified design output without independent validation.

## 1. Risk concepts and analytical units

Define risk for an explicit receptor, spatial unit, time horizon and consequence metric. Distinguish:
- **Hazard:** physical process characterized by intensity, duration, frequency, footprint and temporal evolution.
- **Exposure:** people, buildings, infrastructure, ecosystems, services and economic assets intersecting the hazard footprint.
- **Vulnerability:** conditional propensity for damage or loss given intensity and asset attributes.
- **Consequences:** direct, indirect, systemic, social, environmental and service-disruption outcomes.
- **Capacity and resilience:** capabilities to anticipate, absorb, adapt, recover and transform.

The screening expression (R^*=H\,E\,V\,(1-C)) may be used only when all components are explicitly normalized and the construct is justified. It is not a universal risk law, a probability, or an expected loss. Multiplication can conceal scale effects, dependence, compensability and double counting.

## 2. Hazard characterization

For each hazard, specify the event definition, intensity measure, duration, spatial footprint, temporal resolution, annual frequency model, non-stationarity assumption and uncertainty. Use hazard-specific measures; do not combine incomparable intensities without a defensible transformation.

For a stationary annual exceedance probability (p), the nominal return period is (T_r=1/p). Under independent, stationary annual exceedances:
\[
P(N_n\geq1)=1-(1-p)^n.
\]
This expression is invalid when annual dependence or non-stationarity is material. For a Poisson occurrence process with annual rate \(\lambda\), the probability of one or more events in duration \(t\) is \(1-e^{-\lambda t}\).

## 3. Exposure and vulnerability

Maintain versioned asset inventories with asset identifier, geometry, occupancy/use, replacement value, construction/material/age, floor elevation, network role, source date, completeness and positional uncertainty. Avoid treating missing assets as zero exposure.

Use hazard-specific vulnerability or fragility functions:
\[
P(DS\geq k\mid IM=x,\theta),\qquad
E[L\mid IM=x,\theta]=\sum_s P(DS=s\mid x,\theta)L_s.
\]
Document intensity measure (IM), damage states (DS), parameter uncertainty, calibration population, transferability and epistemic limits. Do not reuse a flood depth-damage function for earthquake or heat impacts.

## 4. Scenario loss, EAL and risk curves

For a deterministic scenario, \(L_s=A\,DR\) is a simplified direct-loss estimate, where asset value \(A\) and damage ratio \(DR\) must be supported by evidence. It is not a complete annualized loss model.

Research-grade expected annual loss is based on a complete event-rate or loss-exceedance representation. If \\(\\nu_L(\\ell)\\) is the annual frequency of loss exceedance above threshold \\(\\ell\\), then:
\\[
EAL=\\int_0^\\infty \\nu_L(\\ell)\\,d\\ell.
\\]
Equivalently, for an event-loss intensity measure \\(\\Lambda_L(d\\ell)\\), use \\(EAL=\\int_0^\\infty \\ell\\,\\Lambda_L(d\\ell)\\). State whether the curve is expressed as annual rate or annual probability; do not conflate them. Include tail treatment, secondary uncertainty, event dependence and portfolio aggregation.

The browser demonstration's single-scenario loss multiplied by AEP is explicitly an approximation, not full EAL/AAL.

## 5. Compound, interacting and cascading hazards

Separate:
1. **Multi-hazard:** multiple hazards affecting the same region or assets.
2. **Compound events:** two or more drivers jointly producing impact (e.g. rainfall plus storm surge).
3. **Cascading hazards:** one event triggers another physical process.
4. **Cascading consequences:** failure or disruption propagates through interdependent infrastructure and services.

Represent interactions with conditional event trees, Bayesian networks, copulas, multivariate extremes, process-based trigger models or network dependency models as appropriate. Define temporal ordering, conditional probabilities, spatial dependence, common-cause failures and shared exposure. Do not multiply marginal probabilities as if independent unless independence is justified. Avoid adding correlated hazard losses without modelling overlap and interaction.

## 6. Uncertainty, probability and sensitivity

Distinguish aleatory variability from epistemic uncertainty. Record distributions, parameter sources, dependence assumptions, priors, likelihoods, calibration data and posterior checks. Use Monte Carlo, Latin Hypercube, Bayesian inference or analytical propagation only when their assumptions are defensible.

Report distributions and quantiles, not only point estimates. Include global or local sensitivity analysis, scenario stress tests, uncertainty decomposition and robustness of decisions. Record random seeds, software versions and reproducibility metadata. A Monte Carlo demonstration that varies hazard intensity alone is not a full probabilistic multi-hazard model.

## 7. Resilience and recovery

The four-R descriptive mean may be calculated as:
\[
R_{4R}=\frac{Robustness+Redundancy+Resourcefulness+Rapidity}{4}.
\]
Equal weights are a design choice, not a universal standard. Define indicators and measurement scales before aggregation.

For functionality trajectory \(F(t)\), a normalized recovery integral can be written:
\[
RI=\frac{\int_0^T F(t)\,dt}{F_{ref}T}.
\]
State the reference functionality, system boundary, assessment horizon and whether functionality is observed, simulated or assumed. Linear recovery is only a demonstrator; use measured or modelled trajectories for inference. Include service interdependencies and distributional impacts where relevant.

## 8. Engineering and hydrological screening equations

- **Rational method (SI):** \(Q=0.00278CiA\), with \(i\) in mm/h, \(A\) in hectares and \(Q\) in m³/s. Check catchment size, time of concentration, rainfall duration, coefficient selection and local design guidance.
- **Manning equation (SI):** \(Q=(1/n)AR^{2/3}S^{1/2}\). State whether flow is uniform, geometry is representative, and roughness/energy slope are defensible.
- **Infinite-slope screening:** \(FS=\frac{c'}{\gamma z\sin\beta\cos\beta}+(1-r_u)\frac{\tan\phi'}{\tan\beta}\). Define pore-pressure ratio convention, soil layering, seepage assumptions and applicability; this is not a general landslide model.
- **Hydrostatic gauge pressure:** \(p=\rho gh\). Distinguish gauge and absolute pressure and account for transient hydrodynamics where required.
- **Return-period exceedance:** \(P(\geq1)=1-(1-1/T_r)^n\) only for independent stationary annual exceedances.

All calculators must declare units, input bounds, equation source, assumptions, boundary conditions and validation status.

## 9. Geospatial data and Earth observation

For every layer record source/provider, licence, acquisition date, temporal coverage, spatial resolution, scale, CRS, datum, axis order, vertical datum, units, processing chain, quality flags and uncertainty. Validate geometry, topology, missingness, duplicate identifiers and temporal alignment. Never calculate planar area/distance directly in geographic degrees. Distinguish observed, modelled, derived and synthetic layers.

Satellite-derived products require sensor/product version, cloud/shadow or radar processing, geolocation accuracy, classification accuracy and field/independent validation. A basemap or visual overlay is not a hazard model.

## 10. Decision analysis and intervention planning

Keep MCDA ranking distinct from multi-objective optimization. Define alternatives, criteria, benefit/cost directions, spatial scale, constraints and stakeholder values before ranking. Compare AHP, objective weights, PROMETHEE, ELECTRE and TOPSIS only with exact variants, parameters, thresholds and consistency diagnostics. Do not publish rankings from invented values.

For optimization, define decision variables and objective functions such as expected loss, life-cycle cost, downtime, resilience, equity and environmental impact. Report Pareto sets, constraint violations, algorithm, seed, stopping rule, sensitivity and rank acceptability. Cost-benefit analysis must declare price year, currency, real/nominal basis, discount rate, O&M, residual risk, replacement cycles and distributional limitations.

## 11. Physics-informed learning, data assimilation and monitoring

Physics-informed neural networks (PINNs) are candidate surrogate/inverse-modelling methods, not a default replacement for validated solvers. Specify governing equations, boundary/initial conditions, observation operators, residual weighting, training/validation split, identifiability, uncertainty calibration and out-of-distribution tests. Compare against conventional numerical models and simpler statistical baselines.

Data assimilation requires a defined state-space model, observation operator, error covariance, update cycle and independent verification. Sensor networks require calibration, drift/outlier detection, missing-data policy, metadata, clock synchronization and quality assurance. Early-warning logic must be hazard-specific and based on validated thresholds/probabilities, lead time, false-alarm/miss rates, uncertainty and an authorized operational protocol. This static site is not an operational warning service.

## 12. Verification, validation and reproducibility

Minimum workflow:
1. Unit, dimensional and range checks.
2. Hand-calculated benchmark cases and analytical limiting cases.
3. Boundary, null, missing, invalid and extreme-input tests.
4. Independent implementation or solver cross-checks.
5. Calibration/validation separation and out-of-sample evaluation.
6. Spatial reference, geometry and data-quality checks.
7. Sensitivity, uncertainty and robustness assessment.
8. Versioned release with provenance, known limitations and reproducible test results.

For each result publish: input data identifiers/hashes, licence, timestamp, CRS, units, parameter source, model/software version, equations, assumptions, random seed, validation data, test results and limitations.

## 13. Static deployment boundary

GitHub Pages serves the public static interface and browser-side tools. It does not itself run PostgreSQL/PostGIS, Python APIs, long-running simulations, private data services or PINN training. Such workloads must not be represented as active until implemented and independently tested in an authorized environment. The current repository does not claim an active database connection or operational backend.

## Core references

- UNDRR, *Sendai Framework for Disaster Risk Reduction 2015–2030*.
- IPCC, *Sixth Assessment Report* (risk, extremes, adaptation and compound events).
- ISO 31000:2018, *Risk management — Guidelines*.
- FEMA, *Hazus* technical and methodology documentation (where applicable).
- Brans, J.-P. & Vincke, P. (1985), PROMETHEE, *Management Science*, 31(6), 647–656. https://doi.org/10.1287/mnsc.31.6.647
- Roy, B. (1991), ELECTRE foundations, *Theory and Decision*, 31, 49–73. https://doi.org/10.1007/BF00134132
- Deb, K. et al. (2002), NSGA-II, *IEEE Transactions on Evolutionary Computation*, 6(2), 182–197. https://doi.org/10.1109/4235.996017

**Integrity note:** A listed method is a methodological option, not evidence that it was used in the original thesis or that it is already implemented in this repository.