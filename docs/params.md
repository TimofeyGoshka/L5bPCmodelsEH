# params.md

Every parameter and target used by the model, with its source. AI summaries are never a source.

**Status:** `from paper` (value taken directly from a cited source) · `estimated` (derived from cited data; say how) · `guess` (no source; replace or justify before use in a result) · `open` (decision made, value not yet found)
**Confidence:** high / medium / low, judged for use in *our* model (species, cell type, agonist match), not for the paper itself.

## A. Parameters with values

| ID | Parameter | Value | Unit | Status | Source (paper, figure/table) | Setup (species, cell type, agonist, dose) | Compartment | Confidence | Used for |
|---|---|---|---|---|---|---|---|---|---|
| P01 | Somatic depolarization after 5-HT2A agonist | 3.9 to 4.3 | mV | from paper | Stephens 2018, fig TBD | mouse mPFC callosal projection neurons (IT-type, not ET); agonist and dose TBD | soma | medium | Calibration target for the size of the receptor effect |
| P02 | Distal apical stimulation site, BAC firing | ~620 | µm from soma | from paper | Hay 2011, fig TBD | rat L5b model | apical dendrite | high | BAC protocol; validation |
| P03 | BAC coincidence window | ~5 | ms (somatic pulse to dendritic input) | from paper | Hay 2011, fig TBD | rat L5b model | soma and distal apical | high | BAC protocol; validation |
| P04 | 5-HT2A receptor staining profile | ordinal: apical trunk (peak) > distal apical branches (moderate) > soma and basal (weak) > spines and axons (not detected; to be checked) | none | from paper (qualitative) | Jakab & Goldman-Rakic 1998, pp. 736-737, figs 1 and 3 | primate cortex, layer 3 and 5 pyramidal cells; immunostaining | all | medium | Candidate compartment weights; conflicts with functional work pointing to the tuft |

## B. Parameters needed 

| ID | Parameter | Needed from | Status |
|---|---|---|---|
| P05 | Activation factor for receptor effects (0 = baseline, 1 = full) | model definition; calibrate to P01 | open |
| P06 | Scale factor on M-current (Im) conductance under 5-HT2A | Stephens; further papers | open |
| P07 | NSCC maximal conductance | Stephens; further papers | open |
| P08 | NSCC reversal potential | further papers | open |
| P09 | NSCC calcium dependence (which Ca pool, affinity) | Stephens; Hay mod files | open |
| P10 | Compartment weights for receptor effects (trunk, tuft, obliques, soma and basal, axon) | Jakab; Aghajanian & Marek; later distal-receptor work | open |
| P11 | Presynaptic scale factor on thalamic release or weight | Barre 2016; Aghajanian & Marek; Lambe & Aghajanian 2001 | open |
| P12 | Loss of 5-HT-evoked EPSC frequency when the apical tuft is cut off | 23.3 ± 3.2 (intact) to 4.7 ± 2.6 (tuft cut); about 80% reduction; n = 8 neighbouring pairs, P < 0.001 | Hz (EPSC frequency); % | from paper | Liu & Aghajanian 2008, fig 1C | adult male rat mPFC layer V pyramidal cells; 400 µm slices, 32 °C; voltage clamp near rest (about -75 ± 5 mV); bath-applied 5-HT, near-maximal (concentration not given in the text read); tuft cut near the trunk bifurcation | distal apical tuft (vs trunk, obliques, basal) | medium: same species as Hay, but measures spontaneous EPSC frequency (synaptic drive), not an intrinsic effect; 80% is an upper bound on a receptor weighting because the cut also removes tuft synapses; cells not labelled ET | Candidate distal-tuft weighting variant for P10; reference for a separate synaptic component of the 5-HT2A effect |

## C. Validation targets (not parameters)

| ID | Target | Value | Source | Status |
|---|---|---|---|---|
| V01 | Step current response of the unmodified Hay cell | 27 spikes at 0.793 nA | original Hay demo files; reproduced in `tests/test_hay_protocols.py` | from demo (not the paper) |
| V02 | Activation factor 0 reproduces V01 exactly | exact match | model definition | by construction |
| V03 | Somatic depolarization at activation factor 1 | see P01 | see P01 | open |
