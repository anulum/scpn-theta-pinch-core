<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
SCPN Theta Pinch Core — documentation overview
-->

# SCPN Theta Pinch Core

Governed device-family repository for the theta-pinch configuration
within the SCPN Reactor Systems Research Group. Evidence maturity
computational_prototype: a validated device configuration model,
diagnostic and clock semantics aligned with the SCPN Phase Orchestrator
observability catalogue, level-0 device physics (the sharp-boundary
relations of the Scyllac review: operating state, toroidal equilibrium,
m = 1 growth with wall stabilisation and end-loss scaling), and
tessellated and B-rep device models with STL, glTF and STEP exports. All
parameter sets are synthetic; no real machine is described, and the claim
inventory is empty.

## Documents

- [Architecture](ARCHITECTURE.md)
- [CONTROL adapter specification](CONTROL_ADAPTER_SPECIFICATION.md)
- [Device 3D model contract](DEVICE_3D_MODEL_CONTRACT.md)
- [Threat model](THREAT_MODEL.md)
- [Benchmarks](benchmarks.md)
- [ADR 0001 — Repository boundary and ownership](adr/0001-repository-boundary.md)
- [ADR 0002 — Device configuration model and evidence-maturity semantics](adr/0002-device-configuration-model.md)
- [ADR 0003 — Diagnostic and clock semantics aligned with the SPO catalogue](adr/0003-diagnostic-clock-semantics.md)
- [ADR 0004 — Signal inventories, frame transformations, and clock topology](adr/0004-signal-frame-clock-depth.md)
- [ADR 0005 — Level-0 device physics: the Scyllac sharp-boundary relations with native parity](adr/0005-level0-device-physics.md)
- [ADR 0006 — Device 3D model: validated geometry, deterministic tessellation, open exports](adr/0006-device-3d-model.md)
- [ADR 0007 — Consume the shared geometry kernels instead of carrying copies](adr/0007-shared-geometry-kernels.md)
- [ADR 0008 — Device CAD model: B-rep solids and a deterministic STEP export on the pinned CAD kernels](adr/0008-device-cad-model.md)

## Status

| Field | State |
| --- | --- |
| Evidence maturity | computational prototype |
| Capabilities | device configuration model, diagnostic clock semantics, level0 device physics, device 3d model, device cad model |
| Claims | none |
| Latest release | 0.1.0 |
| Archive of all releases | [10.5281/zenodo.24960095](https://doi.org/10.5281/zenodo.24960095) |

The source is at <https://github.com/anulum/scpn-theta-pinch-core>.
Questions and private security reports go to <protoscience@anulum.li>.
