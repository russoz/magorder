# Copyright (c) 2027, Alexei Znamensky <russoz@gmail.com>
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

import pickle
from decimal import Decimal
from fractions import Fraction

import pytest

from magorder import (
    Acceleration,
    DataRate,
    DimensionError,
    Energy,
    Force,
    Frequency,
    Length,
    Power,
    Quantity,
    Speed,
)
from magorder import units as u


@pytest.mark.parametrize("quantity, unit, value", [
    (0.1 * u.km, u.m, 100),
    (100_000_000 * u.um, u.m, 100),
    (100_000_000 * u.um, u.km, 0.1),
    (1e26 * u.ym, u.m, 100),
    (1.5 * u.nm, u.m, 1.5e-9),
    (1.234567891234 * u.km, u.m, 1234.567891234),
    (90 * u.minute, u.h, 1.5),
    (2 * u.day, u.h, 48),
    (36 * u.km / u.h, u.m / u.s, 10),
    (1 * u.Gb, u.kb, 1_000_000),
    (4096 * u.MiB, u.GiB, 4),
    (1 * u.MB, u.kb, 8000),
])
def test_to(quantity, unit, value):
    converted = quantity.to(unit)
    assert converted.value == value
    assert converted.unit is unit
    assert type(converted) is type(quantity)


def test_to_invalid():
    with pytest.raises(DimensionError):
        (1 * u.m).to(u.s)
    with pytest.raises(TypeError):
        (1 * u.m).to("km")


@pytest.mark.parametrize("quantity, kind", [
    (1 * u.km, Length),
    (u.km * 1, Length),
    (100 * u.km / (2 * u.h), Speed),
    (5 * u.m / u.s, Speed),
    (u.km / (2 * u.h), Speed),
    (5 * u.m / u.s ** 2, Acceleration),
    (2 * u.kg * (3 * u.m / u.s ** 2), Force),
    (10 * u.N * (3 * u.m), Energy),
    (u.N * (3 * u.m), Energy),
    (3 * u.N * u.m, Energy),
    (3 * u.kW * (2 * u.h), Energy),
    (1 * u.J / (1 * u.s), Power),
    (1 / u.s, Frequency),
    (1 / (2 * u.s), Frequency),
    (1 * u.MB / u.s, DataRate),
    (1 * u.m ** 5, Quantity),
])
def test_kind(quantity, kind):
    assert type(quantity) is kind


def test_constructor():
    assert Length(3, u.km) == 3 * u.km
    assert type(Quantity(3, u.km)) is Length
    with pytest.raises(DimensionError):
        Length(3, u.s)
    with pytest.raises(DimensionError):
        Quantity(3, u.m / u.m)
    with pytest.raises(TypeError):
        Length("3", u.m)
    with pytest.raises(TypeError):
        Length(3, "m")


def test_immutable():
    with pytest.raises(AttributeError):
        (1 * u.m).value = 2


def test_own_kind():
    class Jerk(Quantity, unit=u.m / u.s ** 3):
        pass

    first = Jerk
    assert type(1 * u.km / u.s ** 3) is Jerk

    class Jerk(Quantity, unit=u.m / u.s ** 3):
        pass

    assert Jerk is not first
    assert type(1 * u.km / u.s ** 3) is Jerk

    with pytest.raises(ValueError):
        class Torque(Quantity, unit=u.N * u.m):
            pass
    assert type(1 * u.J) is Energy


def test_dimensionless_results_are_numbers():
    assert 90 * u.minute / u.h == 1.5
    assert 3 * u.km / (1 * u.m) == 3000
    assert 2 * u.s * (3 * u.Hz) == 6
    assert (2 * u.m) ** 0 == 1


def test_decompose():
    force = (5 * u.kN).decompose()
    assert str(force) == "5000 kg·m/s^2"
    assert type(force) is Force
    assert Force.canonical_unit is u.N


def test_arithmetic():
    assert str(1 * u.km + 500 * u.m) == "1.5 km"
    assert str(1 * u.h - 15 * u.minute) == "0.75 h"
    assert str(2 * (3 * u.m)) == str((3 * u.m) * 2) == "6 m"
    assert str(3 * u.m / 2) == "1.5 m"
    assert str((3 * u.m) ** 2) == "9 m^2"
    assert str(-(3 * u.m)) == "-3 m"
    assert str(+(3 * u.m)) == "3 m"
    assert str(abs(-3 * u.m)) == "3 m"
    assert str(round(3.14159 * u.m, 2)) == "3.14 m"
    assert sum([1 * u.m, 2 * u.m, 1 * u.km]) == 1003 * u.m


@pytest.mark.parametrize("operation", [
    lambda: 1 * u.m + 1 * u.s,
    lambda: 1 * u.m - 1 * u.s,
    lambda: 1 * u.m < 1 * u.s,
    lambda: 1 * u.m + 1,
    lambda: 1 + 1 * u.m,
    lambda: 1 * u.m - 1,
    lambda: 1 * u.m < 1,
    lambda: 1 * u.m <= 1,
    lambda: (1 * u.m) * "a",
    lambda: "a" * (1 * u.m),
    lambda: (1 * u.m) / "a",
    lambda: "a" / (1 * u.m),
    lambda: (1 * u.m) ** 0.5,
])
def test_invalid_operations(operation):
    with pytest.raises(TypeError):
        operation()


def test_comparison():
    assert 1 * u.km == 1000 * u.m
    assert hash(1 * u.km) == hash(1000 * u.m)
    assert 1 * u.m != 1 * u.s
    assert 1 * u.m != 1
    assert 1 * u.m < 1 * u.km
    assert 1 * u.km <= 1000 * u.m
    assert 1 * u.h > 59 * u.minute
    assert 1 * u.h >= 60 * u.minute
    assert max(1 * u.day, 25 * u.h) == 25 * u.h
    assert 1 * u.m
    assert not 0 * u.m


def test_other_number_types():
    assert (Decimal("1.1") * u.km).to(u.m).value == Decimal("1100.0")
    assert (Fraction(1, 3) * u.h).to(u.minute).value == 20


def test_text():
    speed = 100 * u.km / (3 * u.h)
    assert f"{speed:.2f}" == "33.33 km/h"
    assert str(5 * u.N) == f"{5 * u.N}" == "5 N"
    assert repr(5 * u.N) == "<Force 5 N>"


def test_pickle():
    quantity = pickle.loads(pickle.dumps(5 * u.km))
    assert quantity == 5 * u.km
    assert type(quantity) is Length
    assert quantity.unit is u.km

# code: language=python tabSize=4
