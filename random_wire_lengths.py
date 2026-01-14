#!/bin/env python3

"""
Simple script to calcuate legnths to avoid
for a random wire antenna using a 9:1 UnUn
"""

# Velocity factor of the antenna wire.
VF = 0.97
# Units for the results.
UNITS = "meters"
#UNITS = "feet"

# The speed of light in meters / second.
c = 299_792_458

# Bands to consider; frequencies in kHz.
BANDS = {
        "160M": { "start": 1800, "end": 1875 },
        "80M":  { "start": 3500, "end": 3700 },
        "60M":  { "start": 5351, "end": 5366 },
        "40M":  { "start": 7000, "end": 7300 },
        "30M":  { "start": 10100, "end": 10150 },
        "20M":  { "start": 14000, "end": 14350 },
        "17M":  { "start": 18068, "end": 18168 },
        "15M":  { "start": 21000, "end": 21450 },
        "12M":  { "start": 24890, "end": 24990 },
        "10M":  { "start": 28000, "end": 29700 },
#       "6M":   { "start": 52000, "end": 54000 },
       "6M":   { "start": 50000, "end": 54000 },
        }

def get_wavelength(freq: int) -> float:
    return ((c * VF) / (freq * 1000))

def meters_to_feet(length: float) -> float:
    return length * 3.281

def format_length_string(length: float, units: str) -> str:
    if units == "feet":
        return f'{meters_to_feet(length):<6.2f}'
    else:
        return f'{length:<6.2f}'

def __main__() -> None:
    lens_to_avoid = []
    for band, freq in BANDS.items():
        for div in [1, 2, 4]:
           lens_to_avoid.append((
            f'{band}/{div}',
            get_wavelength(freq["end"])/div,
            get_wavelength(freq["start"])/div,
            ))

    lens_to_avoid_sorted = sorted(lens_to_avoid, key=lambda wl: wl[1])

    print(f'Lengths, in {UNITS}, to avoid.'
            +f'\nBased on a velocity factor of {VF:.2%}.')
    for length in lens_to_avoid_sorted:
        print(f'{format_length_string(length[1], UNITS)}'
            + f' to {format_length_string(length[2], UNITS)} ({length[0]})')

if __name__ == "__main__":
    __main__()
