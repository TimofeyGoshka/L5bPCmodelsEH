# Schmitz et al. 2025: Psychedelic compounds directly excite 5-HT2A layer V medial prefrontal cortex neurons through 5-HT2A Gq activation
Question group: 2
Why I read it: it tests psilocin and 25CN-NBOH on identified 5-HT2A-expressing layer 5 cells, which is the closest match to our assumed "subset of cells with high 5-HT2A".

## Key findings (own words, 3-5 lines)
- In unselected layer 5 pyramidal cells (PrL/ACC mPFC slices), psilocin (10 µM) has mixed effects: more firing in 10 of 19 cells, less in 5, no change in 4 (Fig. 1H-I).
- In 5-HT2A-reporter cells, psilocin (10 µM) and 25CN-NBOH (200 nM) both take firing to about 200% of baseline, with firing held at a stable 1-6 Hz by consta nt current, and both lower rheobase and threshold (Fig. 2, Fig. 3).
- The excitation depends on 5-HT2A (M100907 prevents it) and on Gq (FR900359 in the bath prevents it), not on 5-HT2C (Fig. 4-6).
- Spontaneous and miniature EPSCs and sIPSCs do not change (Fig. 2I-M, 3H-L, Supplement), so the authors read the effect as direct and postsynaptic, with 2A-positive cells then possibly driving nearby cells through recurrent activity.

## Numbers I may use (value, unit, where in the paper)
| Quantity | Value | Where |
|---|---|---|
| Unselected L5 cells, psilocin 10 µM | up (>120%): 10 cells / 6 mice; down (<80%): 5 / 4; no change: 4 / 4 (n=19) | Fig. 1H-I |
| 2A-positive cells, psilocin 10 µM | firing about 200% of baseline (n=13 cells / 10 mice) | Fig. 2D-E |
| 2A-positive cells, 25CN-NBOH 200 nM | firing about 200% (n=8 cells / 4 mice) | Fig. 3C-D |
| Evoked spikes (400 ms steps at 20, 60, 100 pA), psilocin | increased at all three (n=10-25) | Fig. 2F |
| Threshold and rheobase, psilocin | both decreased (n=25 cells / 12 mice); sizes only in figure | Fig. 2G-H |
| Threshold and rheobase, 25CN-NBOH | both decreased (n=11); evoked spikes unchanged | Fig. 3E-G |
| Synaptic currents | psilocin 10 µM (n=12 sEPSC) and 25CN-NBOH 200 nM (n=7): no change in sEPSC, mEPSC or sIPSC | Fig. 2I-M, 3H-L, Fig. S2-S3 |
| Antagonist alone (M100907 200 nM) | firing to about 40% and about 35% of baseline; then psilocin / NBOH have no effect | Fig. 4 |
| 5-HT2C antagonist RS102221 (5 µM) | firing alone to about 30-35%; psilocin and NBOH still about 200% | Fig. 5 |
| Gq inhibitor FR900359 (1 µM) | in bath: firing to about 40%, no further increase; in pipette: psilocin lowered raw firing (n=9), NBOH no change | Fig. 6 |
| Gq potency at mouse 5-HT2A | EC50 psilocin 7 nM; 25CN-NBOH 46 nM | Fig. 3A |
| Conditions | mice >P60; slices at room temperature; focal y-tube application; held current <120 pA for stable firing | Methods |
| fMRI, psilocin 2 mg/kg s.c. | increased signal in PrL and ACC, not IL | Fig. 1B-C |

## Limitations / what it does not show
- Room temperature, one preparation, and a high psilocin concentration (10 µM). The 25CN-NBOH concentration (200 nM) is closer to in vivo levels.
- 2A-positive cells are identified by morphology and reporter; whether they are ET- or IT-type is not determined.
- No ion channel, no compartment, and no mV value are reported in the text.
- "Direct" rests on unchanged spontaneous and miniature currents. Evoked thalamocortical release is not tested, so Mechanism 2 is neither supported nor excluded here.
- The antagonist and the Gq inhibitor each cut baseline firing to 30-40% on their own, so the "blocked" effects are tested on a depressed baseline. The intracellular Gq result (psilocin lowered raw firing) is less clean than the text suggests.
- The text says 25CN-NBOH has higher potency than psilocin, but the EC50 values given (46 vs 7 nM) point the other way. Analysis was not blinded.
- 25CN-NBOH did not increase evoked spikes at 20-100 pA steps even though it lowered rheobase and threshold.

## What this changes for our model (or "nothing")
- Supports an intrinsic, Gq-dependent increase in excitability in 2A-positive layer 5 cells under constant drive (1.4), which justifies an intrinsic effect in the cell model.
- Gives a target for 1.5 that is not a millivolt value: about 2x firing at 1-6 Hz held firing, with lower rheobase and threshold.
- The responder fraction depends on 2A expression (all 2A-positive vs 10 of 19 unselected), so it should be a parameter.
- It does not identify Im. A Gq-to-M-current route is plausible from general knowledge but is not tested here and needs its own source.
- No change in spontaneous EPSCs weakens the case for a presynaptic effect at these concentrations (Mechanism 2), though it does not test evoked release.

## Open questions it raises
- Are the 2A-positive cells ET-type? (Shao et al. 2025 finds the excited cells are PT, but that is a different preparation.)
- Which channel carries the effect, and does it fit Im reduction?
- How is it reconciled with Wang et al. (2025), who see suppression through M-current in unselected young-mouse cells, and with Stephens et al. (2014), where CPn cells are inhibited?
- Does the effect survive at 34-36 °C?

## Link to the paper
https://pmc.ncbi.nlm.nih.gov/articles/PMC12501219 (doi 10.1038/s41398-025-03611-0)
