## 2026-12-10 

- Deleted the existing comutational work from research questions. Reason: this question will be answered in the process of researching anyways. 
- Deleted the "Readouts and validation section" from model plan. Again, will be done anyways. 
- Renamed the "Other types of cells" to "Network architecture" to match the PROJECT document. 
- Finally finished the first question, will send it to Kristjan for one more review. It seems that now I can simulate the 5HT2a receptors on the Hay cell. 
- Moving onto the Thalamic side. 
- Also froze the params table. THe model plan is doing its work right now. 

## 2026-11-30
- 2026-11-30: Model a 5-HT2A agonist effect alone, mimicking a psychedelic (1.3). 5-HT1A left out for now.
- 2026-11-30: The 5-HT2A effect acts mainly on the apical tuft (1.6); other sites tested later as variants. Basis: Liu & Aghajanian 2008 (upper bound), consistent with the hypothesis paper; not settled (Aghajanian & Marek 1997 hot spots peak at layers IV/Va).
- 2026-11-30: Steady state, no time course (1.7), because simulations are short.
- 2026-11-30: Species/area (1.8): Hay is rat; 5-HT data mix rat, mouse and primate, mostly mPFC/frontal.
- 2026-11-30: Presynaptic (thalamic) effect set aside for now; the postsynaptic effect comes first.
- 2026-11-30: Removed "Barkai et al. 2022" (untraceable); added Moberg & Takahashi 2022 instead.

## 2026-11-26: ‘Barkai et al. 2022’ removed; untraceable in searches. 
Added Moberg & Takahashi 2022 as the review for IT vs ET differences.”

## 2026-11-02: Phase 1 timebox extended; housekeeping
Research questions 3 to 8 have not started and time is 3 h/week, so the end of Phase 1 moves from 2026-11-08 to 2026-12-13 (an estimate; revisit at the weekly review). Also decided: ISO dates throughout; session start/end prompt templates removed from PROJECT.md (not used); params table lives in `docs/params.md`; the PROJECT.md decision log is reduced to standing decisions, as decided on 2026-10-14.

## 2026-10-28: Added two more research question groups
I decided that it is also important to ask about the connectivity between neurons and the way L5 ET neurons form connections with the thalamic population. Added those two question groups to the research plan (questions 4 and 5).

## 2026-10-26: Jakab & Goldman-Rakic (1998) review completed
Anatomical review finished (`docs/literature/jakab_1998_summary.md`). It gives qualitative staining only, peaking on proximal apical trunks, which conflicts with functional models that put the weight on distal tufts in layer 1. Stephens et al. (2018) and Barkai et al. (2022) set as next priority to bridge anatomical receptor distribution with functional channel modulation. Open: the spatial weighting profile.

## 2026-10-24: Hay et al. locked in
Confirmed retaining Hay et al. (2011) as the baseline cell model rather than seeking alternative models. It provides the gold-standard biophysical active dendrite framework; 5-HT2A receptor mechanisms will be implemented as custom parameter modifications in our wrapper during implementation (Phase 3).

## 2026-10-16: Repo structure tree updated
Tree in PROJECT.md section 7 updated to match the repo.

## 2026-10-14: Protocols use CVode like the originals
run_step_protocol and run_bac_protocol use the variable time step with
default tolerances, copying the original hoc scripts. This gave an exact
match with the GUI demo (27 spikes at 0.793 nA). The simple sanity runner
in hay_wrapper.py uses a fixed step (dt 0.025 ms). Revisit for the network
phase; speed and repeatability may favor a fixed step.

## 2026-10-14: Mechanisms loaded once per process
NEURON 9 refuses to load nrnmech.dll twice. The wrapper loads it once.
The original BAC_firing.hoc loads it a second time, so it fails when
started from the mosinit.hoc panel. Run it directly instead:
  cd thirdparty\hay2011\simulationcode
  & "C:\nrn\bin\nrniv.exe" BAC_firing.hoc

## 2026-10-14: NEURON from the Windows installer, not pinned
NEURON 9.0.1 comes from the Windows installer (C:\nrn), not pip, so it
can't be pinned in requirements.txt. numpy and matplotlib are pinned.
The venv sees NEURON via the installer path. Compiled mechanisms match
this install; recompile after any NEURON change.

## 2026-10-14: PROJECT.md holds standing decisions only
History lives here. PROJECT.md keeps a short list of current decisions, so
it stays small enough to paste into every AI session.

## 2026-10-10: No separate audit document
Only five small scripts; a full audit table was overkill. Warnings (synaptic
weight units, arbitrary synapse placement, no seeds, relative paths) are
recorded in the notes file in legacy/.

## 2026-10-10: Hay model stays unmodified in thirdparty/hay2011/
Keeps our changes separate from the original and lets us compare against it
if results look wrong.

## 2026-10-10: Pinned environment via requirements.txt
No conda installed; plain Python 3.12.7. NEURON 9.0.1 recorded because
mechanism behaviour can differ between versions.

## 2026-10-10: NEURON throughout
Simulator: NEURON for the whole project (previously undecided between NEURON
and Brian2). Reason: the Hay model is native NEURON; multicompartment L5 cell
is the core of the project.

## 2026-10-10: Literature review before scientific scoping
Scientific claims and acceptance criteria are defined only after Phase 1
(literature research).
