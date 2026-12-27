<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
SCPN Theta Pinch Core — VALIDATION
-->

# Validation

Every gate currently active in this repository, with its exact scope,
followed by the evidence record of each implemented capability.

## Local gates

| Gate | Command | Scope |
| --- | --- | --- |
| Preparation | `make venv` | pinned validation tools and the package with its CAD extra, matching the complete CI test cohort |
| Lint | `ruff check .` | all Python under `src/`, `tools/`, `tests/` and `benchmarks/` |
| Format | `ruff format --check .` | same scope |
| Docstrings | `pydoclint src tools fuzz tests benchmarks conftest.py` | every documented parameter agrees with its signature |
| Security rules | `bandit -q -c pyproject.toml -r src tools benchmarks` | every rule except the two that report each use of `subprocess` with a fixed argument vector |
| Import contracts | `lint-imports --no-cache --no-logo` | layers of the package, of its physics, of its observability and of its geometry; no direct import of a CAD back-end or of a neighbouring repository |
| Declared dependencies | `deptry src` | every import is declared and every declared dependency is used |
| Typing | `mypy --strict src tools fuzz tests benchmarks conftest.py` | zero errors, strict mode |
| Second type checker | `basedpyright` | zero errors on the same files |
| Tests + coverage | `pytest -q --cov=src --cov=tools --cov-branch --cov-fail-under=100` | 100 % statement and branch coverage of `src/` and `tools/`, in random order, with warnings as errors; the examples of the docstrings and of `docs/tutorials/` run with them |
| Runtime types | `pytest -q --typeguard-packages=scpn_theta_pinch_core --typeguard-collection-check-strategy=ALL_ITEMS` | every annotation of the package holds in the tests |
| Domain manifest | `python3 tools/validate_reactor_domain.py reactor-domain.json` | schema, the project, configurations and registry release of this repository, capability inventory shape and ceiling rule, safety boundary |
| Studio descriptor | `python3 tools/derive_studio_descriptor.py --check` | committed descriptor byte-identical to a fresh derivation |
| Capability inventory | `python3 tools/generate_capability_inventory.py --check` | committed inventory byte-identical to a fresh generation |
| Public API | `python3 tools/check_api_changes.py` | no removed name, moved, removed or newly required parameter or changed default against `origin/main` (in CI the commit before the change) unless a `changed` or `removed` fragment names it |
| Licensing | `reuse lint` | REUSE 3.x compliance of the full tree |
| Workflow lint | `actionlint` | all files under `.github/workflows/` |
| Workflow modularity | `python3 tools/audit_workflows.py` | distributed workflow inventory: single ownership per job, coordinator/gate contract, action pinning, size ceilings |
| Native kernels | `make rust` (`cargo fmt --check`, `cargo clippy --all-targets --features python -- -D warnings`, `cargo doc --no-deps --features python`, `cargo test` in `rust/`) | formatting, lints with warnings denied, native API documentation, kernel unit tests |
| Native parity | `pytest -q tests/test_physics_native_parity.py` | bit-exact float64 agreement of every native kernel with the Python floor (skipped hermetically when the optional native module is absent) |
| Installed wheel (CI only) | `python -I tools/installed_package_check.py --mode base\|cad --checkout <checkout>` in clean environments holding the built wheel with the kernel library (base) or with the CAD extra (cad) | package imported from site-packages, `py.typed` shipped, metadata version and kernel requirement, configuration and geometry round trip, deterministic level-0 record and device model; base must raise `CadUnavailableError` for a CAD request, cad must build a STEP model |
| Documentation | `python3 tools/preflight.py --only docs` | UTF-8 readability and link-target integrity of every Markdown file, including angle-enclosed paths with spaces and parentheses |
| Documentation site | `mkdocs build --strict --clean` | every page of `docs/` builds without a warning |
| Site links | `lychee --offline --include-fragments` | every internal link and anchor of the built site |
| Change fragments | `towncrier build --draft --version check` | every fragment in `changelog.d/` renders |
| Orchestrated | `python3 tools/preflight.py` | fail-closed run of all gates above |

