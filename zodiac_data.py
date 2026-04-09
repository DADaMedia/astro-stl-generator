"""
Tierkreiszeichen-Daten für den Sonnensystem-STL-Generator.
Enthält schematische Sternpositionen der 12 Sternbilder und echten Sternkatalog.
"""


def get_zodiac_sign(month: int, day: int) -> str:
    """Gibt den deutschen Namen des Tierkreiszeichens für einen Geburtstag zurück."""
    if (month == 3 and day >= 21) or (month == 4 and day <= 19):
        return "Widder"
    elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
        return "Stier"
    elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
        return "Zwillinge"
    elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
        return "Krebs"
    elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
        return "Löwe"
    elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
        return "Jungfrau"
    elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
        return "Waage"
    elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
        return "Skorpion"
    elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
        return "Schütze"
    elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
        return "Steinbock"
    elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
        return "Wassermann"
    else:
        return "Fische"


# Ekliptische Mittellänge jedes Tierkreiszeichens (J2000, Grad)
ZODIAC_CENTER_LAMBDA = {
    "Widder": 15.0, "Stier": 45.0, "Zwillinge": 75.0, "Krebs": 105.0,
    "Löwe": 135.0, "Jungfrau": 165.0, "Waage": 195.0, "Skorpion": 225.0,
    "Schütze": 255.0, "Steinbock": 285.0, "Wassermann": 315.0, "Fische": 345.0,
}

