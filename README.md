# physis-worlds

**Open blind physical environments and exact rational anti-cheat audits for embodied agents.**

High benchmark scores mean little if the test environment leaks hidden cues. `physis-worlds` ships five lightweight, zero-proprietary environments along with exact rational (`Fraction`) checks that catch environment shortcuts before an experiment runs. Every world exposes only unlabeled, symmetry-permutable sensory and motor ports, with no hidden clocks, global coordinates, hard-wired indices, or unlogged resource leaks.

> Contract definitions, environment matrices, Lean 4 anchors, and extended checks live in [REFERENCE.md](REFERENCE.md).

---

## Four Shortcuts That Corrupt Embodied Benchmarks

Simulated worlds often let an agent score well without learning the underlying sensorimotor contingency:

| Hidden Benchmark Leak | How It Inflates Scores | How `physis-worlds` Catches It |
| :--- | :--- | :--- |
| Idle environment flicker | The world ticks or blinks on its own and gives the agent a free clock. | Exact quiescent rest check: zero drive produces `0/1` state and observation drift. |
| Hard-wired motor indices | Action `0` always means "move forward" and rewards lucky initial bias. | Channel permutation bisimulation (`0/1` discrepancy) and an exact $R/K$ blind-newborn orbit chance ceiling. |
| Global GPS and episode resets | Exposing `(x, y)` coordinates or resetting wear erases long-horizon cost. | Unlabeled egocentric port firewall under continuous unbroken lifetime semantics. |
| Unlogged mass clipping | Clamping negative stocks to zero creates or destroys ecological resources. | Exact rational conservation ledger with `0/1` mass residual across harvests, pantry transfers, and regrowth. |

All five included environments are deterministic and free of proprietary assets:
- `DelayedCueForagingWorld`: 3-phase working-memory corridor with exact quiescent rest, wire permutations, and sensory rescaling.
- `ConservedCommonsHabitat`: multi-patch resource habitat with exact proportional rationing and carrying-capacity rest stationarity.
- `CrucibleShidokuWorld` and `EmbodiedTownWorld`: lightweight 4×4 constraint validator and minimal 5×5 2D torus reference grid.
- `ModalEscapeWorld`: clean-room nested modal stack with visual-flux exits, aversive overlay traps, and arbitrary wire permutations.

---

## Quickstart

```bash
pip install "physis-worlds>=0.1.4"
```

```python
from fractions import Fraction
import physis_worlds

# 1. Run the built-in exact rational blind-world audit suite
report = physis_worlds.certify_world_suite_all()
if not (
    report["all_certified"]
    and all(physis_worlds.verify_world_receipt_integrity(r) for r in report["receipts"])
):
    raise RuntimeError("Blind-world audit suite failed")

# 2. Verify channel-permutation & 20x sensory-scale bisimulation on DelayedCueForagingWorld
bisim = physis_worlds.certify_w4_conjugation_bisimulation(
    perm=(3, 1, 0, 2), scale=Fraction(20, 1)
)
# 3. Verify exact mass conservation on a 3-patch commons harvest
habitat = physis_worlds.ConservedCommonsHabitat(n_patches=3)
step = habitat.step_harvest_and_conserve([Fraction(2, 1), Fraction(0, 1), Fraction(1, 1)])
print(bisim["holds"], bisim["summary"]["obs_bisimulation_residual_exact"], step["conservation_residual_exact"])
```

Run the full built-in audit suite from the command line via `physis-worlds self-check`.

---

## What Is Certified and Where the Fixtures Stop

Quiescent rest stationarity, channel-permutation and sensory-scale conjugation bisimulation, the full-orbit $R/K$ blind-newborn chance ceiling, and exact commons mass conservation are checked in exact `Fraction` arithmetic. Each check is backed by zero-`sorry` Lean 4 proofs in `physis`.

Keep the lightweight scope of the Python reference fixtures in mind. `ConservedCommonsHabitat` uses linear-deficit regrowth, which does not collapse to irreversible extinction at zero stock; nonlinear logistic extinction collapse is proved in Lean and implemented in `physis-lab`'s standalone benchmark suite. `CrucibleShidokuWorld` and `EmbodiedTownWorld` are minimal reference grids, not full physics simulators.

Passing these audits certifies that the testbed is free of those specific shortcuts. It does not prove that any particular controller is optimal or make claims beyond the five-tier epistemic firewall documented in [REFERENCE.md](REFERENCE.md).

---

## Inside the PHYSIS Stack and Beyond

Exact conservation books, permutation bisimulations, and one-way observation ports reflect a broader measurement discipline shared by stoichiometric reaction networks in `theia-biophysics`, zero-text organizational audits in `theia-communities`, and causal replay in `physis-lab`. Inside the PHYSIS stack, `physis` certifies the dynamical laws, `physis-worlds` audits the physical environments, and `physis-lab` evaluates adaptation without modifying weights after birth.

- Companion paper: Manuscript `P09` (*Developmental Physics and Embodied Systems*) in [open-library](https://github.com/OperatorPhoenix/open-library)
- Upstream foundation: [physis (`physis-dynamics`)](https://github.com/OperatorPhoenix/physis)
- Downstream and sister repositories: [physis-lab](https://github.com/OperatorPhoenix/physis-lab) · [theia-communities](https://github.com/OperatorPhoenix/theia-communities) · [theia-biophysics](https://github.com/OperatorPhoenix/theia-biophysics)
- Specification and license: [REFERENCE.md](REFERENCE.md) · `MITNC-1.1` (`LicenseRef-MITNC-1.1`; see `LICENSE` and `CITATION.cff`)