`make accessibility` checks every built page against WCAG 2.2 AA with axe. It
needs Node.js and Chrome and is not part of the preflight; `docs.yml` runs it.

### Dead-code review

`make dead-code` and the static-analysis workflow print the report of vulture
over `src/`, `tools/` and `benchmarks/`. It is read by a person: a finding is
wired, or kept with its reason, and nothing is removed automatically. The
review of 2026-12-27 decided on these findings:

| Finding | Decision |
| --- | --- |
| `DeviceConfiguration.consistency_report`, `DiagnosticPlan.consistency_report` | kept: public methods for the caller (ADR 0002), covered by the tests |
| `DeviceModelCAD.faceted_meshes` | kept: public field with the meshes that the facet evidence is computed from |
| `FrameKind.MACHINE_CARTESIAN`, `SignalRole.AUXILIARY` | kept: values a declared plan may carry, read from a record by value |

### Registry release of the domain manifest

`reactor-domain.json` names one release of the reactor registry of SCPN Phase
Orchestrator (SPO) by version and digest. Which release and which
configurations belong to this repository is fixed by review, as constants in
`tools/validate_reactor_domain.py`. The manifest, the release record and, with
`--map`, the portfolio map have to agree with these constants; none of them
can select another release. The check needs no network, no map and no installed
registry package, and it finds the record beside the tool, whatever folder it
is started from.

The record is `tools/data/spo-registry-release.json`:

| Property | Value |
| --- | --- |
| Release | `1.0.0`, SHA-256 `786d9542ce76c56dd7748fa948b17efed6c073525e527ce90e6d5e29a2d00090` over the bytes of the file |
| Content | the canonical registry record: 32 configurations, and four aliases, which are not configuration identifiers |
| Origin | <https://github.com/anulum/scpn-phase-orchestrator>, `src/scpn_phase_orchestrator/reactor_semantics/registry.py` at commit `e43be147c6c6210f10d27e38ffb9f7bb92a44178` |
| Licence | AGPL-3.0-or-later, same owner as this repository; ownership record beside the file |

The file is one line without a final newline, as the registry encodes the
record that it digests; hooks and editors leave its end alone.

| Finding | Meaning |
| --- | --- |
| `registry record:` | the record is absent, unreadable or has other bytes |
| `spo_registry: unrecognised pair` | version and digest together are no published release |
| `spo_registry: wrong receiver` | a published release that this repository does not use |
| `spo_registry.source_path:` | not the path of the registry in its repository |
| `project:`, `configurations:` | another project, or not exactly the assigned configurations in order; a name that the release does not contain is reported as well |
| `map:` | the portfolio map is absent, malformed or disagrees with the constants |

A new release is taken over in one reviewed change, after the owners of the
registry and of the portfolio map have agreed to it:

1. With the registry package importable, write the record from its public
   lookup:

   ```python
   import hashlib
   import json
   from pathlib import Path

   from scpn_phase_orchestrator.reactor_semantics import (
       resolve_reactor_registry_release,
   )

   version = "1.0.0"
   digest = "786d9542ce76c56dd7748fa948b17efed6c073525e527ce90e6d5e29a2d00090"
   release = resolve_reactor_registry_release(version, digest)
   record = json.dumps(
       release.to_record(),
       ensure_ascii=False,
       allow_nan=False,
       sort_keys=True,
       separators=(",", ":"),
   ).encode("utf-8")
   assert hashlib.sha256(record).hexdigest() == digest
   Path("tools/data/spo-registry-release.json").write_bytes(record)
   ```

2. Change the constants of the validator, the values in
   `tests/test_registry_release.py` and the pair in `reactor-domain.json`.
3. Renew what carries the digest of the manifest: the Studio descriptor and
   the capability inventory with `--write`, and the recorded plan envelopes.
4. Change every other place that names the release. `git grep` with the old
   digest finds them in the code, its tests and examples and the documents,
   this table included.

## Workflow gates

The workflows run on GitHub with every push to `main` and with every pull
request; the audits and the dependency canary also run on a schedule.

