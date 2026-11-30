# Backlog

Ideas parked by the realism budget. Move one to a task card only when a specific experiment needs it.

## Out of scope for now
- Receptor cross-talk
- 5-HT effects in non-pyramidal cells (interneurons are modelled as the network needs; their 5-HT modulation is not)
- Structural spine growth over time with 5-HT2A stimulation
- ## 2026-11-30

## Decide in a later phase
- Phase 2: current-injection EPSP (epsp.mod) vs conductance synapses for thalamic input onto the tuft
- Phase 2/3: replace index-based synapse placement with compartment- and distance-based placement (the old scripts took the first N sections in list order)
- Phase 3: fixed step vs CVode for network runs (see DECISIONS.md, 2026-10-14)
- - Phase 2: synapse type for thalamic input: AMPA+NMDA conductance synapse (new mod needed). The base review's own sources conflict: psychedelics reduce bath-applied NMDA currents and cause AMPA internalization, but layer 1 stimulation shows increased NMDA currents (Barre 2016).
- Phase 2: presynaptic (thalamic) effect, set aside for now; add when the thalamic synapses are added. Source of the glutamate is contested (recurrent cortical vs thalamic).
- Phase 2: variants for the site of the 5-HT2A effect (default is the tuft): mid-apical/trunk region (Aghajanian & Marek 1997 hot spots peak at layers IV/Va; Jakab staining is proximal), oblique dendrites, possible reduced basal input.

## Limitations

- Callosal vs ET cell problem (Phase 1/2; revisit before scoping the premise):
  the base review says the clearest psychedelic excitation is in ET (pyramidal tract)
  layer V cells, but mouse mPFC slice studies report 5-HT2A excitation mainly in callosal
  (IT) cells, with corticopontine (ET) cells inhibited via 5-HT1A (Avesar & Gulledge 2012;
  Stephens 2014). The Stephens 2018 mechanism data also come from callosal cells.
  Open: whether and what fraction of ET cells respond, whether to model 5-HT1A, and
  whether to apply Stephens' mechanism to ET cells. Working assumption until then: model
  the paper's premise (a subset of ET cells with high 5-HT2A responds by excitation).

  Update 2026-11-30: Stephens 2014 gives the numbers for ET-like (corticopontine) cells:
  hyperpolarized by 5-HT via 5-HT1A; with 5-HT1A blocked, only 10 of 31 cells (32%)
  showed 5-HT2A excitation (+61% firing); no millivolt value. Shao 2025 (mouse,
  psilocybin, in vivo) supports the premise: tuft calcium events and firing rose in about
  20% of PT neurons, with little change in IT. The base review does not discuss the slice
  evidence. The ~4 mV target is from IT cells, so it is a placeholder for ET cells.
