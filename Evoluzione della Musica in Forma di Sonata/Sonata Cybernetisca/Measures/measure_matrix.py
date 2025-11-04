"""
measure_matrix.py
-------------------------------------
Defines the MeasureMatrix — a container for polyphonic voice data
within a single measure, using [p, d, a, t]^T note vectors.

Each time signature determines the horizontal time structure,
and each voice occupies one row in the matrix.
"""

from dataclasses import dataclass, field
import numpy as np
from typing import List, Optional
from Fundamentals.note_vector import NoteVector
from .meter import TimeSignature
from .voice_register import DEFAULT_REGISTERS


@dataclass
class MeasureMatrix:
    """
    Polyphonic measure structure for SSATTB (default) or custom voices.
    """
    time_signature: TimeSignature
    voices: List[str] = field(default_factory=lambda: [r.name for r in DEFAULT_REGISTERS])
    smallest_division_power: int = -2  # default to semiquaver resolution (2^-2)
    matrix: Optional[np.ndarray] = None

    def __post_init__(self):
        self.build_matrix()

    def build_matrix(self):
        """
        Build an empty measure matrix (voices × time steps),
        where each cell holds a NoteVector or None.
        """
        total_duration = self.time_signature.measure_duration()
        division_unit = 2 ** self.smallest_division_power  # smallest rhythmic value
        num_steps = int(total_duration / division_unit)

        self.matrix = np.empty((len(self.voices), num_steps), dtype=object)
        self.matrix[:] = None  # initialize as empty

    def place_note(self, voice_idx: int, start_step: int, note_vector: NoteVector):
        """
        Insert a NoteVector into the matrix starting at a given time step.
        The note occupies as many steps as its duration (in 2^power logic).
        """
        if self.matrix is None:
            raise ValueError("Matrix not initialized.")
        duration_steps = int(note_vector.d / (2 ** self.smallest_division_power))
        end_step = start_step + duration_steps
        if end_step > self.matrix.shape[1]:
            raise ValueError("Note exceeds measure boundary.")
        for s in range(start_step, end_step):
            self.matrix[voice_idx, s] = note_vector

    def get_voice_sequence(self, voice_name: str) -> List[Optional[NoteVector]]:
        """Return the note sequence (row) for a given voice name."""
        if voice_name not in self.voices:
            raise KeyError(f"Voice '{voice_name}' not found.")
        idx = self.voices.index(voice_name)
        return list(self.matrix[idx])

    def __str__(self):
        lines = []
        for i, v in enumerate(self.voices):
            content = ["—" if n is None else f"{n.p}" for n in self.matrix[i]]
            lines.append(f"{v:<12}: {' '.join(content)}")
        return "\n".join(lines)
