"""
pitchmap.py
-------------------------------------
Pitch mapping utilities for musical note representation.

Aligned with real piano indexing:
A0 → index 0
C4 (Middle C) → index 39
A4 (Concert A) → index 48

Supports Bösendorfer (A0–C8, 88 keys) and
Stuart & Sons (A0–C9, 108 keys) ranges.
Enharmonic equivalents (e.g. A♯ / B♭) are supported.
"""

from typing import List, Dict, Tuple

# 12-tone chromatic pitch classes with enharmonic variants
NOTE_NAMES: List[Tuple[str, ...]] = [
    ("A", "G𝄪", "B♭♭"),
    ("A♯", "B♭", "C♭♭"),
    ("B", "A𝄪", "C♭"),
    ("C", "B♯", "D♭♭"),
    ("C♯", "D♭", "B𝄪"),
    ("D", "C𝄪", "E♭♭"),
    ("D♯", "E♭", "F♭♭"),
    ("E", "D𝄪", "F♭"),
    ("F", "E♯", "G♭♭"),
    ("F♯", "G♭", "E𝄪"),
    ("G", "F𝄪", "A♭♭"),
    ("G♯", "A♭"),
]

def generate_note_names(max_octave: int = 8, include_a0: bool = True) -> list[str]:
    """
    Generate chromatic note names from A0 up to the given octave.
    Args:
        max_octave (int): Highest octave number to include (8 or 9).
        include_a0 (bool): Whether to start from A0.
    Returns:
        list[str]: All note names including enharmonic variants.
    """
    notes: list[str] = []
    start_octave = 0 if include_a0 else 1

    # Start from A0 (index 0)
    for octave in range(start_octave, max_octave + 1):
        for enharmonics in NOTE_NAMES:
            for name in enharmonics:
                # skip if before A0 or beyond C8 (for 88-key)
                if octave == 0 and name in ("A♭", "G", "F♯", "F", "E", "D♯", "D", "C♯", "C"):
                    continue
                notes.append(f"{name}{octave}")
    return notes


def create_pitch_map(max_octave: int = 8) -> Tuple[Dict[str, int], Dict[int, str]]:
    """
    Create bidirectional mappings between note names and integer pitch indices.
    Args:
        max_octave (int): 8 for Bösendorfer (A0–C8), 9 for Stuart & Sons (A0–C9).
    Returns:
        (dict, dict): (PITCH_MAP, REVERSE_PITCH_MAP)
    """
    notes = generate_note_names(max_octave)
    pitch_map = {name: i for i, name in enumerate(notes)}
    reverse_map = {i: name for name, i in pitch_map.items()}
    return pitch_map, reverse_map


# --- Default to Stuart & Sons (A0–C9) ---
PITCH_MAP, REVERSE_PITCH_MAP = create_pitch_map(max_octave=9)


def name_to_pitch(name: str) -> int:
    """
    Convert a note name (e.g. 'C4', 'A♯3', 'B♭2') to its pitch index.
    Returns None if not found.
    """
    return PITCH_MAP.get(name)


def pitch_to_name(index: int) -> str:
    """
    Convert an integer pitch index to its note name (e.g. 39 → 'C4').
    Returns None if out of range.
    """
    return REVERSE_PITCH_MAP.get(index)


def list_all_notes() -> list[tuple[str, int]]:
    """Return a list of (note_name, pitch_index) tuples."""
    return [(name, idx) for name, idx in PITCH_MAP.items()]
