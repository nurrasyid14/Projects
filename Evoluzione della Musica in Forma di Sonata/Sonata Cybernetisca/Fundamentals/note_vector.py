"""
note_vector.py
-------------------------------------
Defines the fundamental Note Vector model:
N = [p, d, a, t]^T

Where:
    p : Pitch (from pitchmap.py)
    d : Dynamics / Velocity (from dynamics.py)
    a : Articulation (from articulation.py)
    t : Duration (from duration.py)

Acts as the atomic musical information unit.
"""

from typing import Dict, Any
from pitchmap import name_to_pitch, pitch_to_name
from dynamics import DynamicsModel
from articulation import ArticulationRegistry
from duration import DurationModel


class NoteVector:
    """
    Represents a single musical note as a 4-dimensional vector:
        [pitch, dynamic, articulation, duration]
    """

    def __init__(
        self,
        pitch: str | int,
        dynamic: float | str = "mf",
        articulation: str = "normal",
        duration: str = "crotchet",
        tempo_bpm: float = 120.0,
        temperament: str = "equal"
    ):
        self.duration_model = DurationModel()
        self.articulation_registry = ArticulationRegistry()
        self.dynamics_model = DynamicsModel()

        # --- Pitch handling ---
        if isinstance(pitch, str):
            self.pitch_name = pitch
            self.pitch_index = name_to_pitch(pitch)
        else:
            self.pitch_index = pitch
            self.pitch_name = pitch_to_name(pitch)

        # --- Dynamics handling ---
        self.dynamic_symbol = dynamic
        self.dynamic_value = self.dynamics_model.to_velocity(dynamic)

        # --- Articulation handling ---
        self.articulation_name = articulation
        self.articulation = self.articulation_registry.get(articulation)

        # --- Duration handling ---
        self.duration_symbol = duration
        self.tempo_bpm = tempo_bpm

        # --- Temperament (for future use with temperament.py) ---
        self.temperament = temperament

    # ------------------------------------------------------------
    def to_physical(self) -> Dict[str, Any]:
        """
        Convert the symbolic note parameters to physical values (seconds, velocity).
        """
        base_duration = self.duration_model.to_seconds(self.duration_symbol, self.tempo_bpm)
        duration, velocity = self.articulation.apply(
            self.duration_symbol,
            self.tempo_bpm,
            self.dynamic_value,
            self.duration_model,
        )
        return {
            "pitch_name": self.pitch_name,
            "pitch_index": self.pitch_index,
            "dynamic_value": velocity,
            "articulation": self.articulation_name,
            "duration_seconds": duration,
            "base_duration_seconds": base_duration,
        }

    # ------------------------------------------------------------
    def as_dict(self) -> Dict[str, Any]:
        """Return all parameters (symbolic + physical) as a dictionary."""
        data = {
            "pitch_name": self.pitch_name,
            "pitch_index": self.pitch_index,
            "dynamic_symbol": self.dynamic_symbol,
            "dynamic_value": self.dynamic_value,
            "articulation": self.articulation_name,
            "duration_symbol": self.duration_symbol,
            "tempo_bpm": self.tempo_bpm,
            "temperament": self.temperament,
        }
        data.update(self.to_physical())
        return data

    # ------------------------------------------------------------
    def __repr__(self):
        return (
            f"<NoteVector {self.pitch_name} | "
            f"{self.dynamic_symbol} ({self.dynamic_value:.1f}) | "
            f"{self.articulation_name} | "
            f"{self.duration_symbol} @ {self.tempo_bpm} BPM>"
        )


# --- Internal test ---
if __name__ == "__main__":
    n = NoteVector("C4", dynamic="mf", articulation="staccato", duration="crotchet", tempo_bpm=100)
    print(n)
    print(n.as_dict())
