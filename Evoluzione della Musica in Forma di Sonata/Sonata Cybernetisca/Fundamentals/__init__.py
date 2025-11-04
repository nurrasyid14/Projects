"""
Cybernetisca Sonata Core Library
====================================

A modular framework for representing musical knowledge
through computational models — based on the Note Vector
formalism:

    N = [p, d, a, t]^T

Modules
--------
pitchmap.py      : pitch names ↔ indices ↔ frequency mapping
temperament.py   : tuning systems (Equal, Pythagorean, Well-tempered, etc.)
duration.py      : rhythmic values and temporal modeling
dynamics.py      : dynamics, velocity, and fuzzy intensity mapping
articulation.py  : articulation transformations (staccato, legato, etc.)
note_vector.py   : unified Note Vector structure

Usage Example
--------------
    from sonata import NoteVector

    n = NoteVector("C4", dynamic="mf", articulation="staccato", duration="quaver")
    print(n.as_dict())

This file makes all modules accessible directly under `sonata.*`.
"""

# --- Core Exports ---
from .pitchmap import name_to_pitch, pitch_to_name
from .temperament import *
from .duration import DurationModel
from .dynamics import DynamicFuzzyMap, PhraseDynamics
from .articulation import ArticulationRegistry
from .note_vector import NoteVector

__all__ = [
    "NoteVector",
    "DurationModel",
    "DynamicFuzzyMap",
    "PhraseDynamics",
    "ArticulationRegistry",
    "pythagorean",
    "equal_temperament",
    "werckmeister_iii",
    "neidhardt_iii",
    "well_tempered",
    "get_frequency",
    "name_to_pitch",
    "pitch_to_name",
]

# --- Metadata ---
__version__ = "0.1.0"
__author__ = "Nur Rasyid"
__license__ = ""
__description__ = "Cybernetisca Sonata Core Library — computational representation of musical semantics."
