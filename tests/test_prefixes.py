# Copyright (c) 2027, Alexei Znamensky <russoz@gmail.com>
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

from fractions import Fraction

import pytest

from magorder import Prefixes
from magorder.prefixes import DATA, IEC, SI


def test_prefixes():
    prefixes = Prefixes({"k": 1000, "d": 0.1}, aliases={"K": "k"})
    assert list(prefixes) == ["k", "d", "K"]
    assert prefixes["k"].factor == 1000
    assert prefixes["d"].factor == Fraction(1, 10)
    assert prefixes["K"] is prefixes["k"]
    assert repr(prefixes) == "<Prefixes k d K>"


def test_invalid():
    with pytest.raises(ValueError):
        Prefixes({"": 1000})
    with pytest.raises(ValueError):
        Prefixes({"k": 0})
    with pytest.raises(ValueError):
        Prefixes({"k": 1000}, aliases={"K": "x"})


@pytest.mark.parametrize("micro", ["u", "\u00b5", "\u03bc"])
def test_with_aliases(micro):
    prefixes = SI.with_aliases({"mc": micro})
    assert prefixes["mc"] is SI["u"]
    assert "mc" not in SI


@pytest.mark.parametrize("aliases", [{"": "k"}, {"K": "x"}, {"M": "k"}])
def test_with_aliases_invalid(aliases):
    with pytest.raises(ValueError):
        SI.with_aliases(aliases)


def test_without():
    assert set(SI) - set(SI.without("da", "h")) == {"da", "h"}
    assert "da" in SI
    with pytest.raises(ValueError):
        SI.without("x")


def test_without_aliases():
    # all the ways to write it
    for micro in "\u00b5", "\u03bc":
        assert set(SI) - set(SI.without(micro)) == {"u", "\u03bc"}
    # just that one
    assert set(SI) - set(SI.without("u")) == {"u"}


def test_combine():
    assert set(SI | IEC) == set(SI) | set(IEC)
    assert SI | SI == SI
    with pytest.raises(ValueError):
        SI | Prefixes({"k": 1024})
    with pytest.raises(TypeError):
        SI | {"k": 1000}


def test_magnitude():
    assert [p.magnitude for p in IEC.values()] == [3, 6, 9, 12, 15, 18, 21, 24]
    assert sorted({p.magnitude for p in SI.values()}) == [
        -30, -27, -24, -21, -18, -15, -12, -9, -6, -3, -2, -1, 1, 2, 3, 6, 9, 12, 15, 18, 21, 24, 27, 30]


def test_data_has_no_small_prefixes():
    assert all(p.magnitude >= 3 for p in DATA.values())

# code: language=python tabSize=4
