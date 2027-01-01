# Copyright (c) 2027, Alexei Znamensky <russoz@gmail.com>
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

import pickle
from fractions import Fraction

import pytest

from magorder import DimensionError, Unit, define, units as u


def test_names_match_symbols():
    special = {"min": "minute", "d": "day", "wk": "week", "as": "as_"}
    found = {name: unit for name, unit in vars(u).items() if isinstance(unit, Unit)}
    for name, unit in found.items():
        symbol = str(unit)
        assert name == special.get(symbol, symbol.replace("µ", "u").replace("Ω", "ohm"))
    # 8 base units, g, t, 4 of time, L, 13 derived, B, then those with prefixes
    assert len(found) == 8 + 1 + 1 + 4 + 1 + 13 + 1 + 21 * 24 - 1 + 2 * 10 + 2 * 8


@pytest.mark.parametrize("unit, scale", [
    (u.km, 1000), (u.um, Fraction(1, 10**6)), (u.qm, Fraction(1, 10**30)), (u.Qm, 10**30),
    (u.kg, 1), (u.g, Fraction(1, 1000)), (u.Mg, 1000), (u.t, 1000),
    (u.minute, 60), (u.h, 3600), (u.day, 86400), (u.week, 604800),
    (u.L, Fraction(1, 1000)), (u.mL, Fraction(1, 10**6)),
    (u.B, 8), (u.kB, 8000), (u.KiB, 8192), (u.Gib, 1024**3), (u.YiB, 8 * 1024**8),
])
def test_scale(unit, scale):
    assert unit.scale == scale


def test_combined_units_are_reused():
    assert u.m / u.s is u.m / u.s
    assert u.m * u.s is u.m * u.s
    assert u.s ** 2 is u.s * u.s


@pytest.mark.parametrize("unit, text", [
    (u.m / u.s, "m/s"),
    (u.kg * u.m / u.s ** 2, "kg·m/s^2"),
    (u.J / (u.kg * u.K), "J/(kg·K)"),
    (u.s ** -1, "1/s"),
    (u.m / u.m, "1"),
    (u.m ** 0, "1"),
    (u.um, "µm"),
])
def test_str(unit, text):
    assert str(unit) == text


@pytest.mark.parametrize("unit, text", [
    (u.N, "kg·m/s^2"), (u.kN, "kg·m/s^2"), (u.J, "kg·m^2/s^2"), (u.V, "kg·m^2/(A·s^3)"),
    (u.h, "s"), (u.g, "kg"), (u.B, "b"), (u.km / u.h, "m/s"),
])
def test_decompose(unit, text):
    assert str(unit.decompose()) == text
    assert unit.decompose().scale == 1


def test_equality():
    assert u.N == u.kg * u.m / u.s ** 2
    assert hash(u.N) == hash(u.kg * u.m / u.s ** 2)
    assert u.t == u.Mg
    assert u.m != u.km
    assert u.m != u.s
    assert u.m != 1


def test_invalid_operations():
    with pytest.raises(TypeError):
        u.m * "a"
    with pytest.raises(TypeError):
        u.m / 2
    with pytest.raises(TypeError):
        u.m ** 0.5


def test_pickle():
    assert pickle.loads(pickle.dumps(u.km / u.h)) is u.km / u.h


def test_define():
    inch = define("test_inch", 0.0254 * u.m)
    assert inch.scale == Fraction(254, 10000)
    assert define("test_foot", 12 * inch).scale == Fraction(3048, 10000)
    assert define("test_inch", 2.54 * u.cm) is inch


def test_define_new_dimension():
    px = define("test_px")
    assert str(300 * px / (2 * u.cm)) == "150.0 test_px/cm"
    with pytest.raises(DimensionError):
        (1 * px).to(u.m)


def test_define_invalid():
    with pytest.raises(ValueError):
        define("m", 2 * u.s)
    with pytest.raises(ValueError):
        define("test_zero", 0 * u.m)
    with pytest.raises(ValueError):
        define("test_negative", -1 * u.m)
    with pytest.raises(TypeError):
        define("test_number", 12)

# code: language=python tabSize=4
