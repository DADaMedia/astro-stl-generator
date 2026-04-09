"""
Astronomisch korrekte Planetenpositionen mit skyfield.
Gibt heliozentrische Positionen (x, y, z) in AE zurück.
"""

from datetime import datetime
from skyfield.api import load
import numpy as np

# Planetennamen in Skyfield-Notation
PLANET_NAMES = [
    "mercury", "venus", "earth", "mars",
    "jupiter barycenter", "saturn barycenter",
    "uranus barycenter", "neptune barycenter"
]

DISPLAY_NAMES = [
    "Merkur", "Venus", "Erde", "Mars",
    "Jupiter", "Saturn", "Uranus", "Neptun"
]

# Relative Planetenradien (Erde = 1.0)
PLANET_RADII = {
    "Merkur":  0.383,
    "Venus":   0.949,
    "Erde":    1.000,
    "Mars":    0.532,
    "Jupiter": 11.21,
    "Saturn":  9.45,
    "Uranus":  4.01,
    "Neptun":  3.88,
}

# Mittlere orbitale Abstände in AE (für gleichmäßige Skalierung der Orbits)
MEAN_DISTANCES_AU = {
    "Merkur":  0.387,
    "Venus":   0.723,
    "Erde":    1.000,
    "Mars":    1.524,
    "Jupiter": 5.203,
    "Saturn":  9.537,
    "Uranus":  19.19,
    "Neptun":  30.07,
}

# Asteroidengürtel: zwischen Mars und Jupiter (ca. 2.2 - 3.2 AE)
ASTEROID_BELT_INNER_AU = 2.2
ASTEROID_BELT_OUTER_AU = 3.2


def get_positions(dt: datetime) -> dict:
    """
    Berechnet heliozentrische Positionen aller Planeten und des Mondes
    für den gegebenen Zeitpunkt.

    Returns dict mit:
      - planets: Liste von {name, x, y, z} in AE
      - moon: {x, y, z} relativ zur Erde in AE
    """
    ts = load.timescale()
    eph = load("de421.bsp")

    t = ts.from_datetime(dt.replace(tzinfo=__import__("datetime").timezone.utc)
                         if dt.tzinfo is None else dt)

    sun = eph["sun"]
    earth = eph["earth"]

    planets = []
    earth_pos = None

    for skyfield_name, display_name in zip(PLANET_NAMES, DISPLAY_NAMES):
        body = eph[skyfield_name]
        pos = (body - sun).at(t).position.au
        entry = {
            "name": display_name,
            "x": float(pos[0]),
            "y": float(pos[1]),
            "z": float(pos[2]),
        }
        planets.append(entry)
        if display_name == "Erde":
            earth_pos = pos

    # Mond: Position relativ zur Sonne
    moon = eph["moon"]
    moon_pos = (moon - sun).at(t).position.au
    moon_entry = {
        "name": "Mond",
        "x": float(moon_pos[0]),
        "y": float(moon_pos[1]),
        "z": float(moon_pos[2]),
    }

    return {
        "planets": planets,
        "moon": moon_entry,
    }


def get_asteroid_belt_points(n: int = 1000, seed: int = 42) -> list:
    """
    Erzeugt n gleichmäßig verteilte Punkte im Asteroidengürtel.
    Gibt Liste von {x, y, z} in AE zurück.
    """
    rng = np.random.default_rng(seed)

    # Gleichmäßige Verteilung im Ring
    r = rng.uniform(ASTEROID_BELT_INNER_AU, ASTEROID_BELT_OUTER_AU, n)
    theta = rng.uniform(0, 2 * np.pi, n)
    # Leichte z-Streuung (Ekliptikebene ±0.2 AE)
    z = rng.uniform(-0.2, 0.2, n)

    points = [
        {"x": float(r[i] * np.cos(theta[i])),
         "y": float(r[i] * np.sin(theta[i])),
         "z": float(z[i])}
        for i in range(n)
    ]
    return points