The hosted surface is modular: `ci.yml` is a coordinator that carries
only trigger policy, two reusable-workflow calls, and one stable
fail-closed `gate` job aggregating every category (failure,
cancellation, and unexpected skips all fail the gate). Every job is
declared and owned exactly once in the versioned inventory
`.github/workflow-inventory.json`, which the workflow-modularity guard
verifies locally and in hosted CI.

| Workflow | Purpose |
| --- | --- |
| `ci.yml` | coordinator and stable required gate |
| `reusable-static-policy.yml` | lint, format, typing, domain policy, workflow guard |
| `reusable-tests.yml` | tests with complete statement and branch coverage; native crate gates, parity and benchmark smoke |
| `rust.yml` | native crate: advisories, licences, unused dependencies, every feature set and the tests on the oldest supported Rust, public interface, complete line and function coverage, Miri, cargo-careful, address sanitizer, the Kani proofs and mutation tests |
| `compatibility.yml` | tests on Linux ARM64 with native parity, on CPython 3.14 without the interpreter lock and on the coming CPython |
| `canary.yml` | weekly tests with the dependencies resolved to their lowest and newest versions |
| `mutation.yml` | every changed operation, limit and message of the level-0 physics makes a test fail |
| `fuzz.yml` | changed documents fed to the four public parsers for a minute, and for half an hour every week |
| `pre-commit.yml` | exact pre-commit parity |
| `codeql.yml` | Python code scanning |
| `security-audit.yml` | secrets, dependency, licence, and workflow policy |
| `docs.yml` | documentation site, links, accessibility and change fragments, no deployment |
| `sbom.yml` | reproducible dependency inventory, no release |
| `scorecard.yml` | read-only supply-chain analysis |
| `dependency-review.yml` | dependency changes of pull requests |

## Device configuration model

Evidence record of the `device_configuration_model` capability
(`computational_prototype`; design record: `docs/adr/0002-device-configuration-model.md`).

What is exercised, all under the 100 % statement-and-branch coverage gate:

- Validated frozen parameter objects (`CompressionCoil`, `PlasmaState`,
  `DeviceConfiguration`) rejecting non-finite values, non-positive
  extents, and a declared beta above one (radial pressure balance is a
  hard invariant) — every rejection branch is tested.
- The magnetic-pressure relation `p_B = B^2 / (2 mu0)` as a documented
  derived quantity, with an advisory finding for beta below a declared
  floor of one half (theta pinches run at high beta: the filed Scyllac
  review, Quinn et al. 1973, PDF p. 9, Fig. 6, shows measured on-axis
  beta reaching about 0.7 to 0.8; the Ribe 1975 credit, not on file, was
  removed on 2026-10-31), reported and never clamped.
- Canonical serialisation (sorted keys, NaN/infinity rejected on both
  emit and parse), SHA-256 digest identity, and a strict round-trip
  parser that refuses unknown fields.
- A data-only pin equality check binding the model to the SPO reactor
  registry version and digest declared in `reactor-domain.json`.

Bounded claims — what is NOT claimed:

- No parameter set describes, approximates, or validates any real
  machine; every exercised parameter set is a synthetic test fixture.
- The estimates are advisory regime checks, not equilibrium, stability,
  or end-loss results; no benchmark, dataset, solver, controller, or
  experimental correlation exists in this repository.

## Diagnostic and clock semantics

Evidence record of the `diagnostic_clock_semantics` capability
(`computational_prototype`; design record: `docs/adr/0003-diagnostic-clock-semantics.md`).

What is exercised, all under the 100 % statement-and-branch coverage gate:

- Validated frozen declaration objects (`ClockModel`,
  `DiagnosticChannelPlan`, `DeferredCandidate`, `DiagnosticPlan`)
  rejecting catalogue misalignment: inapplicable candidates,
  inadmissible carriers, evidence-vocabulary mismatches, incompatible
  clock kinds, Nyquist violations, unresolvable event-timing bounds,
  and incomplete candidate coverage — every rejection branch is tested.
- A data-only pin (`ObservabilityBinding`) to the SPO
  observability-profile catalogue release `1.0.0`
  (`d70c0de696534e5a77066ef8420cf7ca17bc4d7321984b0ac83523dbc1dce609`),
  bound in turn to reactor registry `1.0.0`; a plan pinned to any other
  release is rejected.
