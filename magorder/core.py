# Copyright (c) 2027, Alexei Znamensky <russoz@gmail.com>
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

# Unit and Quantity are two halves of the same mechanism and use each other's internals.
# pylint: disable=protected-access

from collections.abc import Iterable
from fractions import Fraction
from numbers import Number
from typing import Any, ClassVar, Self

# Symbols and their exponents. Example: m/s^2 is (("m", 1), ("s", -2))
Exponents = tuple[tuple[str, int], ...]


class DimensionError(TypeError):
    """Exception for when units of different dimensions are mixed, as in adding meters to seconds."""


def _is_number(value: Any) -> bool:
    # The first test is redundant, but much faster
    return type(value) in (int, float) or isinstance(value, Number)


def _combine(left: Exponents, right: Exponents, sign: int) -> Exponents:
    result = dict(left)
    for symbol, exponent in right:
        result[symbol] = result.get(symbol, 0) + sign * exponent
    return tuple((s, e) for s, e in result.items() if e)


def _format(exponents: Iterable[tuple[str, int]]) -> str:
    return "·".join(s if e == 1 else f"{s}^{e}" for s, e in exponents)


class Unit:
    """A unit of measurement: what it is called, what it measures and how large it is.

    Units are found in, and added to, a ``Units`` object. They are combined with ``*``, ``/`` and ``**``. Multiplying
    a number by a unit makes a ``Quantity``.

    There is only ever one object for each distinct unit, and these are kept for the lifetime of
    the program. That allows conversion ratios and combined units to be calculated only once.
    """
    __slots__ = ("_den", "_dimension", "_num", "_products", "_quotients", "_ratios", "_symbols")

    _symbols: Exponents
    _dimension: Exponents
    _num: int
    _den: int
    _ratios: dict[int, tuple[int, int]]
    _products: dict[int, "Unit"]
    _quotients: dict[int, "Unit"]

    _instances: ClassVar[dict[tuple[Exponents, Exponents, Fraction], "Unit"]] = {}

    def __new__(cls, symbols: Exponents, dimension: Exponents, scale: Fraction) -> Self:
        """Return the object for a unit. Use ``Units.define()`` to create new units.

        Args:
            symbols (Exponents): symbols used to display the unit.
            dimension (Exponents): the unit expressed in terms of base units.
            scale (Fraction): how many of these base units there are in the unit.
        """
        dimension = tuple(sorted(dimension))
        key = (symbols, dimension, scale)
        unit = cls._instances.get(key)
        if unit is None:
            unit = super().__new__(cls)
            unit._symbols = symbols
            unit._dimension = dimension
            unit._num, unit._den = scale.numerator, scale.denominator
            # These are keyed by id(), which is safe because units are never discarded
            unit._ratios = {}
            unit._products = {}
            unit._quotients = {}
            unit = cls._instances.setdefault(key, unit)
        return unit

    @property
    def scale(self) -> Fraction:
        """How many of the base units there are in this unit. Example: 3600 for an hour."""
        return Fraction(self._num, self._den)

    def decompose(self) -> "Unit":
        """Return the combination of base units measuring the same thing. Example: kg·m/s^2 for N."""
        return Unit(self._dimension, self._dimension, Fraction(1))

    def _ratio(self, target: "Unit") -> tuple[int, int]:
        ratio = self._ratios.get(id(target))
        if ratio is None:
            if not isinstance(target, Unit):
                raise TypeError(f"Expected a unit, got {target!r}")
            if self._dimension != target._dimension:
                raise DimensionError(f"Cannot convert '{self}' to '{target}'")
            scale = self.scale / target.scale
            ratio = self._ratios[id(target)] = (scale.numerator, scale.denominator)
        return ratio

    def __mul__(self, other: Any) -> Any:
        if isinstance(other, Unit):
            result = self._products.get(id(other))
            if result is None:
                result = self._products[id(other)] = Unit(
                    _combine(self._symbols, other._symbols, 1),
                    _combine(self._dimension, other._dimension, 1),
                    self.scale * other.scale)
            return result
        return self.__rmul__(other)

    def __rmul__(self, value: Any) -> Any:
        return _make(value, self) if _is_number(value) else NotImplemented

    def __truediv__(self, other: Any) -> "Unit":
        if not isinstance(other, Unit):
            return NotImplemented
        result = self._quotients.get(id(other))
        if result is None:
            result = self._quotients[id(other)] = Unit(
                _combine(self._symbols, other._symbols, -1),
                _combine(self._dimension, other._dimension, -1),
                self.scale / other.scale)
        return result

    def __rtruediv__(self, value: Any) -> Any:
        return _make(value, self ** -1) if _is_number(value) else NotImplemented

    def __pow__(self, exponent: int) -> "Unit":
        if not isinstance(exponent, int):
            return NotImplemented
        return Unit(tuple((s, e * exponent) for s, e in self._symbols if exponent),
                    tuple((s, e * exponent) for s, e in self._dimension if exponent),
                    self.scale ** exponent)

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Unit):
            return NotImplemented
        return self is other or (self._dimension, self._num, self._den) == (other._dimension, other._num, other._den)

    def __hash__(self) -> int:
        return hash((self._dimension, self._num, self._den))

    def __reduce__(self) -> tuple[Any, ...]:
        return Unit, (self._symbols, self._dimension, self.scale)

    def __str__(self) -> str:
        above = _format((s, e) for s, e in self._symbols if e > 0) or "1"
        below = [(s, -e) for s, e in self._symbols if e < 0]
        if not below:
            return above
        return f"{above}/({_format(below)})" if len(below) > 1 else f"{above}/{_format(below)}"

    def __repr__(self) -> str:
        return f"<Unit {self}>"


