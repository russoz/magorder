# Copyright (c) 2027, Alexei Znamensky <russoz@gmail.com>
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

"""Sets of prefixes, which are templates for creating multiples of units."""

from collections.abc import Iterator, Mapping
from fractions import Fraction
from math import log10
from typing import Any, NamedTuple
from unicodedata import normalize


class Prefix(NamedTuple):
    """One prefix, such as k for 1000."""
    symbol: str
    factor: Fraction

    @property
    def magnitude(self) -> int:
        """The closest power of 10. Example: 3 for both k (1000) and Ki (1024)."""
        return round(log10(self.factor))


class Prefixes(Mapping[str, Prefix]):
    """A set of prefixes that can be used with a unit.

    Sets are immutable. Combine them with ``|``, and create variations for specific units using
    ``with_aliases()`` and ``without()``.
    """

    def __init__(self, factors: Mapping[str, Any], aliases: Mapping[str, str] | None = None) -> None:
        """Create an object.

        Args:
            factors (Mapping[str, Number]): what each prefix multiplies the unit by. Example: ``{"k": 1000}``.
            aliases (Mapping[str, str] | None, optional): other ways to write these prefixes. Defaults to ``None``. Example: ``{"u": "µ"}``.

        Raises:
            ValueError: raised if a prefix is empty or its factor is not positive, or if an alias is not valid.
        """
        self._prefixes: dict[str, Prefix] = {}
        for symbol, factor in factors.items():
            # Same as in units, 0.1 means exactly that
            prefix = Prefix(symbol, Fraction(str(factor)))
            if not symbol or prefix.factor <= 0:
                raise ValueError(f"Invalid prefix '{symbol}' for {factor}")
            self._prefixes[normalize("NFKC", symbol)] = prefix
        if aliases:
            self._prefixes = self.with_aliases(aliases)._prefixes

    @classmethod
    def _create(cls, prefixes: dict[str, Prefix]) -> "Prefixes":
        result = cls({})
        result._prefixes = prefixes
        return result

    def _find(self, symbol: str) -> Prefix:
        prefix = self.get(normalize("NFKC", symbol))
        if prefix is None:
            raise ValueError(f"Unknown prefix '{symbol}'")
        return prefix

    def with_aliases(self, aliases: Mapping[str, str]) -> "Prefixes":
        """Return a set that has other ways to write some prefixes. Units are still displayed with the original ones.

        Args:
            aliases (Mapping[str, str]): the prefix for each alias. Example: ``{"mc": "µ"}``, for micrograms as mcg.

        Raises:
            ValueError: raised if an alias is empty or taken by a different prefix, or if a prefix is not in the set.
        """
        if "" in aliases:
            raise ValueError("An alias cannot be empty")
        return self | self._create({normalize("NFKC", a): self._find(s) for a, s in aliases.items()})

    def without(self, *symbols: str) -> "Prefixes":
        """Return a set that lacks some prefixes. Removing a prefix removes its aliases, but not the other way around.

        Args:
            symbols (str): prefixes, or aliases, to be removed.

        Raises:
            ValueError: raised if any of these is not in the set.
        """
        names = {normalize("NFKC", s) for s in symbols}
        removed = {p.symbol for p in map(self._find, symbols) if normalize("NFKC", p.symbol) in names}
        return self._create({n: p for n, p in self.items() if n not in names and p.symbol not in removed})

    def __getitem__(self, name: str) -> Prefix:
        return self._prefixes[name]

    def __iter__(self) -> Iterator[str]:
        return iter(self._prefixes)

    def __len__(self) -> int:
        return len(self._prefixes)

    def __or__(self, other: Any) -> "Prefixes":
        if not isinstance(other, Prefixes):
            return NotImplemented
        for name in self.keys() & other.keys():
            if self[name] != other[name]:
                raise ValueError(f"Prefix '{name}' is different in each set")
        return self._create({**self._prefixes, **other._prefixes})

    def __repr__(self) -> str:
        return f"<Prefixes {' '.join(self)}>"


_SI_LARGE = Prefixes({symbol: 10 ** power for symbol, power in (
    ("k", 3), ("M", 6), ("G", 9), ("T", 12), ("P", 15), ("E", 18), ("Z", 21), ("Y", 24), ("R", 27), ("Q", 30),
)})

# There are two characters for micro. The micro sign is the one in keyboards, hence used for
# display, whereas normalizing turns it into the Greek letter, as Python does for identifiers.
SI = Prefixes({symbol: Fraction(10) ** power for symbol, power in (
    ("q", -30), ("r", -27), ("y", -24), ("z", -21), ("a", -18), ("f", -15), ("p", -12), ("n", -9),
    ("\N{MICRO SIGN}", -6), ("m", -3), ("c", -2), ("d", -1), ("da", 1), ("h", 2),
)}, aliases={"u": "\N{MICRO SIGN}"}) | _SI_LARGE

IEC = Prefixes({symbol: 1024 ** power for power, symbol in enumerate(
    ("Ki", "Mi", "Gi", "Ti", "Pi", "Ei", "Zi", "Yi"), start=1)})

# There is no such thing as a millibit
DATA = _SI_LARGE | IEC

# code: language=python tabSize=4
