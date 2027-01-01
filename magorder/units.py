# Copyright (c) 2027, Alexei Znamensky <russoz@gmail.com>
# GNU General Public License v3.0+ (see LICENSES/GPL-3.0-or-later.txt or https://www.gnu.org/licenses/gpl-3.0.txt)
# SPDX-License-Identifier: GPL-3.0-or-later

"""Units, named after their symbols.

The exceptions are ``minute``, ``day`` and ``week``, ``ohm`` instead of Ω, ``u`` instead of µ for
the micro prefix, and ``as_`` for attoseconds because ``as`` is a reserved word.
"""

from fractions import Fraction
from typing import List

from .core import Unit, define

_SI = (
    ("q", -30), ("r", -27), ("y", -24), ("z", -21), ("a", -18), ("f", -15), ("p", -12), ("n", -9),
    ("µ", -6), ("m", -3), ("c", -2), ("d", -1), ("da", 1), ("h", 2), ("k", 3), ("M", 6),
    ("G", 9), ("T", 12), ("P", 15), ("E", 18), ("Z", 21), ("Y", 24), ("R", 27), ("Q", 30),
)
_IEC = ("Ki", "Mi", "Gi", "Ti", "Pi", "Ei", "Zi", "Yi")


def _si(unit: Unit) -> List[Unit]:
    return [define(f"{prefix}{unit}", Fraction(10) ** power * unit) for prefix, power in _SI]


def _si_data(unit: Unit) -> List[Unit]:
    return [define(f"{prefix}{unit}", 10 ** power * unit) for prefix, power in _SI if power >= 3]


def _iec_data(unit: Unit) -> List[Unit]:
    return [define(f"{prefix}{unit}", 1024 ** power * unit) for power, prefix in enumerate(_IEC, start=1)]


# The names are spelled out so that editors and linters can see them

# Base units
m = define("m")
kg = define("kg")
s = define("s")
A = define("A")
K = define("K")
mol = define("mol")
cd = define("cd")
b = define("b")

g = define("g", Fraction(1, 1000) * kg)

qm, rm, ym, zm, am, fm, pm, nm, um, mm, cm, dm, dam, hm, km, Mm, Gm, Tm, Pm, Em, Zm, Ym, Rm, Qm = _si(m)
qg, rg, yg, zg, ag, fg, pg, ng, ug, mg, cg, dg, dag, hg, kg, Mg, Gg, Tg, Pg, Eg, Zg, Yg, Rg, Qg = _si(g)
qs, rs, ys, zs, as_, fs, ps, ns, us, ms, cs, ds, das, hs, ks, Ms, Gs, Ts, Ps, Es, Zs, Ys, Rs, Qs = _si(s)
qA, rA, yA, zA, aA, fA, pA, nA, uA, mA, cA, dA, daA, hA, kA, MA, GA, TA, PA, EA, ZA, YA, RA, QA = _si(A)
qK, rK, yK, zK, aK, fK, pK, nK, uK, mK, cK, dK, daK, hK, kK, MK, GK, TK, PK, EK, ZK, YK, RK, QK = _si(K)
qmol, rmol, ymol, zmol, amol, fmol, pmol, nmol, umol, mmol, cmol, dmol, damol, hmol, kmol, Mmol, Gmol, Tmol, Pmol, Emol, Zmol, Ymol, Rmol, Qmol = _si(mol)
qcd, rcd, ycd, zcd, acd, fcd, pcd, ncd, ucd, mcd, ccd, dcd, dacd, hcd, kcd, Mcd, Gcd, Tcd, Pcd, Ecd, Zcd, Ycd, Rcd, Qcd = _si(cd)

# Mass
t = define("t", 1000 * kg)

# Time
minute = define("min", 60 * s)
h = define("h", 60 * minute)
day = define("d", 24 * h)
week = define("wk", 7 * day)

# Volume
L = define("L", dm ** 3)

# Mechanics
Hz = define("Hz", s ** -1)
N = define("N", kg * m / s ** 2)
Pa = define("Pa", N / m ** 2)
J = define("J", N * m)
W = define("W", J / s)

