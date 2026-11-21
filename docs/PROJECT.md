# PROJECT.md

> Entry point for humans and AI assistants. Paste or upload this file at the start of every AI session. At the end of a session, update the **Status** and **Standing decisions** sections, and add any new decision to `docs/DECISIONS.md`.

## 1. Goal

Model a cortical column in **NEURON**, centred on the layer 5 extratelencephalic (L5 ET) pyramidal neuron, plus a thalamic component, in order to test the hypothesis described in `docs/literature/Hypercontextualisation_NBR_submit.docx.txt` (apical hypercontextualisation under 5-HT2A agonism).

**End product:** Paper
**Time available per week:** 3 hours

## 2. Hypothesis (as stated in the source paper, not yet scoped)

The paper proposes that 5-HT2A agonism:

1. amplifies apical-dendrite responses in a subset of extratelencephalic (ET) layer 5 cells, and
2. boosts presynaptic glutamate release from thalamocortical afferents onto those apical dendrites,

together sustaining a cortex → thalamus → apical-tuft loop with more bursting and broader broadcast of cortical information.

Open points the paper itself leaves unresolved: the location of the postsynaptic effect (tuft, integration zone, oblique dendrites, intracellular receptors), the role of interneurons, and layers 2/3 and 6.

**Scientific claims, model variants and acceptance criteria are deliberately NOT defined yet.** They are fixed in Phase 2, after the literature review.

## 3. Principles

- **The repo is the memory.** AI chats are disposable; decisions and plans live in files.
- **Spec before code.** Every coding task has a task card (Appendix A) with an acceptance test.
- **Realism budget.** A new biological detail is added only if a specific experiment needs it. Everything else goes to `docs/BACKLOG.md`.
- **Every claim and parameter traces to a source.** Params live in `docs/params.md` and carry a status: `from paper`, `estimated`, or `guess` (see Appendix B). AI summaries are never a source on their own.
- **Truth comes from tests and sources, not model agreement.** Two AIs agreeing is not evidence.
- **Small steps, committed often.** One task per branch/chat; run sanity tests after every change.
- **Simulator:** NEURON throughout (decision logged below).

## 4. Phases

### Phase 0: Reset and framework _(done)_
- [x] Create repo structure, requirements.txt, .gitignore
- [x] Compile NEURON mechanisms (nrnivmodl in thirdparty/hay2011/mod)
- [x] Review existing code (notes in legacy/README.md)
- [x] Freeze feature additions; ideas go to docs/BACKLOG.md
- [x] Write docs/DECISIONS.md
- [x] Hay wrapper (src/cells/hay_wrapper.py) and sanity test
- [x] Reproduce original demos in Python (src/protocols/hay_protocols.py);
      step count at 0.793 nA matches the original GUI demo exactly (27)
- [x] Fresh-clone test: clone the repo into a new folder, compile the
      mechanisms, run both tests

**Exit when:** a clean checkout runs the baseline L5 cell and reproduces a known behaviour, and this file is up to date.

### Phase 1: Literature research _(timebox: 2026-10-16 to 2026-12-13; extended from 2026-11-08, see `docs/DECISIONS.md`)_
Organized by questions. No conclusions drawn yet.

1. **L5 cell models:** What does the Hay et al. model reproduce about apical-basal coupling and burst firing, and where does it fall short? How do ET cells differ from other L5 types? Are there better-suited models?
2. **5-HT2A effects on L5 cells:** Which cell types, compartments, magnitudes, currents/receptors? Extract numbers into the params table with source and confidence.
3. **Thalamic side:** Which populations are relevant (higher-order, intralaminar)? What models exist for thalamic relay cells? What is known about their synapses onto layer 1 and about presynaptic 5-HT2A effects?
4. **Architecture of the network:** Which neurons sit between L5 ET cells and the thalamic populations? How do we simulate the flow of information between these populations, and how do we simulate interneurons correctly?
5. **Connections:** How should the neurons be connected to each other? Include synaptic conductance values (in µS), checked against the literature.
6. **Existing computational work:** What has already been modelled on apical drive and thalamocortical loops? What can be reused rather than built?
7. **Driving the network:** What type of input should be used?
8. **Scale:** Given in-degrees from questions 3-5 and the input model from question 7, how many simulated cells does each level of the ladder need?