- A reference plan mirroring canonical practice with synthetic
  declarations: bank waveform event train, rotational-mode probe array, synthetic oscillator, each bound to its clock domain.
- Advisory checks against declared synthetic design bounds: a
  rotational/wobble instability band of 0.1–10 MHz, a 100 ns bank-timing
  bound and a ~1 ms discharge-duration bound. They were earlier credited to
  F. L. Ribe, Rev. Mod. Phys. 47 (1975) 7, which is not on file, so they
  were never checked against it; the attribution was removed (2026-10-31).
  Findings are reported, never clamped.
- Canonical serialisation (sorted keys, NaN/infinity rejected on both
  emit and parse), SHA-256 digest identity, and a strict round-trip
  parser that refuses unknown fields.

Bounded claims — what is NOT claimed:

- No channel describes a real diagnostic, measurement, or facility;
  every plan is a synthetic declaration of HOW evidence slots would be
  bound, marked `synthetic=True` by hard invariant.
- No SPO semantic-profile ingress is declared; the profile registry
  `ingress_state` for this device family remains `not_declared`, and
  no adapter, producer, or handoff exists in this repository.

### Portable plan envelope

The `diagnostic_clock_semantics` capability additionally exercises a
producer-owned portable envelope
(`src/scpn_theta_pinch_core/plan_envelope.py`,
`scpn.reactor-diagnostic-plan-envelope.v1` version `1.0.0`): one
canonically serialised object carrying the exact project identity and
owned configurations, the capability and its maturity, the
synthetic/review-only/non-actuating statements, both SPO registry pins,
the SHA-256 digest of the inner canonical plan, the producer revision,
and fixed no-observation/no-control non-claims. The committed immutable
fixture (`tests/data/plan_envelope_fixture.json`, byte hash pinned in
the tests) is verified together with positive, tamper, wrong-project,
wrong-configuration, registry-drift, duplicate-member, and non-finite
rejection paths, all under the 100 % coverage gate. The envelope claims
nothing beyond the enveloped synthetic declaration.

### Typed frames, clock relations, and acquisition geometry

The deepened model adds typed reference frames (per-repository allowed
`FrameKind` subset; every noncyclic `coordinate_frame` binding must
reference a declared frame), clock synchronisation relations
(synthetic offset/uncertainty BOUNDS between declared non-simulation
clocks with an explicit method statement — no correlation evidence is
claimed and no clock is mapped to physical wall time), and per-channel
acquisition windows and element counts with device-cited advisory
scales. Both decoders are hardened per the SPO intake architecture:
recursive exact-key refusal in every nested entry, duplicate-member
refusal, and byte-canonical refusal (a document that is not exactly
canonical bytes is rejected). The envelope is `1.1.0`, adding
`manifest_sha256` — the SHA-256 of the committed canonical
`reactor-domain.json` — verified in tests against the committed file.
All declarations remain synthetic; nothing here observes or controls
anything.

### Signal inventories, frame transformations, and clock topology

The depth slice (envelope `1.2.0`; a `1.1.0` document is refused by the
`1.2.0` codec and vice versa — no defaults, no cross-version coercion;
`1.1.0` remains historical custody at the consumer) adds three typed
declaration surfaces, every branch under the 100 % statement-and-branch
gate:

- A per-channel **signal inventory** (`SignalDeclaration`: identifier,
  quantity, unit, role, description). Hard rules: non-empty, unique and
  sorted; exactly one `carrier`; a `timing_marker` in `"s"` exactly for
  event-relative channels and forbidden otherwise; numerical-only
  channels declare a single `phase`/`rad` carrier. Quantity and unit are
  declared tokens — no SI or UCUM validation is performed or claimed —
  and no declaration creates or overrides a candidate, carrier,
  observation, or phase: the candidate profile stays authoritative. An
  advisory flags a multi-element cyclic array without an amplitude
  signal.
- **Frame transformations** (`FrameTransformation`): the frame kinds this
  repository may declare admit no transformation pair, so the
  transformation tuple must be empty and a second frame — which could
  never be connected — is refused. The model, its admissibility table
  and its declaration-only semantics (`evidence_claimed` always `False`)
  are shared with the portfolio.
