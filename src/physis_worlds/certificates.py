"""Semantic C14 v3 certificates for ``physis-worlds`` bound 1-to-1 to compiled primary ``Physis.*`` theorems."""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Sequence

from physis_dynamics.certificates import _seal_receipt, verify_physis_receipt_integrity
from physis_dynamics.developmental import (
    PhysisRefusal,
    admit_exact_fraction,
    admit_permutation,
    admit_vector_exact,
)

from .blind_contract import (
    verify_w1_quiescent_stationarity,
    verify_w2_port_firewall,
    verify_w4_conjugation_bisimulation,
    verify_w5_newborn_orbit_chance_ceiling,
)
from .environments import (
    ConservedCommonsHabitat,
    CrucibleShidokuWorld,
    DelayedCueForagingWorld,
    ModalEscapeWorld,
)


def verify_world_receipt_integrity(receipt: Dict[str, object]) -> bool:
    """Verify SHA-256 and evidence-fidelity integrity of a ``physis-worlds`` receipt."""
    return verify_physis_receipt_integrity(receipt)


def certify_w1_quiescent_stationarity(n_actions: int = 4, horizon: int = 8) -> Dict[str, object]:
    world = DelayedCueForagingWorld(n_actions=n_actions)
    w2 = verify_w2_port_firewall(world.ports)
    rest_state = [Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)]
    s1, _ = world.step_pure(rest_state, [Fraction(0, 1)] * n_actions)
    h_rest_fixed = (s1 == rest_state)
    w1 = verify_w1_quiescent_stationarity(rest_state, world.step_pure, n_actions, horizon=horizon)
    summary = {
        "n_actions": n_actions,
        "horizon": horizon,
        "max_state_drift_exact": w1["max_state_drift_exact"],
        "max_obs_drift_exact": w1["max_obs_drift_exact"],
        "w2_ports_ok": bool(w2["holds"]),
    }
    return _seal_receipt(
        certificate_id="PHYSIS-W01-QUIESCENT-REST",
        theorem_fqn="Physis.Developmental.quiescentFixedPoint_iter",
        interpretation_tier="structural_invariance_law",
        premises={
            "h_w2_port_firewall": bool(w2["holds"]),
            "hrest": h_rest_fixed,
            "h_horizon_pos": horizon >= 1,
        },
        holds=bool(w1["holds"]),
        summary=summary,
        verdict_fields=summary,
        claim_text="DelayedCueForagingWorld satisfies step0(s_rest)=s_rest and exact Fraction(0) observation drift.",
        package_name="physis-worlds",
    )


def certify_w4_conjugation_bisimulation(
    perm: Sequence[int] = (2, 0, 3, 1),
    scale: object = Fraction(20, 1),
) -> Dict[str, object]:
    p = admit_permutation(perm, 4, "perm")
    sc = admit_exact_fraction(scale, "scale")
    h_valid_perm = sorted(p) == [0, 1, 2, 3]
    h_positive_scale = sc > 0

    def step_scaled(s, a, prm, c):
        w = DelayedCueForagingWorld(n_actions=4, actuator_perm=prm, scale=c)
        _, obs = w.step_pure(s, a)
        return obs, sum(obs, Fraction(0, 1))

    if h_valid_perm and h_positive_scale:
        res = verify_w4_conjugation_bisimulation(
            state=[Fraction(2, 1), Fraction(1, 1), Fraction(0, 1)],
            action_vec=[Fraction(0, 1), Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)],
            step_fn=step_scaled,
            perm=p,
            scale=sc,
        )
        obs_res = res["obs_bisimulation_residual_exact"]
        pay_res = res["pay_bisimulation_residual_exact"]
        holds = bool(res["holds"])
    else:
        obs_res = "unverified_premise"
        pay_res = "unverified_premise"
        holds = False

    summary = {
        "scale_exact": str(sc),
        "obs_bisimulation_residual_exact": obs_res,
        "pay_bisimulation_residual_exact": pay_res,
    }
    return _seal_receipt(
        certificate_id="PHYSIS-W04-CONJUGATION",
        theorem_fqn="Physis.Developmental.conjugatedWorld_coupled_iter_bisimulation",
        interpretation_tier="algebraic_identity",
        premises={"h_valid_perm": h_valid_perm, "h_positive_scale": h_positive_scale},
        holds=holds,
        summary=summary,
        verdict_fields=summary,
        claim_text="Actuator permutation and scale conjugation preserve exact bisimulation with Fraction(0) discrepancy.",
        package_name="physis-worlds",
    )