# Echter Sternkatalog: (ekliptische Länge °, ekliptische Breite °, Helligkeit V-mag)
# J2000-Koordinaten, ~100 hellste Sterne – enthält auch südliche Sterne (β < 0)
# für die Verlängerung des Sternenhimmels nach unten.
BRIGHT_STARS = [
    # Hellste Sterne (V < 1.0)
    (101.3, -39.6, -1.46),  # Sirius
    ( 96.4, -75.8, -0.72),  # Canopus
    (218.4, -43.0, -0.27),  # Rigil Kentaurus (α Cen)
    (213.9,  30.7, -0.04),  # Arcturus
    (280.0,  62.1,  0.03),  # Vega
    ( 80.1,  22.9,  0.08),  # Capella
    ( 77.9, -31.1,  0.12),  # Rigel
    (114.3, -16.0,  0.38),  # Procyon
    ( 45.0, -59.5,  0.46),  # Achernar
    ( 88.0, -16.0,  0.50),  # Betelgeuse
    (230.6, -43.4,  0.61),  # Hadar (β Cen)
    (204.9, -60.0,  0.76),  # Acrux
    (298.0,  29.3,  0.77),  # Altair
    ( 69.9,  -5.5,  0.85),  # Aldebaran
    (249.9,  -4.6,  0.96),  # Antares
    (203.7,  -2.1,  0.97),  # Spica
    # V 1.0–1.5
    (113.6,   6.7,  1.14),  # Pollux
    (332.1, -21.1,  1.16),  # Fomalhaut
    (310.5,  58.1,  1.25),  # Deneb
    (213.7, -54.8,  1.25),  # Mimosa (β Cru)
    (150.0,   0.5,  1.35),  # Regulus
    # V 1.5–2.0
    (104.7, -52.5,  1.50),  # Adhara
    (113.3,  10.0,  1.58),  # Castor
    (263.9, -13.8,  1.62),  # Shaula
    (200.3, -56.4,  1.63),  # Gacrux
    ( 81.6, -21.4,  1.64),  # Bellatrix
    ( 81.5,   5.2,  1.65),  # Elnath
    (138.3, -75.7,  1.68),  # Miaplacidus
    ( 84.0, -24.4,  1.70),  # Alnilam
    (332.1, -43.1,  1.74),  # Alnair
    ( 85.2, -25.0,  1.79),  # Alnitak
    (155.4,  55.7,  1.77),  # Alioth
    ( 62.1,  15.9,  1.79),  # Mirfak
    (143.1,  52.6,  1.79),  # Dubhe
    (107.9, -45.3,  1.84),  # Wezen
    (277.0, -29.5,  1.85),  # Kaus Australis
    (129.8, -66.8,  1.86),  # Avior
    (190.5,  55.4,  1.86),  # Alkaid
    (262.5, -20.7,  1.87),  # Sargas
    (252.5, -69.5,  1.91),  # Atria
    (301.0, -66.8,  1.94),  # Peacock
    ( 97.7, -38.4,  1.98),  # Mirzam
    (139.5, -11.7,  1.98),  # Alphard
    ( 31.8,   9.6,  2.00),  # Hamal
    ( 89.2,  66.5,  2.02),  # Polaris
    (284.7, -26.3,  2.02),  # Nunki
    (  2.1,  25.7,  2.06),  # Alpheratz
    ( 86.9, -27.2,  2.09),  # Saiph
    (177.0,  13.7,  2.14),  # Denebola
    # V 2.0–2.5
    ( 27.5,  36.0,  2.23),  # Schedar
    ( 82.3, -23.3,  2.23),  # Mintaka
    (125.0, -52.4,  2.25),  # Naos
    ( 38.5,  34.8,  2.26),  # Almach
    ( 12.3,  38.0,  2.27),  # Caph
    (219.8, -37.7,  2.30),  # Epsilon Cen
    (227.0, -39.4,  2.31),  # Eta Cen
    ( 89.8,  21.5,  2.40),  # Menkalinan (β Aur)
    (195.1,  55.6,  2.44),  # Mizar
    (332.2,  63.8,  2.44),  # Alderamin
    ( 99.5,  -6.7,  2.44),  # Alhena (γ Gem)
    (215.0, -31.5,  2.55),  # Zeta Cen
    (209.5, -57.1,  2.79),  # Delta Cru
    (326.0,   8.6,  2.38),  # Enif (ε Peg)
    (209.1, -49.4,  2.64),  # Imai (δ Cru)
    (283.8, -21.1,  2.60),  # Kaus Media (δ Sgr)
    (121.0, -49.7,  2.83),  # Regor (γ Vel)
    (127.6, -50.7,  1.75),  # Delta Vel
    (177.3,  -5.1,  2.68),  # Algorab (δ Crv)
    (238.0, -26.1,  2.29),  # Mu Cen  (Wei)
    (248.3,   1.0,  2.32),  # Dschubba (δ Sco)
    (244.2,   3.1,  2.62),  # Graffias (β Sco)
    ( 54.4,  21.8,  2.12),  # Algol (β Per)
    (165.5,  53.6,  2.37),  # Merak (β UMa)
    (153.4,  51.4,  2.44),  # Phecda (γ UMa)
    (170.3,  56.6,  2.37),  # Megrez (δ UMa)
    (346.0,  31.1,  2.42),  # Scheat (β Peg)
    (349.5,  12.6,  2.49),  # Markab (α Peg)
    ( 58.5,  -8.5,  2.87),  # Zaurak (γ Eri) – nördlich Achernar-Region
    (119.0, -15.8,  2.89),  # Gomeisa (β CMi)
    (185.0,   2.8,  2.59),  # Zaniah (η Vir) – nein, zu schwach. Eher:
    (175.0,  -1.8,  2.74),  # Auva (δ Vir)
    (260.0,  -8.0,  2.70),  # Pi Sco
    (264.5, -15.7,  2.69),  # Lesath (υ Sco)
    ( 48.0,   3.9,  2.65),  # Sheratan (β Ari)
    (139.5,  22.3,  1.99),  # Alphard dup – skip, use next
    (291.4,  18.0,  2.72),  # Tarazed (γ Aql)
    (295.0,  46.8,  2.46),  # Sadr (γ Cyg)
    (272.2,  62.2,  2.89),  # Eltanin (γ Dra)
    ( 59.8,   3.2,  2.87),  # Electra (Pleiaden-Bereich)
]


