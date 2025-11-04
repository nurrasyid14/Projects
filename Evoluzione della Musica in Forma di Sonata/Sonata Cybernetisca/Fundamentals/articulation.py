"""
articulation.py
-------------------------------------
Models articulation effects on note duration and velocity.

Articulations modify:
  - duration_ratio (how much of the nominal duration is sounded)
  - velocity_ratio (how strongly the note is played)

Integrates with DurationModel (from duration.py) and DynamicsModel.
"""

from typing import Dict, Tuple
from .duration import DurationModel
from .dynamics import DynamicFuzzyMap, PhraseDynamics 

class Articulation:
    """
    Represents a single articulation type and its modification factors.
    """
    def __init__(self, name: str, duration_ratio: float, velocity_ratio: float):
        self.name = name
        self.duration_ratio = duration_ratio
        self.velocity_ratio = velocity_ratio

    def apply(
        self,
        duration_symbol: str,
        tempo_bpm: float,
        velocity: float,
        duration_model: DurationModel
    ) -> Tuple[float, float]:
        """
        Apply articulation to a note's nominal duration and velocity.
        Args:
            duration_symbol (str): e.g. "crotchet", "quaver"
            tempo_bpm (float): tempo in beats per minute
            velocity (float): base velocity (0–127)
            duration_model (DurationModel): duration converter instance
        Returns:
            (adjusted_duration, adjusted_velocity)
        """
        base_duration = duration_model.to_seconds(duration_symbol, tempo_bpm)
        adjusted_duration = base_duration * self.duration_ratio
        adjusted_velocity = velocity * self.velocity_ratio
        return adjusted_duration, adjusted_velocity


class ArticulationRegistry:
    """
    Holds standard articulation definitions and provides lookup utilities.
    """
    def __init__(self):
        self.registry = self._build_registry()

    def _build_registry(self) -> Dict[str, Articulation]:
        spicc = Articulation("spiccato / staccatissimo", 0.25, 0.9)

        return {
            "normal":        Articulation("normal", 1.0, 1.0),
            "legato":        Articulation("legato", 1.05, 0.95),
            "tenuto":        Articulation("tenuto", 1.0, 1.05),
            "staccato":      Articulation("staccato", 0.5, 0.9),
            "staccatissimo": spicc,
            "spiccato":      spicc,
            "accent":        Articulation("accent", 1.0, 1.25),
            "marcato":       Articulation("marcato", 0.9, 1.3),
            "slur":          Articulation("slur", 1.1, 0.95),
            "portato":       Articulation("portato", 0.8, 1.0),
        }


    def get(self, name: str) -> Articulation:
        """Return an articulation by name, or 'normal' if not found."""
        return self.registry.get(name.lower(), self.registry["normal"])

    def list(self) -> Dict[str, Dict[str, float]]:
        """Return a summary of available articulations."""
        return {
            name: {
                "duration_ratio": art.duration_ratio,
                "velocity_ratio": art.velocity_ratio
            }
            for name, art in self.registry.items()
        }