class Quantity:
    """A number with a unit. Quantities are immutable.

    Subclasses give a name to what is being measured, and are picked automatically based on the
    unit: ``3 * u.m`` is a ``Length``. Quantities that have no such class are plain ``Quantity``
    objects, whereas results without any dimension, such as a length divided by another length,
    are plain numbers.
    """
    __slots__ = ("_unit", "_value")

    _value: Any
    _unit: Unit

    canonical_unit: Unit | None = None
    _kinds: ClassVar[dict[Exponents, type["Quantity"]]] = {}

    def __init_subclass__(cls, unit: Unit, **kwargs: Any) -> None:
        """Register a subclass as the one to be used for everything measured in the same dimension as ``unit``.

        Args:
            unit (Unit): the canonical unit for this kind of quantity. Example: N for force.

        Raises:
            ValueError: raised if there is a class for that dimension already.
        """
        super().__init_subclass__(**kwargs)
        existing = Quantity._kinds.get(unit._dimension)
        # Running the same definition again is fine, that is routine in notebooks
        if existing and (existing.__module__, existing.__qualname__) != (cls.__module__, cls.__qualname__):
            raise ValueError(f"Cannot use '{unit}' for {cls.__name__}: it is already measured by {existing.__name__}")
        cls.canonical_unit = unit
        Quantity._kinds[unit._dimension] = cls

    def __new__(cls, value: Any, unit: Unit) -> Any:
        """Create an object. ``Length(3, u.m)`` is the same as ``3 * u.m``, except that the unit is verified.

        Args:
            value (Number): the number.
            unit (Unit): the unit.

        Raises:
            DimensionError: raised if the unit does not measure this kind of quantity.
        """
        if not _is_number(value):
            raise TypeError(f"Expected a number, got {value!r}")
        if not isinstance(unit, Unit):
            raise TypeError(f"Expected a unit, got {unit!r}")
        if not unit._dimension:
            raise DimensionError("A quantity must have a dimension, use a plain number instead")
        if cls.canonical_unit is not None and cls.canonical_unit._dimension != unit._dimension:
            raise DimensionError(f"'{unit}' is not a unit of {cls.__name__}")
        return _make(value, unit)

    @property
    def value(self) -> Any:
        """The number, without its unit."""
        return self._value

    @property
    def unit(self) -> Unit:
        """The unit."""
        return self._unit

    def _in(self, unit: Unit) -> Any:
        num, den = self._unit._ratio(unit)
        return self._value * num if den == 1 else self._value * num / den

    def _with(self, value: Any, unit: Unit) -> Self:
        # Shortcut for when the dimension remains the same, hence the class does too
        result = object.__new__(type(self))
        result._value = value
        result._unit = unit
        return result

    def to(self, unit: Unit) -> Self:
        """Convert to another unit.

        Args:
            unit (Unit): the unit to convert to.

        Raises:
            DimensionError: raised if the unit measures something else.
        """
        return self._with(self._in(unit), unit)

    def decompose(self) -> Self:
        """Convert to base units. Example: 5 N becomes 5 kg·m/s^2."""
        return self.to(self._unit.decompose())

    def _base_value(self) -> Any:
        unit = self._unit
        return self._value * unit._num if unit._den == 1 else self._value * unit._num / unit._den

    def __add__(self, other: Any) -> Self:
        if not isinstance(other, Quantity):
            return NotImplemented
        return self._with(self._value + other._in(self._unit), self._unit)

    def __radd__(self, other: Any) -> Self:
        # sum() starts from 0
        return self if _is_number(other) and other == 0 else NotImplemented

    def __sub__(self, other: Any) -> Self:
        if not isinstance(other, Quantity):
            return NotImplemented
        return self._with(self._value - other._in(self._unit), self._unit)

    def __mul__(self, other: Any) -> Any:
        if isinstance(other, Quantity):
            return _make(self._value * other._value, self._unit * other._unit)
        if isinstance(other, Unit):
            return _make(self._value, self._unit * other)
        return self._with(self._value * other, self._unit) if _is_number(other) else NotImplemented

    def __rmul__(self, other: Any) -> Any:
        if isinstance(other, Unit):
            return _make(self._value, other * self._unit)
        return self._with(other * self._value, self._unit) if _is_number(other) else NotImplemented

    def __truediv__(self, other: Any) -> Any:
        if isinstance(other, Quantity):
            return _make(self._value / other._value, self._unit / other._unit)
        if isinstance(other, Unit):
            return _make(self._value, self._unit / other)
        return self._with(self._value / other, self._unit) if _is_number(other) else NotImplemented

    def __rtruediv__(self, other: Any) -> Any:
        if isinstance(other, Unit):
            return _make(1 / self._value, other / self._unit)
        return _make(other / self._value, self._unit ** -1) if _is_number(other) else NotImplemented

    def __pow__(self, exponent: int) -> Any:
        if not isinstance(exponent, int):
            return NotImplemented
        return _make(self._value ** exponent, self._unit ** exponent)

    def __neg__(self) -> Self:
        return self._with(-self._value, self._unit)

    def __pos__(self) -> Self:
        return self

    def __abs__(self) -> Self:
        return self._with(abs(self._value), self._unit)

    def __round__(self, ndigits: int | None = None) -> Self:
        return self._with(round(self._value, ndigits), self._unit)

    def __bool__(self) -> bool:
        return bool(self._value)

    def _comparable(self, other: "Quantity") -> tuple[Any, Any]:
        if self._unit._dimension != other._unit._dimension:
            raise DimensionError(f"Cannot compare '{self._unit}' with '{other._unit}'")
        return self._base_value(), other._base_value()

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Quantity):
            return NotImplemented
        return self._unit._dimension == other._unit._dimension and self._base_value() == other._base_value()

    def __hash__(self) -> int:
        return hash((self._unit._dimension, self._base_value()))

    def __lt__(self, other: Any) -> bool:
        if not isinstance(other, Quantity):
            return NotImplemented
        left, right = self._comparable(other)
        return left < right

    def __le__(self, other: Any) -> bool:
        if not isinstance(other, Quantity):
            return NotImplemented
        left, right = self._comparable(other)
        return left <= right

    def __reduce__(self) -> tuple[Any, ...]:
        return _make, (self._value, self._unit)

    def __format__(self, spec: str) -> str:
        return f"{self._value:{spec}} {self._unit}"

    def __str__(self) -> str:
        return f"{self._value} {self._unit}"

    def __repr__(self) -> str:
        return f"<{type(self).__name__} {self}>"


