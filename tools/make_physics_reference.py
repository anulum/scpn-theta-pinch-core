# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# SCPN Theta Pinch Core — reference values of the level-0 physics from the equations

"""Write the reference values that the Python floor and the native crate must meet.

Every value comes from the published equation, evaluated here a second time with
sixty decimal digits. Nothing of the package is imported, so an error in a
formula of the package does not reach the table. An input is the exact double
that the kernels receive, so the only difference left between a kernel and the
table is the rounding of the kernel itself.

Usage: ``make_physics_reference.py [--check]``. Without the option the table is
written; with it the command fails when the tracked table differs.
"""

from __future__ import annotations

import argparse
import math
import sys
from collections.abc import Callable
from decimal import Context, Decimal, localcontext
from pathlib import Path
from typing import Final

TABLE: Final = Path("rust/tests/physics_reference.txt")
DIGITS: Final = Context(prec=60)
HEADER: Final = """\
# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# SCPN Theta Pinch Core — reference values of the level-0 physics
#
# Written by tools/make_physics_reference.py from the published equations with
# sixty decimal digits. One line holds: function, inputs, =, outputs.
# The lines of steps_between hold two numbers and how many binary64 values lie
# from one to the other; both readers check their measure of distance on them.
"""

PI: Final = Decimal("3.14159265358979323846264338327950288419716939937510582097494459")
with localcontext(DIGITS):  # the caller may work with fewer digits
    VACUUM_PERMEABILITY: Final = 4 * PI / 10**7
ELEMENTARY_CHARGE_C: Final = Decimal("1.602176634e-19")

type Value = Decimal | bool


def sharp_boundary_state(*inputs: Decimal) -> tuple[Value, ...]:
    """Return what the pressure balance says about the straight column.

    Parameters
    ----------
    *inputs
        In this order:

        1. field of the coil in tesla;
        2. length of the coil in metres;
        3. pressure of the plasma in pascal;
        4. mass of an ion in kilograms;
        5. ions per cubic metre.

    Returns
    -------
    tuple[Value, ...]
        Beta, ion temperature in electronvolts, Alfven speed and the time of
        an Alfven wave from an end to the middle.
    """
    field, length, pressure, mass, density = inputs
    beta = 2 * VACUUM_PERMEABILITY * pressure / field**2
    # Electrons and ions carry one half of the pressure each.
    temperature = pressure / 2 / density / ELEMENTARY_CHARGE_C
    speed = (field**2 / (VACUUM_PERMEABILITY * density * mass)).sqrt()
    return beta, temperature, speed, length / (2 * speed)


def toroidal_equilibrium(*inputs: Decimal) -> tuple[Value, ...]:
    """Return the excursions of the bent column and their balance.

    Parameters
    ----------
    *inputs
        In this order:

        1. beta;
        2. radius of the plasma in metres;
        3. major radius in metres;
        4. helical wavenumber in inverse metres;
        5. helical field over the main field;
        6. bumpy field over the main field.

    Returns
    -------
    tuple[Value, ...]
        The members of the equilibrium in the order of their class.
    """
    beta, radius, major, wavenumber, helical, bumpy = inputs
    first = 2 * helical / (wavenumber * radius * (2 - beta))
    zeroth = -bumpy / (2 - 2 * beta)
    needed = -2 / ((3 - 2 * beta) * wavenumber**2 * radius * major)
    # The source counts the product of the two fields as negative.
    fields = needed * (wavenumber * radius * (2 - beta) / 2) * (2 - 2 * beta)
    return (
        first,
        zeroth,
        first * zeroth,
        needed,
        first * zeroth / needed,
        fields,
        helical * bumpy / 4,
    )


def m1_growth_estimate(*inputs: Decimal) -> tuple[Value, ...]:
    """Return the terms of the dispersion relation and the growth rates.

    Parameters
    ----------
    *inputs
        In this order:

        1. beta;
        2. Alfven speed in metres per second;
        3. helical wavenumber in inverse metres;
        4. radius of the plasma in metres;
        5. radius of the coil in metres;
        6. helical excursion over the radius of the plasma;
        7. bumpy excursion over the radius of the plasma;
        8. helical field over the main field.

    Returns
    -------
    tuple[Value, ...]
        The members of the estimate in the order of their class.
    """
    beta, speed, wavenumber, radius, coil, first, zeroth, helical = inputs
    wall = -((beta * first * radius**2 / coil**2) ** 2)
    bend = (wavenumber * radius * first) ** 2
    bend *= beta * (4 - 3 * beta) * (2 - beta) / (8 - 8 * beta)
    bump = zeroth**2 * beta * (3 - 2 * beta) * (1 - beta) / (2 - beta)
    total = wall + bend + bump
    rate = (total if total > 0 else Decimal(0)).sqrt() * wavenumber * speed
    reduced = beta * (4 - 3 * beta) / (2 * (1 - beta) * (2 - beta))
    reduced = reduced.sqrt() * speed * wavenumber * helical
    return wall, bend, bump, total, rate, total <= 0, reduced


