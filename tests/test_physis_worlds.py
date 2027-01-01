"""Unit tests for ``physis-worlds`` W1-W10 contracts and open worlds (zero bare asserts)."""

from __future__ import annotations

import unittest
from fractions import Fraction

from physis_dynamics.developmental import PhysisRefusal
from physis_worlds import (
    ConservedCommonsHabitat,
    CrucibleShidokuWorld,
    DelayedCueForagingWorld,
    EmbodiedTownWorld,
    ModalEscapeWorld,
    certify_world_suite_all,
    verify_w1_quiescent_stationarity,
    verify_w5_newborn_orbit_chance_ceiling,
    verify_world_receipt_integrity,
)
from physis_worlds.blind_contract import verify_w2_port_firewall


class TestPhysisWorlds(unittest.TestCase):
    def test_world_suite_all_certified(self) -> None:
        rep = certify_world_suite_all()
        self.assertTrue(rep["all_certified"])
        self.assertTrue(rep["shidoku_solved"])
        self.assertTrue(rep["modal_neutral_unwind_ok"])
        for r in rep["receipts"]:
            self.assertTrue(verify_world_receipt_integrity(r))

    def test_w2_refuses_oracle_ports(self) -> None:
        with self.assertRaises(PhysisRefusal):
            verify_w2_port_firewall(["sensory_vector", "oracle_target_hint"])

    def test_w1_catches_planted_flicker_crutch(self) -> None:
        tick = {"n": 0}

        def flicker_step(s, a):
            tick["n"] += 1
            return [Fraction(tick["n"] % 2, 1)], [Fraction(tick["n"] % 2, 1)]

        res = verify_w1_quiescent_stationarity([Fraction(0, 1)], flicker_step, 2, horizon=4)
        self.assertFalse(res["holds"])

    def test_w1_refuses_changing_observation_length(self) -> None:
        tick = {"n": 0}

        def ragged_obs_step(s, a):
            tick["n"] += 1
            if tick["n"] == 1:
                return [Fraction(0, 1)], [Fraction(0, 1), Fraction(0, 1)]
            return [Fraction(0, 1)], [Fraction(0, 1), Fraction(0, 1), Fraction(999, 1)]

        with self.assertRaises(PhysisRefusal):
            verify_w1_quiescent_stationarity([Fraction(0, 1)], ragged_obs_step, 2, horizon=3)

    def test_w5_refuses_non_simplex_policy(self) -> None:
        with self.assertRaises(PhysisRefusal):
            verify_w5_newborn_orbit_chance_ceiling([Fraction(1, 2), Fraction(1, 4)], [1, 0])

    def test_embodied_town_idle_and_forage(self) -> None:
        town = EmbodiedTownWorld(size=5)
        r0 = town.step(0)
        self.assertEqual(r0["pos"], (0, 0))
        self.assertEqual(r0["pay"], Fraction(0, 1))

    def test_modal_escape_world_and_commons_conservation(self) -> None:
        hab = ConservedCommonsHabitat(n_patches=3)
        step = hab.step_harvest_and_conserve([Fraction(1, 1), Fraction(0, 1), Fraction(1, 2)])
        self.assertTrue(step["conserved_exact"])
        mw = ModalEscapeWorld(n_channels=7)
        mw.inject_modal_stack(2)
        e1 = mw.step(1)
        e2 = mw.step(1)
        self.assertEqual(e1["modal_depth"], 1)
        self.assertEqual(e2["modal_depth"], 0)


if __name__ == "__main__":
    unittest.main()
