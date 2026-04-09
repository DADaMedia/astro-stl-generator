"""
Astronomisch korrekte Kometenpositionen für die letzten ~100 Jahre.
Verwendet Kepler- bzw. Barker-Gleichungen für die Bahnberechnung.
Koordinatensystem: heliozentrisch ekliptikal (J2000), Einheit AU.
"""

import numpy as np
from datetime import datetime, timezone

# Gaußsche Gravitationskonstante: k = sqrt(GM_sun) in AU^(3/2) day^(-1)
K_GAUSS = 0.01720209895

# Bekannte Kometen der letzten ~100 Jahre
# e: Exzentrizität  q: Perihelabstand (AU)  i: Inklination (°)
# Omega: Länge des aufsteigenden Knotens (°)  omega: Argument des Perihels (°)
# T: Periheldurchgang (UTC)  period_days: Umlaufzeit (nur periodische Kometen)
FAMOUS_COMETS = [
    {
        "name": "Halley",
        "e": 0.96714, "q": 0.58598,
        "i": 162.263, "Omega": 58.42, "omega": 111.33,
        "T": datetime(1986, 2, 9, 10, 34, tzinfo=timezone.utc),
        "period_days": 27507,          # ~75.3 Jahre; für jede Erscheinung anwendbar
    },
    {
        "name": "Hale-Bopp",
        "e": 0.99503, "q": 0.91402,
        "i": 89.43, "Omega": 282.47, "omega": 130.59,
        "T": datetime(1997, 4, 1, 12, 0, tzinfo=timezone.utc),
    },
    {
        "name": "Hyakutake",
        "e": 0.99989, "q": 0.23006,
        "i": 124.92, "Omega": 188.05, "omega": 130.17,
        "T": datetime(1996, 5, 1, 0, 0, tzinfo=timezone.utc),
    },
    {
        "name": "NEOWISE",
        "e": 0.99921, "q": 0.29463,
        "i": 128.94, "Omega": 61.01, "omega": 37.28,
        "T": datetime(2020, 7, 3, 12, 0, tzinfo=timezone.utc),
    },
    {
        "name": "West",
        "e": 0.99997, "q": 0.19661,
        "i": 43.07, "Omega": 118.30, "omega": 358.50,
        "T": datetime(1976, 2, 25, 12, 0, tzinfo=timezone.utc),
    },
    {
        "name": "Ikeya-Seki",
        "e": 0.99990, "q": 0.00775,
        "i": 141.86, "Omega": 346.96, "omega": 69.05,
        "T": datetime(1965, 10, 21, 12, 0, tzinfo=timezone.utc),
    },
    {
        "name": "Bennett",
        "e": 0.99596, "q": 0.53760,
        "i": 90.04, "Omega": 224.06, "omega": 354.20,
        "T": datetime(1970, 3, 20, 12, 0, tzinfo=timezone.utc),
    },
    {
        "name": "Kohoutek",
        "e": 0.99999, "q": 0.14240,
        "i": 14.30, "Omega": 258.10, "omega": 38.00,
        "T": datetime(1973, 12, 28, 12, 0, tzinfo=timezone.utc),
    },
    {
        "name": "McNaught",
        "e": 1.00028, "q": 0.17074,
        "i": 77.84, "Omega": 267.41, "omega": 155.98,
        "T": datetime(2007, 1, 12, 12, 0, tzinfo=timezone.utc),
    },
    {
        "name": "Mrkos",
        "e": 0.99999, "q": 0.35500,
        "i": 93.90, "Omega": 215.50, "omega": 176.40,
        "T": datetime(1957, 8, 1, 12, 0, tzinfo=timezone.utc),
    },
    {
        "name": "Arend-Roland",
        "e": 0.99990, "q": 0.31600,
        "i": 119.95, "Omega": 214.70, "omega": 29.00,
        "T": datetime(1957, 4, 8, 12, 0, tzinfo=timezone.utc),
    },
]

# Nur zeigen wenn Heliozentrische Distanz < MAX_AU
MAX_AU = 3.0
# Nur zeigen wenn innerhalb MAX_DAYS vom Perihel
MAX_DAYS = 730


