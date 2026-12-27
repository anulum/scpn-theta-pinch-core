<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
SCPN Theta Pinch Core — tutorial: a theta pinch
-->

# Tutorial: a theta pinch from declaration to record

This page follows one synthetic design through the package: a validated
configuration, its state behind a sharp boundary, the loss through the open ends, and
the complete level-0 record with its digest. The numbers describe no real machine.
Every example runs in the test suite, so the output shown is the output of the code.

## Declare the configuration

A configuration names its device class, the compression coil, the plasma, and the
registry version that the class identifier comes from.

```pycon
>>> from scpn_theta_pinch_core import (
...     CompressionCoil,
...     DeviceConfiguration,
...     PlasmaState,
...     RegistryBinding,
... )
>>> registry = RegistryBinding(
...     version="1.0.0",
...     digest_sha256="786d9542ce76c56dd7748fa948b17efed6c073525e527ce90e6d5e29a2d00090",
... )
>>> configuration = DeviceConfiguration(
...     identifier="theta_pinch",
...     coil=CompressionCoil(coil_field_t=1.0, coil_radius_m=0.1, coil_length_m=1.0),
...     plasma=PlasmaState(plasma_pressure_pa=3.0e5),
...     registry=registry,
... )
>>> print(f"beta {configuration.beta():.3f}")
beta 0.754
>>> configuration.consistency_report()
()

```

The field holds the plasma, so the plasma cannot press harder than the field:

```pycon
>>> from dataclasses import replace
>>> replace(configuration, plasma=PlasmaState(plasma_pressure_pa=5.0e5))
Traceback (most recent call last):
    ...
scpn_theta_pinch_core.errors.DeviceConfigurationError: plasma.plasma_pressure_pa: beta 1.257 exceeds one — radial pressure balance admits no confined state above unity beta

```

A theta pinch works at high beta. A low value is accepted and reported:

```pycon
>>> thin = replace(configuration, plasma=PlasmaState(plasma_pressure_pa=1.0e5))
>>> for finding in thin.consistency_report():
...     print(f"{finding.field}: {finding.message}")
plasma.plasma_pressure_pa: beta 0.251 is below the declared high-beta floor 0.5 of theta pinches

```

## The sharp boundary

With the ion mass and the density declared, the pressure balance gives the
temperature. The speed of a magnetic disturbance follows from the field:

```pycon
>>> from scpn_theta_pinch_core import DEUTERON_MASS_KG, sharp_boundary_state
>>> state = sharp_boundary_state(
...     configuration, ion_mass_kg=DEUTERON_MASS_KG, ion_density_per_m3=1.0e22
... )
>>> print(f"{state.ion_temperature_ev:.0f} eV")
94 eV
>>> print(f"{state.alfven_speed_m_s / 1e3:.0f} km/s")
154 km/s

```

## The loss through the ends

A straight theta pinch is open at both ends. The time of the loss is scaled from one
published measurement; a longer coil holds the plasma longer, a hotter plasma leaves
earlier:

```pycon
>>> from scpn_theta_pinch_core import SCYLLAC_LINEAR_REFERENCE, end_loss_estimate
>>> reference = SCYLLAC_LINEAR_REFERENCE
>>> print(f"reference: {reference.loss_time_s * 1e6:.1f} us")
reference: 11.5 us
>>> for length in (1.0, 5.0):
...     loss = end_loss_estimate(length, state.ion_temperature_ev, reference)
...     print(f"{length:.0f} m: {loss.loss_time_s * 1e6:.1f} us")
1 m: 12.4 us
5 m: 61.8 us

```

## The complete level-0 record

`level0_physics` adds the relations for a pinch that is bent into a torus, with
helical fields that hold it in place. Its shape is declared:

```pycon
>>> from scpn_theta_pinch_core import ModelInputs, level0_physics
>>> inputs = ModelInputs(
...     ion_mass_kg=DEUTERON_MASS_KG,
...     ion_density_per_m3=1.0e22,
...     plasma_radius_m=0.01,
...     major_radius_m=2.5,
...     helical_wavenumber_per_m=20.0,
...     l1_field_ratio=0.08,
...     l0_field_ratio=0.08,
...     end_loss_reference=reference,
... )
>>> record = level0_physics(configuration, inputs)
>>> print(f"balance ratio {record.equilibrium.balance_ratio:.2f}")
balance ratio 0.78
>>> record.growth.stable, record.wall.stabilised
(False, False)

```

This shape is not held: the helical fields give less than the balance asks for, a
displacement grows, and the wall stands too far away to stop it.

The record is serialised canonically. Its digest identifies the configuration, the
inputs and every result together, and the statements on what the record does not
claim are part of it.

```pycon
>>> record.digest_sha256()
'4f80ae4d087b4314e1c2128b06219c8c88a10631f2f3b73889f91a573dcf612e'
>>> record.to_record()["non_claims"][1]
'no equilibrium, stability, compression or transport equation is solved'

```

## Where to go next

- [Architecture](../ARCHITECTURE.md) places the package among its neighbours.
- [Device 3D model contract](../DEVICE_3D_MODEL_CONTRACT.md) continues from the same
  configuration to a closed 3D model of the device.
- [ADR 0005](../adr/0005-level0-device-physics.md) names the source of each closed
  form.
