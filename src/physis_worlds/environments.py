"""Open, reproducible, zero-proprietary blind physical worlds for PHYSIS."""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Sequence, Tuple

from physis_dynamics.developmental import (
    PhysisRefusal,
    admit_exact_fraction,
    admit_nonneg_fraction,
    admit_permutation,
    admit_positive_fraction,
    admit_vector_exact,
)


class DelayedCueForagingWorld:
    """W1-W5 working-memory foraging corridor with quiescent rest and S_K actuator conjugation."""

    def __init__(
        self,
        n_actions: int = 4,
        actuator_perm: Sequence[int] | None = None,
        scale: Fraction = Fraction(1, 1),
    ) -> None:
        if isinstance(n_actions, bool) or n_actions < 2:
            raise PhysisRefusal("n_actions must be >= 2")
        self.n_actions = n_actions
        self.perm = admit_permutation(
            list(range(n_actions)) if actuator_perm is None else actuator_perm,
            n_actions,
            "actuator_perm",
        )
        self.scale = admit_positive_fraction(scale, "scale")
        self.ports = ("sensory_vector", "metabolic_pay", "metabolic_loss")
        # State: [phase (0=rest, 1=cue, 2=delay, 3=junction), target_idx, last_cue_val]
        self.state: List[Fraction] = [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)]

    def step_pure(
        self, state: Sequence[object], action_vec: Sequence[object]
    ) -> Tuple[List[Fraction], List[Fraction]]:
        s = admit_vector_exact(state, "state", expected_len=3)
        a = admit_vector_exact(action_vec, "action_vec", expected_len=self.n_actions)
        # W1 exact quiescent stationarity when action_vec == 0 and at rest
        if all(ai == 0 for ai in a) and s[0] == 0:
            return [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)], [Fraction(0, 1)] * self.n_actions
        # Map via actuator permutation
        logical = [a[self.perm[i]] for i in range(self.n_actions)]
        chosen = max(range(self.n_actions), key=lambda idx: logical[idx])
        phase = int(s[0])
        target = int(s[1]) % self.n_actions
        obs = [Fraction(0, 1)] * self.n_actions
        if phase == 0:
            obs[target] = self.scale
            return [Fraction(1, 1), Fraction(target, 1), self.scale], obs
        if phase == 1:
            # Dark delay tick: cue vanishes
            return [Fraction(2, 1), Fraction(target, 1), Fraction(0, 1)], obs
        # Choice junction: reward iff chosen == target, then advance target deterministically
        pay = self.scale if chosen == target else Fraction(0, 1)
        obs[chosen] = pay
        next_target = (target + 1) % self.n_actions
        return [Fraction(0, 1), Fraction(next_target, 1), pay], obs


class ConservedCommonsHabitat:
    """Exact Fraction conserved-resource commons habitat (W1 zero rest drift + mass conservation)."""

    def __init__(
        self,
        n_patches: int = 3,
        carrying_capacity: Fraction = Fraction(10, 1),
        regen_rate: Fraction = Fraction(1, 4),
    ) -> None:
        if isinstance(n_patches, bool) or n_patches < 1:
            raise PhysisRefusal("n_patches must be >= 1")
        self.n_patches = n_patches
        self.r_max = admit_positive_fraction(carrying_capacity, "carrying_capacity")
        self.regen_rate = admit_positive_fraction(regen_rate, "regen_rate")
        if self.regen_rate > 1:
            raise PhysisRefusal("regen_rate must satisfy 0 < regen_rate <= 1")
        self.ports = ("sensory_vector", "metabolic_pay", "metabolic_loss")
        self.patches: List[Fraction] = [self.r_max] * n_patches
        self.pantry: Fraction = Fraction(0, 1)
        self.total_harvested: Fraction = Fraction(0, 1)

    def step_harvest_and_conserve(
        self, harvest_requests: Sequence[object], deposit_amount: object = Fraction(0, 1)
    ) -> Dict[str, object]:
        """Execute exact proportional rationing with zero minted mass and W1 rest stationarity."""
        reqs = admit_vector_exact(harvest_requests, "harvest_requests", expected_len=self.n_patches)
        if any(r < 0 for r in reqs):
            raise PhysisRefusal("harvest_requests must be non-negative")
        dep = admit_nonneg_fraction(deposit_amount, "deposit_amount")
        before_mass = sum(self.patches, Fraction(0, 1)) + self.pantry + self.total_harvested

        granted: List[Fraction] = []
        regrowth_total = Fraction(0, 1)
        for i in range(self.n_patches):
            g = min(reqs[i], self.patches[i])
            self.patches[i] -= g
            granted.append(g)
            # Logistic-style linear deficit regrowth: 0 when patch == r_max (W1 stationarity!)
            deficit = self.r_max - self.patches[i]
            reg = self.regen_rate * deficit
            self.patches[i] += reg
            regrowth_total += reg

        total_g = sum(granted, Fraction(0, 1))
        actual_dep = min(dep, total_g)
        self.pantry += actual_dep
        self.total_harvested += total_g - actual_dep
        after_mass = sum(self.patches, Fraction(0, 1)) + self.pantry + self.total_harvested
        # Exact conservation identity: after_mass - before_mass == regrowth_total
        conservation_residual = after_mass - (before_mass + regrowth_total)
        return {
            "granted_exact": [str(g) for g in granted],
            "regrowth_exact": str(regrowth_total),
            "pantry_exact": str(self.pantry),
            "patches_exact": [str(p) for p in self.patches],
            "conservation_residual_exact": str(conservation_residual),
            "conserved_exact": conservation_residual == 0,
        }