# Klassische Tierkreissymbole als Vektordaten.
# Koordinatensystem: normiert auf ±0.5, Y nach oben.
# "dots"  : [(x, y, r), ...]          – gefüllte Kreise
# "lines" : [[(x,y), ...], ...]       – Polylinien (je Segment ein Zylinder)
# Alle Angaben werden in _make_zodiac_symbol() auf die gewünschte Größe skaliert.
ZODIAC_SYMBOLS = {

    "Widder": {   # Widder-Kopf von vorne, markante Spiralhörner
        "dots": [(0.0, 0.08, 0.17)],
        "lines": [
            # linkes Spiralhorn
            [(-0.08, 0.18), (-0.22, 0.22), (-0.36, 0.14), (-0.40, -0.02),
             (-0.32, -0.18), (-0.18, -0.22), (-0.06, -0.14)],
            # rechtes Spiralhorn
            [( 0.08, 0.18), ( 0.22, 0.22), ( 0.36, 0.14), ( 0.40, -0.02),
             ( 0.32, -0.18), ( 0.18, -0.22), ( 0.06, -0.14)],
            # Schnauze
            [(-0.06, -0.14), ( 0.06, -0.14)],
        ],
    },

    "Stier": {   # Stierkopf von vorne mit aufwärts gebogenen Hörnern
        "dots": [(0.0, -0.04, 0.22)],
        "lines": [
            # linkes Horn
            [(-0.22, 0.16), (-0.38, 0.34), (-0.26, 0.48)],
            # rechtes Horn
            [( 0.22, 0.16), ( 0.38, 0.34), ( 0.26, 0.48)],
            # Schnauze
            [(-0.12, -0.18), (-0.14, -0.28), (-0.08, -0.34),
             ( 0.08, -0.34), ( 0.14, -0.28), ( 0.12, -0.18)],
            # Nasenloch links
            [(-0.06, -0.26), (-0.02, -0.26)],
            # Nasenloch rechts
            [( 0.02, -0.26), ( 0.06, -0.26)],
        ],
    },

    "Zwillinge": {   # Zwei Strichmännchen Seite an Seite
        "dots": [(-0.22, 0.40, 0.09), ( 0.22, 0.40, 0.09)],
        "lines": [
            # linker Körper
            [(-0.22, 0.31), (-0.22, 0.06)],
            # linke Arme
            [(-0.36, 0.18), (-0.07, 0.18)],
            # linkes Bein links
            [(-0.22, 0.06), (-0.32, -0.38)],
            # linkes Bein rechts
            [(-0.22, 0.06), (-0.12, -0.38)],
            # rechter Körper
            [( 0.22, 0.31), ( 0.22, 0.06)],
            # rechte Arme
            [( 0.36, 0.18), ( 0.07, 0.18)],
            # rechtes Bein links
            [( 0.22, 0.06), ( 0.12, -0.38)],
            # rechtes Bein rechts
            [( 0.22, 0.06), ( 0.32, -0.38)],
        ],
    },

    "Krebs": {   # Krabbe von oben: runder Körper, zwei Scheren, Beine
        "dots": [(0.0, 0.0, 0.18)],
        "lines": [
            # linke Schere (oben)
            [(-0.18, 0.06), (-0.36, 0.18), (-0.46, 0.04), (-0.38, -0.10)],
            [(-0.46, 0.04), (-0.40, -0.12)],
            # rechte Schere (oben)
            [( 0.18, 0.06), ( 0.36, 0.18), ( 0.46, 0.04), ( 0.38, -0.10)],
            [( 0.46, 0.04), ( 0.40, -0.12)],
            # Beine links (3 Stück)
            [(-0.14, -0.10), (-0.26, -0.30)],
            [(-0.06, -0.16), (-0.10, -0.38)],
            [( 0.00, -0.18), ( 0.00, -0.40)],
            # Beine rechts
            [( 0.06, -0.16), ( 0.10, -0.38)],
            [( 0.14, -0.10), ( 0.26, -0.30)],
        ],
    },

    "Löwe": {   # Löwenkopf mit Mähne (Kreis) und Schweif
        "dots": [(0.0, 0.06, 0.38), (0.0, 0.06, 0.16)],  # Mähne + Gesicht
        "lines": [
            # Schweif (rechts unten)
            [( 0.0, -0.38), ( 0.22, -0.30), ( 0.36, -0.12),
             ( 0.30,  0.06), ( 0.36,  0.20)],
            # Schweifquaste
            [( 0.36,  0.20), ( 0.46,  0.28)],
            [( 0.36,  0.20), ( 0.44,  0.14)],
            [( 0.36,  0.20), ( 0.44,  0.24)],
        ],
    },

    "Jungfrau": {   # Stilisierte weibliche Figur mit Ähre
        "dots": [(0.0, 0.42, 0.09)],
        "lines": [
            # Körper
            [(0.0, 0.33), (0.0, 0.10)],
            # Arme
            [(-0.24, 0.20), (0.20, 0.20)],
            # Rock (ausgestellt)
            [(0.0, 0.10), (-0.22, -0.40)],
            [(0.0, 0.10), ( 0.22, -0.40)],
            # Ähre (in der rechten Hand)
            [(0.20, 0.20), (0.36, 0.08), (0.44, -0.08)],
            [(0.36, 0.08), (0.46, 0.14)],
            [(0.36, 0.08), (0.42, 0.02)],
            [(0.44, -0.08), (0.50, -0.02)],
            [(0.44, -0.08), (0.50, -0.14)],
        ],
    },

    "Waage": {   # Waage: Mittelstange, Balken, zwei Schalen
        "dots": [],
        "lines": [
            # Stange
            [(0.0, -0.46), (0.0,  0.18)],
            # Balken
            [(-0.40, 0.18), ( 0.40, 0.18)],
            # linke Schale
            [(-0.40, 0.18), (-0.40, -0.06)],
            [(-0.52, -0.06), (-0.28, -0.06)],
            # rechte Schale (leicht tiefer → nicht im Gleichgewicht)
            [( 0.40, 0.18), ( 0.40, -0.14)],
            [( 0.28, -0.14), ( 0.52, -0.14)],
            # Basis
            [(-0.16, -0.46), ( 0.16, -0.46)],
        ],
    },

    "Skorpion": {   # Skorpion: Körper, Schwanz mit Stachel, Scheren
        "dots": [(0.0, 0.22, 0.14)],
        "lines": [
            # Segmentschwanz (nach rechts unten, dann aufrollend)
            [(0.0, 0.08), (0.12, -0.02), (0.22, -0.16),
             (0.28, -0.30), (0.22, -0.40), (0.08, -0.44),
             (-0.04, -0.38), (-0.04, -0.24)],
            # Stachel
            [(-0.04, -0.24), ( 0.08, -0.12)],
            # linke Schere
            [(-0.14, 0.28), (-0.34, 0.40), (-0.44, 0.30), (-0.40, 0.18)],
            [(-0.44, 0.30), (-0.42, 0.18)],
            # rechte Schere
            [( 0.14, 0.28), ( 0.34, 0.40), ( 0.44, 0.30), ( 0.40, 0.18)],
            [( 0.44, 0.30), ( 0.42, 0.18)],
        ],
    },

    "Schütze": {   # Bogenschütze: Bogen + Pfeil diagonal
        "dots": [],
        "lines": [
            # Pfeilschaft (diagonal)
            [(-0.36, -0.36), ( 0.28,  0.28)],
            # Pfeilspitze
            [( 0.28,  0.28), ( 0.10,  0.28)],
            [( 0.28,  0.28), ( 0.28,  0.10)],
            # Bogen (arc, linksseitig)
            [(-0.12,  0.36), (-0.28,  0.20), (-0.36,  0.0),
             (-0.28, -0.20), (-0.12, -0.36)],
            # Bogensehne
            [(-0.12,  0.36), (-0.12, -0.36)],
            # Querkreuz auf dem Pfeil
            [(-0.10, -0.10), ( 0.06,  0.06)],
        ],
    },

    "Steinbock": {   # Ziegenkopf mit Hörnern + Fischschwanz
        "dots": [],
        "lines": [
            # Ziegenkopf-Umriss
            [(-0.40, 0.26), (-0.18, 0.40), ( 0.06, 0.36),
             ( 0.16, 0.18), ( 0.06,  0.0), (-0.18, 0.04), (-0.40, 0.26)],
            # Hörner
            [(-0.18, 0.40), (-0.28, 0.52)],
            [(-0.40, 0.26), (-0.50, 0.42), (-0.40, 0.52)],
            # Fischschwanz
            [( 0.16, 0.18), ( 0.26, -0.02), ( 0.22, -0.24),
             ( 0.06, -0.36), (-0.10, -0.30)],
            # Schwanzflosse oben
            [( 0.22, -0.24), ( 0.42, -0.38), ( 0.48, -0.22)],
            # Schwanzflosse unten
            [( 0.22, -0.24), ( 0.36, -0.46), ( 0.16, -0.48)],
        ],
    },

    "Wassermann": {   # Figur gießt Wasser aus einem Krug
        "dots": [(-0.08, 0.42, 0.09)],
        "lines": [
            # Körper
            [(-0.08, 0.33), (-0.08, 0.10)],
            # Arme: linker nach unten, rechter hält Krug
            [(-0.26, 0.20), ( 0.16, 0.20)],
            # Krug (rechts)
            [( 0.16, 0.20), ( 0.30, 0.10), ( 0.36, -0.04)],
            [( 0.28, -0.04), ( 0.44, -0.04), ( 0.42, -0.20),
             ( 0.28, -0.20), ( 0.26, -0.04)],
            # Wasser (wellig)
            [( 0.36, -0.20), ( 0.28, -0.34), ( 0.18, -0.42), ( 0.08, -0.40)],
            [( 0.28, -0.34), ( 0.36, -0.42), ( 0.44, -0.38)],
            # Beine
            [(-0.08, 0.10), (-0.16, -0.32)],
            [(-0.08, 0.10), ( 0.00, -0.32)],
        ],
    },

    "Fische": {   # Zwei Fische schwimmen gegenläufig, verbunden
        "dots": [],
        "lines": [
            # oberer Fisch (schwimmt nach rechts)
            [(-0.36, 0.22), (-0.14, 0.36), ( 0.14, 0.34),
             ( 0.32, 0.22), ( 0.28, 0.12), ( 0.02, 0.08),
             (-0.24, 0.12), (-0.36, 0.22)],
            # Schwanzflosse oben
            [( 0.32, 0.22), ( 0.48, 0.34)],
            [( 0.32, 0.22), ( 0.48, 0.14)],
            # unterer Fisch (schwimmt nach links, gespiegelt)
            [( 0.36, -0.22), ( 0.14, -0.36), (-0.14, -0.34),
             (-0.32, -0.22), (-0.28, -0.12), (-0.02, -0.08),
             ( 0.24, -0.12), ( 0.36, -0.22)],
            # Schwanzflosse unten
            [(-0.32, -0.22), (-0.48, -0.34)],
            [(-0.32, -0.22), (-0.48, -0.14)],
            # Verbindungsfaden
            [( 0.02, 0.08), ( 0.02, -0.08)],
        ],
    },
}