def _solve_kepler(M, e, tol=1e-12):
    """Keplersche Gleichung M = E − e·sin(E) → E (elliptisch)."""
    E = float(M)
    for _ in range(100):
        dE = (M - E + e * np.sin(E)) / (1.0 - e * np.cos(E))
        E += dE
        if abs(dE) < tol:
            break
    return E


def _barker_nu(dt_days, q):
    """Wahre Anomalie für parabolische Bahn via Barkerscher Gleichung."""
    W = 3.0 * K_GAUSS * dt_days / (q ** 1.5 * np.sqrt(2.0))
    # Lösung: s³ + 3s = W  (Kardano)
    y = np.cbrt(W + np.sqrt(W * W + 1.0))
    s = y - 1.0 / y
    return 2.0 * np.arctan(s)


def _xyz(nu, e, q, i_deg, Omega_deg, omega_deg):
    """Heliozentrisch ekliptikale XYZ-Koordinaten (AU) aus Bahnelementen + wahrer Anomalie."""
    i  = np.radians(i_deg)
    Om = np.radians(Omega_deg)
    om = np.radians(omega_deg)

    # Radiusvektor
    r = q * (1.0 + e) / (1.0 + e * np.cos(nu))

    x_orb = r * np.cos(nu)
    y_orb = r * np.sin(nu)

    cos_O, sin_O = np.cos(Om), np.sin(Om)
    cos_o, sin_o = np.cos(om), np.sin(om)
    cos_i, sin_i = np.cos(i),  np.sin(i)

    Px =  cos_O * cos_o - sin_O * sin_o * cos_i
    Py =  sin_O * cos_o + cos_O * sin_o * cos_i
    Pz =  sin_o * sin_i
    Qx = -cos_O * sin_o - sin_O * cos_o * cos_i
    Qy = -sin_O * sin_o + cos_O * cos_o * cos_i
    Qz =  cos_o * sin_i

    return np.array([
        Px * x_orb + Qx * y_orb,
        Py * x_orb + Qy * y_orb,
        Pz * x_orb + Qz * y_orb,
    ])


def get_active_comets(dt: datetime) -> list:
    """
    Berechnet Positionen aktiver Kometen zum Zeitpunkt dt.
    Gibt nur Kometen zurück, die innerhalb MAX_AU der Sonne und
    innerhalb MAX_DAYS des Perihels liegen.

    Rückgabe: Liste von Dicts mit
      name, x, y, z (AU, heliozentrisch), r_au,
      tail_dx/dy/dz (Einheitsvektor weg von Sonne)
    """
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)

    result = []
    for el in FAMOUS_COMETS:
        T        = el["T"]
        dt_days  = (dt - T).total_seconds() / 86400.0
        e        = el["e"]
        q        = el["q"]

        # Periodischen Kometen auf nächste Erscheinung anpassen
        if "period_days" in el:
            P = el["period_days"]
            dt_days = dt_days - round(dt_days / P) * P

        if abs(dt_days) > MAX_DAYS:
            continue

        try:
            if abs(e - 1.0) < 0.005 or e > 1.0:
                nu = _barker_nu(dt_days, q)
            else:
                a = q / (1.0 - e)
                M = K_GAUSS / (a ** 1.5) * dt_days
                E = _solve_kepler(M, e)
                nu = 2.0 * np.arctan2(
                    np.sqrt(1.0 + e) * np.sin(E / 2.0),
                    np.sqrt(1.0 - e) * np.cos(E / 2.0),
                )

            pos   = _xyz(nu, e, q, el["i"], el["Omega"], el["omega"])
            r_au  = float(np.linalg.norm(pos))

            if r_au > MAX_AU or r_au < 1e-6:
                continue

            tail_dir = (pos / r_au).tolist()   # Schweif zeigt von der Sonne weg
            result.append({
                "name":    el["name"],
                "x":       float(pos[0]),
                "y":       float(pos[1]),
                "z":       float(pos[2]),
                "r_au":    r_au,
                "tail_dx": tail_dir[0],
                "tail_dy": tail_dir[1],
                "tail_dz": tail_dir[2],
            })
        except Exception:
            continue

    return result
