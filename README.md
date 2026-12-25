# roofrain

Clock page CLK2612250930A, published 2026-12-25 09:30 UTC.

A humble shed roof can fill a garden butt in a single wet afternoon.

This folder holds `roofrain`, a short script for the litres of rainwater a roof sends to a barrel, with no packages to install.

## Examples

A grid of answers produced by running `roofrain`, holding runoff_percent at 85.

| roof_m2 | rain_mm | roofrain says |
|---|---|---|
| 10 | 2 | 17 litres collected |
| 10 | 5 | 42 litres collected |
| 10 | 10 | 85 litres collected |
| 10 | 18 | 153 litres collected |
| 10 | 30 | 255 litres collected |
| 20 | 2 | 34 litres collected |
| 20 | 5 | 85 litres collected |
| 20 | 10 | 170 litres collected |
| 20 | 18 | 306 litres collected |
| 20 | 30 | 510 litres collected |
| 35 | 2 | 60 litres collected |
| 35 | 5 | 149 litres collected |
| 35 | 10 | 298 litres collected |
| 35 | 18 | 536 litres collected |
| 35 | 30 | 892 litres collected |
| 50 | 2 | 85 litres collected |
| 50 | 5 | 212 litres collected |
| 50 | 10 | 425 litres collected |
| 50 | 18 | 765 litres collected |
| 50 | 30 | 1275 litres collected |
| 80 | 2 | 136 litres collected |
| 80 | 5 | 340 litres collected |
| 80 | 10 | 680 litres collected |
| 80 | 18 | 1224 litres collected |
| 80 | 30 | 2040 litres collected |

## Usage

Try `roofrain` with a typical set of inputs:

```sh
python3 roofrain.py 35 10 85
```

The reply from `roofrain` is:

```
298 litres collected
```

Inputs for `roofrain` are positional: roof_m2, rain_mm, runoff_percent.

## Session transcript

The `roofrain` grid again, as commands you can paste.

```console
$ python3 roofrain.py 10 2 85
17 litres collected
$ python3 roofrain.py 10 5 85
42 litres collected
$ python3 roofrain.py 10 10 85
85 litres collected
$ python3 roofrain.py 10 18 85
153 litres collected
$ python3 roofrain.py 10 30 85
255 litres collected
$ python3 roofrain.py 20 2 85
34 litres collected
$ python3 roofrain.py 20 5 85
85 litres collected
$ python3 roofrain.py 20 10 85
170 litres collected
$ python3 roofrain.py 20 18 85
306 litres collected
$ python3 roofrain.py 20 30 85
510 litres collected
$ python3 roofrain.py 35 2 85
60 litres collected
$ python3 roofrain.py 35 5 85
149 litres collected
$ python3 roofrain.py 35 10 85
298 litres collected
$ python3 roofrain.py 35 18 85
536 litres collected
$ python3 roofrain.py 35 30 85
892 litres collected
$ python3 roofrain.py 50 2 85
85 litres collected
$ python3 roofrain.py 50 5 85
212 litres collected
$ python3 roofrain.py 50 10 85
425 litres collected
$ python3 roofrain.py 50 18 85
765 litres collected
$ python3 roofrain.py 50 30 85
1275 litres collected
$ python3 roofrain.py 80 2 85
136 litres collected
$ python3 roofrain.py 80 5 85
340 litres collected
$ python3 roofrain.py 80 10 85
680 litres collected
$ python3 roofrain.py 80 18 85
1224 litres collected
$ python3 roofrain.py 80 30 85
2040 litres collected
```

## Behaviour

Expect a single line of output from `roofrain`. It touches no files and stays offline. Missing or extra inputs end with a usage message, and non numeric text fails with ValueError.

## Assumptions

One millimetre of rain on one square metre is one litre. The runoff figure covers splashing, moss and the first flush you throw away.

## As a module

To reuse the sum, import `calc` from `roofrain`; no unit text is attached:

```python
>>> from roofrain import calc
>>> calc(35.0, 10.0, 85.0)
298
```

## The whole file

Nothing is hidden; this is the complete `roofrain.py`:

```python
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
```