**Outputs:** a note per paper in `docs/literature/`, a params table (`docs/params.md`) with sources and confidence, a gap list, and a one-page answer to *"what can this model test that isn't already known?"*

**Exit when:** that one-page answer can be stated in your own words.

### Phase 2: Scientific scoping _(timebox: ~1 week, adjust)_
- [ ] Define the exact question and predictions
- [ ] Define model variants (e.g. candidate sites of the postsynaptic effect, proximal vs distal 5-HT2A weighting)
- [ ] Define observables and acceptance criteria
- [ ] Define the staged ladder of levels (single cell → cell + thalamic loop → column) and the test for each
- [ ] Set the realism budget
- [ ] Cross-critique by two AIs; review with a domain expert if possible

**Exit when:** the scope document is written and reviewed.

### Phase 3: Staged implementation in NEURON
Levels and tests are defined in Phase 2. Do not move up a level until the current one meets its criteria.

### Phase 4: Experiments and analysis
Run configured experiments, record in `docs/EXPERIMENTS.md`, compare against predictions, including failed predictions.

### Phase 5: Review and write-up
Decide whether to iterate, extend, or write up.

## 5. Working with AI

| Use | Suggested tool (swap if it works poorly) |
|---|---|
| Planning, architecture, code, code review | Claude |
| Digesting long papers / many files at once | Gemini |
| Cross-review | Each critiques the other's plan or diff; write results to `docs/REVIEW.md` |

**Free-tier habits:** short chats, one task each; upload files rather than long pastes; never rely on chat history.

## 6. Weekly review (15 min)
- What moved? What is blocked?
- Was anything added without an experiment that needs it? (move it to the backlog)
- Is the current phase's exit criterion closer?
- Have both AIs critique this file's Status section.

## 7. Repo structure

```
L5bPCmodelsEH/
├── .gitignore
├── requirements.txt
├── .venv/                   # virtual environment
├── docs/
│   ├── BACKLOG.md
│   ├── DECISIONS.md
│   ├── LEGACY_README.md
│   ├── PROJECT.md
│   ├── README.md
│   ├── SOURCE.md
│   ├── params.md            # params table (to be created)
│   └── literature/          # one note per paper, plus the source paper
│       └── jakab_1998_summary.md
├── thirdparty/hay2011/      # original Hay model, unmodified
├── legacy/                  # old scripts, reference only
│   ├── hay.py
│   ├── hayneuron.py
│   ├── network.py
│   ├── Synapse_test.py
│   └── tools.py
├── src/
│   ├── tools.py             # planned, from legacy/tools.py (decision 2026-10-10)
│   ├── cells/
│   │   └── hay_wrapper.py
│   └── protocols/
│       └── hay_protocols.py
└── tests/
    ├── test_baseline.py
    └── test_hay_protocols.py
```

Every run saves its config, random seed and git commit hash with its results.

## 8. Status _(update at the end of each session)_

- **Current phase:** 1 (Literature research)
- **Last updated:** 2026-11-21
- **Timebox for Phase 1:** until 2026-12-13 (extended from 2026-11-08)
- **Phase 1 progress** (numbering follows section 4; details in `docs/literature/`):
  1. L5 cell models: done. Hay et al. 2011 reviewed, alternatives reviewed, Hay retained.
  2. 5-HT2A effects on L5 cells: in progress. Read: Jakab & Goldman-Rakic 1998 (receptor distribution, qualitative) and Stephens et al. 2018 (mechanisms). `docs/params.md` started with first rows; most values still open. Priority reading is listed in the one-pager (Shao 2025, Aghajanian & Marek 1997, Liu & Aghajanian 2008, systematic review of psychedelic electrophysiology).
  3. Thalamic side: not started. First paper: Barre et al. 2016.
  4. Architecture of the network: not started
  5. Connections: not started
  6. Existing computational work: not started
  7. Driving the network: not started
  8. Scale: not started
