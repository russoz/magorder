# Copyright (c) 2027, Alexei Znamensky <russoz@gmail.com>
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

import copy
import pickle
from fractions import Fraction

import pytest

from magorder import DimensionError, Prefixes, Unit, Units
from magorder import units as u
from magorder.prefixes import IEC, SI

DECIMAL = {
    "q": -30, "r": -27, "y": -24, "z": -21, "a": -18, "f": -15, "p": -12, "n": -9, "µ": -6,
    "m": -3, "c": -2, "d": -1, "da": 1, "h": 2, "k": 3, "M": 6, "G": 9, "T": 12, "P": 15,
    "E": 18, "Z": 21, "Y": 24, "R": 27, "Q": 30,
}
BINARY = {"Ki": 1, "Mi": 2, "Gi": 3, "Ti": 4, "Pi": 5, "Ei": 6, "Zi": 7, "Yi": 8}


@pytest.mark.parametrize("symbol", ["m", "g", "s", "A", "K", "mol", "cd", "L", "Hz", "N", "Pa", "J", "W", "C", "V", "F", "Ω", "S", "Wb", "T", "H"])
def test_decimal_prefixes(symbol):
    for prefix, power in DECIMAL.items():
        unit = u(prefix + symbol)
        assert str(unit) == prefix + symbol
        assert unit.scale == Fraction(10) ** power * u(symbol).scale


@pytest.mark.parametrize("symbol", ["b", "B"])
def test_data_prefixes(symbol):
    for prefix, power in BINARY.items():
        assert str(u(prefix + symbol)) == prefix + symbol
        assert u(prefix + symbol).scale == 1024 ** power * u(symbol).scale
    for prefix, power in DECIMAL.items():
        if power >= 3:
            assert u(prefix + symbol).scale == 10 ** power * u(symbol).scale
        else:
            with pytest.raises(ValueError):
                u(prefix + symbol)


def test_text():
    assert u("km") is u.km
    assert 90 * u("km") / u("h") == 90 * u.km / u.h
    assert str(u("as")) == "as"


def test_aliases():
    assert u.min is u.minute
    assert u.d is u.day
    assert u.wk is u.week
    assert u("kΩ") is u.kohm
    # u, micro sign, and Greek letter mu
    assert u("um") is u("\u00b5m") is u("\u03bcm") is u.µm
    # Greek letter omega, and ohm sign
    assert u("\u03a9") is u("\u2126") is u.ohm


def test_alias_for_micrograms():
    assert u.mcg is u.ug is u("µg")
    assert str(u.mcg) == "µg"
    assert "mcg" in dir(u)
    for name in "mcm", "mcs", "mcL":
        with pytest.raises(ValueError):
            u(name)
    assert u.mcd.scale == Fraction(1, 1000)
    with pytest.raises(AttributeError, match="range"):
        _ = Units(minimum="m").mcg


@pytest.mark.parametrize("name", ["", "k", "xm", "kmin", "kkm", "kkg", "km/h", "KM", "KiV", "mB"])
def test_unknown(name):
    with pytest.raises(ValueError):
        u(name)
    with pytest.raises(AttributeError):
        getattr(u, name)


def test_private_names_are_not_units():
    assert not hasattr(u, "_m")
    assert copy.copy(u).km is u.km
    assert pickle.loads(pickle.dumps(Units(maximum="k"))).km is u.km


def test_dir():
    names = [name for name in dir(u) if isinstance(getattr(u, name), Unit)]
    assert {"m", "km", "um", "minute", "GiB", "kohm"} <= set(names)
    assert "as" not in names
    assert "mm" not in dir(Units(minimum="c"))


def test_limits():
    own = Units(minimum="n", maximum="M")
    assert own.nm is u.nm
    assert own.MB is u.MB
    assert own.MiB is u.MiB
    for name in "pm", "Gm", "GiB":
        with pytest.raises(AttributeError, match="range"):
            getattr(own, name)
        with pytest.raises(ValueError, match="range"):
            own(name)
    assert (1 * u.Gm).to(own.Mm) == 1 * u.Gm


def test_limits_do_not_apply_without_prefix():
    for own in Units(minimum="M"), Units(maximum="n"), Units(minimum="", maximum=""):
        assert own.m is u.m
        assert own.kg is u.kg
        assert own.week is u.week
        with pytest.raises(AttributeError):
            _ = own.km


