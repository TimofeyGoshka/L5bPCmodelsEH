 # Model plan (draft v1, 2026-11-29)

Structure: for each model component, the **decisions** to make and the **reading** that answers them. The reading parts get deleted once the decisions are made.
Replaces the earlier skeleton; hypothesis, limitations and predictions sections are stubs, to be redrafted at the end of the session.

Status of decisions: **known** · **partly known** · **open** · **to log** (assumption to record)
Status of reading: **read** · **P1 / P2 / P3** (to read, in priority order) · **lead** (cited in the base review or seen in a search, unchecked) · **to search**
Links were found by search or from the base review's reference list; check details on the page before relying on them.

## 1. Hypothesis and justification
5-HT2A agonism makes the apical dendrites of a subset of layer 5 ET cells more sensitive to their inputs (Mechanism 1). It also boosts glutamate release from thalamocortical terminals onto those apical dendrites by acting on presynaptic 5-HT2A receptors (Mechanism 2). Together this strengthens a loop: ET cell, then thalamus, then layer 1 apical tuft. The cell fires more, with more bursting, and its signal is broadcast widely as context to other cortical areas.

## 2. Model plan by component

### Component 1: L5 ET cell with its 5-HT2A effect
**Working assumption:** the model follows the paper's premise, that a subset of ET cells with high 5-HT2A responds by excitation. The conflicting cell-type evidence is parked in `BACKLOG.md`.

**Decisions**
| # | Decision | Status |
|---|---|---|
| 1.1 | Cell model: Hay et al. 2011 | known |
| 1.2 | keep Hay et al. 2011 (unmodified, thirdparty/hay2011/) as the L5 ET cell. At the soma it is ET-like in direction and in resting potential, but its input resistance is about half and its sag about 1.6-2x the mouse mPFC corticopontine (CPn) values. | known (see decisions 1.2) |
| 1.3 | 5-HT2A agonist alone mimicking the psychedelics like psilocin | known |
| 1.4 | Mechanism 1: reduce the intrinsic K⁺ brake Im in the apical tuft by a factor f that falls as a_post rises (f = 1 is baseline); no new mod file. Why: 2A effects are activity-gated (Stephens 2014, Figs 2, 5, 6), and in Hay Im is about 5% open at −50 mV (half-activation −35 mV; Hay Im.mod), so it acts mainly when the tuft is depolarised. The effector is an assumption: Stephens 2014 (Discussion) names M-like K⁺ currents and a cation conductance as candidates; Schmitz 2025 shows Gq dependence without identifying the channel; do not model the 2A-independent M-current increase of 25CN-NBOH (Wang 2025, Fig. 3). Calibration (replaces 1.5): on the single cell, drive the soma with DC current giving about 6 Hz baseline firing and measure the peak increase in instantaneous spike frequency over baseline, the measure used for CPn cells (Stephens 2014, Methods). Target +61 ± 14% (CPn cells with 2A excitation revealed after 5-HT1A block, 10 of 31 cells; Stephens 2014, Fig. 9B), the ET-side, 2A-only condition that matches 1.3. Set f once at the single-cell level, freeze it when thalamus and loop are added, and report loop results as a sweep over f with this value marked. Calibrate in firing gain, not in nA or mV, because Hay’s input resistance is 34–41 MΩ against about 77 MΩ for CPn cells (decision 1.2; Stephens 2014, Table 1). Test of form: drive tuft and, separately, basal input at three strengths (subthreshold, near threshold, suprathreshold) for several f values. Pass: (a) the calibrated f gives +47 to +75% (within one SEM of the target); (b) no added spikes and no depolarisation under subthreshold drive (Stephens 2014, Fig. 5); (c) f = 1 reproduces the baseline (27 spikes at 0.793 nA); (d) larger effect for tuft than basal drive (hypercontextualisation paper). Escalate only if (a) or (b) fails: a cation conductance (NSCC, new mod file; candidate in Stephens 2014), then a persistent Na⁺ boost, as a variant only (Carr 2002, as cited in Stephens 2014 and Wang 2025, reports Na⁺ current reduction).| partly known |
| 1.5 | Merged into 1.4.  | known |
| 1.6 | The 5HT mainly acts on the apical tuft (Liu & Aghajanian 2008), other possibilities tested later. | known |
| 1.7 | Steady state, because simulation is on a short time scale | assumption |
| 1.8 | Hay is rat; the 5-HT data mix rat, mouse and primate; areas are mostly mPFC/frontal | known |