- A **clock topology** (`ClockDomain`, `ClockTopology`): every physical
  clock in exactly one domain, the simulation clock in none; a domain
  holding a facility clock is rooted there, otherwise at its shot-event
  epoch; every non-root member declares a relation to its root; every
  non-reference root declares a relation to the reference root (star);
  relations must not form a cycle. The reference plan declares one
  domain (`clk_facility` root, `clk_shot` member); multi-domain rules
  are exercised by test-constructed plans. Scopes are declarations;
  `mapping_state` stays `unmapped`.

## Level-0 device physics

Evidence record of the `level0_device_physics` capability
(`computational_prototype`; design record: `docs/adr/0005-level0-device-physics.md`).
Source: W. E. Quinn et al., "Review of Scyllac theta-pinch experiments",
LA-UR-73-1053 (1973), OSTI 4460392 (open access).

What is exercised, all under the 100 % statement-and-branch coverage gate
(`src/scpn_theta_pinch_core/physics/`):

- **Sharp-boundary state** (`balance.py`): `beta = p / (B^2 / 2 mu0)` from
  the configuration, the equal-species ion temperature `T = p / (2 n e)`,
  the Alfvén speed `B / sqrt(mu0 n m_i)` and the end-to-centre propagation
  time `(L/2) / v_A` at a declared density and ion mass; `beta = 1`
  (allowed by the configuration) is refused by every sharp-boundary model,
  never clamped. Tests verify the closed forms and the `m_i^-1/2`, `n^-1/2`
  scalings.
- **Scyllac `l = 1, 0` toroidal equilibrium** (`toroidal_equilibrium.py`;
  source p. 2, eqs. 3 and 7): the excursions `delta_1`, `delta_0`, their
  product against the required `-2 / ((3 - 2 beta) h^2 a R)`, the balance
  ratio (unity at equilibrium, tested to `1e-12`), the required
  field-ratio product and the auxiliary field ratio of eq. (3). Anchor:
  the 5-m sector point of Fig. 2 (beta 0.85, a 0.7 cm, R 2.375 m,
  h 0.19 /cm) yields a required product of −0.0059 against the measured
  −0.0064 and the plotted sharp-boundary value ≈ −0.0065; the quotient
  forms of the excursions are the ones that reproduce it, which resolves
  the scan's typographical ambiguity, with a declared 10 % tolerance.
