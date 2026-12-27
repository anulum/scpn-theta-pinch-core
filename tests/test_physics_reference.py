# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# SCPN Theta Pinch Core — Python floor against the reference values

"""The Python floor meets the values of the published equations.

The table is the one that the native crate reads. It comes from
``tools/make_physics_reference.py``, which evaluates the equations a second
time with sixty decimal digits and imports nothing of the package.
"""

from __future__ import annotations

import math
import runpy
import struct
from collections.abc import Callable
from dataclasses import astuple, replace
from decimal import localcontext
from pathlib import Path

import pytest
from make_physics_reference import CASES, DISTANCES, PI, TABLE, main, table

from physics_fixtures import configuration
from scpn_theta_pinch_core.errors import DeviceConfigurationError
from scpn_theta_pinch_core.parameters import CompressionCoil, PlasmaState
from scpn_theta_pinch_core.physics import (
    EndLossReference,
    end_loss_estimate,
    m1_growth_estimate,
    require_sharp_boundary_beta,
    sharp_boundary_state,
    toroidal_equilibrium,
    wall_stabilisation,
)

ROOT = Path(__file__).resolve().parents[1]
LARGEST_DISTANCE = 16
"""Steps of binary64, the rounding of the longest formula with room to spare."""
Output = float | bool


def _sharp_boundary_state(*inputs: float) -> tuple[Output, ...]:
    field, length, pressure, mass, density = inputs
    device = replace(
        configuration(),
        coil=CompressionCoil(field, 0.08, length),
        plasma=PlasmaState(pressure),
    )
    state = sharp_boundary_state(device, mass, density)
    assert (state.field_t, state.plasma_pressure_pa) == (field, pressure)
    assert state.ion_density_per_m3 == density
    return (
        state.beta,
        state.ion_temperature_ev,
        state.alfven_speed_m_s,
        state.end_alfven_time_s,
    )


def _end_loss_time(*inputs: float) -> tuple[Output, ...]:
    length, temperature, *known = inputs
    estimate = end_loss_estimate(length, temperature, EndLossReference(*known))
    assert (estimate.coil_length_m, estimate.ion_temperature_ev) == inputs[:2]
    return (estimate.loss_time_s,)


FLOOR: dict[str, Callable[..., tuple[Output, ...]]] = {
    "sharp_boundary_state": _sharp_boundary_state,
    "toroidal_equilibrium": lambda *inputs: astuple(toroidal_equilibrium(*inputs)),
    "m1_growth_estimate": lambda *inputs: astuple(m1_growth_estimate(*inputs)),
    "wall_stabilisation": lambda *inputs: astuple(wall_stabilisation(*inputs)),
    "end_loss_time": _end_loss_time,
}
LINES = [
    line
    for line in (ROOT / TABLE).read_text(encoding="utf-8").splitlines()
    if not line.startswith("#")
]
STEPS = [line for line in LINES if line.startswith("steps_between ")]


def steps_between(one: float, other: float) -> int:
    """Count the binary64 values from one number to the other; both zeros are one."""

    def place(value: float) -> int:
        bits: int = struct.unpack("<q", struct.pack("<d", value))[0]
        return bits if bits >= 0 else -(bits + 2**63)

    return abs(place(one) - place(other))


@pytest.mark.parametrize("line", STEPS)
def test_the_distance_is_the_number_of_steps(line: str) -> None:
    """The native reader counts the same steps from the same lines."""
    left, steps = line.split(" = ")
    _, one, other = left.split(" ")
    assert steps_between(float(one), float(other)) == int(steps)
    assert steps_between(float(other), float(one)) == int(steps)


@pytest.mark.parametrize("line", [line for line in LINES if line not in STEPS])
def test_the_floor_meets_the_published_equation(line: str) -> None:
    """Every output lies within sixteen steps of binary64 from the table."""
    left, right = line.split(" = ")
    function, *inputs = left.split(" ")
    outputs = FLOOR[function](*(float(one) for one in inputs))
    expected = right.split(" ")
    assert len(outputs) == len(expected)
    for output, word in zip(outputs, expected, strict=True):
        if isinstance(output, bool):
            assert str(output).lower() == word
        else:
            assert steps_between(output, float(word)) <= LARGEST_DISTANCE


def test_every_limit_is_held_to_its_last_value() -> None:
    """The model has no beta of one, and a plasma is smaller than its coil."""
    for beta in (math.ulp(0.0), math.nextafter(1.0, 0.0)):
        assert require_sharp_boundary_beta(beta) == beta
    for beta in (0.0, 1.0):
        with pytest.raises(DeviceConfigurationError, match="beta"):
            require_sharp_boundary_beta(beta)
    with pytest.raises(DeviceConfigurationError, match="plasma_radius_m"):
        wall_stabilisation(0.5, 1.0, 0.1, 0.1)
    # A coil at the required distance still holds the plasma.
    coil = 0.02370161862924818
    wall = wall_stabilisation(0.5, 13.0, 0.01, coil)
    assert wall.stabilised
    assert wall.radius_ratio == wall.required_radius_ratio
    further = wall_stabilisation(0.5, 13.0, 0.01, math.nextafter(coil, 1.0))
    assert not further.stabilised
    # Without an excursion nothing grows, and that is a stable column.
    still = m1_growth_estimate(0.5, 1.0, 1.0, 0.1, 0.2, 0.0, 0.0, 0.1)
    assert (still.bracket, still.growth_rate_per_s, still.stable) == (0.0, 0.0, True)


def test_a_caller_with_few_digits_gets_the_same_table() -> None:
    """The tool counts with its own sixty digits, from its first line on."""
    with localcontext(prec=9):
        again = runpy.run_path(str(ROOT / "tools/make_physics_reference.py"))
        assert again["table"]() == table()


def test_the_table_is_the_one_of_the_equations(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    """The tracked table is current; a changed or missing one is refused."""
    assert float(PI) == math.pi
    assert len(LINES) == len(CASES) + len(DISTANCES)
    assert len(STEPS) == len(DISTANCES)
    assert main(["--check", "--root", str(ROOT)]) == 0
    (tmp_path / TABLE).parent.mkdir(parents=True)
    assert main(["--check", "--root", str(tmp_path)]) == 1
    assert "write it again" in capsys.readouterr().err
    assert main(["--root", str(tmp_path)]) == 0
    assert (tmp_path / TABLE).read_text(encoding="utf-8") == table()
    (tmp_path / TABLE).write_text(table().replace("true", "false"), encoding="utf-8")
    assert main(["--check", "--root", str(tmp_path)]) == 1
