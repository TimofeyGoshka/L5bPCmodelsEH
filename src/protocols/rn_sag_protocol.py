"""
Input resistance (RN), resting potential and sag for the Hay cell, measured
the way Avesar & Gulledge 2012 / Stephens et al. 2014 measured mouse mPFC
corticopontine (CPn, ET-type) neurons, so decision 1.2 can be closed.

Suggested location: src/protocols/rn_sag_protocol.py
Run from anywhere:  python src/protocols/rn_sag_protocol.py   (or python -m src.protocols.rn_sag_protocol from the repo root)
Self-test (no Hay needed, passive cell):  python -m src.protocols.rn_sag_protocol --selftest

make_cell() uses src.cells.hay_wrapper.HayNeuron (fixed step, like the wrapper).

Definitions (from the Methods of the two papers):
  * RN   = slope of the linear part of the steady-state V-I relation from
           somatic current steps of about -50 to +50 pA.
  * Sag  = current step sized to give a 20 mV PEAK hyperpolarization relative
           to rest; sag % = rebound from that peak to steady state, as a
           percent of the peak hyperpolarization. (The papers' wording is
           "relative rebound (percent) from peak ... at steady-state"; the
           denominator is our reading. Step length is not given; we use 1000 ms.)
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

import functools
import numpy as np

print = functools.partial(print, flush=True)  # show progress immediately

# make `src` importable however the script is launched (repo root = parents[2])
REPO_ROOT = Path(__file__).resolve().parents[2]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

# ----------------------------------------------------------------------------
# Protocol settings
# ----------------------------------------------------------------------------
SETTLE_MS = 1000.0       # run before any current step so Ih etc. settle
STEP_MS = 1000.0         # current step duration
TAIL_MS = 20.0           # recording after the step (not analysed)
USE_CVODE = False        # set by --cvode
SS_WINDOW_MS = 100.0     # steady state = mean V over last 100 ms of step
RN_CURRENTS_NA = np.arange(-0.050, 0.0501, 0.005)   # -50..+50 pA, 5 pA steps
SAG_TARGET_MV = 20.0     # peak hyperpolarization relative to rest
SAG_TOL_MV = 0.25
V_INIT = -80.0           # Hay et al. 2011 default; change if the wrapper differs
REC_DT = 0.1             # ms, recording interval (multiple of DT)
DT = 0.025               # ms, fixed step, same as hay_wrapper.run_soma_current_step

# ----------------------------------------------------------------------------
# Reference values (mean, SEM, n). SD is DERIVED here as SEM*sqrt(n).
# ----------------------------------------------------------------------------
REFERENCE = {
    "Avesar&Gulledge2012 CPn": {"n": 17, "rmp": (-76, 1), "rn": (78, 4), "sag": (16, 1)},
    "Stephens2014 CPn":        {"n": 9,  "rmp": (-78, 1), "rn": (77, 7), "sag": (13, 1)},
}


# ----------------------------------------------------------------------------
# EDIT THIS: return the section to record from / inject into (the soma)
# ----------------------------------------------------------------------------
_NEURON = None


def make_cell(morphology="cell1.asc"):
    """Hay L5b cell from the project wrapper; returns the soma section."""
    from src.cells.hay_wrapper import HayNeuron
    global _NEURON
    _NEURON = HayNeuron(morphology)   # keep the cell alive: if it is garbage-collected,
    return _NEURON.cell.soma[0]       # NEURON deletes its sections


def make_passive_cell():
    """Selftest cell: passive single compartment with known RN."""
    from neuron import h
    soma = h.Section(name="selftest_soma")
    soma.L = soma.diam = 20.0           # um
    soma.cm = 1.0
    soma.insert("pas")
    soma.g_pas = 1.0 / 20000.0          # S/cm2 -> Rm = 20 kOhm.cm2
    soma.e_pas = -75.0
    return soma


# ----------------------------------------------------------------------------
# NEURON side
# ----------------------------------------------------------------------------
def run_step(soma, amp_nA):
    """One current-clamp trial. Returns (t_ms, v_mV, t_on_ms, t_off_ms)."""
    from neuron import h
    h.load_file("stdrun.hoc")
    stim = h.IClamp(soma(0.5))
    stim.delay = SETTLE_MS
    stim.dur = STEP_MS
    stim.amp = amp_nA                    # nA
    t, v = h.Vector(), h.Vector()
    t.record(h._ref_t, REC_DT)
    v.record(soma(0.5)._ref_v, REC_DT)
    if USE_CVODE:
        h.CVode().active(1)
        h.CVode().atol(1e-4)
    else:
        h.CVode().active(0)
        h.dt = DT
    h.v_init = V_INIT
    h.tstop = SETTLE_MS + STEP_MS + TAIL_MS
    t0 = time.time()
    h.finitialize(V_INIT)
    h.continuerun(h.tstop)
    print(f"    (trial {amp_nA*1000:+.1f} pA took {time.time()-t0:.1f} s)")
    out = np.array(t), np.array(v), SETTLE_MS, SETTLE_MS + STEP_MS
    del stim
    return out


# ----------------------------------------------------------------------------
# Analysis (pure numpy; no NEURON needed)
# ----------------------------------------------------------------------------
def window_mean(t, v, t0, t1):
    m = (t >= t0) & (t < t1)
    return float(np.mean(v[m]))


def rest_and_steady(t, v, t_on, t_off):
    """Baseline (last 100 ms before step) and steady state (last 100 ms of step)."""
    base = window_mean(t, v, t_on - SS_WINDOW_MS, t_on)
    ss = window_mean(t, v, t_off - SS_WINDOW_MS, t_off)
    return base, ss


def fit_rn(currents_nA, v_ss_mV):
    """RN in MOhm (mV/nA). Returns (slope, intercept, r2)."""
    x, y = np.asarray(currents_nA), np.asarray(v_ss_mV)
    slope, icpt = np.polyfit(x, y, 1)
    pred = slope * x + icpt
    r2 = 1 - np.sum((y - pred) ** 2) / np.sum((y - y.mean()) ** 2)
    return float(slope), float(icpt), float(r2)


def sag_percent(t, v, t_on, t_off):
    """Peak hyperpolarization, steady-state, and sag % = rebound / peak amplitude."""
    base, ss = rest_and_steady(t, v, t_on, t_off)
    m = (t >= t_on) & (t < t_off)
    v_peak = float(np.min(v[m]))
    peak_amp = base - v_peak                 # positive mV
    ss_amp = base - ss
    sag = 100.0 * (peak_amp - ss_amp) / peak_amp if peak_amp > 0 else float("nan")
    return dict(base=base, v_peak=v_peak, v_ss=ss, peak_amp=peak_amp, sag_pct=sag)


def find_sag_current(peak_amp_fn, lo=-0.3, hi=-0.001, target=SAG_TARGET_MV,
                     tol=SAG_TOL_MV, max_iter=25, max_expand=5):
    """Bisect on current (nA, negative) until peak hyperpolarization == target.
    peak_amp_fn(i_nA) -> peak amplitude in mV (positive, grows as i gets more negative).
    If lo is not hyperpolarizing enough, lo is extended by x1.5 up to max_expand times."""
    a_lo, a_hi = peak_amp_fn(lo), peak_amp_fn(hi)
    for _ in range(max_expand):
        if a_lo >= target:
            break
        lo *= 1.5
        a_lo = peak_amp_fn(lo)
    if not (a_hi < target <= a_lo):
        raise RuntimeError(f"Target {target} mV not bracketed: "
                           f"{a_hi:.2f} mV at {hi} nA, {a_lo:.2f} mV at {lo} nA")
    for _ in range(max_iter):
        mid = 0.5 * (lo + hi)
        a = peak_amp_fn(mid)
        if abs(a - target) <= tol:
            return mid, a
        if a > target:       # too hyperpolarized -> less negative current
            lo = mid
        else:
            hi = mid
    return mid, a


def compare(rmp, rn, sag):
    rows = []
    for name, ref in REFERENCE.items():
        row = {"source": name}
        for key, val in (("rmp", rmp), ("rn", rn), ("sag", sag)):
            mean, sem = ref[key]
            sd = sem * np.sqrt(ref["n"])        # derived, not reported
            row[key] = dict(model=round(val, 1), ref_mean=mean,
                            ref_sd_derived=round(float(sd), 1),
                            z=round((val - mean) / sd, 2))
        rows.append(row)
    return rows


# ----------------------------------------------------------------------------
# Driver
# ----------------------------------------------------------------------------
def git_hash():
    try:
        return subprocess.check_output(["git", "rev-parse", "HEAD"],
                                       stderr=subprocess.DEVNULL).decode().strip()
    except Exception:
        return "unknown"


def measure(soma):
    from neuron import h
    # 1. RN from V-I
    ss, base_list = [], []
    for i in RN_CURRENTS_NA:
        t, v, t_on, t_off = run_step(soma, float(i))
        base, v_ss = rest_and_steady(t, v, t_on, t_off)
        ss.append(v_ss)
        base_list.append(base)
        print(f"  RN step {i*1000:+6.1f} pA  Vss = {v_ss:8.3f} mV")
    slope, icpt, r2 = fit_rn(RN_CURRENTS_NA, ss)
    rmp = float(np.mean(base_list))

    # 2. sag at 20 mV peak hyperpolarization
    cache = {}

    def peak_amp(i):
        t, v, t_on, t_off = run_step(soma, i)
        cache[i] = sag_percent(t, v, t_on, t_off)
        return cache[i]["peak_amp"]

    i_sag, a = find_sag_current(peak_amp)
    sag = cache[i_sag]
    print(f"  Sag step {i_sag*1000:.1f} pA -> peak {a:.2f} mV below rest, "
          f"sag {sag['sag_pct']:.1f}%")

    return dict(rmp_mV=rmp, rn_MOhm=slope, rn_fit_r2=r2, rn_intercept_mV=icpt,
                sag_current_nA=i_sag, sag=sag, celsius=float(h.celsius))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--morphology", default="cell1.asc",
                    help="file in thirdparty/hay2011/morphologies (default cell1.asc)")
    ap.add_argument("--out", default=None,
                    help="output path without extension (default results/rn_sag_<morphology>)")
    ap.add_argument("--cvode", action="store_true",
                    help="variable time step (much faster; cell stays subthreshold)")
    ap.add_argument("--rn-step-pA", type=float, default=5.0,
                    help="spacing of the RN current steps (default 5 pA)")
    ap.add_argument("--check", action="store_true",
                    help="run one -50 pA trial fixed-step and CVode and compare, then exit")
    ap.add_argument("--celsius", type=float, default=None,
                    help="override h.celsius (default: leave whatever Hay/wrapper set)")
    args = ap.parse_args()

    print(f"loading Hay model ({args.morphology}) ..." if not args.selftest else "building passive cell ...")
    global USE_CVODE, RN_CURRENTS_NA
    USE_CVODE = args.cvode
    RN_CURRENTS_NA = np.arange(-0.050, 0.05001, args.rn_step_pA / 1000.0)
    soma = make_passive_cell() if args.selftest else make_cell(args.morphology)
    print("model loaded; starting protocol (first trial may take a while)")
    from neuron import h
    if args.celsius is not None:
        h.celsius = args.celsius
    print(f"h.celsius = {h.celsius}")
    if not args.selftest and h.celsius < 30:
        print("WARNING: h.celsius is low (NEURON default is 6.3). Hay's channel kinetics "
              "are temperature dependent; check thirdparty/hay2011 for 'celsius' and "
              "compare with the papers (35-36 C). Rerun with --celsius if needed.")
    if args.check:
        out = {}
        for flag in (False, True):
            USE_CVODE = flag
            t0 = time.time()
            t, v, t_on, t_off = run_step(soma, -0.050)
            out[flag] = (rest_and_steady(t, v, t_on, t_off), time.time() - t0)
        (b0, s0), t_fix = out[False]
        (b1, s1), t_cv = out[True]
        print(f"fixed step: rest {b0:.3f}, Vss {s0:.3f} mV, {t_fix:.1f} s")
        print(f"CVode     : rest {b1:.3f}, Vss {s1:.3f} mV, {t_cv:.1f} s")
        print(f"difference: rest {b1-b0:+.3f} mV, Vss {s1-s0:+.3f} mV (want < ~0.1 mV)")
        return
    res = measure(soma)

    if args.selftest:
        area_cm2 = np.pi * (20e-4) ** 2          # sphere-like cylinder approx used by NEURON: pi*L*diam
        rn_expected = 1.0 / ((1.0 / 20000.0) * area_cm2) / 1e6   # Ohm -> MOhm
        print(f"\nSELFTEST: RN measured {res['rn_MOhm']:.1f} MOhm, expected ~{rn_expected:.1f}; "
              f"sag {res['sag']['sag_pct']:.2f}% (expected ~0)")
        return

    comp = compare(res["rmp_mV"], res["rn_MOhm"], res["sag"]["sag_pct"])
    print("\nModel vs CPn reference (z = (model - ref mean) / derived SD):")
    for row in comp:
        print(f"  {row['source']}")
        for k in ("rmp", "rn", "sag"):
            r = row[k]
            print(f"    {k:>3}: model {r['model']:7.1f}  ref {r['ref_mean']:6.1f} "
                  f"(SD~{r['ref_sd_derived']:.1f})  z = {r['z']:+.2f}")

    out = Path(args.out) if args.out else REPO_ROOT / "results" / f"rn_sag_{Path(args.morphology).stem}"
    out.parent.mkdir(parents=True, exist_ok=True)
    record = dict(timestamp=time.strftime("%Y-%m-%dT%H:%M:%S"), git_commit=git_hash(),
                  morphology=args.morphology,
                  random_seed=None,   # protocol is deterministic
                  settings=dict(settle_ms=SETTLE_MS, step_ms=STEP_MS, v_init=V_INIT,
                                rn_currents_nA=[float(x) for x in RN_CURRENTS_NA],
                                sag_target_mV=SAG_TARGET_MV),
                  results=res, comparison=comp)
    path = out.with_suffix(".json")
    path.write_text(json.dumps(record, indent=2))
    print(f"\nSaved {path}")


if __name__ == "__main__":
    sys.exit(main())