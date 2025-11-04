"""
temperament.py
-------------------------------------
Defines tuning systems (temperaments) for pitch frequency calculation.

Integrates with pitchmap.py indexing:
A0 → 0
A4 → 48 → 440 Hz reference

Supported temperaments:
- Equal Temperament
- Pythagorean
- Werckmeister III
- Neidhardt III
- Well-Tempered
"""

from math import pow
from typing import Dict

# --- Base constants ---
A4_INDEX = 48
A4_FREQ = 440.0


# === 1. Equal Temperament (12-TET) ===
def equal_temperament(n: int) -> float:
    """Equal temperament (12-TET) frequency."""
    return A4_FREQ * pow(2, (n - A4_INDEX) / 12)


# === 2. Pythagorean Temperament ===
# Relative to C, 12-tone cycle of fifths
_PYTHAGOREAN_RATIOS = [
    1.0,             # C
    256/243,         # C♯/D♭
    9/8,             # D
    32/27,           # D♯/E♭
    81/64,           # E
    4/3,             # F
    729/512,         # F♯/G♭
    3/2,             # G
    128/81,          # G♯/A♭
    27/16,           # A
    16/9,            # A♯/B♭
    243/128          # B
]

def pythagorean(n: int) -> float:
    """Pythagorean tuning frequency."""
    semitone = (n - A4_INDEX) % 12
    octaves = (n - A4_INDEX) // 12
    ratio = _PYTHAGOREAN_RATIOS[semitone] * (2 ** octaves)
    return A4_FREQ * ratio / (27/16)  # Normalize A4 to 440


# === 3. Werckmeister III (well temperament) ===
# Simplified Werckmeister III ratios relative to C
_WERCKMEISTER_III_RATIOS = [
    1.0000, 1.0699, 1.1250, 1.1963, 1.2656, 1.3333,
    1.3975, 1.4600, 1.5260, 1.5900, 1.6625, 1.7320
]

def werckmeister_iii(n: int) -> float:
    """Werckmeister III temperament."""
    semitone = (n - A4_INDEX) % 12
    octaves = (n - A4_INDEX) // 12
    ratio = _WERCKMEISTER_III_RATIOS[semitone] * (2 ** octaves)
    return A4_FREQ * ratio / 1.5900  # Normalize A4 = 440


# === 4. Neidhardt III ===
_NEIDHARDT_III_RATIOS = [
    1.0000, 1.0595, 1.1200, 1.1890, 1.2600, 1.3340,
    1.4050, 1.4800, 1.5600, 1.6400, 1.7300, 1.8200
]

def neidhardt_iii(n: int) -> float:
    """Neidhardt III temperament."""
    semitone = (n - A4_INDEX) % 12
    octaves = (n - A4_INDEX) // 12
    ratio = _NEIDHARDT_III_RATIOS[semitone] * (2 ** octaves)
    return A4_FREQ * ratio / 1.6400  # Normalize A4 = 440


# === 5. Well Tempered (Bach-style) ===
_WELL_TEMPERED_RATIOS = [
    1.0000, 1.0594, 1.1224, 1.1892, 1.2599, 1.3348,
    1.4142, 1.4983, 1.5874, 1.6818, 1.7818, 1.8877
]

def well_tempered(n: int) -> float:
    """Well-tempered tuning frequency."""
    semitone = (n - A4_INDEX) % 12
    octaves = (n - A4_INDEX) // 12
    ratio = _WELL_TEMPERED_RATIOS[semitone] * (2 ** octaves)
    return A4_FREQ * ratio / 1.5874  # Normalize A4 = 440


# === Dispatcher ===
TEMPERAMENTS: Dict[str, callable] = {
    "equal": equal_temperament,
    "pythagorean": pythagorean_temperament,
    "werckmeister_iii": werckmeister_iii,
    "neidhardt_iii": neidhardt_iii,
    "well_tempered": well_tempered,
}


def get_frequency(n: int, temperament: str = "equal", base_freq: float = A4_FREQ) -> float:
    """
    Get frequency of a pitch index using selected temperament.
    Args:
        n (int): Pitch index (A0=0)
        temperament (str): One of ['equal', 'pythagorean', 'werckmeister_iii', 'neidhardt_iii', 'well_tempered']
        base_freq (float): Base frequency for A4 (default 440 Hz)
    Returns:
        float: Frequency in Hz
    """
    func = TEMPERAMENTS.get(temperament.lower(), equal_temperament)
    freq = func(n)
    # Adjust to new base A4 frequency if needed
    return freq * (base_freq / A4_FREQ)
