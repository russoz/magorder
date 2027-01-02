# Copyright (c) 2027, Alexei Znamensky <russoz@gmail.com>
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

from fractions import Fraction
from keyword import iskeyword
from typing import Dict, List, Optional, Tuple, Union
from unicodedata import normalize

from .core import Quantity, Unit, define
from .prefixes import DATA, IEC, SI, Prefix, Prefixes

_NONE = Prefixes({})
_ALL = SI | IEC


def _magnitude(prefix: str) -> int:
    prefix = normalize("NFKC", prefix)
    if prefix and prefix not in _ALL:
        raise ValueError(f"Unknown prefix '{prefix}'")
    return _ALL[prefix].magnitude if prefix else 0


class Units:
    """A collection of units, available by symbol as either attributes or text: ``u.km`` is the same as ``u("km")``.

    Objects can have different limits and units of their own, but what is measured with units
    from one can be used with the others.
    """

    def __init__(self, minimum: Optional[str] = None, maximum: Optional[str] = None) -> None:
        """Create an object.

        Limits apply to prefixes only: units without one, as well as kg, are always available.
        Prefixes are compared by order of magnitude, so that Ki is as large as k.

        Args:
            minimum (Optional[str], optional): smallest SI or IEC prefix allowed, or ``""`` for none smaller than the unit itself. Defaults to no limit.
            maximum (Optional[str], optional): largest SI or IEC prefix allowed, or ``""`` for none larger than the unit itself. Defaults to no limit.

        Raises:
            ValueError: raised if a prefix does not exist, or if the minimum is larger than the maximum.
        """
        if minimum is not None and maximum is not None and _magnitude(minimum) > _magnitude(maximum):
            raise ValueError(f"The minimum magnitude '{minimum}' is larger than the maximum '{maximum}'")
        self._minimum = None if minimum is None else _magnitude(minimum)
        self._maximum = None if maximum is None else _magnitude(maximum)
        self._named: Dict[str, Unit] = {}
        self._prefixes: Dict[str, Prefixes] = {}
        self._cache: Dict[str, Unit] = {}
        self._add_defaults()

    def _add_defaults(self) -> None:
        def add(symbol: str, definition: Union[Unit, Quantity, None] = None,
                prefixes: Optional[Prefixes] = None, alias: Optional[str] = None) -> Unit:
            unit = define(symbol, definition)
            for name in (symbol, alias) if alias else (symbol,):
                self._named[name] = unit
                self._prefixes[name] = prefixes or _NONE
            return unit

        # Base units
        m = add("m", None, SI)
        kg = add("kg")
        s = add("s", None, SI)
        A = add("A", None, SI)
        add("K", None, SI)
        add("mol", None, SI)
        add("cd", None, SI)
        b = add("b", None, DATA)

        # Mass
        add("g", Fraction(1, 1000) * kg, SI.with_aliases({"mc": "µ"}))
        add("t", 1000 * kg)

        # Time
        minute = add("min", 60 * s, alias="minute")
        h = add("h", 60 * minute)
        day = add("d", 24 * h, alias="day")
        add("wk", 7 * day, alias="week")

        # Volume
        add("L", Fraction(1, 1000) * m ** 3, SI)

        # Mechanics
        add("Hz", s ** -1, SI)
        N = add("N", kg * m / s ** 2, SI)
        add("Pa", N / m ** 2, SI)
        J = add("J", N * m, SI)
        W = add("W", J / s, SI)

        # Electromagnetism
        C = add("C", A * s, SI)
        V = add("V", W / A, SI)
        add("F", C / V, SI)
        add("Ω", V / A, SI, alias="ohm")
        add("S", A / V, SI)
        add("Wb", V * s, SI)
        add("T", V * s / m ** 2, SI)
        add("H", V * s / A, SI)

        # Data
        add("B", 8 * b, DATA)

    def _find(self, name: str) -> Optional[Tuple[Optional[Prefix], Unit]]:
        """Return the prefix and the unit for a name, regardless of limits."""
        name = normalize("NFKC", name)
        # Whole names come first: "min" is a minute, no matter what "in" is
        if name in self._named:
            return None, self._named[name]
        for size in range(1, len(name)):
            prefix = self._prefixes.get(name[size:], _NONE).get(name[:size])
            if prefix:
                return prefix, self._named[name[size:]]
        return None

    def _in_range(self, prefix: Prefix) -> bool:
        return ((self._minimum is None or prefix.magnitude >= self._minimum)
                and (self._maximum is None or prefix.magnitude <= self._maximum))

    def __call__(self, name: str) -> Unit:
        """Return a unit by name. Combined units, such as "km/h", are not supported.

        Args:
            name (str): symbol for the unit, including the prefix. Example: "km".

        Raises:
            ValueError: raised if the unit does not exist, or if its prefix is out of range.
        """
        unit = self._cache.get(name)
        if unit is None:
            found = self._find(name)
            if found is None:
                raise ValueError(f"Unknown unit '{name}'")
            prefix, unit = found
            if prefix:
                if not self._in_range(prefix):
                    raise ValueError(f"Unit '{name}' is out of the range of magnitudes allowed")
                unit = define(f"{prefix.symbol}{unit}", prefix.factor * unit)
            self._cache[name] = unit
        return unit

    def __getattr__(self, name: str) -> Unit:
        # Only called for what is not an attribute yet
        if name.startswith("_"):
            raise AttributeError(f"'{type(self).__name__}' object has no attribute '{name}'")
        try:
            unit = self(name)
        except ValueError as e:
            raise AttributeError(str(e)) from None
        setattr(self, name, unit)
        return unit

    def __dir__(self) -> List[str]:
        names = set(self._named)
        for name, prefixes in self._prefixes.items():
            names.update(p + name for p, prefix in prefixes.items() if self._in_range(prefix))
        return sorted({*super().__dir__(), *(n for n in names if n.isidentifier() and not iskeyword(n))})

    def define(self, symbol: str, definition: Union[Unit, Quantity, None] = None,
               prefixes: Optional[Prefixes] = None) -> Unit:
        """Add a unit to this object.

        Args:
            symbol (str): symbol for the unit. Example: "in".
            definition (Union[Unit, Quantity, None], optional): what the unit is equal to. Examples: ``2.54 * u.cm``, or ``u.N * u.m``. Defaults to ``None``, which creates a base unit for a dimension of its own.
            prefixes (Optional[Prefixes], optional): prefixes that can be used with the unit, such as ``prefixes.SI``. Defaults to ``None``, meaning that there are none.

        Raises:
            ValueError: raised if the symbol, with or without prefixes, is taken by a different unit, or the definition is not positive.

        Returns:
            Unit: the new unit.
        """
        name = normalize("NFKC", symbol)
        prefixes = _NONE if prefixes is None else prefixes
        if not isinstance(prefixes, Prefixes):
            raise TypeError(f"Expected a set of prefixes, got {prefixes!r}")
        # Defining the same unit again is fine, and may add prefixes to it
        existing = self._prefixes.get(name, _NONE)
        prefixes = existing | prefixes
        new_names = [p + name for p in prefixes if p not in existing]
        if name not in self._named:
            new_names.append(name)
        for new_name in new_names:
            if self._find(new_name):
                raise ValueError(f"Cannot define '{symbol}': '{new_name}' is a different unit already")
        unit = define(symbol, definition)
        self._named[name] = unit
        self._prefixes[name] = prefixes
        return unit


units = Units()

# code: language=python tabSize=4
