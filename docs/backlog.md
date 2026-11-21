# Backlog

Ideas parked by the realism budget. Move one to a task card only when a specific experiment needs it.

## Out of scope for now
- Receptor cross-talk
- 5-HT effects in non-pyramidal cells (interneurons are modelled as the network needs; their 5-HT modulation is not)
- Structural spine growth over time with 5-HT2A stimulation

## Decide in a later phase
- Phase 2: current-injection EPSP (epsp.mod) vs conductance synapses for thalamic input onto the tuft
- Phase 2/3: replace index-based synapse placement with compartment- and distance-based placement (the old scripts took the first N sections in list order)
- Phase 3: fixed step vs CVode for network runs (see DECISIONS.md, 2026-10-14)

## Limitations

- Callosal vs ET cell problem (Phase 1/2; revisit before scoping the premise):
  the base review says the clearest psychedelic excitation is in ET (pyramidal tract)
  layer V cells, but mouse mPFC slice studies report 5-HT2A excitation mainly in callosal
  (IT) cells, with corticopontine (ET) cells inhibited via 5-HT1A (Avesar & Gulledge 2012;
  Stephens 2014). The Stephens 2018 mechanism data also come from callosal cells.
  Open: whether and what fraction of ET cells respond, whether to model 5-HT1A, and
  whether to apply Stephens' mechanism to ET cells. Working assumption until then: model
  the paper's premise (a subset of ET cells with high 5-HT2A responds by excitation).