def certify_w5_newborn_orbit_ceiling(
    newborn_policy: Sequence[object] = (Fraction(1, 2), Fraction(1, 4), Fraction(1, 8), Fraction(1, 8)),
    target_payoffs: Sequence[object] = (Fraction(1, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)),
) -> Dict[str, object]:
    pi = admit_vector_exact(newborn_policy, "newborn_policy")
    pay = admit_vector_exact(target_payoffs, "target_payoffs", expected_len=len(pi))
    h_k_pos = len(pi) >= 1
    h_nonneg = all(x >= 0 for x in pi)
    h_sum_one = sum(pi, Fraction(0, 1)) == Fraction(1, 1)
    if h_k_pos and h_nonneg and h_sum_one:
        res = verify_w5_newborn_orbit_chance_ceiling(pi, pay)
        orbit_mean = res["orbit_mean_exact"]
        theo = res["theoretical_R_over_K_exact"]
        perms_n = res["permutations_checked"]
        holds = bool(res["holds"])
    else:
        orbit_mean = "unverified_premise"
        theo = str(sum(pay, Fraction(0, 1)) / len(pi))
        perms_n = 0
        holds = False

    summary = {
        "k_actions": len(pi),
        "permutations_checked": perms_n,
        "orbit_mean_exact": orbit_mean,
        "theoretical_R_over_K_exact": theo,
    }
    return _seal_receipt(
        certificate_id="PHYSIS-W05-NEWBORN-CEILING",
        theorem_fqn="Physis.Developmental.blindNewborn_orbit_chance_ceiling",
        interpretation_tier="algebraic_identity",
        premises={"h_k_pos": h_k_pos, "h_nonneg": h_nonneg, "hsum": h_sum_one},
        holds=holds,
        summary=summary,
        verdict_fields=summary,
        claim_text="Every newborn simplex policy averages strictly to R/K across the full S_K actuator permutation orbit.",
        package_name="physis-worlds",
    )


def certify_commons_conservation(
    carrying_capacity: object = Fraction(10, 1),
    regen_rate: object = Fraction(1, 4),
) -> Dict[str, object]:
    r_max = admit_exact_fraction(carrying_capacity, "carrying_capacity")
    rr = admit_exact_fraction(regen_rate, "regen_rate")
    h_rmax_nonneg = r_max > 0
    h_regen_in_unit = (rr > 0) and (rr <= 1)
    if h_rmax_nonneg and h_regen_in_unit:
        hab = ConservedCommonsHabitat(n_patches=3, carrying_capacity=r_max, regen_rate=rr)
        rest_step = hab.step_harvest_and_conserve([Fraction(0, 1)] * 3)
        act_step = hab.step_harvest_and_conserve([Fraction(2, 1), Fraction(1, 2), Fraction(0, 1)], Fraction(1, 1))
        holds = bool(
            rest_step["conserved_exact"]
            and rest_step["regrowth_exact"] == "0"
            and act_step["conserved_exact"]
        )
        rest_reg = rest_step["regrowth_exact"]
        act_res = act_step["conservation_residual_exact"]
        pantry_s = act_step["pantry_exact"]
    else:
        holds = False
        rest_reg = "unverified_premise"
        act_res = "unverified_premise"
        pantry_s = "unverified_premise"

    summary = {
        "rest_regrowth_exact": rest_reg,
        "active_conservation_residual_exact": act_res,
        "pantry_exact": pantry_s,
    }
    return _seal_receipt(
        certificate_id="PHYSIS-W06-COMMONS-CONSERVATION",
        theorem_fqn="Physis.Developmental.logisticPatchStep_rest_stationary",
        interpretation_tier="structural_invariance_law",
        premises={"hR": h_rmax_nonneg, "h_regen_in_unit": h_regen_in_unit},
        holds=holds,
        summary=summary,
        verdict_fields=summary,
        claim_text="ConservedCommonsHabitat has zero carrying-capacity rest drift and exact mass conservation under harvest.",
        package_name="physis-worlds",
    )


def certify_world_suite_all() -> Dict[str, object]:
    shidoku = CrucibleShidokuWorld()
    p1 = shidoku.place(0, 1, 2)
    p2 = shidoku.place(3, 3, 1)
    if not (p1["accepted"] and p2["accepted"] and shidoku.is_solved()):
        raise PhysisRefusal("CrucibleShidokuWorld baseline verification failed")

    modal = ModalEscapeWorld(n_channels=7, channel_perm=[3, 1, 0, 2, 4, 5, 6])
    modal.inject_modal_stack(depth=2)
    s1 = modal.step(1)
    s2 = modal.step(1)
    if not (s1["modal_depth"] == 1 and s2["modal_depth"] == 0 and s2["loss"] == 0 and s2["pay"] == 0):
        raise PhysisRefusal("ModalEscapeWorld neutral unwind check failed")

    receipts: List[Dict[str, object]] = [
        certify_w1_quiescent_stationarity(),
        certify_w4_conjugation_bisimulation(),
        certify_w5_newborn_orbit_ceiling(),
        certify_commons_conservation(),
    ]
    for r in receipts:
        verify_world_receipt_integrity(r)
    return {
        "package": "physis-worlds",
        "all_certified": all(bool(r["holds"]) for r in receipts),
        "certificate_count": len(receipts),
        "receipts": receipts,
        "shidoku_solved": shidoku.is_solved(),
        "modal_neutral_unwind_ok": s2["modal_depth"] == 0,
    }
