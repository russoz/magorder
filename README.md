magorder
========
[![codecov](https://codecov.io/gh/russoz/magorder/branch/main/graph/badge.svg?token=URMPURMN8S)](https://codecov.io/gh/russoz/magorder)

This library handles numbers with units: it converts them, combines them, and prevents mixing them up.

## Installation

Install it as usual:

    pip install magorder

## Dependencies

This library has no runtime dependencies.

## Usage

Multiply a number by a unit to make a quantity, and use `to()` to convert it:

```python
from magorder import units as u

distance = 100 * u.km
speed = distance / (2 * u.h)

print(speed)                            # 50.0 km/h
print(f"{speed.to(u.m / u.s):.2f}")     # 13.89 m/s
print(1 * u.h + 15 * u.minute)          # 1.25 h
```

Divide by a unit to get a plain number:

```python
assert 90 * u.minute / u.h == 1.5
assert 4096 * u.MiB / u.GiB == 4
```

Mind the parentheses when dividing: `distance / 2 * u.h` is half the distance, multiplied by one hour.

### Units

Units are named after their symbols: `u.km`, `u.kPa`, `u.GiB`. The exceptions are `u.minute`, `u.day` and `u.week`, `u.ohm`, `u` in the place of `µ` (as in `u.um`), and `u.as_` for attoseconds.

Combine units with `*`, `/` and `**`, and define your own based on any others:

```python
from magorder import define

inch = define("in", 2.54 * u.cm)
acre = define("acre", 4046.8564224 * u.m ** 2)
pixel = define("px")                    # something else entirely, unrelated to other units

print((10 * inch).to(u.cm))             # 25.4 cm
print(300 * pixel / inch)               # 300 px/in
```

Conversions are a multiplication by a ratio that is calculated only once, so it makes no difference whether that ratio is a power of 10.

### Kinds of quantities

Each quantity belongs to a class named after what it measures, such as `Length`, `Time`, `Speed` or `Force`. That is determined by the unit, no matter how it came about:

```python
from magorder import DimensionError, Energy, Force, Length

force = 2 * u.kg * (3 * u.m / u.s ** 2)
assert isinstance(force, Force)
assert isinstance(force * (5 * u.m), Energy)

try:
    Length(3, u.s)
except DimensionError as e:
    print(e)                            # 's' is not a unit of Length
```

Each class has a canonical unit, and everything can be decomposed into base units:

```python
print(force.to(Force.canonical_unit))   # 6 N
print((5 * u.kN).decompose())           # 5000 kg·m/s^2
print(u.V.decompose())                  # kg·m^2/(A·s^3)
```

Create a class for anything that does not have one:

```python
from magorder import Quantity

class Jerk(Quantity, unit=u.m / u.s ** 3):
    pass

assert isinstance(3 * u.m / u.s ** 3, Jerk)
```

### Limitations

- Quantities are told apart by their dimensions only. Torque is measured in N·m, hence it is an `Energy`.
- Units are multiples of each other, which leaves out °C and °F. Use `u.K` for temperatures.

See the module tests for more examples.

## Development

This project uses [Poetry](https://python-poetry.org/) to manage dependencies and build the package, and requires Python 3.11 or newer.

Install the project and its development dependencies:

    poetry install --with dev

Run the linter and the tests:

    poetry run pylint magorder
    poetry run pytest -v

Build the package:

    poetry build

Releases are made by running the "Release version" workflow in GitHub Actions, which determines the next version from the [commit messages](https://www.conventionalcommits.org/), updates the changelog, builds the package and publishes it to PyPI: `fix` and `perf` commits make a patch release, `feat` a minor one, and breaking changes a major one. If there are no such commits since the last release, nothing is released.

## License

Check the file [LICENSE](LICENSE).

## Contributions

Feel free to contribute to this code at:

[https://github.com/russoz/magorder](https://github.com/russoz/magorder)
