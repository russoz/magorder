# Copyright (c) 2027, Alexei Znamensky <russoz@gmail.com>
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

"""Names for what is being measured, each with its canonical unit."""

from .core import Quantity
from .system import units as u


class Length(Quantity, unit=u.m):
    __slots__ = ()


class Mass(Quantity, unit=u.kg):
    __slots__ = ()


class Time(Quantity, unit=u.s):
    __slots__ = ()


class Current(Quantity, unit=u.A):
    __slots__ = ()


class Temperature(Quantity, unit=u.K):
    __slots__ = ()


class Amount(Quantity, unit=u.mol):
    __slots__ = ()


class LuminousIntensity(Quantity, unit=u.cd):
    __slots__ = ()


class Data(Quantity, unit=u.b):
    __slots__ = ()


class Area(Quantity, unit=u.m ** 2):
    __slots__ = ()


class Volume(Quantity, unit=u.m ** 3):
    __slots__ = ()


class Density(Quantity, unit=u.kg / u.m ** 3):
    __slots__ = ()


class Frequency(Quantity, unit=u.Hz):
    __slots__ = ()


class Speed(Quantity, unit=u.m / u.s):
    __slots__ = ()


class Acceleration(Quantity, unit=u.m / u.s ** 2):
    __slots__ = ()


class Momentum(Quantity, unit=u.kg * u.m / u.s):
    __slots__ = ()


class Force(Quantity, unit=u.N):
    __slots__ = ()


class Pressure(Quantity, unit=u.Pa):
    __slots__ = ()


class Energy(Quantity, unit=u.J):
    __slots__ = ()


class Power(Quantity, unit=u.W):
    __slots__ = ()


class Charge(Quantity, unit=u.C):
    __slots__ = ()


class Voltage(Quantity, unit=u.V):
    __slots__ = ()


class Capacitance(Quantity, unit=u.F):
    __slots__ = ()


class Resistance(Quantity, unit=u.ohm):
    __slots__ = ()


class Conductance(Quantity, unit=u.S):
    __slots__ = ()


class MagneticFlux(Quantity, unit=u.Wb):
    __slots__ = ()


class MagneticFluxDensity(Quantity, unit=u.T):
    __slots__ = ()


class Inductance(Quantity, unit=u.H):
    __slots__ = ()


class DataRate(Quantity, unit=u.b / u.s):
    __slots__ = ()

# code: language=python tabSize=4
