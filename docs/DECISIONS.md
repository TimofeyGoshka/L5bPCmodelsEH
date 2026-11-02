## 2026-10-28: Added two more recearch question groups
 I decided that it is also important to ask about the connectivity between neurons and the way 5LP neurons form connections with the thalamic population. Added  those two question groups tp the recearch plan. 
## 2026-10-24: Hay et al. locked in. 
 Confirmed retaining Hay et al. (2011) as the baseline cell model rather than seeking alternative models. It provides the gold-standard biophysical active dendrite framework; 5-HT2A receptor mechanisms will be implemented as custom parameter modifications in our wrapper during Phase 2.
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