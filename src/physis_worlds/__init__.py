"""PHYSIS-WORLDS: Open, zero-proprietary blind physical worlds and W1-W10 falsification protocols.

Depends strictly on ``physis-dynamics >= 0.1.4`` and ``numpy`` (zero ``torch``, zero proprietary assets).
"""

from __future__ import annotations

from .blind_contract import (
    verify_w1_quiescent_stationarity,
    verify_w4_conjugation_bisimulation,
    verify_w5_newborn_orbit_chance_ceiling,
)
from .certificates import (
    certify_commons_conservation,
    certify_w1_quiescent_stationarity,
    certify_w4_conjugation_bisimulation,
    certify_w5_newborn_orbit_ceiling,
    certify_world_suite_all,
    verify_world_receipt_integrity,
)
from .environments import (
    ConservedCommonsHabitat,
    CrucibleShidokuWorld,
    DelayedCueForagingWorld,
    EmbodiedTownWorld,
    ModalEscapeWorld,
)

__version__ = "0.1.4"

__all__ = [
    "__version__",
    "verify_w1_quiescent_stationarity",
    "verify_w4_conjugation_bisimulation",
    "verify_w5_newborn_orbit_chance_ceiling",
    "DelayedCueForagingWorld",
    "ConservedCommonsHabitat",
    "CrucibleShidokuWorld",
    "EmbodiedTownWorld",
    "ModalEscapeWorld",
    "certify_w1_quiescent_stationarity",
    "certify_w4_conjugation_bisimulation",
    "certify_w5_newborn_orbit_ceiling",
    "certify_commons_conservation",
    "certify_world_suite_all",
    "verify_world_receipt_integrity",
]