def _make(value: Any, unit: Unit) -> Any:
    """Return the quantity, or just a number if the unit has no dimension."""
    if not unit._dimension:
        return value * unit._num if unit._den == 1 else value * unit._num / unit._den
    result = object.__new__(Quantity._kinds.get(unit._dimension, Quantity))
    result._value = value
    result._unit = unit
    return result


_defined: dict[str, Unit] = {}


def define(symbol: str, definition: Unit | Quantity | None = None) -> Unit:
    """Define a unit.

    Args:
        symbol (str): symbol for the unit. Example: "min".
        definition (Unit | Quantity | None, optional): what the unit is equal to. Examples: ``60 * u.s``, or ``u.kg * u.m / u.s ** 2``. Defaults to ``None``, which creates a base unit for a dimension of its own.

    Raises:
        ValueError: raised if the symbol is taken by a different unit, or the definition is not positive.

    Returns:
        Unit: the new unit.
    """
    if definition is None:
        dimension, scale = ((symbol, 1),), Fraction(1)
    elif isinstance(definition, Unit):
        dimension, scale = definition._dimension, definition.scale
    elif isinstance(definition, Quantity):
        # Going through str() makes 0.0254 mean exactly that, and not its closest binary fraction
        dimension = definition._unit._dimension
        scale = Fraction(str(definition._value)) * definition._unit.scale
    else:
        raise TypeError(f"Expected a unit or a quantity, got {definition!r}")
    if scale <= 0:
        raise ValueError(f"Unit '{symbol}' must be greater than zero")

    unit = Unit(((symbol, 1),), dimension, scale)
    if _defined.setdefault(symbol, unit) is not unit:
        raise ValueError(f"Unit '{symbol}' is already defined as something else")
    return unit

# code: language=python tabSize=4
