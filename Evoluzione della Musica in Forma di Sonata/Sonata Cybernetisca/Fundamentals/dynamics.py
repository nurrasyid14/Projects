"""
dynamics.py
-------------------------------------
Dynamic and expressive control for musical modeling.

Contains:
- DynamicFuzzyMap: defines fuzzy velocity states (ppp → fff)
- PhraseDynamics: applies crescendo/diminuendo transformations across notes
"""

from typing import List, Literal, Dict
import numpy as np
import skfuzzy as fuzz


# --------------------------------------------------------
# 🎚️ Dynamic fuzzy mapping
# --------------------------------------------------------

class DynamicFuzzyMap:
    """
    Defines fuzzy sets for 9 classical musical dynamics:
    [ppp, pp, p, mp, <neutral>, mf, f, ff, fff]
    """

    STATES = ["ppp", "pp", "p", "mp", "neutral", "mf", "f", "ff", "fff"]

    # MIDI velocity range
    MIN_VEL = 0
    MAX_VEL = 127

    def __init__(self):
        # Define fuzzy membership functions
        self.x_vel = np.arange(self.MIN_VEL, self.MAX_VEL + 1, 1)
        self.memberships = self._build_memberships()

    def _build_memberships(self) -> Dict[str, np.ndarray]:
        """
        Build fuzzy membership functions for dynamic states.
        Uses overlapping Gaussian curves for smooth transition.
        """
        centers = np.linspace(20, 110, len(self.STATES))
        width = 10  # overlap control
        memberships = {
            state: fuzz.gaussmf(self.x_vel, center, width)
            for state, center in zip(self.STATES, centers)
        }
        return memberships

    def dynamic_to_velocity(self, dynamic: str) -> int:
        """
        Map symbolic dynamic (e.g. 'p', 'mf') to representative velocity.
        """
        if dynamic not in self.STATES:
            raise ValueError(f"Unknown dynamic '{dynamic}'")
        centers = np.linspace(20, 110, len(self.STATES))
        return int(centers[self.STATES.index(dynamic)])

    def fuzzy_interpolate(self, v1: int, v2: int, ratio: float) -> float:
        """Fuzzy linear interpolation between two velocities."""
        return v1 + (v2 - v1) * ratio

    def describe(self) -> Dict[str, int]:
        """Get representative MIDI velocity of each dynamic."""
        return {d: self.dynamic_to_velocity(d) for d in self.STATES}


# --------------------------------------------------------
# 🌊 Phrase-level dynamic evolution
# --------------------------------------------------------

class PhraseDynamics:
    """
    Apply expressive transformations (crescendo/diminuendo) to sequences of notes.

    Example:
        phrase = [{"note": "C4", "velocity": 64}, {"note": "E4", "velocity": 64}]
        PhraseDynamics().apply(phrase, "crescendo", start_dynamic="p", end_dynamic="ff")
    """

    def __init__(self, fuzzy_map: DynamicFuzzyMap | None = None):
        self.map = fuzzy_map or DynamicFuzzyMap()

    def _interpolate_curve(
        self, n: int, curve: Literal["linear", "ease_in", "ease_out", "exp"]
    ) -> np.ndarray:
        """Generate curve ratios for n steps."""
        ratios = np.linspace(0, 1, n)
        if curve == "ease_in":
            ratios = ratios ** 2
        elif curve == "ease_out":
            ratios = np.sqrt(ratios)
        elif curve == "exp":
            ratios = (np.exp(ratios) - 1) / (np.e - 1)
        return ratios

    def apply(
        self,
        phrase: List[Dict[str, int]],
        expression: Literal["crescendo", "diminuendo"] = "crescendo",
        start_dynamic: str = "p",
        end_dynamic: str = "f",
        curve: Literal["linear", "ease_in", "ease_out", "exp"] = "linear",
    ) -> List[Dict[str, int]]:
        """Apply crescendo/diminuendo to a phrase of notes."""
        n = len(phrase)
        v_start = self.map.dynamic_to_velocity(start_dynamic)
        v_end = self.map.dynamic_to_velocity(end_dynamic)

        if expression == "diminuendo":
            v_start, v_end = v_end, v_start

        ratios = self._interpolate_curve(n, curve)
        new_velocities = [
            int(self.map.fuzzy_interpolate(v_start, v_end, r)) for r in ratios
        ]

        for i, note in enumerate(phrase):
            note["velocity"] = new_velocities[i]

        return phrase
