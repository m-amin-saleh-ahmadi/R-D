# M.A.S.A. R&D — Methodology and equation register

## 1. Risk-component screening
R* = H × E × V × (1 − C), where H is normalized hazard intensity/likelihood, E exposure, V vulnerability and C coping/adaptive capacity, each in [0,1]. This is a transparent screening index, not a universal risk law or calibrated probability. Definitions, normalization, dependence and double-counting must be assessed for each study.

## 2. Scenario loss and annual exceedance
Scenario loss: Ls = A × DR, where A is exposed asset value and DR a damage ratio in [0,1]. For stationary annual exceedance probability p, T = 1/p. Under independent stationary annual exceedances, P(at least one exceedance in n years) = 1 − (1 − p)^n. The browser's Ls × p is a single-point approximation, not full AAL. Research-grade AAL should integrate a complete loss-exceedance curve over annual exceedance probability, with explicit event-rate and tail treatment.

## 3. Four-R resilience and recovery
Displayed descriptive mean = (Robustness + Redundancy + Resourcefulness + Rapidity)/4. Equal weighting is a design choice, not a universal standard. The demonstration assumes linear recovery from post-event functionality F0 to pre-event functionality F1 over recovery time tr, capped at F1. Normalized AUC is the integral of functionality over assessment horizon T divided by F1 × T. Replace with observed or modelled recovery trajectories where possible.

## 4. Cost-benefit analysis
NPV = −CAPEX + Σ[(AvoidedLoss_t − O&M_t)/(1+r)^t] + Salvage_n/(1+r)^n. BCR = PV(Benefits)/PV(Costs). Simple payback = CAPEX/(annual avoided loss − annual O&M) when denominator is positive. Current tool assumes constant annual streams and omits automatic inflation, taxes, distributional effects, residual risk, uncertainty and replacement cycles. Set consistent currency, price year, real/nominal basis and discount-rate convention.

## 5. Engineering screening calculators
- Rational method (SI): Q = 0.00278 C i A, i in mm/h, A in hectares, Q in m³/s.
- Manning equation (SI): Q = (1/n) A R^(2/3) S^(1/2).
- Simplified infinite slope: FS = c'/(γ z sinβ cosβ) + (1 − ru) tanφ'/tanβ. Verify pore-pressure ratio definition and applicability.
- Hydrostatic gauge pressure: p = ρ g h.
- Coating theoretical volume: V_L = Area × DFT_µm / (1000 × VS_fraction) × (1 + waste_fraction). Confirm volume solids, DFT basis, stripe coats, losses and pack sizes.
- Return period exceedance: P(≥1 event in n years) = 1 − (1 − 1/T)^n, assuming independent stationary annual exceedances.

## 6. Geospatial and data governance
Record CRS (datum, projection, units and axis order), spatial resolution, temporal coverage, source and licence for each layer. Do not mix geographic degrees with metric calculations. Tile and imagery services are subject to provider terms and availability. Public feeds are not substitutes for authoritative operational warning services.

## 7. Validation protocol
1. Unit and range checks.
2. Hand-calculated benchmark cases.
3. Boundary tests (zero, maximum, invalid and missing inputs).
4. Independent implementation cross-checks.
5. Sensitivity analysis and uncertainty propagation.
6. Spatial reference and geometry validity tests.
7. Comparison against authoritative datasets or accepted model outputs.
8. Versioned release with data and software provenance.

This is a static research demonstrator. Do not use outputs as certified engineering design or operational emergency-management decisions without independent review and validation.
