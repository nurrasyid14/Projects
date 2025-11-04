"""
voice_register.py
-------------------------------------
Defines standard and extended voice register ranges (e.g., Sub-Bass → Altus).

Note: "Altus" here is used as an **upper** register — above the soprano —
to cover extremely high voices/voices-in-alt. Ranges are symbolic and
resolved to numeric pitch indices via pitchmap.name_to_pitch().
"""

from dataclasses import dataclass
from typing import Tuple
from Fundamentals.pitchmap import name_to_pitch


@dataclass
class VoiceRegister:
    name: str
    range: Tuple[str, str]  # symbolic note boundaries, e.g. ("C3", "C5")

    @property
    def numeric_range(self) -> Tuple[int, int]:
        """Return (low, high) numeric pitch indices using pitchmap."""
        low = name_to_pitch(self.range[0])
        high = name_to_pitch(self.range[1])
        if low is None or high is None:
            raise ValueError(f"Invalid range in {self.name}: {self.range}")
        return (low, high)

    def contains(self, pitch_index: int) -> bool:
        """Check if a pitch lies within this register."""
        low, high = self.numeric_range
        return low <= pitch_index <= high

    def __str__(self) -> str:
        return f"{self.name}: {self.range[0]}–{self.range[1]}"


# --- Extended Polyphonic Vocal/Instrumental Register Set ---
# Covers complete tonal field for choral, orchestral, and piano composition.
# Altus placed above Soprano I (extreme high register up to C9).
DEFAULT_REGISTERS = [
    VoiceRegister("Sub-Bass", ("C0", "C2")),        # Full low extension
    VoiceRegister("Bass", ("C2", "E3")),
    VoiceRegister("Baritone", ("A2", "C4")),
    VoiceRegister("Tenor II", ("C3", "E4")),
    VoiceRegister("Tenor I", ("E3", "G4")),
    VoiceRegister("Alto", ("C3", "F5")),
    VoiceRegister("Mezzo-Soprano", ("F3", "A5")),
    VoiceRegister("Soprano II", ("A3", "C6")),
    VoiceRegister("Soprano I", ("C4", "C6")),
    VoiceRegister("Altus", ("C6", "C9")),           # ABOVE Soprano I — extreme high register
]

# Optional: quick lookup by name
REGISTER_MAP = {reg.name: reg for reg in DEFAULT_REGISTERS}


def get_register(name: str) -> VoiceRegister:
    """Retrieve a predefined voice register by name."""
    reg = REGISTER_MAP.get(name)
    if reg is None:
        raise KeyError(f"Voice register '{name}' not found.")
    return reg
