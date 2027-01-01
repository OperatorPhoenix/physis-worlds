# physis-worlds: Technical Reference

Agent-ready technical specification for `physis-worlds`, covering package coordinates, CLI commands, Python API signatures, `W1–W10` blind-world contracts, Lean-vs.-Python reference environment scope separation, theorem anchors, epistemic firewall mapping, and extended verification scripts.

---

## 1. Package and Build Coordinates

| Field | Value |
| :--- | :--- |
| GitHub Repository | `https://github.com/OperatorPhoenix/physis-worlds` |
| PyPI Distribution Name | `physis-worlds` |
| Python Import Path | `import physis_worlds` |
| Package Version | `0.1.4` |
| Python Runtime | `>=3.10` (`3.10–3.12+` tested; zero `torch`, zero proprietary assets, zero bare `assert` statements) |
| Python Dependencies | `numpy>=1.24`, `physis-dynamics>=0.1.4,<0.2` |
| Backing Lean 4 Modules | `Physis.Developmental.BlindWorldContract`, `Physis.Developmental.WorldBooksAndMeasures`, `Physis.Developmental.WidthAndHabitatLaws`, `Physis.Developmental.ReasoningParity`, `Physis.Developmental.EmbodiedChartLaws`, `Physis.Discrete.{DemonLoopBreakersAndOverlayFlagger,ModalMenuStackAndVisualReset}` (hosted in [`physis`](https://github.com/OperatorPhoenix/physis), `leanprover/lean4:v4.32.1`, `0 sorry`) |
| License | Software: `MITNC-1.1` (`LicenseRef-MITNC-1.1`); explanatory documentation: `MITNC-1.1` |

### Clean-Environment CLI Commands

```bash
pip install "physis-worlds>=0.1.4"

# Run all 4 exact rational W1/W4/W5/conservation Semantic C14 v3 certificates
# Python 3.10: use -I -B -O -X utf8 (Python 3.11+: add -P for safe-path isolation)
python -I -B -O -X utf8 -m physis_worlds self-check
physis-worlds self-check
```

---

## 2. Public Python API (`src/physis_worlds/`)

| Module | Public Symbols and Behavior |
| :--- | :--- |
| `blind_contract.py` | `verify_w1_quiescent_stationarity`, `verify_w2_port_firewall`, `verify_w4_conjugation_bisimulation`, `verify_w5_newborn_orbit_chance_ceiling` |
| `environments.py` | `DelayedCueForagingWorld`, `ConservedCommonsHabitat`, `CrucibleShidokuWorld`, `EmbodiedTownWorld`, `ModalEscapeWorld` |
| `certificates.py` | `certify_w1_quiescent_stationarity` (`PHYSIS-W01-QUIESCENT-REST`), `certify_w4_conjugation_bisimulation` (`PHYSIS-W04-CONJUGATION`), `certify_w5_newborn_orbit_ceiling` (`PHYSIS-W05-NEWBORN-CEILING`), `certify_commons_conservation` (`PHYSIS-W06-COMMONS-CONSERVATION`), `certify_world_suite_all()` (runs `CrucibleShidokuWorld` and `ModalEscapeWorld` sanity checks plus all `4` SHA-256-sealed Semantic `C14` v3 certificates returned under `"receipts"`), `verify_world_receipt_integrity(receipt)` |
| `__main__.py` | CLI entry point for `python -m physis_worlds self-check` and `physis-worlds` |

---

## 3. Formal `W1–W10` Blind-World Contracts and Environment Scope Matrix

### 3.1 `W1–W10` Invariants (Runtime Certificates vs. Lean 4 Proofs)

| Clause | Invariant | Executable Runtime Verification (`physis-worlds`) | Lean 4 Anchor (`physis`) |
| :---: | :--- | :--- | :--- |
| `W1` | Quiescent rest stationarity | `PHYSIS-W01-QUIESCENT-REST`: exact `Fraction(0)` state and observation drift under zero drive. | `Physis.Developmental.quiescentFixedPoint_iter` |
| `W2` | Unbroken `in_play == 1` port firewall | `verify_w2_port_firewall`: verifies unlabeled port tuple `("sensory_vector", "metabolic_pay", "metabolic_loss")` with zero GPS/heading/reset ports. | `Physis.Developmental.coupledBox_iter_invariant` |
| `W3–W4` | $400\times$ scale and $S_K$ conjugation bisimulation | `PHYSIS-W04-CONJUGATION`: exact `Fraction(0)` observation and payoff discrepancy under arbitrary `actuator_perm` and positive rational `scale`. | `Physis.Developmental.conjugatedWorld_coupled_iter_bisimulation` |
| `W5` | Full-$S_K$ blind-newborn orbit chance ceiling | `PHYSIS-W05-NEWBORN-CEILING`: exact orbit mean equals $R / K$ across all $K!$ permutations. | `Physis.Developmental.blindNewborn_orbit_chance_ceiling` |
| `W6–W10` | Conservation books, light cones, body/name blindness, and one-way glass | `PHYSIS-W06-COMMONS-CONSERVATION`: exact `Fraction(0)` mass conservation residual plus carrying-capacity rest stationarity in `ConservedCommonsHabitat`. | `Physis.Developmental.{logisticPatchStep_rest_stationary,oneWayGlass_run}` and `WorldBooksAndMeasures` |

### 3.2 Five Open Reference Environments (Python Implementation vs. Lean 4 / `physis-lab` Scope)

| Environment Class | What the Python Reference Class Executes | Scope Separation |
| :--- | :--- | :--- |
| `DelayedCueForagingWorld` | 3-phase working-memory corridor (`rest -> cue -> delay -> junction`) with `W1` quiescent rest, `actuator_perm`, and rational `scale`. | Certified by `PHYSIS-W01`, `PHYSIS-W04`, and `PHYSIS-W05`. |
| `ConservedCommonsHabitat` | Multi-patch habitat with exact `Fraction` proportional rationing (`conservation_residual == 0`), carrying-capacity rest stationarity, and linear-deficit regrowth `regen_rate * (r_max - p)`. | Linear-deficit regrowth does not collapse to irreversible extinction at `p = 0`; nonlinear logistic collapse is proved in Lean (`WidthAndHabitatLaws`) and executed in `physis-lab`'s `LogisticCommonsHabitat` (`R4`). |
| `CrucibleShidokuWorld` | 4×4 Latin-and-2×2-block constraint-satisfaction placement validator (`place`, `is_solved`, default `2` empty cells). | Lightweight validator only; belief-propagation invariance is proved separately in Lean (`ReasoningParity`). |
| `EmbodiedTownWorld` | Minimal 5×5 2D torus reference grid (`idle`, `forward`, `turn_left`, `turn_right`, `harvest`) that returns `(pos, heading, pay, loss=0)`. | Minimal reference grid; richer bilateral/wear theorems live in Lean (`EmbodiedChartLaws`), and closed-loop egocentric torus foraging runs in `physis-lab`'s `EgocentricTorusForagingWorld` (`R5`, `R8`). |
| `ModalEscapeWorld` | Clean-room finite-state nested modal stack (`depth >= 1`) with neutral `0.0/0.0` + visual-flux ($\Delta V > 0$) layer-pop exits, aversive overlay traps, and arbitrary $S_K$ `channel_perm` (`0` proprietary assets). | Used by `physis-lab` for blind modal escape and bit-exact SHA-256 causal replay. |

---

## 4. Epistemic Scope, Companion Manuscript, and Provenance

- Companion manuscript: `P09` (*Closed-Grammar Developmental Physics, Blind Physical Worlds, and Non-Invasive Observatories for Embodied Systems*).
- Five-Tier Epistemic Firewall: follows the five-tier classification in [`physis/REFERENCE.md`](https://github.com/OperatorPhoenix/physis). `W1–W10` invariants and exact-rational world certificates are Tier 1 formal mechanisms; closed-loop runs are Tier 2 standalone demonstrations; Tier 5 philosophical conclusions (consciousness, sentience, moral patienthood) sit outside formal scope.
- Authorship and verification provenance: Phoenix directed the scientific questions and adversarial falsification standards. Formal Lean 4 proofs and executable verification software were co-developed with AI research agents and checked independently by the Lean 4 kernel (`0 sorry`, standard axioms only) and clean-environment test suites.




### Citation and External Literature

Cite this repository via [`CITATION.cff`](CITATION.cff) (or GitHub's *Cite this repository* sidebar) as `Phoenix (2027), physis-worlds, https://github.com/OperatorPhoenix/physis-worlds`. Primary external literature engaged across this package and companion manuscript P09 includes Golubitsky and Stewart (2005, DOI `10.1142/9789812702067_0002`), Pearl (2009, DOI `10.1017/CBO9780511803161`), Feinberg (2019, DOI `10.1007/978-3-030-03858-8`), and Ostrom (1990, DOI `10.1017/CBO9780511807763`). Full bibliographic records and BibTeX templates live in [`open-library/REFERENCES.md`](https://github.com/OperatorPhoenix/open-library/blob/main/REFERENCES.md).

---

## 5. Extended Verification Recipes

```python
from fractions import Fraction
import physis_worlds

# 1. Verify all 4 world certificates + Shidoku & ModalEscapeWorld sanity checks
suite = physis_worlds.certify_world_suite_all()
if not (suite["all_certified"] and suite["shidoku_solved"] and suite["modal_neutral_unwind_ok"]):
    raise RuntimeError("physis-worlds self-check failed")

# 2. Verify W5 exact newborn orbit chance ceiling (4! = 24 permutations -> exact 1/4)
w5 = physis_worlds.certify_w5_newborn_orbit_ceiling(
    newborn_policy=(Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8)),
    target_payoffs=(Fraction(1, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)),
)
if not (w5["holds"] and physis_worlds.verify_world_receipt_integrity(w5)):
    raise RuntimeError("W5 newborn orbit chance ceiling certificate failed")

# 3. Verify W1 quiescent rest stationarity across an 8-step horizon
w1 = physis_worlds.certify_w1_quiescent_stationarity(n_actions=4, horizon=8)
if not (w1["holds"] and w1["summary"]["max_state_drift_exact"] == "0"):
    raise RuntimeError("W1 quiescent rest check failed")
print(f"Verified {suite['certificate_count']} world certificates; W1 drift={w1['summary']['max_state_drift_exact']}.")
```
