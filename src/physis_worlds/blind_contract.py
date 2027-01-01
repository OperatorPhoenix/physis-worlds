"""W1-W10 atomic blind-world contract verifiers in exact rational arithmetic."""

from __future__ import annotations

import itertools
from fractions import Fraction
from typing import Callable, Dict, List, Sequence, Tuple

from physis_dynamics.developmental import (
    PhysisRefusal,
    admit_exact_fraction,
    admit_permutation,
    admit_positive_fraction,
    admit_vector_exact,
    perm_vec_exact,
)

ALLOWED_WORLD_PORTS = frozenset(
    {"sensory_vector", "sensory_field", "vocal_channel", "metabolic_pay", "metabolic_loss"}
)


def verify_w2_port_firewall(port_names: Sequence[str]) -> Dict[str, object]:
    """Enforce W2 blind physical socket: reject oracle tags, episode resets, or hidden cues."""
    if isinstance(port_names, (str, bytes)) or not isinstance(port_names, (list, tuple, set, frozenset)):
        raise PhysisRefusal("W2 ORACLE-CRUTCH: port_names must be a collection of strings")
    ports = list(port_names)
    if not ports:
        raise PhysisRefusal("W2 ORACLE-CRUTCH: port_names cannot be empty")
    bad = [p for p in ports if p not in ALLOWED_WORLD_PORTS]
    if bad:
        raise PhysisRefusal(f"W2 ORACLE-CRUTCH: illegal non-physical ports refused: {bad}")
    return {"holds": True, "ports_verified": sorted(set(ports))}


def verify_w1_quiescent_stationarity(
    rest_state: Sequence[object],
    step_fn: Callable[[List[Fraction], List[Fraction]], Tuple[List[Fraction], List[Fraction]]],
    n_actuators: int,
    horizon: int = 8,
) -> Dict[str, object]:
    """Enforce W1 quiescent stationarity: zero actuation at rest yields Fraction(0) drift."""
    if isinstance(n_actuators, bool) or not isinstance(n_actuators, int) or n_actuators < 1:
        raise PhysisRefusal("n_actuators must be a positive integer")
    if isinstance(horizon, bool) or not isinstance(horizon, int) or horizon < 1:
        raise PhysisRefusal("horizon must be a positive integer")
    s0 = admit_vector_exact(rest_state, "rest_state")
    zero_act = [Fraction(0, 1)] * n_actuators
    s = list(s0)
    obs0: List[Fraction] | None = None
    max_state_drift = Fraction(0, 1)
    max_obs_drift = Fraction(0, 1)
    for _ in range(horizon):
        s_next, obs = step_fn(s, zero_act)
        s_next_ex = admit_vector_exact(s_next, "s_next", expected_len=len(s0))
        obs_ex = admit_vector_exact(
            obs,
            "obs",
            expected_len=(len(obs0) if obs0 is not None else None),
        )
        if obs0 is None:
            obs0 = obs_ex
        s_drift = max(abs(a - b) for a, b in zip(s_next_ex, s0, strict=True))
        o_drift = max(abs(a - b) for a, b in zip(obs_ex, obs0, strict=True))
        if s_drift > max_state_drift:
            max_state_drift = s_drift
        if o_drift > max_obs_drift:
            max_obs_drift = o_drift
        s = s_next_ex
    holds = (max_state_drift == 0) and (max_obs_drift == 0)
    return {
        "holds": holds,
        "horizon": horizon,
        "max_state_drift_exact": str(max_state_drift),
        "max_obs_drift_exact": str(max_obs_drift),
    }


def verify_w4_conjugation_bisimulation(
    state: Sequence[object],
    action_vec: Sequence[object],
    step_fn: Callable[[List[Fraction], List[Fraction], List[int], Fraction], Tuple[List[Fraction], Fraction]],
    perm: Sequence[int],
    scale: object = Fraction(20, 1),
) -> Dict[str, object]:
    """Enforce W4 conjugation bisimulation across actuator permutation and positive amplitude scale."""
    s = admit_vector_exact(state, "state")
    a = admit_vector_exact(action_vec, "action_vec")
    p = admit_permutation(perm, len(a), "perm")
    c = admit_positive_fraction(scale, "scale")

    # Identity world with direct action vs conjugated world with inverse-permuted action
    inv_p = [0] * len(p)
    for i, pi in enumerate(p):
        inv_p[pi] = i
    id_p = list(range(len(a)))
    obs_id, pay_id = step_fn(s, a, id_p, Fraction(1, 1))
    obs_conj, pay_conj = step_fn(s, perm_vec_exact(inv_p, a), p, c)
    obs_id_ex = admit_vector_exact(obs_id, "obs_id")
    obs_conj_ex = admit_vector_exact(obs_conj, "obs_conj", expected_len=len(obs_id_ex))
    pay_id_ex = admit_exact_fraction(pay_id, "pay_id")
    pay_conj_ex = admit_exact_fraction(pay_conj, "pay_conj")

    # Under scale c, conjugated observation/payoff equals c * unscaled observation/payoff
    obs_residual = max(abs(oc - c * oi) for oc, oi in zip(obs_conj_ex, obs_id_ex, strict=True))
    pay_residual = abs(pay_conj_ex - c * pay_id_ex)
    holds = (obs_residual == 0) and (pay_residual == 0)
    return {
        "holds": holds,
        "scale_exact": str(c),
        "obs_bisimulation_residual_exact": str(obs_residual),
        "pay_bisimulation_residual_exact": str(pay_residual),
    }


def verify_w5_newborn_orbit_chance_ceiling(
    newborn_policy: Sequence[object],
    target_payoffs: Sequence[object],
) -> Dict[str, object]:
    """Verify exact W5 full-S_K orbit average equals R / K for ANY newborn simplex policy."""
    pi = admit_vector_exact(newborn_policy, "newborn_policy")
    pay = admit_vector_exact(target_payoffs, "target_payoffs", expected_len=len(pi))
    k = len(pi)
    if k > 6:
        raise PhysisRefusal("Exact full S_K enumeration supports K <= 6 (720 permutations)")
    if any(p < 0 for p in pi) or sum(pi, Fraction(0, 1)) != 1:
        raise PhysisRefusal("newborn_policy must be an exact probability simplex summing to 1")
    total = Fraction(0, 1)
    n_perms = 0
    for perm in itertools.permutations(range(k)):
        n_perms += 1
        total += sum(pi[i] * pay[perm[i]] for i in range(k))
    orbit_mean = total / n_perms
    expected_ceiling = sum(pay, Fraction(0, 1)) / k
    holds = orbit_mean == expected_ceiling
    return {
        "holds": holds,
        "k_actions": k,
        "permutations_checked": n_perms,
        "orbit_mean_exact": str(orbit_mean),
        "theoretical_R_over_K_exact": str(expected_ceiling),
    }