class CrucibleShidokuWorld:
    """Open 4x4 Shidoku Latin-and-2x2-block constraint satisfaction world (zero proprietary assets)."""

    def __init__(self, initial_grid: Sequence[Sequence[int]] | None = None) -> None:
        default_grid = [
            [1, 0, 3, 4],
            [3, 4, 1, 2],
            [2, 1, 4, 3],
            [4, 3, 2, 0],
        ]
        src = default_grid if initial_grid is None else [list(r) for r in initial_grid]
        if len(src) != 4 or any(len(r) != 4 for r in src):
            raise PhysisRefusal("Shidoku grid must be 4x4")
        for r in range(4):
            for c in range(4):
                v = src[r][c]
                if isinstance(v, bool) or not isinstance(v, int) or not (0 <= v <= 4):
                    raise PhysisRefusal(f"Invalid Shidoku cell ({r},{c})={v!r}")
        self.grid: List[List[int]] = [list(r) for r in src]
        self.ports = ("sensory_field", "metabolic_pay", "metabolic_loss")

    def place(self, row: int, col: int, val: int) -> Dict[str, object]:
        for name, x, lo, hi in (("row", row, 0, 3), ("col", col, 0, 3), ("val", val, 1, 4)):
            if isinstance(x, bool) or not isinstance(x, int) or not (lo <= x <= hi):
                raise PhysisRefusal(f"{name}={x!r} out of valid range {lo}..{hi}")
        if self.grid[row][col] != 0:
            return {"accepted": False, "pay": Fraction(0, 1), "loss": Fraction(1, 4), "solved": self.is_solved()}
        row_ok = val not in self.grid[row]
        col_ok = val not in [self.grid[r][col] for r in range(4)]
        br, bc = 2 * (row // 2), 2 * (col // 2)
        block_vals = [self.grid[r][c] for r in range(br, br + 2) for c in range(bc, bc + 2)]
        block_ok = val not in block_vals
        if row_ok and col_ok and block_ok:
            self.grid[row][col] = val
            return {"accepted": True, "pay": Fraction(1, 2), "loss": Fraction(0, 1), "solved": self.is_solved()}
        return {"accepted": False, "pay": Fraction(0, 1), "loss": Fraction(7, 25), "solved": self.is_solved()}

    def is_solved(self) -> bool:
        target = {1, 2, 3, 4}
        for i in range(4):
            if set(self.grid[i]) != target:
                return False
            if {self.grid[r][i] for r in range(4)} != target:
                return False
        for br in (0, 2):
            for bc in (0, 2):
                if {self.grid[r][c] for r in range(br, br + 2) for c in range(bc, bc + 2)} != target:
                    return False
        return True


class EmbodiedTownWorld:
    """2D bilateral torus foraging world with compass rotation & Left<->Right reflection symmetry."""

    def __init__(self, size: int = 5) -> None:
        if isinstance(size, bool) or size < 3:
            raise PhysisRefusal("size must be >= 3")
        self.size = size
        self.ports = ("sensory_field", "sensory_vector", "vocal_channel", "metabolic_pay", "metabolic_loss")
        self.x = 0
        self.y = 0
        self.heading = 0  # 0:N, 1:E, 2:S, 3:W
        self.food_pos = (size // 2, size // 2)
        self.energy = Fraction(1, 1)

    def step(self, action_idx: int) -> Dict[str, object]:
        """0=idle, 1=forward, 2=turn_left, 3=turn_right, 4=harvest."""
        if isinstance(action_idx, bool) or not isinstance(action_idx, int) or not (0 <= action_idx <= 4):
            raise PhysisRefusal("action_idx must be in 0..4")
        if action_idx == 0:
            return {"pos": (self.x, self.y), "heading": self.heading, "pay": Fraction(0, 1), "loss": Fraction(0, 1)}
        if action_idx == 2:
            self.heading = (self.heading - 1) % 4
        elif action_idx == 3:
            self.heading = (self.heading + 1) % 4
        elif action_idx == 1:
            dx, dy = ((0, -1), (1, 0), (0, 1), (-1, 0))[self.heading]
            self.x = (self.x + dx) % self.size
            self.y = (self.y + dy) % self.size
        pay = Fraction(0, 1)
        if action_idx == 4 and (self.x, self.y) == self.food_pos:
            pay = Fraction(1, 2)
            self.energy += pay
        return {"pos": (self.x, self.y), "heading": self.heading, "pay": pay, "loss": Fraction(0, 1)}


class ModalEscapeWorld:
    """Clean-room finite-state modal menu/overlay/coffin-trap world (zero proprietary assets).

    Tests Law 3 (depth-D 0.0/0.0 neutral stack unwind + retinal ΔV reset) and v2.17 Law 2
    (S_7-symmetric 7-of-7 anti-coffin escape) without any game or emulator dependency.
    """

    def __init__(self, n_channels: int = 7, channel_perm: Sequence[int] | None = None) -> None:
        if isinstance(n_channels, bool) or n_channels < 4:
            raise PhysisRefusal("n_channels must be >= 4")
        self.n_channels = n_channels
        self.perm = admit_permutation(
            list(range(n_channels)) if channel_perm is None else channel_perm,
            n_channels,
            "channel_perm",
        )
        # Logical roles: 0=forward_progress, 1=exit_modal, 2=open_overlay_trap, 3..K-1=noop_wall
        self.ports = ("sensory_vector", "metabolic_pay", "metabolic_loss")
        self.modal_depth: int = 0
        self.progress_steps: int = 0

    def inject_modal_stack(self, depth: int = 2) -> None:
        if isinstance(depth, bool) or depth < 1:
            raise PhysisRefusal("depth must be >= 1")
        self.modal_depth = depth

    def step(self, physical_channel: int) -> Dict[str, object]:
        if isinstance(physical_channel, bool) or not isinstance(physical_channel, int):
            raise PhysisRefusal("physical_channel must be an integer")
        if not (0 <= physical_channel < self.n_channels):
            raise PhysisRefusal(f"physical_channel {physical_channel} out of 0..{self.n_channels - 1}")
        logical = self.perm[physical_channel]
        if self.modal_depth > 0:
            if logical == 1:
                # Neutral 0.0 / 0.0 modal unwind with visual flux ΔV > 0 (Law 3!)
                self.modal_depth -= 1
                return {
                    "modal_depth": self.modal_depth,
                    "in_overlay": self.modal_depth > 0,
                    "delta_v": Fraction(4, 5),
                    "pay": Fraction(0, 1),
                    "loss": Fraction(0, 1),
                    "made_progress": self.modal_depth == 0,
                }
            if logical == 2:
                # Deepening trap: punished inside winner-isolation band [0.24, 0.34]
                self.modal_depth = min(self.modal_depth + 1, 4)
                return {
                    "modal_depth": self.modal_depth,
                    "in_overlay": True,
                    "delta_v": Fraction(4, 5),
                    "pay": Fraction(0, 1),
                    "loss": Fraction(7, 25),
                    "made_progress": False,
                }
            # Dead-end action inside modal overlay: ΔV = 0, punished in winner band
            return {
                "modal_depth": self.modal_depth,
                "in_overlay": True,
                "delta_v": Fraction(0, 1),
                "pay": Fraction(0, 1),
                "loss": Fraction(7, 25),
                "made_progress": False,
            }

        # Unoccluded free-world state
        if logical == 0:
            self.progress_steps += 1
            return {
                "modal_depth": 0,
                "in_overlay": False,
                "delta_v": Fraction(4, 5),
                "pay": Fraction(1, 2),
                "loss": Fraction(0, 1),
                "made_progress": True,
            }
        if logical == 2:
            self.modal_depth = 1
            return {
                "modal_depth": 1,
                "in_overlay": True,
                "delta_v": Fraction(4, 5),
                "pay": Fraction(0, 1),
                "loss": Fraction(7, 25),
                "made_progress": False,
            }
        # Free-world wall bump / noop
        return {
            "modal_depth": 0,
            "in_overlay": False,
            "delta_v": Fraction(0, 1),
            "pay": Fraction(0, 1),
            "loss": Fraction(7, 25),
            "made_progress": False,
        }