- **One-pager:** v1 is a decision map with seven components. Component 1 (L5 ET cell with its 5-HT2A effect) has its decisions drafted. Components 2 to 7 have reading but no decisions yet. Hypothesis, limitations and predictions sections are stubs.
- **Findings from the Hay mechanism check (2026-11-18):** the wrapper loads `L5PCbiophys3`. Im exists only in the apical dendrite and is nearly closed below about -50 mV, so scaling it alone cannot reproduce a resting depolarization. The mod set has no NMDA or AMPA synapse (only the current-based `epsp`) and no NSCC mechanism.
- **Blocked / open questions:**
  - How to simulate the 5-HT2A effect on the cell: which of Stephens' effectors to include, given the Im finding above. May require our own `.mod` files (NMDA synapse, possibly NSCC or a Kv7-like channel), compiled alongside Hay's without modifying `thirdparty/hay2011/`.
  - Spatial weighting profile of the effect: proximal trunk staining (Jakab & Goldman-Rakic 1998) vs distal tuft (Aghajanian & Marek; Liu & Aghajanian; later work on distal receptors). Proposed handling: document both profiles with sources in Phase 1, treat them as model variants in Phase 2.
- **Next concrete task:** Read the P1 papers (Shao 2025; Aghajanian & Marek 1997; Liu & Aghajanian 2008; the systematic review), entering values in `docs/params.md` with figure or table references. Then write the decisions for component 2 (thalamic cells), starting from Barre et al. 2016.
- **Housekeeping:**
  - Re-check the spine and presynaptic claims in the Jakab note against the paper.
  - Clean the Hay note (stray "[cite: 1]", unverified list of studies that adapt the Hay template, and the 27-spike number, which comes from the demo rather than the paper).
  - Trace where "Barkai et al. 2022" came from; it was not found in searches or in the source paper. Remove it if untraceable.

## 9. Standing decisions _(current only; history and reasoning in `docs/DECISIONS.md`)_

- **Simulator:** NEURON throughout.
- **Baseline cell:** Hay et al. (2011), kept unmodified in `thirdparty/hay2011/`; all changes go in our wrapper in `src/`. 5-HT2A effects are implemented as parameter modifications in the wrapper during implementation (Phase 3).
- **Order of work:** literature review (Phase 1) before scientific scoping and acceptance criteria (Phase 2).
- **Environment:** Python 3.12.7; numpy 2.5.1 and matplotlib 3.11.1 pinned in `requirements.txt`. NEURON 9.0.1 comes from the Windows installer (`C:\nrn`), not pinned; recompile mechanisms after any NEURON change.
- **Mechanisms** load once per process; run `BAC_firing.hoc` directly, not from the mosinit panel.
- **Integration:** protocols use CVode like the original hoc scripts; revisit fixed step for the network phase.
- **Research plan:** includes connectivity between neurons and L5-to-thalamus connections (questions 4 and 5).
- **Phase 1 timebox:** ends 2026-12-13.
- **Conventions:** ISO dates; params table in `docs/params.md`.

---

## Appendix A: Task card template

Copy into a new file or the top of a chat, one card per task.

```
Task:
Phase / level:
Goal (one sentence):
Inputs (files, params, papers):
Out of scope (what NOT to add):
Acceptance test (how we know it's done):
Params touched and their source/status:
Branch:
Notes / result:
```

## Appendix B: Glossary and conventions

**Param status labels** (used in `docs/params.md`)

| Status | Meaning |
|---|---|
| `from paper` | Value taken directly from a cited source |
| `estimated` | Derived or extrapolated from cited data; say how |
| `guess` | No source; must be replaced or justified before use in a result |

**Terms**

| Term | Meaning |
|---|---|
| 5-HT2A | Serotonin 2A receptor, the target of the hypothesis |
| ET | Extratelencephalic layer 5 pyramidal cell type |
| Hay 2011 | Hay et al. (2011) L5b pyramidal cell model, the baseline cell here |
| Apical tuft | Distal apical dendritic branches in layer 1 |
| Hypercontextualisation | The source paper's term for enhanced apical (contextual) drive under 5-HT2A agonism |
| $\bar{g}_{NSCC}$ | Maximal conductance of the non-selective cation current |
| $\bar{g}_{Im}$ | Maximal conductance of the M-type potassium current |
| Realism budget | Rule that biological detail is added only when an experiment needs it |