**Reading**
| Paper | Status | Feeds | Link |
|---|---|---|---|
| Hay et al. 2011 | read | 1.1, 1.2 | |
| Jakab & Goldman-Rakic 1998 (re-check spine and presynaptic claims) | read | 1.6 | https://www.pnas.org/doi/10.1073/pnas.95.2.735 |
| Stephens et al. 2018 | read | 1.4, 1.5 | https://www.frontiersin.org/journals/neural-circuits/articles/10.3389/fncir.2018.00002/pdf |
| Shao et al. 2025, Nature: PT (ET) neurons in awake mice, calcium transients and firing | read | 1.5, 1.7, 6 | https://alexkwanlab.org/wp-content/uploads/2025/04/shaoNature2025.pdf |
| Aghajanian & Marek 1997, Neuropharmacology | read | 1.4, 1.6 | doi 10.1016/S0028-3908(97)00051-8 |
| Liu & Aghajanian 2008: EPSCs mainly from the apical tuft | read | 1.6 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2224217 |
| Systematic review of psychedelic electrophysiology (bioRxiv 2025): likely source of magnitudes | **P1** | 1.4, 1.5 | https://www.biorxiv.org/content/10.1101/2025.07.05.663289.full.pdf |
| Carr et al. 2002: sodium current and back-propagating spike reduction | P2 | 1.4 | https://www.jneurosci.org/content/22/16/6846 |
| Stephens, Avesar & Gulledge 2014: activity dependence | P2 | 1.4, and component 5 | https://www.frontiersin.org/articles/10.3389/fncir.2014.00097 |
| Cornea-Hébert et al. 2002: rat receptor ultrastructure | P2 | 1.6 | https://www.ibroneuroscience.org/article/S0306-4522(02)00146-X/abstract |
| Aghajanian & Marek 1999, Brain Res: late asynchronous EPSCs | P2 | 1.4, and component 2 | https://pubmed.ncbi.nlm.nih.gov/10216183/ |
| Avesar & Gulledge 2012; Avesar et al. 2018: ET-type vs callosal physiology | P3 | 1.2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC3308333 |
| Psilocin direct excitation, Transl Psychiatry 2025 | P3 | 1.3, 1.5 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12501219 |
| Dendritic calcium and behavioural state (bioRxiv 2026) | P3 | 1.7 | https://www.biorxiv.org/content/10.64898/2026.07.16.738983.full.pdf |
| Weber & Andrade 2010; Béïque et al. 2007; Muir 2024; Schmitz 2025; Wang 2025; Martin & Nichols 2016 | lead | 1.3, 1.4, 1.6 | find full references in the base review |



### Component 2: Thalamic cells with their presynaptic 5-HT2A effect
**Working assumption:** the thalamic component closes the apical thalamocortical loop with L5 ET (5LP) cells and increases glutamate onto their layer 1 apical dendrites under 5-HT2A agonism, while keeping thalamic single-cell biophysics minimal (reduced spiking model rather than a full multicompartmental relay cell).

**Exit criteria (when Question 3 / Component 2 is done):**
- **Population & loop role chosen:** we can name which thalamic population represents the loop partner, how L5 ET drives it, and whether it acts solely as a local loop partner or also models divergent contextual broadcasting.
- **Thalamic neuron model picked:** we have selected the specific simplified spiking formulation (e.g., EIF, AdEx, Izhikevich, or another reduced model) and know how it couples with the Hay cell in NEURON.
- **Mechanism 2 / glutamate rule specified:** we have defined how elevated apical glutamate / presynaptic 5-HT2A is modeled (separating synaptic/release efficacy from thalamic firing rate), backed by empirical numbers in literature notes and `docs/params.md`.
- **Boundaries & mismatches logged:** we have recorded what is deferred to `docs/BACKLOG.md` or Questions 4–7, along with species/nucleus/model caveats.

