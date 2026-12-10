import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # repo root (file is in src/protocols/)

import time
from neuron import h
from src.cells.hay_wrapper import HayNeuron, run_soma_current_step

n = HayNeuron()
print("segments:", sum(sec.nseg for sec in h.allsec()))
t0 = time.time()
run_soma_current_step(n, 0.0, tstop_ms=100.0)   # 100 ms simulated, fixed dt = 0.025
print(f"100 ms simulated took {time.time() - t0:.1f} s")