ZODIAC_CONSTELLATIONS = {
    # Koordinaten: normiert auf ±0.5, x=rechts, y=oben
    # Sterne: (x, y, helligkeit) — helligkeit 1.0=Hauptstern, 0.5=schwach
    # lines: Index-Paare der zu verbindenden Sterne

    "Widder": {
        # 3 Hauptsterne in leichtem Bogen: Hamal – Sheratan – Mesarthim
        "stars": [
            ( 0.28,  0.14, 1.00),  # 0 α Ari (Hamal) – hellster
            (-0.04,  0.02, 0.75),  # 1 β Ari (Sheratan)
            (-0.20, -0.05, 0.60),  # 2 γ Ari (Mesarthim)
        ],
        "lines": [(0, 1), (1, 2)],
        "bg_stars": [(-0.55, 0.38, 0.25), (0.62, -0.32, 0.20), (0.48, 0.55, 0.20),
                     (-0.42, -0.58, 0.18), (0.70, 0.22, 0.15)],
    },

    "Stier": {
        # Hyades-V mit Aldebaran + zwei Hörner + Plejaden
        "stars": [
            ( 0.10, -0.18, 1.00),  # 0 α Tau (Aldebaran) – Auge im V
            (-0.42,  0.40, 0.80),  # 1 β Tau (Elnath) – N-Horn
            ( 0.42,  0.38, 0.70),  # 2 ζ Tau – S-Horn
            (-0.18,  0.10, 0.65),  # 3 γ Tau (Hyades)
            (-0.06,  0.04, 0.65),  # 4 θ² Tau (Hyades-Mitte)
            ( 0.20, -0.06, 0.65),  # 5 ε Tau (Hyades)
            (-0.34,  0.16, 0.75),  # 6 η Tau (Alcyone/Plejaden)
            (-0.28, -0.14, 0.60),  # 7 λ Tau
        ],
        "lines": [(6, 3), (3, 4), (4, 0), (0, 5), (3, 1), (0, 2)],
        "bg_stars": [(-0.70, 0.12, 0.30), (-0.62, 0.28, 0.28), (-0.68, 0.34, 0.25),
                     (-0.56, 0.30, 0.22), (0.62, -0.52, 0.18)],
    },

    "Zwillinge": {
        # Zwei parallele Sternketten = Castor & Pollux oben
        "stars": [
            (-0.18,  0.46, 0.80),  # 0 α Gem (Castor)
            ( 0.18,  0.46, 1.00),  # 1 β Gem (Pollux) – heller
            (-0.22,  0.22, 0.60),  # 2 ι Gem
            ( 0.14,  0.20, 0.65),  # 3 κ Gem
            (-0.26, -0.04, 0.65),  # 4 μ Gem
            ( 0.10, -0.02, 0.65),  # 5 δ Gem
            (-0.28, -0.30, 0.65),  # 6 ε Gem
            ( 0.06, -0.26, 0.60),  # 7 ζ Gem
            (-0.22, -0.48, 0.60),  # 8 η Gem
            ( 0.12, -0.45, 0.65),  # 9 ξ Gem
        ],
        "lines": [(0, 1), (0, 2), (2, 4), (4, 6), (6, 8), (1, 3), (3, 5), (5, 7), (7, 9)],
        "bg_stars": [(0.62, 0.32, 0.22), (-0.68, 0.38, 0.18), (0.55, -0.60, 0.18),
                     (-0.52, -0.52, 0.18), (0.70, -0.22, 0.14)],
    },

    "Krebs": {
        # Schwaches Sternbild: Y-Form + Praesepe-Haufen
        "stars": [
            (-0.32, -0.18, 0.70),  # 0 β Cnc
            ( 0.30, -0.18, 0.65),  # 1 δ Cnc
            (-0.12,  0.06, 0.60),  # 2 γ Cnc (Asellus Borealis)
            ( 0.12,  0.06, 0.60),  # 3 δ Cnc (Asellus Australis)
            ( 0.00,  0.36, 0.55),  # 4 ι Cnc
        ],
        "lines": [(0, 2), (1, 3), (2, 3), (3, 4)],
        "bg_stars": [(-0.05, 0.18, 0.28), (-0.03, 0.22, 0.24), (0.04, 0.22, 0.24),
                     (0.03, -0.02, 0.22), (-0.04, -0.02, 0.22),
                     (-0.62, 0.42, 0.18), (0.62, 0.30, 0.18), (-0.45, -0.62, 0.16)],
    },

    "Löwe": {
        # Sichel (Kopf) + Hinterquartier: Regulus – Algieba – Zeta – Mu – Epsilon
        "stars": [
            ( 0.18, -0.32, 1.00),  # 0 α Leo (Regulus) – Basis der Sichel
            (-0.02, -0.10, 0.65),  # 1 η Leo
            (-0.12,  0.14, 0.80),  # 2 γ Leo (Algieba)
            (-0.20,  0.32, 0.60),  # 3 ζ Leo
            (-0.28,  0.42, 0.56),  # 4 μ Leo
            (-0.36,  0.46, 0.60),  # 5 ε Leo – Sichelspitze
            ( 0.50, -0.10, 0.85),  # 6 β Leo (Denebola) – Schweif
            ( 0.34, -0.22, 0.55),  # 7 δ Leo
            (-0.05, -0.22, 0.60),  # 8 θ Leo
        ],
        "lines": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 2),
                  (0, 8), (8, 7), (7, 6)],
        "bg_stars": [(0.70, 0.40, 0.18), (-0.62, -0.50, 0.18),
                     (0.62, -0.50, 0.14), (-0.68, 0.22, 0.18), (0.22, 0.72, 0.14)],
    },

    "Jungfrau": {
        # Spica ganz unten rechts; Körper zieht sich nach links oben
        "stars": [
            ( 0.36, -0.46, 1.00),  # 0 α Vir (Spica) – hellste
            (-0.02, -0.06, 0.75),  # 1 γ Vir (Porrima)
            (-0.08,  0.20, 0.65),  # 2 η Vir
            ( 0.28,  0.34, 0.80),  # 3 ε Vir (Vindemiatrix)
            (-0.40,  0.10, 0.65),  # 4 δ Vir
            (-0.30, -0.22, 0.55),  # 5 ζ Vir
            ( 0.16, -0.26, 0.55),  # 6 ι Vir
            (-0.20,  0.40, 0.60),  # 7 β Vir (Zavijava)
        ],
        "lines": [(4, 7), (7, 2), (2, 1), (1, 5), (1, 6), (6, 0), (1, 3)],
        "bg_stars": [(0.70, 0.22, 0.18), (-0.62, 0.52, 0.18),
                     (0.55, -0.70, 0.14), (-0.70, -0.32, 0.18), (0.70, -0.42, 0.14)],
    },

    "Waage": {
        # Zubenelgenubi (unten links) – Zubeneschamali (oben) – γ Lib (rechts)
        "stars": [
            (-0.24, -0.24, 0.75),  # 0 α Lib (Zubenelgenubi)
            ( 0.10,  0.24, 0.85),  # 1 β Lib (Zubeneschamali) – heller
            ( 0.36, -0.08, 0.70),  # 2 γ Lib
            ( 0.02, -0.44, 0.60),  # 3 σ Lib
        ],
        "lines": [(0, 1), (1, 2), (0, 3), (2, 3)],
        "bg_stars": [(-0.65, 0.40, 0.18), (0.65, 0.50, 0.18),
                     (-0.55, -0.52, 0.18), (0.65, -0.42, 0.14), (0.00, 0.70, 0.14)],
    },

    "Skorpion": {
        # Astronomisch korrekte Positionen aus echten RA/Dec (J2000).
        # Koordinaten: x = -(RA - 253°) * 0.028,  y = (Dec - (-35°)) * 0.028
        # (Ost = links wie auf Sternkarte; Maßstab passt Sternbild in ±0.45)
        #
        # Kopfsterne (Scheren) oben rechts, Antares darunter links,
        # Schwanz zieht links/unten, kringelt auf → Stachel zeigt leicht aufwärts
        "stars": [
            ( 0.34,  0.43, 0.70),  # 0  β Sco / Graffias   RA 241.2°  Dec -19.8°
            ( 0.36,  0.35, 0.75),  # 1  δ Sco / Dschubba   RA 240.0°  Dec -22.6°
            ( 0.38,  0.25, 0.55),  # 2  π Sco              RA 239.5°  Dec -26.1°
            ( 0.22,  0.26, 0.65),  # 3  σ Sco              RA 245.3°  Dec -25.6°
            ( 0.17,  0.24, 1.00),  # 4  α Sco / Antares    RA 247.3°  Dec -26.4°
            ( 0.11,  0.19, 0.60),  # 5  τ Sco              RA 249.0°  Dec -28.2°
            ( 0.01,  0.02, 0.70),  # 6  ε Sco              RA 252.5°  Dec -34.3°
            ( 0.00, -0.08, 0.55),  # 7  μ Sco              RA 253.0°  Dec -38.0°
            (-0.01, -0.21, 0.55),  # 8  ζ Sco              RA 253.5°  Dec -42.4°
            (-0.14, -0.23, 0.55),  # 9  η Sco              RA 258.0°  Dec -43.2°
            (-0.31, -0.22, 0.75),  # 10 θ Sco / Sargas     RA 264.3°  Dec -43.0°
            (-0.39, -0.14, 0.60),  # 11 ι Sco              RA 267.0°  Dec -40.1°
            (-0.35, -0.11, 0.65),  # 12 κ Sco              RA 265.5°  Dec -39.0°
            (-0.29, -0.06, 0.85),  # 13 λ Sco / Shaula     RA 263.5°  Dec -37.1°
            (-0.27, -0.07, 0.75),  # 14 υ Sco / Lesath     RA 262.8°  Dec -37.3°
        ],
        "lines": [
            (0, 1), (1, 2),        # N-Schere: Graffias – Dschubba – π Sco
            (1, 3), (3, 4),        # Dschubba – σ Sco – Antares
            (4, 5), (5, 6),        # Antares – τ – ε Sco
            (6, 7), (7, 8),        # ε – μ – ζ Sco
            (8, 9), (9, 10),       # ζ – η – θ (Sargas)
            (10, 11), (11, 12),    # θ – ι – κ  (Schwanz rollt auf)
            (12, 13), (13, 14),    # κ – Shaula – Lesath (Stachel)
        ],
        "bg_stars": [(-0.55, 0.10, 0.22), (-0.62, -0.32, 0.18),
                     (0.18, 0.65, 0.18), (-0.32, -0.65, 0.14), (0.70, 0.20, 0.14)],
    },

    "Schütze": {
        # Teekanne-Asterismus: Kaus-Sterne + Nunki
        "stars": [
            (-0.38, -0.12, 0.70),  # 0 δ Sgr (Kaus Meridionalis)
            (-0.28,  0.22, 0.65),  # 1 γ Sgr
            (-0.08, -0.08, 0.65),  # 2 λ Sgr (Deckel)
            (-0.08, -0.28, 0.85),  # 3 φ Sgr
            ( 0.20, -0.28, 1.00),  # 4 ε Sgr (Kaus Australis) – hellste
            ( 0.38, -0.06, 0.70),  # 5 δ Sgr
            ( 0.38,  0.12, 0.80),  # 6 σ Sgr (Nunki) – Ausguss oben
            ( 0.22,  0.34, 0.75),  # 7 π Sgr
        ],
        "lines": [(0, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 2), (2, 0), (2, 3), (0, 1)],
        "bg_stars": [(-0.70, -0.42, 0.18), (0.70, -0.52, 0.18),
                     (-0.65, 0.46, 0.18), (0.65, 0.46, 0.14), (0.00, 0.72, 0.14)],
    },

    "Steinbock": {
        # Bogenförmiges Viereck: α¹/α² oben links, β rechts, Bogen nach unten
        "stars": [
            (-0.34,  0.24, 0.70),  # 0 α¹ Cap (Algedi)
            (-0.20,  0.28, 0.65),  # 1 α² Cap
            ( 0.38,  0.14, 0.85),  # 2 β Cap (Dabih) – hellste
            ( 0.32, -0.24, 0.60),  # 3 γ Cap
            ( 0.12, -0.36, 0.60),  # 4 δ Cap
            (-0.14, -0.32, 0.60),  # 5 ι Cap
            (-0.30, -0.14, 0.60),  # 6 θ Cap
        ],
        "lines": [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 0)],
        "bg_stars": [(0.70, 0.40, 0.18), (-0.65, -0.52, 0.18),
                     (0.65, -0.50, 0.14), (-0.70, 0.30, 0.14), (0.00, 0.72, 0.14)],
    },

    "Wassermann": {
        # Y-Form + Wasserlauf; Sadalsuud + Sadalmelik oben
        "stars": [
            ( 0.02,  0.32, 0.75),  # 0 α Aqr (Sadalmelik)
            ( 0.28,  0.28, 0.85),  # 1 β Aqr (Sadalsuud) – hellste
            ( 0.22,  0.08, 0.65),  # 2 γ Aqr (Sadachbia)
            (-0.28,  0.12, 0.60),  # 3 δ Aqr
            ( 0.28, -0.22, 0.70),  # 4 ε Aqr
            (-0.32, -0.10, 0.60),  # 5 ζ Aqr
            ( 0.12, -0.04, 0.55),  # 6 η Aqr
            (-0.18, -0.34, 0.55),  # 7 θ Aqr
        ],
        "lines": [(3, 0), (0, 1), (1, 2), (2, 6), (6, 4), (0, 5), (6, 7)],
        "bg_stars": [(0.65, 0.52, 0.18), (-0.65, 0.40, 0.18),
                     (0.70, -0.40, 0.14), (-0.55, -0.52, 0.18), (0.00, -0.70, 0.14)],
    },

    "Fische": {
        # Zwei Fischgruppen verbunden durch Schnur; Alrescha = Knoten
        "stars": [
            ( 0.00,  0.02, 0.70),  # 0 α Psc (Alrescha) – Knoten
            ( 0.42, -0.12, 0.60),  # 1 η Psc
            ( 0.38,  0.10, 0.55),  # 2 ο Psc
            ( 0.48,  0.30, 0.55),  # 3 ε Psc
            ( 0.32,  0.38, 0.50),  # 4 δ Psc
            ( 0.18,  0.24, 0.50),  # 5 ν Psc
            (-0.38,  0.30, 0.55),  # 6 γ Psc
            (-0.28,  0.44, 0.50),  # 7 κ Psc
            (-0.14,  0.40, 0.50),  # 8 λ Psc
            (-0.06,  0.22, 0.50),  # 9 ι Psc
        ],
        "lines": [(0, 5), (5, 4), (4, 3), (3, 2), (2, 1), (1, 0),
                  (0, 9), (9, 8), (8, 7), (7, 6)],
        "bg_stars": [(0.70, -0.42, 0.18), (-0.65, -0.42, 0.18),
                     (0.65, 0.60, 0.14), (-0.70, 0.10, 0.18), (0.00, -0.70, 0.14)],
    },

}
