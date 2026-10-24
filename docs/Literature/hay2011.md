# Hay et al: Models of neocortical layer 5b pyramidal cells
Question group: 1 (L5 cell models)
Why I read it: Establishes our baseline single-cell L5b model, its morphological compartments, and how it handles active dendritic integration (BAC firing).

## Key findings (own words, 3-5 lines)
- Successfully bridges perisomatic firing constraints with distal dendritic active properties using an evolutionary optimization algorithm.
- Demonstrates BAC firing: coincidence of backpropagating somatic spikes and distal dendritic input triggers a regenerative dendritic calcium spike and somatic bursting.
- Highlights that models constrained by only one domain fail to capture full physiological behavior.
- De Facto Standard in Literature: Nearly every major study investigating active dendrites, impedance, or neuromodulation in L5 Pyramidal Tract (PT) / Extratelencephalic (ET) neurons over the past decade directly inherits or adapts the L5PCbiophys2.hoc template from Hay et al. (2011). Examples include research by Shai et al. (2015), Zylbertal et al. (2017), Kelley et al. (2021), and Barlow et al. (2024).

## Numbers I may use (value, unit, where in the paper)
- Distal apical stimulation site for BAC firing: ~620 µm from the soma.
- Timing window for BAC coincidence: ~5 ms delay between somatic pulse and dendritic input.
- Step-current baseline validation: 0.793 nA step giving 27 spikes (matching our reproduction script).

## Limitations / what it does not show
- **Built on generic thick-tufted L5b data:** It does not explicitly differentiate between extratelencephalic (ET) and intratelencephalic (IT) L5 projection subtypes, whereas our hypothesis specifically focuses on subcortically-projecting ET neurons[cite: 1].
- **No receptor or neuromodulatory mechanisms:** The model is purely biophysical and electrical; it contains zero built-in serotonin or 5-HT2A receptor conductance dynamics out-of-the-box.

## What this changes for our model (or "nothing")
Nothing for the baseline code validation, but it provides the exact biophysical compartments and channel distributions (calcium hot zones) that we must modify in our wrapper to simulate 5-HT2A apical hypercontextualisation.

## Open questions it raises
How should we map 5-HT2A receptor agonism onto Hay's spatial conductance tables (e.g., scaling distal calcium channels or modifying dendritic kinetics) to test our hypothesis without breaking baseline validation?
