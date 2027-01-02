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

Units are named after their symbols, and are available as either attributes or text:

```python
assert 90 * u("km") / u("h") == 90 * u.km / u.h
```

For convenience, `minute`, `day`, `week` and `ohm` work as well as `min`, `d`, `wk` and `Ω`, and so does `u` in the place of `µ`, as in `u.um`. Micrograms can be written as `mcg` too. Text is limited to single units. Combine them with `*`, `/` and `**`.

Define your own units based on any others:

```python
u.define("in", 2.54 * u.cm)
u.define("ft", 12 * u("in"))
u.define("px")                          # something else entirely, unrelated to other units

print((10 * u.ft).to(u.m))              # 3.048 m
print(300 * u.px / u("in"))             # 300 px/in
```

Units have no prefixes unless told otherwise. Pass a set of them to get all the corresponding multiples of the unit. There are `SI` and `IEC`, and you can create your own:

```python
from magorder import Prefixes
from magorder.prefixes import SI

u.define("eV", 1.602176634e-19 * u.J, prefixes=SI)
print((1500 * u.eV).to(u.keV))          # 1.5 keV

# leave some out, or add other ways to write them
u.define("bar", 100_000 * u.Pa, prefixes=SI.without("da", "h").with_aliases({"mc": "µ"}))
print(5 * u.mcbar)                      # 5 µbar

# M is a thousand for the gas industry in the US
u.define("Btu", 1055.05585262 * u.J, prefixes=Prefixes({"M": 1000, "MM": 1_000_000}))
print((1 * u.MMBtu).to(u.MBtu))         # 1000 MBtu
```

To restrict the magnitudes to those that make sense for your use case, create your own `Units` object:

```python
from magorder import Units

lab = Units(minimum="n", maximum="k")
assert lab.nm == u.nm

try:
    lab("Mm")
except ValueError as e:
    print(e)                            # Unit 'Mm' is out of the range of magnitudes allowed
```

Limits apply to prefixes only, so that units without one, as well as `kg`, are always available. Use `""` as a limit to rule out any prefixes smaller, or larger, than the unit itself.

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

Set up the [pre-commit](https://pre-commit.com/) hooks, which run the linters and verify that commit messages follow [Conventional Commits](https://www.conventionalcommits.org/):

    pre-commit install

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
