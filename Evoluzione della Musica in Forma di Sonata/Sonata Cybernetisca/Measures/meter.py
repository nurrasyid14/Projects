"""
meter.py
-------------------------------------
Defines metric structure: time signature, beat unit, and meter logic.
All beat units follow the 2^x logic (e.g., 2^0 = crotchet, 2^-1 = quaver, etc.).
"""

from dataclasses import dataclass

@dataclass
class TimeSignature:
    """
    Represents a time signature (e.g. 4/4, 3/8, 6/8).
    The denominator is expressed as a power of two: 2^x.
    """
    numerator: int
    denominator_power: int  # 0 = quarter, -1 = eighth, etc.

    def measure_duration(self) -> float:
        """Total measure length in crotchet units (2^0 = 1)."""
        beat_unit = 2 ** self.denominator_power
        return self.numerator * beat_unit

    def __str__(self) -> str:
        return f"{self.numerator}/{int(1 / (2 ** self.denominator_power))}"

@dataclass
class Tempo:
    """
    Tempo in beats per minute (BPM).
    """
    bpm: float
    beat_unit_power: int = 0  # default: crotchet beat = 2^0

    def beat_duration_seconds(self) -> float:
        """Duration of one beat in seconds."""
        return 60.0 / self.bpm

    def measure_duration_seconds(self, time_signature: TimeSignature) -> float:
        """Measure duration in seconds."""
        beats = time_signature.measure_duration() / (2 ** self.beat_unit_power)
        return beats * self.beat_duration_seconds()
