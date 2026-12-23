# M.A.S.A. R&D — Poldokhtar MCDA / MOO Protocol

**Status:** research implementation specification; not a claim that source thesis datasets or expert matrices have been re-created.

## 1. Decision problem

Define alternatives as actionable interventions (e.g., building-level floodproofing, elevation/relocation, drainage improvement, river-corridor setback, warning/evacuation improvement, critical-facility protection). Define criteria before inspecting rankings. Keep the decision scale explicit: building, neighborhood, municipality, basin or infrastructure network.

For every alternative (a_i), criterion (g_j), scenario (s_k), record:
- raw value, unit, benefit/cost direction, source and timestamp;
- spatial unit and aggregation rule;
- uncertainty/distribution and missing-data flag;
- normalization function and any threshold;
- whether criteria are correlated or potentially double-counted.

Do not populate project rankings with fabricated values. The user must supply validated observations, model outputs, expert judgments or clearly labelled illustrative data.

## 2. AHP weighting

For a reciprocal pairwise comparison matrix (A=[a_{ij}]), (a_{ii}=1), (a_{ji}=1/a_{ij}), estimate priority vector (w) (principal eigenvector or normalized geometric mean) and normalize (sum_j w_j=1).

[
CI=(lambda_{max}-m)/(m-1), qquad CR=CI/RI_m
]

Report matrix, scale, expert count, aggregation method, (lambda_{max}), CI, RI source and CR. A CR threshold of 0.10 is a common screening convention, not a proof of validity. Do not silently adjust judgments to force consistency. For group AHP, aggregate judgments using geometric means and preserve respondent-level matrices for sensitivity analysis.

## 3. Objective weighting comparators

Entropy weighting: normalize non-negative comparable criterion values to (p_{ij}), compute (e_j=-ksum_i p_{ij}ln p_{ij}), (k=1/ln n), divergence (d_j=1-e_j), and (w_j=d_j/sum_jd_j). Define a zero-column policy and do not apply to signed values without a justified transformation.

CRITIC: standardize criteria, calculate standard deviation (sigma_j), correlation (r_{jk}), information content (C_j=sigma_jsum_k(1-r_{jk})), and normalize. Explain how missing values and correlated criteria are handled. Compare AHP, entropy and CRITIC rather than averaging them without justification.

## 4. PROMETHEE II

For each criterion define a preference function (P_j(a,b)in[0,1]), direction, and indifference/preference thresholds. Aggregate:
[
pi(a,b)=sum_j w_jP_j(a,b)
]
[
phi^+(a)=rac{1}{n-1}sum_{b
e a}pi(a,b),quad
phi^-(a)=rac{1}{n-1}sum_{b
e a}pi(b,a),quad
phi(a)=phi^+(a)-phi^-(a)
]
Rank by net flow for PROMETHEE II. Publish the preference-function type and thresholds; test alternative thresholds and weights.

## 5. ELECTRE outranking

For each ordered pair (a,b), compute criterion-level concordance and discordance using the declared thresholds and weights. State the concordance and discordance cut levels, veto thresholds, normalization and outranking distillation procedure. ELECTRE versions differ; name the exact variant (e.g. ELECTRE III) before implementation. Do not present a generic concordance/discordance expression as a complete ELECTRE implementation.

## 6. TOPSIS comparator

Normalize the decision matrix, apply weights, construct ideal and anti-ideal points with benefit/cost direction respected, calculate distances (D_i^+), (D_i^-), and closeness:
[
C_i^* = D_i^-/(D_i^+ + D_i^-)
]
Report normalization choice, vector/Euclidean distance, criterion directions and treatment of zero ranges.

## 7. Multi-objective optimization

Keep MOO separate from MCDA ranking. Example intervention vector (x) may minimize expected annual loss, life-cycle cost and service downtime while maximizing resilience/equity:
[
min_x [EAL(x), LCC(x), Downtime(x)],quad
max_x [Resilience(x), Equity(x)]
]
Subject to budget, engineering feasibility, land-use, environmental and service constraints. Use Pareto dominance and report the non-dominated set, algorithm, seed, stopping rule and constraint violations. NSGA-II is a candidate, not an automatic choice.

## 8. Scenario and uncertainty analysis

Cross hazard scenarios (e.g. return period, hydrograph shape, climate perturbation) with exposure/vulnerability assumptions. Use Monte Carlo or Latin Hypercube only with defensible distributions and dependence assumptions. Report median and quantiles, rank acceptability, probability of being Pareto-optimal and regret. Preserve random seeds and code/data versions.

## 9. Required reproducibility package

- machine-readable alternatives × criteria matrix (CSV/Parquet);
- criteria dictionary and units;
- data provenance register (source, licence, acquisition date, CRS, resolution);
- expert AHP matrices and anonymized metadata where consent permits;
- exact method variant, parameters and thresholds;
- scripts/notebooks, environment lockfile and random seeds;
- benchmark cases and independent verification report;
- maps and charts with scale, north arrow, CRS, date and source;
- decision log and limitations.

## 10. Minimum acceptance tests

1. AHP reciprocal matrix and row-sum checks; known 3×3 benchmark.
2. PROMETHEE pairwise preference bounds and zero self-preference.
3. ELECTRE concordance/discordance bounds and veto behavior.
4. TOPSIS benefit/cost reversal test.
5. Weight sum equals one within tolerance.
6. Alternative order invariant to row permutation.
7. Missing/constant criteria handled explicitly.
8. Sensitivity runs reproduce exactly from recorded seed.
9. Independent hand calculation for a small test matrix.
10. No decision ranking published until source values and provenance are reviewed.

## References and method foundations

- Saaty, T. L. (1980). *The Analytic Hierarchy Process*. McGraw-Hill.
- Brans, J.-P., & Vincke, P. (1985). A preference ranking organisation method. *Management Science*, 31(6), 647–656. https://doi.org/10.1287/mnsc.31.6.647
- Roy, B. (1991). The outranking approach and the foundations of ELECTRE methods. *Theory and Decision*, 31, 49–73. https://doi.org/10.1007/BF00134132
- Hwang, C.-L., & Yoon, K. (1981). *Multiple Attribute Decision Making: Methods and Applications*. Springer.
- Deb, K., Pratap, A., Agarwal, S., & Meyarivan, T. (2002). A fast and elitist multiobjective genetic algorithm: NSGA-II. *IEEE Transactions on Evolutionary Computation*, 6(2), 182–197. https://doi.org/10.1109/4235.996017

**Caution:** Methods and references support the proposed research extension; they do not establish that each method was used in the original thesis.