- **`m = 1` growth estimate and wall stabilisation** (`stability.py`;
  eqs. 4 and 6; the wall condition derived from eq. 6): the three terms,
  the bracket, the growth rate `h v_A sqrt(bracket)` with a stable
  disposition when the bracket is non-positive, and the reduced eq. (4)
  estimate. Anchors: the source's worked example `a = 3 cm, beta = 0.8,
  h a = 0.13 → a/b = 0.4` is reproduced to `0.40 ± 0.01` (0.399); with the
  source's stated orders of magnitude for the 5-m sector (B ~ 3.6 T,
  n ~ 2.5e22 m^-3, beta 0.85, equal field ratios with product 0.0064) the
  growth rate lands within a factor of two of the source's calculated
  1.0 MHz (the source does not print every input of its own calculation,
  so no tighter statement is made); the growth rate is exactly zero at the
  wall-stabilisation boundary.
- **End-loss scaling** (`end_loss.py`; p. 15 and Table I on p. 16): `tau ∝ L /
  T_i^(1/2)` normalised to the linear Scyllac point (5 m, 2.7 keV,
  11.5 μs); the Table I rows for Scylla IV-1 (2.13 μs) and Scylla IV-3
  (9.67 μs) are reproduced within 1 %, the spread that two-figure rounding of
  the printed temperatures allows (a reference of 2.75 keV instead of 2.7 keV
  gives 2.13 μs for Scylla IV-1); the
  scaling exponents are exact.
- A composed `Level0PhysicsRecord` (`scpn.theta-pinch-level0-physics.v1`
  `1.0.0`) with canonical bytes, SHA-256 digest and fixed non-claims, built
  from the validated configuration and explicit `ModelInputs`; every input
  rejects non-positive and non-finite values; a plasma radius not smaller
  than the coil radius is refused.
- **Native parity**: the Rust crate in `rust/` mirrors every kernel with
  identical operation order; `tests/test_physics_native_parity.py`
  compares float64 bit patterns over a 36-point state grid plus the
  equilibrium, growth, wall and end-loss inputs.
- **Reference values**: `tools/make_physics_reference.py` evaluates the
  equations a second time with sixty decimal digits and imports nothing of
  the package. `tests/test_physics_reference.py` and
  `rust/tests/physics_reference.rs` read the same table and allow sixteen
  units in the last place. Mutation tests change every operation of the
  Python formulas; `mutation.yml` fails when a change passes the tests.
  Changes that behave like the original are listed with their reason in
  [`tests/equivalent_mutants.txt`](tests/equivalent_mutants.txt).
- **Benchmark**: `benchmarks/level0_physics.py` per the ecosystem
  benchmark standard; results in `docs/benchmarks.md` and the committed
  local artefact `benchmarks/results/level0_physics.local.json`.

Bounded claims — what is NOT claimed:

- Every number is a closed-form evaluation of a 1973 sharp-boundary model
  on a synthetic configuration; no equilibrium, stability, compression or
  transport equation is solved, and no eigenvalue problem exists here.
- The anchors reproduce numbers printed in the source; they are not
  correlations with experimental data, and the growth-rate anchor is an
  order-of-magnitude reproduction by design.
- No adiabatic-compression, implosion-heating, yield, gain, reactivity or
  confinement statement is made; the end-loss scaling is an empirical
  three-device fit that the source itself contrasts with two disagreeing
  theoretical models.
- No value describes, approximates or validates any real machine; the
  benchmark measures per-point evaluation cost of two implementations of
  the same closed forms, not physics.
- Maturity stays `computational_prototype`.

## Device 3D model

Evidence record of the `device_3d_model` capability
(`computational_prototype`; design records: `docs/adr/0006-device-3d-model.md`
and `docs/adr/0007-shared-geometry-kernels.md`; consumer contract:
`docs/DEVICE_3D_MODEL_CONTRACT.md`).

The unit circle, the tessellation primitives, the closed-mesh contract and
the STL/GLB serialisers are consumed from the shared kernel library
`scpn-reactor-kernels`, pinned in the manifest (`kernel_library`: commit
object and kernel-inventory digest) and in `pyproject.toml`; their evidence
(polynomial accuracy against `libm`, exact polygon-prism identities,
quadratic convergence, closure and orientation, export layouts, native
parity) is the library's, at its `VALIDATION.md#geometry-kernels`. What
this repository exercises, all under the coverage gate
(`src/scpn_theta_pinch_core/geometry/`):

- **Device geometry** (`DeviceGeometry`): seven SI parameters of the linear
  theta-pinch envelope (discharge-tube bore and wall, tube overhang, main
  coil wall, mirror-coil length and wall, end-flange thickness) with
  fail-closed positivity, canonical bytes, SHA-256 digest and a strict
  parser refusing unknown fields and non-finite literals; every rejection
  branch is tested. The coil bore radius and the coil length are not
  repeated here: they are the validated configuration's `coil_radius_m`
  and `coil_length_m`. The layout is the qualitative arrangement of the
  linear theta pinch described in section VI.A (pp. 13-14) of the Scyllac
  review already on file for the level-0 models (W. E. Quinn et al.,
  LA-UR-73-1053 (1973)): a straight theta pinch whose main compression
  coil is flanked by mirror coils of their own bank, main and mirror coils
  sharing one bore, with a discharge tube of smaller bore inside them. The
  reference fixtures are synthetic; one anchor fixture carries the printed
  dimensions (coil bore 11 cm, coil length five metres, mirror-coil length
  16 cm, tube bore 8.8 cm) and a test proves the model reproduces every one
  of them. Reproducing a printed dimension is an anchor, never a claim
  about that machine.
- **Kernel library pin**: the manifest block `kernel_library` is validated
  field by field (distribution, version, 40-hex source commit, 64-hex
  inventory digest, sorted unique kernel identifiers, no other field); a
  contract test proves the manifest, the `pyproject.toml` dependency, the
  installed library version and the CI install steps name one commit.