**Decisions**
| # | Decision | Status |
|---|---|---|
| 2.1 | **Thalamic population & loop role:** Which thalamic population(s) do we represent (higher-order/LP/mediodorsal driven by L5 vs. midline/intralaminar carrying presynaptic 5-HT2A vs. a single lumped feedback relay population), how does L5 ET drive it (driver vs. modulator), and do we model only local loop closure back onto the L5 ET tuft or also divergent contextual broadcasting? | open |
| 2.2 | **Thalamic neuron model:** Use a simplified spiking neuron model in NEURON rather than a full multicompartmental relay cell; pick the exact formulation (e.g., EIF, AdEx, Izhikevich, or another reduced model), its baseline firing/excitability parameters, and whether tonic firing suffices or burst-like output is required to sustain loop reverberation. | open |
| 2.3 | **Mechanism 2 (presynaptic 5-HT2A & elevated apical glutamate):** How do we parameterize the thalamic / presynaptic 5-HT2A effect that increases glutamate around L5 ET (5LP) apical dendrites—distinguishing increased presynaptic release / synaptic efficacy (weight scaling, NMDA/GluN2B or slow/late EPSC spillover kinetics, activity gating) from increased thalamic spike/burst rate, and deciding whether 5-HT2A acts strictly at thalamocortical terminals or also shifts thalamic cell excitability? | open |
| 2.4 | **Thalamic scope, inhibition & mismatches:** What is deferred to `docs/BACKLOG.md` or Questions 4–7 (e.g., thalamic reticular nucleus [TRN] inhibition, thalamic 5-HT1A/other receptors, network wiring/cell counts) vs. required for a stable baseline loop, and what species/nucleus/model caveats must be logged? | open |

**Reading**
| Paper | Status | Feeds | Link |
|---|---|---|---|
| Barre et al. 2016, PNAS: presynaptic 5-HT2A, NMDA EPSC potentiation at thalamocortical synapses | **P1** | 2.1, 2.3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC4791007 |
| Lambe & Aghajanian 2001 (and 2006b): thalamic terminals as glutamate source, spillover & GluN2B-NMDA | P2 | 2.1, 2.3 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6763033 |
| Sherman & Guillery 1996, 1998: layer 5 as driver input to higher-order thalamus | P2 | 2.1 | |
| Rubio-Garrido et al. 2009; Roth et al. 2016: thalamic convergence and contextual projections to layer 1 | P3 | 2.1 | |
| Simplified thalamic relay models in NEURON (e.g., EIF, AdEx, Izhikevich thalamocortical formulations) | to search | 2.2 | |
| Inserra et al. 2021; Avram et al. 2022, 2024; Siegel et al. 2024 (from base review): higher-order vs. primary thalamic effects | lead | 2.1, 2.3, 2.4 | |


### Component 3: Architecture of the network 
**Decisions:** *(to be written)*

**Reading**
| Paper | Status |
|---|---|
| Bodor et al. 2025; Aru et al. 2020 (cited in the base review) | lead |
| Interneuron types targeting the tuft | to search |

### Component 4: Connections (wiring and synapse properties)
**Decisions:** *(to be written)*

**Reading:** synaptic conductance values, in-degrees, thalamic convergence onto ET cells: **to search** (needed for `params.md`).

### Component 5: Background input
**Decisions:** *(to be written; activity dependence from Stephens 2014 matters here)*

**Reading:** in vivo L5 ET firing rates and input statistics: **to search**.

### Component 6: Size
**Decisions:** *(depends on components 2 to 5)*

**Reading:** Potjans & Diesmann 2014; van Albada et al. 2015 (recalled from memory, **unverified**), plus a search for downscaling methods.

## 3. Limitations and possible alterations
*(stub: Phase 2)* Candidate variations: 5-HT2A weighting profile, responding vs non-responding cells, 5-HT1A, sodium-current reduction. Caveat to cite: Baker et al. 2026, Nature Neuroscience (https://www.nature.com/articles/s41593-026-02490-y).

## 4. Predictions
*(stub: Phase 2, with numbers and quantitative tests)*


