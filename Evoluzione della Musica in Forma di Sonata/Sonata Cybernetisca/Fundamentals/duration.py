"""
duration.py
-------------------------------------
Power-of-two duration model.

Each rhythmic value corresponds to 2^n, where:
    breve        = 2^3
    semibreve    = 2^2
    minim        = 2^1
    crotchet     = 2^0
    quaver       = 2^-1
    semiquaver   = 2^-2
    demisemiquaver = 2^-3
    hemidemisemiquaver = 2^-4

Durations are expressed in 'beat units' (relative) or seconds (tempo-scaled).
"""

from typing import Dict


class DurationModel:
    def __init__(self, tempo_bpm: float = 120.0, beat_unit: str = "crotchet"):
        self.tempo_bpm = tempo_bpm
        self.beat_unit = beat_unit
        self.symbol_table = self._build_symbol_table()
        self.beat_seconds = 60.0 / tempo_bpm  # crotchet = one beat

    # --------------------------------------------------------
    def _build_symbol_table(self) -> Dict[str, float]:
        """Map traditional note names to power-of-two durations."""
        # power: breve=3 → 2^3 = 8, etc.
        powers = {
            "breve": 3,
            "semibreve": 2,
            "minim": 1,
            "crotchet": 0,
            "quaver": -1,
            "semiquaver": -2,
            "demisemiquaver": -3,
            "hemidemisemiquaver": -4,
        }
        return {k: 2 ** v for k, v in powers.items()}

    # --------------------------------------------------------
    def to_value(self, name: str) -> float:
        """Return duration ratio relative to crotchet = 1."""
        base = self.symbol_table.get("crotchet", 1)
        return self.symbol_table.get(name, base) / base

    def to_seconds(self, name: str) -> float:
        """Convert a symbolic duration to seconds based on tempo."""
        return self.to_value(name) * self.beat_seconds

    def from_value(self, value: float) -> str:
        """Find closest duration symbol to numeric ratio."""
        closest = min(
            self.symbol_table.items(),
            key=lambda kv: abs(kv[1] / self.symbol_table["crotchet"] - value)
        )
        return closest[0]

    def describe(self) -> Dict[str, Dict[str, float]]:
        """Summarize duration table."""
        return {
            name: {
                "power": round(math.log2(value), 2),
                "ratio": round(value / self.symbol_table["crotchet"], 4),
                "seconds": round(self.to_seconds(name), 4),
            }
            for name, value in self.symbol_table.items()
        }
