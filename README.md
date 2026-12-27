<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
SCPN Theta Pinch Core — README
-->

<div align="center">
  <img src="docs/assets/repo_header.png"
       alt="An axial field and a circumferential current mark a theta-pinch column.">
</div>

# SCPN Theta Pinch Core

[![CI](https://github.com/anulum/scpn-theta-pinch-core/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/anulum/scpn-theta-pinch-core/actions/workflows/ci.yml)
[![CodeQL](https://github.com/anulum/scpn-theta-pinch-core/actions/workflows/codeql.yml/badge.svg?branch=main)](https://github.com/anulum/scpn-theta-pinch-core/actions/workflows/codeql.yml)
[![Pre-commit](https://github.com/anulum/scpn-theta-pinch-core/actions/workflows/pre-commit.yml/badge.svg?branch=main)](https://github.com/anulum/scpn-theta-pinch-core/actions/workflows/pre-commit.yml)
[![Security audit](https://github.com/anulum/scpn-theta-pinch-core/actions/workflows/security-audit.yml/badge.svg?branch=main)](https://github.com/anulum/scpn-theta-pinch-core/actions/workflows/security-audit.yml)
[![Docs](https://github.com/anulum/scpn-theta-pinch-core/actions/workflows/docs.yml/badge.svg?branch=main)](https://github.com/anulum/scpn-theta-pinch-core/actions/workflows/docs.yml)
[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/anulum/scpn-theta-pinch-core/badge)](https://scorecard.dev/viewer/?uri=github.com/anulum/scpn-theta-pinch-core)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24960095.svg)](https://doi.org/10.5281/zenodo.24960095)
[![License: AGPL-3.0-or-later](https://img.shields.io/badge/License-AGPL--3.0--or--later-blue.svg)](LICENSE)
[![Commercial license available](https://img.shields.io/badge/Commercial_license-available-success.svg)](mailto:protoscience@anulum.li?subject=SCPN%20Theta%20Pinch%20Core%20Commercial%20License)
[![Sponsor](https://img.shields.io/badge/Sponsor-GitHub%20Sponsors-ea4aaa?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/anulum)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-anulum-ffdd00?logo=buymeacoffee&logoColor=black)](https://buymeacoffee.com/anulum)

Governed device-family repository for theta-pinch fusion systems within the
SCPN Reactor Systems Research Group. This repository is the designated
owner of device-level truth for the `theta_pinch` configuration of the SCPN
Phase Orchestrator reactor registry (azimuthal-current pinch).

**Evidence maturity: `computational_prototype`** (per-capability; ADR 0002).
Five capabilities are implemented: the device configuration model —
validated parameter objects with documented consistency estimates,
canonical serialisation, and a data-only SPO registry pin
(evidence: `VALIDATION.md#device-configuration-model`) — and the
diagnostic and clock semantics model — synthetic channel and clock
declarations aligned fail-closed with the pinned SPO observability
catalogue (ADR 0003, evidence:
`VALIDATION.md#diagnostic-and-clock-semantics`); and the level-0 device
physics — the sharp-boundary relations of the 1973 Scyllac review
(operating state, `l = 1, 0` toroidal equilibrium, `m = 1` growth estimate
with wall stabilisation, end-loss scaling) evaluated on the validated
configuration, with optional native kernels proven bit-exact against the
Python floor (ADR 0005, evidence: `VALIDATION.md#level-0-device-physics`);
and the device 3D model — a validated mechanical envelope of the linear
theta-pinch layout and seven analytic bodies tessellated into closed
triangle meshes with binary STL and glTF 2.0 exports, built on the pinned
shared geometry kernels (ADR 0006 and ADR 0007, evidence:
`VALIDATION.md#device-3d-model`, consumer contract:
`docs/DEVICE_3D_MODEL_CONTRACT.md`); and the device CAD model — the same
seven bodies as B-rep solids on the pinned third-party OpenCASCADE kernel
through the shared library's CAD group, each checked against its analytic
closed form and against its tessellated twin, with a normalised
deterministic STEP export (ADR 0008, evidence:
`VALIDATION.md#device-cad-model`).
No parameter set, channel or body describes any real machine or diagnostic; the claim inventory
is empty and verified by the domain validator.

## Scope

This repository owns, for the theta-pinch device family:

- the analytic device physics models: closed-form and 0-D models from the
  theta-pinch literature evaluated on the validated configuration (no
  solver code, no FUSION seam);
- the device boundary: plant and experiment truth, shot lifecycle, and
  configuration policy for linear devices in which a fast-rising axial
  magnetic field, driven by a single-turn coil around the discharge tube,
  induces an azimuthal plasma current whose interaction with the axial
  field radially implodes and compresses the column;
- implosion-heating and adiabatic-compression semantics at device level
  (shock formation, end-loss timescales of the open-ended geometry) as
  configuration facets;
- diagnostic semantics, reference frames, and clock identity declarations;
- actuator-response model boundaries and the declared safety envelope;
- the device-owned CONTROL adapter specification;
- the binding to the SCPN Phase Orchestrator reactor registry
  (version `1.0.0`, digest
  `786d9542ce76c56dd7748fa948b17efed6c073525e527ce90e6d5e29a2d00090`);
- the machine-readable domain manifest `reactor-domain.json` and the derived
  Studio portfolio descriptor (integration state `not_federated`).

## Explicit exclusions

- **Axial-current Z-pinch devices** (current/field roles reversed):
  `SCPN-Z-PINCH-CORE`.
- **FRC equilibrium, transport, and stability physics**: `SCPN-FRC-CORE` —
  theta-pinch-class programming appears there only as an FRC formation
  facet; this repository owns the theta pinch as a compression device in
  its own right.
- **Dense plasma focus**: `SCPN-DENSE-PLASMA-FOCUS-CORE`.
- **Solver mathematics and validation evidence**: `SCPN-FUSION-CORE` until
  an exact surface passes the reactor family migration gate; no solver code
  exists in, or was copied into, this repository.
- **Typed signal semantics and comparability**: `SCPN-PHASE-ORCHESTRATOR`
  (review-only output; never actuation).
- **Control admission and action formation**: `SCPN-CONTROL` is the sole
  software authority that forms an admitted `ControlAction`.
- **Machine protection**: independent systems retain the final veto.
- **Portfolio presentation, identity, entitlement, and execution gating**:
  `SCPN-STUDIO`.

## Non-claims

This repository is not machine-ready, not safety-certified, and not
reactor-ready. It contains no implemented solver, no controller, no
experimental correlation, no dataset, and no published artefact; the
level-0 sharp-boundary models and their timing benchmark are computational
prototypes, not validated performance or confinement claims, and no
parameter set describes or validates any real machine. Coil-geometry and fuel-cycle choices are configuration
facets, not separate claims. No capability has reached any
evidence-maturity state beyond `computational_prototype`.

## Installation

The package needs Python 3.13 or later. It is installed from this
repository; it is not on PyPI yet.

```bash
python3 -m venv .venv
. .venv/bin/activate
python -m pip install "scpn-theta-pinch-core @ git+https://github.com/anulum/scpn-theta-pinch-core.git@v0.1.0"
```

The optional CAD back-end (B-rep geometry and STEP export) is the `cad`
extra; it also needs the host's OpenGL utility library (`libglu1-mesa` on
Debian and Ubuntu):

```bash
python -m pip install "scpn-theta-pinch-core[cad] @ git+https://github.com/anulum/scpn-theta-pinch-core.git@v0.1.0"
```

For an environment whose every download is checked against a hash, install
from a checkout of the release tag. The build back-end comes from its own
hash-locked set first, and both packages are then built without build
isolation, so pip fetches nothing unhashed:

```bash
git clone --branch v0.1.0 https://github.com/anulum/scpn-theta-pinch-core.git
cd scpn-theta-pinch-core
python -m pip install --require-hashes -r requirements-build.txt
python -m pip install --no-build-isolation --require-hashes -r requirements-kernels.txt
python -m pip install --no-build-isolation --no-deps .
```

## Quick start

Validate a synthetic theta-pinch configuration and evaluate the level-0
sharp-boundary pressure balance of its compression coil: the plasma beta
and the ion temperature it implies at a declared deuteron density of
10^22 m^-3, with equal ion and electron temperatures. The parameter set
describes no real machine; the registry pin is the one this repository
binds to.

```python
from scpn_theta_pinch_core import configuration_from_record
from scpn_theta_pinch_core.physics import DEUTERON_MASS_KG, sharp_boundary_state

record = {
    "identifier": "theta_pinch",
    "coil": {"coil_field_t": 1.0, "coil_radius_m": 0.1, "coil_length_m": 1.0},
    "plasma": {"plasma_pressure_pa": 3.0e5},
    "registry": {
        "version": "1.0.0",
        "digest_sha256": "786d9542ce76c56dd7748fa948b17efed6c073525e527ce90e6d5e29a2d00090",
    },
}
configuration = configuration_from_record(record)
print(configuration.digest_sha256())
state = sharp_boundary_state(
    configuration, ion_mass_kg=DEUTERON_MASS_KG, ion_density_per_m3=1.0e22
)
print(f"beta {state.beta:.2f}, ion temperature {state.ion_temperature_ev:.0f} eV")
```

It prints the configuration digest, the beta and the ion temperature:

```text
067a768adbe00f6a13567c7ae51c20b2b7ff9911b9c82c4c80ee70d1fd7f2261
beta 0.75, ion temperature 94 eV
```

`tests/test_readme_quick_start.py` runs this example and compares its output
with the text above. The tutorial
[`docs/tutorials/theta-pinch.md`](docs/tutorials/theta-pinch.md) continues
from here to the complete level-0 record.

## Architecture

The five-surface boundary and the position of this repository in the SCPN
ecosystem are defined in [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md) and
fixed by
[`docs/adr/0001-repository-boundary.md`](docs/adr/0001-repository-boundary.md).
The threat model is in [`docs/THREAT_MODEL.md`](docs/THREAT_MODEL.md); the
CONTROL adapter contract is in
[`docs/CONTROL_ADAPTER_SPECIFICATION.md`](docs/CONTROL_ADAPTER_SPECIFICATION.md).

## Validation

Every gate currently active in this repository is listed in
[`VALIDATION.md`](VALIDATION.md). The local sequence is:

```bash
make venv        # pinned tools and the package's CAD validation extra
make lint        # ruff, pydoclint, bandit, import contracts, declared dependencies
make typecheck   # mypy --strict and basedpyright
make test        # pytest with 100 % statement and branch coverage, then with runtime type checks
make validate    # domain manifest, descriptor, inventory, workflow and public API checks
make links       # strict documentation site and its internal links
make changelog   # change fragments render
make rust        # native crate: fmt, clippy, rustdoc, tests
make preflight   # the full fail-closed gate sequence
```

`make venv` prepares the complete Python validation environment, including
the optional CAD extra exercised by the test cohort. CAD remains optional
for consumers of the package. The Make targets, preflight and CI retain
the same source and tooling coverage scope and four-root strict typing.

## Security

See [`SECURITY.md`](SECURITY.md) for the supported states and the private
reporting route (<protoscience@anulum.li>).

## Licensing

AGPL-3.0-or-later for the public repository, with a commercial licence
available (see [`NOTICE.md`](NOTICE.md)). Licence texts are under
[`LICENSES/`](LICENSES/); machine-readable licensing metadata follows
REUSE 3.x (`REUSE.toml`).

## Citation

Citation metadata is provided in [`CITATION.cff`](CITATION.cff). Every release
is archived on Zenodo under the concept DOI
[10.5281/zenodo.24960095](https://doi.org/10.5281/zenodo.24960095), which always
resolves to the latest version. The source archive of version 0.1.0 has the
version DOI [10.5281/zenodo.24960096](https://doi.org/10.5281/zenodo.24960096).

<p align="center">
  <a href="https://www.anulum.li">
    <img src="docs/assets/protoscience_logo.png" height="44" alt="PROTOSCIENCE">
  </a>
  <br><br>
  <a href="https://www.anulum.li">
    <img src="docs/assets/anulum_logo.png" height="70" alt="ANULUM">
  </a>
  &nbsp;&nbsp;&nbsp;&nbsp;
  <a href="https://www.anulum.li">
    <img src="docs/assets/fortis_studio_logo.jpg" height="70" alt="Fortis Studio">
  </a>
  <br>
  <em>Developed by <a href="https://www.anulum.li">ANULUM</a> / Fortis Studio under PROTOSCIENCE</em>
</p>

## Text and data mining reservation

The rightsholder, Miroslav Šotek (ANULUM), expressly reserves the use of the
works in this repository for text and data mining, including the collection of
this content for, and its use in, training, fine-tuning or evaluating machine
learning and artificial intelligence models, in accordance with Article 4(3) of
Directive (EU) 2019/790 and the national provisions transposing it.

No permission for such use has been granted beyond what the licence in
`LICENSE` grants. This reservation does not change that licence: uses the
licence permits remain permitted on its terms, including its attribution and
share-alike conditions.

Reservation made on 2026-10-19. Requests for permission: contact the
rightsholder through the contact listed in this repository.