def wall_stabilisation(
    beta: Decimal, wavenumber: Decimal, radius: Decimal, coil: Decimal
) -> tuple[Value, ...]:
    """Return whether the coil stands close enough to hold the displacement.

    Parameters
    ----------
    beta
        Beta of the plasma.
    wavenumber
        Helical wavenumber in inverse metres.
    radius
        Radius of the plasma in metres.
    coil
        Radius of the coil in metres.

    Returns
    -------
    tuple[Value, ...]
        The members of the condition in the order of their class.
    """
    # The wall term of the dispersion relation equals its helical term.
    fourth = (4 - 3 * beta) * (2 - beta) * (wavenumber * radius) ** 2
    needed = (fourth / (8 * beta - 8 * beta**2)).sqrt().sqrt()
    return radius / coil, needed, radius / coil >= needed


def end_loss_time(*inputs: Decimal) -> tuple[Value, ...]:
    """Return the time in which the ends empty the column.

    Parameters
    ----------
    *inputs
        In this order:

        1. length of the coil in metres;
        2. ion temperature in electronvolts;
        3. length of the reference experiment in metres;
        4. its ion temperature in electronvolts;
        5. its loss time in seconds.

    Returns
    -------
    tuple[Value, ...]
        The one time: a length over the thermal speed.
    """
    length, temperature, known_length, known_temperature, known_time = inputs
    ratio = length**2 / temperature / (known_length**2 / known_temperature)
    return (known_time * ratio.sqrt(),)


CASES: Final[tuple[tuple[Callable[..., tuple[Value, ...]], tuple[float, ...]], ...]] = (
    (sharp_boundary_state, (3.7, 5.3, 4.1e6, 3.3435837724e-27, 2.3e22)),
    (sharp_boundary_state, (1.3, 0.83, 1.7e5, 1.67262192369e-27, 7.1e21)),
    (toroidal_equilibrium, (0.83, 0.0071, 2.41, 19.3, 0.079, 0.083)),
    (toroidal_equilibrium, (0.37, 0.023, 3.7, 11.9, 0.13, 0.031)),
    (m1_growth_estimate, (0.83, 3.1e5, 19.3, 0.0071, 0.083, 0.89, -0.23, 0.079)),
    (m1_growth_estimate, (0.79, 2.7e5, 1.7, 0.041, 0.053, 0.71, -0.013, 0.031)),
    (wall_stabilisation, (0.79, 1.7, 0.041, 0.053)),
    (wall_stabilisation, (0.61, 19.3, 0.0071, 0.083)),
    (end_loss_time, (3.1, 1430.0, 5.0, 2700.0, 1.15e-5)),
    (end_loss_time, (0.97, 3170.0, 4.7, 2300.0, 1.31e-5)),
)


DISTANCES: Final = (
    (1.0, math.inf, 0),
    (3.5, math.inf, 16),
    (3.5, math.inf, 17),
    (3.5, -math.inf, 16),
    (-3.5, math.inf, 17),
    (2.0, -math.inf, 16),
    (float.fromhex("0x1.7ffffffffffffp+0"), math.inf, 24),
    (1e-323, -math.inf, 5),
)
"""Start, direction and number of steps, also over a power of two and over zero."""


def table() -> str:
    """Return the text of the reference table.

    Returns
    -------
    str
        Header, one line for each case and one for each distance.
    """
    lines = [HEADER]
    with localcontext(DIGITS):
        for function, inputs in CASES:
            outputs = function(*(Decimal(one) for one in inputs))
            row = [function.__name__, *(repr(one) for one in inputs), "="]
            lines.append(" ".join([*row, *(_written(one) for one in outputs)]) + "\n")
    for start, direction, steps in DISTANCES:
        end = math.nextafter(start, direction, steps=steps)
        lines.append(f"steps_between {start!r} {end!r} = {steps}\n")
    return "".join(lines)


def _written(value: Value) -> str:
    """Return one output as the table holds it."""
    if isinstance(value, Decimal):
        return repr(float(value))
    return str(value).lower()


def main(arguments: list[str] | None = None) -> int:
    """Write the table, or compare it with the tracked one.

    Parameters
    ----------
    arguments
        Command line without the program name; the process arguments by default.

    Returns
    -------
    int
        Zero on success, one when the tracked table differs.
    """
    parser = argparse.ArgumentParser(description="reference values of the physics")
    parser.add_argument("--check", action="store_true", help="only compare")
    parser.add_argument("--root", type=Path, default=Path(), help="repository root")
    options = parser.parse_args(arguments)
    path = options.root / TABLE
    text = table()
    if not options.check:
        path.write_text(text, encoding="utf-8")
        sys.stdout.write(f"wrote {TABLE}\n")
        return 0
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        sys.stdout.write(f"{TABLE} is current\n")
        return 0
    sys.stderr.write(f"{TABLE} differs from the equations, write it again\n")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