# Electromagnetism
C = define("C", A * s)
V = define("V", W / A)
F = define("F", C / V)
ohm = define("Ω", V / A)
S = define("S", A / V)
Wb = define("Wb", V * s)
T = define("T", Wb / m ** 2)
H = define("H", Wb / A)

qL, rL, yL, zL, aL, fL, pL, nL, uL, mL, cL, dL, daL, hL, kL, ML, GL, TL, PL, EL, ZL, YL, RL, QL = _si(L)
qHz, rHz, yHz, zHz, aHz, fHz, pHz, nHz, uHz, mHz, cHz, dHz, daHz, hHz, kHz, MHz, GHz, THz, PHz, EHz, ZHz, YHz, RHz, QHz = _si(Hz)
qN, rN, yN, zN, aN, fN, pN, nN, uN, mN, cN, dN, daN, hN, kN, MN, GN, TN, PN, EN, ZN, YN, RN, QN = _si(N)
qPa, rPa, yPa, zPa, aPa, fPa, pPa, nPa, uPa, mPa, cPa, dPa, daPa, hPa, kPa, MPa, GPa, TPa, PPa, EPa, ZPa, YPa, RPa, QPa = _si(Pa)
qJ, rJ, yJ, zJ, aJ, fJ, pJ, nJ, uJ, mJ, cJ, dJ, daJ, hJ, kJ, MJ, GJ, TJ, PJ, EJ, ZJ, YJ, RJ, QJ = _si(J)
qW, rW, yW, zW, aW, fW, pW, nW, uW, mW, cW, dW, daW, hW, kW, MW, GW, TW, PW, EW, ZW, YW, RW, QW = _si(W)
qC, rC, yC, zC, aC, fC, pC, nC, uC, mC, cC, dC, daC, hC, kC, MC, GC, TC, PC, EC, ZC, YC, RC, QC = _si(C)
qV, rV, yV, zV, aV, fV, pV, nV, uV, mV, cV, dV, daV, hV, kV, MV, GV, TV, PV, EV, ZV, YV, RV, QV = _si(V)
qF, rF, yF, zF, aF, fF, pF, nF, uF, mF, cF, dF, daF, hF, kF, MF, GF, TF, PF, EF, ZF, YF, RF, QF = _si(F)
qohm, rohm, yohm, zohm, aohm, fohm, pohm, nohm, uohm, mohm, cohm, dohm, daohm, hohm, kohm, Mohm, Gohm, Tohm, Pohm, Eohm, Zohm, Yohm, Rohm, Qohm = _si(ohm)
qS, rS, yS, zS, aS, fS, pS, nS, uS, mS, cS, dS, daS, hS, kS, MS, GS, TS, PS, ES, ZS, YS, RS, QS = _si(S)
qWb, rWb, yWb, zWb, aWb, fWb, pWb, nWb, uWb, mWb, cWb, dWb, daWb, hWb, kWb, MWb, GWb, TWb, PWb, EWb, ZWb, YWb, RWb, QWb = _si(Wb)
qT, rT, yT, zT, aT, fT, pT, nT, uT, mT, cT, dT, daT, hT, kT, MT, GT, TT, PT, ET, ZT, YT, RT, QT = _si(T)
qH, rH, yH, zH, aH, fH, pH, nH, uH, mH, cH, dH, daH, hH, kH, MH, GH, TH, PH, EH, ZH, YH, RH, QH = _si(H)

# Data
B = define("B", 8 * b)

kb, Mb, Gb, Tb, Pb, Eb, Zb, Yb, Rb, Qb = _si_data(b)
kB, MB, GB, TB, PB, EB, ZB, YB, RB, QB = _si_data(B)
Kib, Mib, Gib, Tib, Pib, Eib, Zib, Yib = _iec_data(b)
KiB, MiB, GiB, TiB, PiB, EiB, ZiB, YiB = _iec_data(B)

# code: language=python tabSize=4
