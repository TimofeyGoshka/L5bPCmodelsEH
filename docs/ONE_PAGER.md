 # One-page answer: model plan (draft v1, 2026-11-18)

Structure: for each model component, the **decisions** to make and the **reading** that answers them. The reading parts get deleted once the decisions are made.
Replaces the earlier skeleton; hypothesis, limitations and predictions sections are stubs, to be redrafted at the end of the session.

Status of decisions: **known** · **partly known** · **open** · **to log** (assumption to record)
Status of reading: **read** · **P1 / P2 / P3** (to read, in priority order) · **lead** (cited in the base review or seen in a search, unchecked) · **to search**
Links were found by search or from the base review's reference list; check details on the page before relying on them.

## 1. Hypothesis and justification
5-HT2A agonism makes the apical dendrites of a subset of layer 5 ET cells more sensitive to their inputs (Mechanism 1). It also boosts glutamate release from thalamocortical terminals onto those apical dendrites by acting on presynaptic 5-HT2A receptors (Mechanism 2). Together this strengthens a loop: ET cell, then thalamus, then layer 1 apical tuft. The cell fires more, with more bursting, and its signal is broadcast widely as context to other cortical areas. The paper’s conclusion is that psychedelics change the relations between representations rather than the representations themselves.

## 2. Model plan by component

### Component 1: L5 ET cell with its 5-HT2A effect
**Working assumption:** the model follows the paper's premise, that a subset of ET cells with high 5-HT2A responds by excitation. The conflicting cell-type evidence is parked in `BACKLOG.md`.

**Decisions**
| # | Decision | Status |
|---|---|---|
| 1.1 | Cell model: Hay et al. 2011 | known |
| 1.2 | Is Hay a fair ET stand-in (input resistance, HCN response, dendritic arbor)? | open |
| 1.3 | 5-HT2A agonist alone mimicking the psychedelics like psilocin | known |
| 1.4 | Step 1, no new mod file: scale the Im conductance in the tuft sections by a factor that falls as a_post rises. Hay already has Im in the apical dendrite. Because Im is nearly closed below about -50 mV, this effect only appears when the dendrite is depolarized. That gives activity dependence without extra machinery. It also partly reverses what I suggested earlier. I said Im scaling cannot reproduce a resting depolarization. But Stephens 2014 suggests the rest depolarization is small and drive-dependent, so Im closure may fit better than I thought. This needs testing. Step 2, only if Step 1 falls short: add a depolarizing cation conductance (NSCC) in the tuft. It needs a new mod file, and its parameters (P07-P09) are still open. Step 3, optional: a persistent sodium boost. Aghajanian & Marek 1997 report 169 ± 18 pA at -50 mV in IT-type recordings. First check whether Hay’s mod folder has a persistent sodium mechanism, since I don’t know that. Carr 2002 reports the opposite direction (sodium current reduction), so this is a variant, not a default. | partly known |
| 1.5 | The effect placeholder is ~4 mV somatic depolarization from Stephens et al. 2018 and there will be no dose mapping (the goal is to test if there will be any loop at all, so no specific does required) | known |
| 1.6 | The 5HT mainly acts on the apical tuft (Liu & Aghajanian 2008), other possibilities tested later. | known |
| 1.7 | Steady state, because simulation is on a short time scale | known |
| 1.8 | Hay is rat; the 5-HT data mix rat, mouse and primate; areas are mostly mPFC/frontal | known |

**Reading**
| Paper | Status | Feeds | Link |
|---|---|---|---|
| Hay et al. 2011 | read | 1.1, 1.2 | |
| Jakab & Goldman-Rakic 1998 (re-check spine and presynaptic claims) | read | 1.6 | https://www.pnas.org/doi/10.1073/pnas.95.2.735 |
| Stephens et al. 2018 | read | 1.4, 1.5 | https://www.frontiersin.org/journals/neural-circuits/articles/10.3389/fncir.2018.00002/pdf |
| Shao et al. 2025, Nature: PT (ET) neurons in awake mice, calcium transients and firing | **P1** | 1.5, 1.7, 6 | https://alexkwanlab.org/wp-content/uploads/2025/04/shaoNature2025.pdf |
| Aghajanian & Marek 1997, Neuropharmacology | **P1** | 1.4, 1.6 | doi 10.1016/S0028-3908(97)00051-8 |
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
**Decisions:** *(to be written next)*

**Reading**
| Paper | Status | Link |
|---|---|---|
| Barre et al. 2016, PNAS: presynaptic 5-HT2A, NMDA EPSC potentiation at thalamocortical synapses | **P1** | https://pmc.ncbi.nlm.nih.gov/articles/PMC4791007 |
| Lambe & Aghajanian (found as 2001; title unchecked): thalamic terminals as the glutamate source | P2 | https://pmc.ncbi.nlm.nih.gov/articles/PMC6763033 |
| Sherman & Guillery 1996, 1998: layer 5 as driver input to higher-order thalamus | lead | |
| Thalamic relay cell models | to search | |

### Component 3: Other cortical cells (interneurons and other pyramidal types)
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

### Component 6: Readouts and validation
**Decisions:** what you measure to judge the hypothesis (Phase 2), and how you know the receptor effect is simulated correctly: factor 0 reproduces the baseline (27 spikes at 0.793 nA); the ~4 mV depolarization at full activation; other targets still open.

**Reading**
| Paper | Status | Link |
|---|---|---|
| Spindle & Thomas 2014: TCB-2 recurrent burst discharge in L5 cells | P2 | https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4098732/ |
| Shao et al. 2025 (see component 1) | **P1** | |

### Component 7: Size
**Decisions:** *(depends on components 2 to 5)*

**Reading:** Potjans & Diesmann 2014; van Albada et al. 2015 (recalled from memory, **unverified**), plus a search for downscaling methods.

## 3. Limitations and possible alterations
*(stub: Phase 2)* Candidate variations: 5-HT2A weighting profile, responding vs non-responding cells, 5-HT1A, sodium-current reduction. Caveat to cite: Baker et al. 2026, Nature Neuroscience (https://www.nature.com/articles/s41593-026-02490-y).

## 4. Predictions
*(stub: Phase 2, with numbers and quantitative tests)*