def test_limits_micro():
    for prefix in "u", "\u00b5", "\u03bc":
        own = Units(minimum=prefix)
        assert own.um is u.um
        with pytest.raises(AttributeError):
            _ = own.nm


def test_limits_invalid():
    with pytest.raises(ValueError):
        Units(minimum="x")
    with pytest.raises(ValueError):
        Units(maximum="x")
    with pytest.raises(ValueError):
        Units(minimum="k", maximum="m")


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
    own = Units()
    inch = own.define("in", 0.0254 * u.m)
    assert inch.scale == Fraction(254, 10000)
    assert own("in") is inch
    assert own.define("ft", 12 * inch).scale == Fraction(3048, 10000)
    assert own.ft is own("ft")
    assert own.define("in", 2.54 * u.cm) is inch
    assert own.min is u.minute
    with pytest.raises(ValueError):
        own("kft")
    with pytest.raises(ValueError):
        u("ft")


def test_define_with_prefixes():
    own = Units(maximum="k")
    own.define("eV", 1.602176634e-19 * u.J, prefixes=SI)
    assert own.keV.scale == 1000 * own.eV.scale
    assert "keV" in dir(own)
    with pytest.raises(AttributeError):
        _ = own.MeV


def test_define_new_dimension():
    px = Units().define("px")
    assert str(300 * px / (2 * u.cm)) == "150.0 px/cm"
    with pytest.raises(DimensionError):
        (1 * px).to(u.m)


def test_define_with_own_prefixes():
    # In the US, M stands for a thousand and MM for a million in some industries
    roman = Prefixes({"M": 1000, "MM": 1_000_000})
    own = Units(maximum="k")
    own.define("Btu", 1055.05585262 * u.J, prefixes=roman)
    assert own.MBtu.scale == 1000 * own.Btu.scale
    assert str(own.MBtu) == "MBtu"
    with pytest.raises(AttributeError, match="range"):
        _ = own.MMBtu
    with pytest.raises(AttributeError, match="Unknown"):
        _ = own.kBtu

    unlimited = Units()
    unlimited.define("Btu", 1055.05585262 * u.J, prefixes=roman)
    assert unlimited.MMBtu.scale == 1_000_000 * unlimited.Btu.scale
    # does not affect the others
    assert unlimited.MJ.scale == 1_000_000


def test_define_with_exceptions():
    own = Units()
    own.define("bar", 100_000 * u.Pa, prefixes=SI.without("da", "h").with_aliases({"K": "k"}))
    assert own.mbar.scale == 100
    assert own.Kbar is own.kbar
    with pytest.raises(AttributeError):
        _ = own.hbar
    # aliases for units that exist already
    own.define("L", own.L, prefixes=SI.with_aliases({"mc": "µ"}))
    assert own.mcL is u.uL


def test_define_again_adds_prefixes():
    own = Units()
    own.define("pt", 2 * u.s)
    own.define("pt", 2 * u.s, prefixes=Prefixes({"k": 1000}))
    own.define("pt", 2 * u.s, prefixes=IEC)
    own.define("pt", 2 * u.s)
    assert own.kpt.scale == 2000
    assert own.Kipt.scale == 2048
    with pytest.raises(ValueError):
        own.define("pt", 2 * u.s, prefixes=Prefixes({"k": 1024}))
    # milli-inch would be "min", also when prefixes are added later
    own.define("in", 2.54 * u.cm)
    with pytest.raises(ValueError):
        own.define("in", 2.54 * u.cm, prefixes=SI)


@pytest.mark.parametrize("prefixes", [True, "k", {"k": 1000}])
def test_define_invalid_prefixes(prefixes):
    with pytest.raises(TypeError):
        Units().define("x", 2 * u.s, prefixes=prefixes)


@pytest.mark.parametrize("symbol, definition, prefixes", [
    ("m", lambda: 2 * u.s, None),
    ("km", lambda: 2 * u.s, None),
    ("ym", lambda: 2 * u.s, None),     # out of range, but still not available
    ("in", lambda: 2.54 * u.cm, SI),  # milli-inch would be "min"
    ("zero", lambda: 0 * u.m, None),
    ("negative", lambda: -1 * u.m, None),
])
def test_define_invalid(symbol, definition, prefixes):
    with pytest.raises(ValueError):
        Units(minimum="n").define(symbol, definition(), prefixes=prefixes)


def test_define_number():
    with pytest.raises(TypeError):
        Units().define("dozen", 12)

# code: language=python tabSize=4