- **Device model** (`DeviceModel3D`, `scpn.theta-pinch-3d-model.v1`
  `1.0.0`): seven bodies in the fixed order with declared roles and
  materials; the mirror coils abut the main coil with no gap and no
  overlap and share its bore; the tube overhangs both mirror coils by the
  declared extension and each flange caps one tube end; the plasma column
  lies inside the tube bore over the main coil; convergence of every body
  volume to its analytic cylinder or tube; refusal of a tube wider than
  the coil bore, of a column not inside the tube bore, and of a
  non-positive column radius (the library's segment refusal is re-raised
  under `DeviceGeometryError`); the fixed body inventory; determinism (two
  builds equal, digests equal); canonical bytes and one pinned reference
  digest (segments = 8) as an immutability fixture.
- **Exports**: the device-side provenance record (`glb_extras`: schema,
  both source digests, model digest, plasma radius, segment count, units,
  non-claims) is exactly what the library's GLB carries as document
  `extras`; the bytes are proven identical to the library serialisers
  called directly; the binary STL and glTF 2.0 binary layouts are read
  back with minimal specification-level readers; determinism of the bytes;
  the file writers.
- **Native parity**: `tests/test_geometry_native_parity.py` builds the
  seven device bodies on the library's Python floor and compares float64
  bit patterns of every vertex coordinate, the face index streams, the
  signed volume and the surface area against the library's native module
  (`scpn_reactor_kernels_native`); the consumer inherits the library's
  parity rather than re-proving the kernels. The crate in `rust/` carries
  physics only and is unchanged by this capability.
- **Benchmark**: `benchmarks/device_model_3d.py` per the ecosystem
  benchmark standard, measuring the library's Python floor (through the
  validated device build) against the library's native kernels; results in
  `docs/benchmarks.md` and the committed local artefact
  `benchmarks/results/device_model_3d.local.json`.

Bounded claims — what is NOT claimed:

- The bodies are analytic surfaces of a synthetic design: no B-rep solid,
  no equilibrium boundary, no engineering model. The plasma body is the
  declared column radius of the sharp-boundary models extruded over the
  main coil, not a computed plasma boundary.
- The end flanges are plain closing discs of the tube outer diameter; the
  feed-through hardware of a real assembly is not modelled, and neither
  are coil slots, feed plates, ports, diagnostics or supports.
- No material property, load, field, thermal or neutronic quantity is
  carried; the material tokens are declarations only.
- The tessellation is exact only as an inscribed polygonal prism: every
  volume and area is below the analytic value by the declared deficit, and
  that deficit is measured, not assumed.
- No value describes, approximates or validates any real machine; the
  benchmark measures tessellation cost of two implementations of the same
  kernels, not physics.
- Maturity stays `computational_prototype`.

## Device CAD model

Evidence record of the `device_cad_model` capability
(`computational_prototype`; design record: `docs/adr/0008-device-cad-model.md`;
the STEP surface of the consumer contract `docs/DEVICE_3D_MODEL_CONTRACT.md`).

The B-rep, STEP, faceting and body-evidence kernels are the shared
library's `cad` group (`scpn-reactor-kernels` pinned in the manifest
`kernel_library` block, and reachable through this package's own optional
`cad` extra, which names the same commit);
their evidence (analytic agreement, determinism, deficit bounds, refusals)
is the library's, at its `VALIDATION.md#cad-kernels`. What this repository
exercises (`src/scpn_theta_pinch_core/geometry/cad.py`,
`tests/test_geometry_cad.py`):

- **Same design, same bodies**: the seven B-rep bodies are built at the
  names, roles, material tokens and extents of the tier-G1 model, proven
  by an inventory comparison against `build_device_model`.
- **B-rep measures against the analytic closed forms**: every body's
  OpenCASCADE volume and surface area agree with the analytic cylinder or
  tube forms within the library's measure tolerance `1e-9` relative
  (measured `0` to `4.9e-16` for volume and `0` to `1.7e-16` for area in
  the reference environment), fail-closed by construction of the record.
  The closed forms the comparison uses are evaluated on the fixture values
  in the library's operation order, not written as decimal literals: the
  axial extents are sums of three fixture values whose binary result is
  not the decimal one, and an equality against a literal would be a false
  precision.
