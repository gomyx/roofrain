#!/usr/bin/env python3
"""roofrain: litres of rainwater a roof sends to a barrel."""
import sys


def calc(roof_m2, rain_mm, runoff_percent):
    """roofrain takes roof_m2, rain_mm, runoff_percent."""
    return round(roof_m2*rain_mm*runoff_percent/100)


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit("usage: roofrain.py roof_m2 rain_mm runoff_percent")
    roofrain_in = [float(x) for x in sys.argv[1:]]
    print(calc(*roofrain_in), "litres collected")
