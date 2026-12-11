# EngineQ — IoT Domain, Factors and Optimization Basis

## Scope
EngineQ's initial demonstration is a **simulated smart-irrigation system**. This document defines the domain and provisional experiment inputs; it does not report completed implementation or measured field results.

## Provisional factor levels (defaults to challenge)
| Factor | Example levels | Definition |
|---|---|---|
| Sensor sampling interval | 1, 5, 15 minutes | Time between simulated readings |
| Data transmission interval | 1, 5, 15 minutes | Time between transmissions; independent of sampling |
| Processing location | Device, edge, cloud | Where inference/decision computation runs |
| Model complexity | Lightweight, medium, heavy | Relative compute/model burden |
| Compression | Off, lightweight, strong | Compression effort/payload reduction |
| Network condition | Good, moderate, poor | Scenario profiles for bandwidth, delay, loss, availability |

These are **illustrative simulation defaults**, not agronomic standards or measured values. The team should challenge and freeze them only after agreeing on the simulator's time scale and assumptions.

## Environmental scenario inputs
Initial soil moisture, weather/dryness profile, crop-demand profile, sensor noise/calibration error, network availability and packet loss. Keep these distinct from controllable system factors.

## Responses and definitions
- Decision quality: correct decisions / evaluated decisions, or a pre-agreed metric.
- Decision latency: last required reading to generated decision; optionally report end-to-end latency separately.
- Energy proxy: simulated sensing + processing + communication cost; call it a proxy unless calibrated to hardware.
- Bandwidth: transmitted bytes per simulated period.
- Reliability: successful delivery/decision completion ratio.
- Water-use proxy: simulated irrigation volume or normalized pump-on duration.

## Objectives
Minimize water-use proxy, energy proxy and latency; maximize decision quality and reliability. Show Pareto trade-offs before using a weighted score.

## Constraints
Minimum decision quality, maximum latency, energy budget and minimum delivery reliability are **team-defined thresholds** and remain TBD. Also enforce plausible simulated irrigation bounds, safe mock-actuator interlocks and resource limits.

## Optimization methods and evidence
| Method | EngineQ use | Supporting sources |
|---|---|---|
| Rule-based threshold control | Transparent baseline | R1, R2, R4 |
| Genetic algorithm | Discrete/mixed configuration search | R11, R13 |
| Particle swarm optimization | Parameter tuning; irrigation planning example | R11, R12 |
| Fuzzy logic | Linguistic rules under imprecise inputs | R12, R13 |
| Pareto / multi-objective optimization | Expose conflicting performance objectives | R11, R13 |
| Compression-aware optimization | Balance radio savings against compute energy and delay | R8, R9 |
| Edge/cloud comparison | Compare placement effects on latency and energy | R10 |

## Literature-to-design mapping
- **R1 Nsoh et al. (2024):** broad smart-irrigation architecture and sensing/processing/reliability context; use to justify the domain workflow.
- **R2 Lozoya et al. (2021):** energy-efficient communication for irrigation; justifies treating transmit interval separately from sensor sampling.
- **R3 Togneri et al. (2023):** water-need estimation survey; informs environmental and sensor input selection.
- **R4 Datta & Taghvaeian (2023):** soil-water sensor accuracy depends strongly on calibration; include calibration/noise as scenario assumptions.
- **R5 Dutta et al. (2026):** recent review of IoT and communication integration; use for architecture context, not as primary experimental evidence.
- **R6 Allen et al. (1998), FAO-56:** evapotranspiration framework for crop-water-demand context; foundational agronomy reference.
- **R7 OASIS MQTT v5.0 (2019):** protocol reference only if MQTT is included as an extension.
- **R8 Lee et al. (2014):** compression can reduce radio energy but add compute energy and delay; motivates compression as a factor.
- **R9 Piątkowski et al. (2024):** microcontroller-based compression energy study; supports measuring device-side compression cost.
- **R10 Caiazza et al. (2022):** edge versus cloud communication latency and terminal energy; motivates processing-location comparison.
- **R11 Morankar et al. (2016):** PSO with fuzzy multiobjective irrigation planning; supports PSO/fuzzy multiobjective background.
- **R12 Xie et al. (2022):** fuzzy irrigation control and PSO-tuned approach; supports fuzzy control comparison.
- **R13 Pazouki (2021):** fuzzy and metaheuristic irrigation design; supports hybrid/evolutionary method discussion.

## Research gap
The reviewed work addresses irrigation prediction/control, sensor accuracy, communication, compression, edge/cloud placement, or optimization in particular settings. EngineQ's proposed contribution is a single configurable, repeatable student-scale sandbox that explores the **combined** effects of sampling cadence, transmission cadence, processing location, model complexity, network conditions and compression using common performance responses. This is a scoped gap claim, not a claim that no prior integrated platform exists.

## Limitations
The MVP is software simulation with synthetic/documented scenarios, a simulated pump and a mock control API. Do not report simulated metrics as field measurements or claim autonomous safety-critical control or quantum advantage. Disclose simplified soil-water dynamics, crop/soil specificity, synthetic network assumptions and uncalibrated energy proxies.

## References and verification
See `references.md`. Publisher/authoritative pages were opened for R1, R2, R4–R9. R3's ScienceDirect landing page was inaccessible in the browser check; its DOI is provided but should be checked via Crossref/publisher before formal submission. R10–R13 metadata were checked against publisher/search records. FAO-56 is cited as the 1998 publication, not a revised 2025 edition.