- **Faceting evidence**: every body faceted at the declared deflections
  (linear `1e-4 m`, angular `0.1 rad`) validates as a closed,
  outward-oriented mesh of the tier-G1 contract; the faceted volume
  deficit against the analytic form stays within the declared bound
  `2 d / r` (measured `3.7e-5` to `2.6e-4` against bounds `2.5e-3` to
  `2.9e-2`), and the faceted volume agrees with the tier-G1 reference mesh
  at the declared eight segments within the exact polygon-deficit bound
  `0.09968` (measured `9.942e-2` to `9.965e-2`).
- **Assembly-level placement**: the flanges close the discharge tube at
  both ends face to face, the mirror coils sit against the compression
  coil at both ends, and the flange discs carry the tube's outer radius —
  read from the assembly manifest's bounding boxes, which are the exact
  boxes of the geometry and do not move when the bodies are faceted.
- **Anchor**: every dimension the filed Scyllac review prints for the
  five-metre linear theta pinch — coil bore and length, discharge-tube
  bore, mirror-coil length — appears in the built solids, proven from the
  bounding boxes and the analytic volumes. A dimension reproduced from a
  published arrangement is an anchor, not a claim about that machine, and
  the fields the source does not print are declared as declared in the
  fixture.
- **STEP export**: the written file is exactly the byte string whose
  SHA-256 the record carries as `step_sha256`; two builds of the same
  design are byte-identical in the pinned back-end environment; a
  re-import in a separate reader process reproduces every body volume
  within `1e-9`.
- **Record**: `scpn.theta-pinch-cad-model.v1` `1.0.0` with canonical
  bytes, SHA-256 digest and fixed non-claims; one pinned reference digest
  in the reference back-end environment (cadquery 2.8.0, OCP 7.9.3.1) as
  an immutability fixture; invalid segments, invalid deflections, a
  foreign body inventory, a foreign manifest schema and a malformed STEP
  digest are refused; the plasma containment and coil-bore invariants of
  the tier-G1 build are enforced on the same path.
- **Benchmark**: `benchmarks/device_model_cad.py` per the ecosystem
  benchmark standard (build, export, facet and full record build);
  results in `docs/benchmarks.md` and the committed local artefact
  `benchmarks/results/device_model_cad.local.json`.

Bounded claims — what is NOT claimed:

- The bodies are exact analytic solids of a declared design built by a
  pinned third-party kernel: not an engineering model, no equilibrium
  boundary, no manufacturing drawing; the plasma body is the declared
  column of the level-0 models, and the end flanges are closing discs.
- Determinism of the STEP bytes is claimed within the pinned back-end
  environment only; identity across OpenCASCADE or gmsh versions is not
  claimed, and a back-end bump re-pins the record digest as a governed
  data change.
- No value describes, approximates or validates any real machine; the
  anchor fixture reproduces printed dimensions and claims nothing beyond
  that. The benchmark measures build, export and faceting cost, not
  physics.
- Maturity stays `computational_prototype`.

## Shared geometry kernel adoption

Python, the optional CAD extra and the native CI build use kernel commit
`c83745c6011d9b0ea6c413cf0b7d607c724090e7` (`2.0.0.dev0`). The manifest
records the SHA-256 of that commit's kernel inventory bytes. The library
rejects malformed mesh rows and indices, non-finite CAD evidence, exports
that lose facet area in float32, and caller-preinitialised Gmsh sessions.
This consumer does not invoke the Gmsh volume-meshing capability.

The reference mesh and CAD record digests change because the repaired
signed-volume summation changes their embedded volume measurements. The
body geometry, vertex/face data, physical equations and parameter fixtures
are unchanged. The dedicated geometry tests retain analytic volume bounds,
STEP round-trip checks, export parsing and bit-exact native parity.

The diagnostic fixture binds the new canonical manifest bytes; its producer
revision and inner plan are preserved. The Studio lifecycle evidence pointer
resolves to this file. These are design-only records: no observation,
scientific validation, federation or control authority is added.
