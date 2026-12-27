<!--
SPDX-License-Identifier: AGPL-3.0-or-later
Commercial license available
© Concepts 1996–2026 Miroslav Šotek. All rights reserved.
© Code 2020–2026 Miroslav Šotek. All rights reserved.
ORCID: 0009-0009-3560-0851
Contact: www.anulum.li | protoscience@anulum.li
SCPN Theta Pinch Core — CHANGELOG
-->

# Changelog

Each release adds its notes below this paragraph. The older entries were written
by hand.

<!-- towncrier release notes start -->

## [Unreleased]

### Changed

- Workflow commands longer than the YAML line limit are split with a line
  continuation; what runs is unchanged.
- Markdown and TOML files follow the new linters: table separator rows carry
  spaces; e-mail addresses are autolinked; the NOTICE title is a heading; pipes
  inside code in table cells are escaped, so those rows render as one cell;
  repeated `Added` and `Changed` lists within a release section are one list (no
  entry changed); TOML comments are aligned (`pyproject.toml`; the data are
  unchanged).
- The brand marks are those of the owner's 2026-12-08 brand kit: their
  metadata is the shared house set (title, author, description, copyright
  and licence, and the kit's name) instead of the editing tool's entries;
  the image data is unchanged, and every digest pin follows the new bytes.
- The XMP sidecar of the README artwork (`docs/assets/repo_header.xmp`)
  drops one subject entry and the source digests of the private master
  illustration and emblem; it keeps the title, the description, the
  remaining subjects, the image digest, the type and the format.
- The generated header figures (`docs/assets/repo_header_*.png`) carry the
  house metadata set (title, author, description, copyright and licence, and
  a comment naming the collection and the repository) instead of the
  plotting library's name; the pixel data and every other chunk are
  unchanged. `docs/assets/generate_header.py` writes the same set and drops
  that name.
- The metadata of `docs/assets/repo_header.png` is the house set (title,
  author, description, copyright and licence, and a comment naming the
  collection and the repository) instead of the tool and provenance text it
  carried; the pixel data and every other chunk are unchanged.

### Added

- Supply-chain and CI hardening: every workflow job starts with the pinned
  egress-hardening step; the security audit scans every requirements lock
  with osv-scanner and runs the repository's own Semgrep rules
  (`.semgrep.yml`) in a digest-pinned container without network; pull
  requests get a dependency review. `tests/test_ci_hardening.py` keeps the
  arrangement in place.
- Lint hooks for YAML (yamllint), Markdown (markdownlint-cli2) and TOML
  (taplo), and a conventional-commit form check at commit-msg beside the
  trailer check.
- `SECURITY-INSIGHTS.yml`, an OpenSSF Security Insights 2.2.0 document of the
  reporting route, the owner, the licence, the linked policies, the security
  tools the workflows run and the release distribution points, and
  `MAINTAINERS.md` with the bus factor (one).
  `tests/test_security_insights.py` binds every fact the document states to
  the repository, and the surface table enrols the new file.
- The Zenodo archive of release 0.1.0 in the README and the citation file:
  a DOI badge for the concept DOI `10.5281/zenodo.24960095`, a citation paragraph naming
  the concept and version DOIs, and both DOIs in `CITATION.cff` (`doi` holds
  the concept DOI, as in the group's other cores).
- The OpenSSF Scorecard badge, now that the Scorecard workflow publishes its
  result.

## [0.1.0] - 2026-12-08

### Security

- `configuration_from_bytes` and `geometry_from_bytes` refuse duplicate JSON
  members and any document that is not byte-for-byte the canonical
  serialisation, as the diagnostic-plan and plan-envelope parsers already
  did; a duplicate member was resolved last-wins.
- All four public parsers report JSON nested deeper than the decoder can
  follow as their own error type; a `RecursionError` previously escaped
  them. Property and fuzz tests cover arbitrary bytes, single-byte
  mutations, field substitutions and overflowing number literals.

### Fixed

- `build_device_cad` raises `CadUnavailableError` when the optional CAD
  back-end is missing, as documented; it previously re-raised it as
  `DeviceGeometryError`.

### Added

- Installation and quick-start sections in the README; a test runs the
  example, compares its output with the README text, checks that every
  install command names the tag of the declared version and that the
  hash-locked install builds without build isolation after the build lock.
- `tools/check_commit_trailers.py --audit-range REV_RANGE` checks the
  messages of existing commits read-only with the commit-msg rules; exit `2`
  when the range cannot be read.
- README badge block for the evidence this repository has earned: the CI,
  CodeQL, pre-commit, security-audit and docs workflows on `main`, the
  AGPL-3.0-or-later licence, the commercial licence route and GitHub
  Sponsors, bound by a contract test; unearned services stay forbidden.
- An installed-wheel job in the required CI gate: the wheel is built
  without build isolation from hash-locked `setuptools` and `wheel`
  (`requirements-build.txt`), installed into clean base and CAD environments
  and exercised from outside the checkout by `tools/installed_package_check.py`.

- Device CAD model (`src/scpn_theta_pinch_core/geometry/cad.py`), the
  fifth implemented capability at `computational_prototype` (ADR 0008):
  the same seven bodies as exact B-rep solids of revolution, built by the
  pinned third-party OpenCASCADE kernel through the shared library's CAD
  group, with a `DeviceModelCAD` record
  (`scpn.theta-pinch-cad-model.v1`) carrying both source digests, the
  declared plasma radius, the declared deflections and reference segment
  count, the back-end versions, the assembly manifest, the STEP digest and
  the per-body evidence, plus `write_step` writing exactly the digested
  bytes. The per-body evidence is the shared library's, not this
  repository's: the checks are statements about a solid, a mesh and a
  bound, so a violated bound raises the library's error and the build
  re-raises it. The anchor fixture is exercised at this tier too — a test
  proves the coil bore and length, the discharge-tube bore and the
  mirror-coil length the filed Scyllac review prints all appear in the
  built solids. The kernel-library pin moves to the commit carrying the
  CAD group, its body-evidence kernel and its bounding-box correction, and
  the library's CAD back-end stays optional — this package declares its own
  `cad` extra naming the same commit, rather than making a roughly
  one-gigabyte B-rep kernel a hard requirement of a package whose other
  four capabilities do not need it; the CI gains a `cad` job that
  installs the system library the mesher's wheel links against before the
  extra; the manifest, descriptor, inventory and envelope fixture are
  regenerated; a standard-conformant benchmark with a committed local
  artefact is added.

  The library's bounding-box correction was found here: the assembly-level
  placement checks read the manifest's boxes, and two bodies that meet
  face to face were reported a deflection apart, because the kernel's box
  consulted the triangulation that the faceting had attached.

- Device 3D model (`src/scpn_theta_pinch_core/geometry/`), the fourth
  implemented capability at `computational_prototype` (ADR 0006 and ADR
  0007): a validated `DeviceGeometry` of the linear theta-pinch envelope
  (discharge-tube bore and wall, tube overhang, main-coil wall,
  mirror-coil length and wall, end-flange thickness — the coil bore and
  length stay in the configuration), and a `DeviceModel3D` record
  (`scpn.theta-pinch-3d-model.v1`) composing seven closed,
  outward-oriented triangle bodies: discharge tube, main compression
  coil, two mirror coils abutting it, two end flanges and the declared
  plasma column. The layout follows section VI.A of the Scyllac review
  already on file; every dimension is synthetic. Binary STL and glTF 2.0
  binary exports carry the device provenance in the document `extras`.
  The unit circle, the primitives, the mesh contract and the serialisers
  are consumed from the shared kernel library `scpn-reactor-kernels`,
  pinned by commit object and kernel-inventory digest in
  `pyproject.toml` and in the manifest block `kernel_library` (validated
  field by field and cross-checked by a contract test); every body is
  proven bit-exact against the library's native module. The manifest
  declares the capability, the owned domain
  `device_geometry_and_3d_model` and the excluded domain
  `shared_physics_geometry_and_numerics_kernels`; descriptor and
  inventory regenerated; the envelope fixture regenerated for the new
  `manifest_sha256` (plan bytes unchanged). A standard-conformant
  benchmark (`benchmarks/device_model_3d.py`) with a committed local
  artefact and a `docs/benchmarks.md` section; CI installs the package so
  the pinned library resolves, and the native job additionally builds the
  library's native module so the parity file never skips.

- Level-0 device physics (`src/scpn_theta_pinch_core/physics/`), the third
  implemented capability at `computational_prototype` (ADR 0005): the
  sharp-boundary relations of the 1973 Scyllac review — operating state
  (beta, ion temperature, Alfvén speed, end propagation time), the
  `l = 1, 0` toroidal equilibrium, the `m = 1` growth estimate with the
  wall-stabilisation condition, and the empirical end-loss scaling — with
  a canonical `Level0PhysicsRecord` and explicit `ModelInputs`. Native
  kernels (`rust/`, crate `scpn-theta-pinch-rs`, optional distribution
  `scpn-theta-pinch-native`) reproduce every value bit for bit, proven by
  parity tests; a standard-conformant benchmark
  (`benchmarks/level0_physics.py`) with a committed local artefact and
  `docs/benchmarks.md`. The manifest declares the capability and the
  owned domain `analytic_device_physics_models`; descriptor and inventory
  regenerated; the envelope fixture regenerated for the new
  `manifest_sha256` (plan bytes unchanged). Gates extended: `mypy` scope
  includes `benchmarks/` (and `make typecheck` now covers `src/`), a
  `rust` CI job runs the crate gates, parity and a benchmark smoke,
  `make rust` locally.

- Diagnostic-plan depth: per-channel signal inventories, frame
  transformations with a fixed kind-admissibility table and connectivity
  rule, and a clock topology partitioning the physical clocks into rooted
  domains with a star of relations to the reference root. Envelope
  `scpn.reactor-diagnostic-plan-envelope.v1` bumped to `1.2.0`; the
  fixture is regenerated from the public surface and re-pinned. All new
  members are declarations: no observation, phase, mapping, or control
  authority is created.
- Local gate parity with the wider ecosystem: the pre-commit chain now
  also runs REUSE licensing compliance and a typographical checker
  (`_typos.toml` carries the deliberate reactor vocabulary), and adds
  the upstream YAML, TOML, large-file and private-key guards. Licensing
  and spelling were previously verified only in hosted CI, so a broken
  REUSE annotation — including the aggregate annotation that covers the
  binary header images — could reach a push before being caught.
- Generated repository header artwork: `docs/assets/generate_header.py`
  renders three deterministic 1280x640 images from the repository's own
  domain surface (the compression-coil device view used by the README,
  the beta pressure-balance gate, and the implosion sequence).
- Modular hosted-workflow surface per the ecosystem workflow-modularity
  standard: `ci.yml` reduced to a coordinator with a stable fail-closed
  `gate` job, single-responsibility reusable workflows for static
  analysis/repository policy and for tests, a versioned machine-readable
  inventory (`.github/workflow-inventory.json`,
  `scpn.workflow-inventory.v1` `1.0.0`), and a fail-closed modularity
  guard (`tools/audit_workflows.py`) enforced locally (preflight gate,
  pre-commit hook) and in hosted CI. The duplicate documentation-links
  step was removed from the CI chain; `docs.yml` remains the single
  owner of documentation validation.

- Typed reference frames, clock synchronisation relations (synthetic
  bounds only; no correlation evidence claimed), and per-channel
  acquisition windows and element counts in the diagnostic model;
  hardened decoders (recursive exact-key, duplicate-member, and
  byte-canonical refusal in both codecs); envelope `1.1.0` adding
  `manifest_sha256` over the committed canonical `reactor-domain.json`
  (fixture regenerated; byte hash re-pinned in tests).

- Portable diagnostic-plan envelope
  (`src/scpn_theta_pinch_core/plan_envelope.py`,
  `scpn.reactor-diagnostic-plan-envelope.v1` version `1.0.0`): a
  producer-owned, canonically serialised wrapper carrying project
  identity, exact owned configurations, capability and maturity,
  synthetic/review-only/non-actuating statements, both SPO registry
  pins, the inner plan's SHA-256, the producer revision, and fixed
  no-observation/no-control non-claims; strict parsers refuse unknown,
  duplicate, and non-finite members, and an immutable committed fixture
  exercises the exchange end to end.

- Diagnostic and clock semantics model
  (`src/scpn_theta_pinch_core/observability.py`), the second implemented
  capability at `computational_prototype`: frozen clock, channel,
  deferral, and plan objects aligned fail-closed with the pinned SPO
  observability-profile catalogue (candidate applicability, carrier
  admissibility, exact class-fixed evidence vocabularies, clock-kind
  compatibility, Nyquist and event-timing bounds); cited advisory band
  and timing checks; canonical serialisation with SHA-256 digests and
  strict NaN-rejecting round-trip parsing (design record
  `docs/adr/0003-diagnostic-clock-semantics.md`).

- Device configuration model (`src/scpn_theta_pinch_core/`), the first implemented
  capability at `computational_prototype`: validated frozen parameter
  objects with device-specific invariants and documented, cited
  consistency estimates; canonical serialisation with SHA-256 digests
  and strict NaN-rejecting round-trip parsing; a data-only pin to the
  SPO reactor registry; and the reactor-domain validator branch
  enforcing populated capability inventories with the ADR 0002
  evidence-maturity ceiling rule (design record
  `docs/adr/0002-device-configuration-model.md`).

- Architecture-only repository scaffold: governance, security, licensing,
  REUSE metadata, contribution and support policies, and citation metadata.
- Machine-readable domain manifest `reactor-domain.json` binding the project
  to SCPN Phase Orchestrator reactor registry `1.0.0`
  (configuration `theta_pinch`).
- Device-owned CONTROL adapter specification and threat model.
- Derived Studio portfolio descriptor (`not_federated`) and generated
  capability inventory (zero implemented capabilities).
- Validation tooling: domain-manifest validator, descriptor derivation and
  inventory generation with drift checks, and a fail-closed preflight
  orchestrator, each with statement- and branch-complete tests.
- Continuous-integration, code-scanning, security-audit, documentation,
  SBOM, pre-commit, and Scorecard workflow definitions (read-only
  permissions; no publication or deployment workflows).

### Changed

- The README opens with the group's illustrated header image, described by
  `docs/assets/repo_header.xmp`, carries the Buy Me a Coffee badge beside
  GitHub Sponsors and closes with the PROTOSCIENCE, ANULUM and Fortis Studio
  logos. The owner's brand marks are in `docs/assets/brand/` under
  `LicenseRef-Owner-Supplied-Emblem`, each pinned by SHA-256 in
  `tests/test_brand_marks.py`. `docs/assets/generate_header.py` no longer
  writes `repo_header.png`.
- The development and audit tools move to cyclonedx-bom 9.0.2, reuse 6.3.0,
  ruff 0.17.6, mypy 2.4.1, pytest 9.2.0, hypothesis 6.170.29, coverage
  7.18.0, PyYAML 6.0.4, types-PyYAML 6.0.12.20261206 and maturin 1.16.0,
  with every lock regenerated; the code-scanning, Scorecard and Go set-up
  actions and the reuse and typos hooks move to their newest releases, and
  the Scorecard workflow publishes its result.
- The end-loss scaling cites the page that states it (p. 15 of the Scyllac
  review; Table I is on p. 16), and the evidence record says why the Table I
  rows agree only within 1 %: two-figure rounding of the printed
  temperatures. No value changes.
- `MU0` documents its convention: the pre-2019 SI value `4 pi x 10^-7` H/m
  used by the cited theta-pinch literature, about `5.4 x 10^-10` relative
  below CODATA 2018 and `1.3 x 10^-10` above CODATA 2022, in Python and in the
  native crate. The proton and deuteron masses name their edition, CODATA
  2018, and the offset to CODATA 2022; the elementary charge is the exact SI
  value. No value changes; tests bind each convention.
- `scpn_theta_pinch_core.observability` is now a package with one module per
  responsibility — vocabulary, catalogue binding, frames, clocks, signals and
  channels, plan composition, record parsing — behind the unchanged public
  import path. The 34 public names, canonical plan bytes and refusal
  behaviour are unchanged.
- The documentation gate reads only files git would publish, so a
  git-ignored private tree is never link-checked. Hooks without their own
  stage list run before a commit and before a push only; commit-msg runs the
  trailer guard alone.
- Local and hosted gates check the same cohorts: `conftest.py` joins the
  typed cohort everywhere and `make validate` runs the workflow audit. A parity
  test binds the make targets and the preflight plan to the hosted workflows,
  and an enrollment test maps every tracked file — including the native crate
  and the benchmarks — to exactly one gated surface.
- Install every CI dependency from hash-locked requirement sets with
  `--require-hashes`: the development toolchain, the CAD extra, the audit
  and inventory tools, and the first-party kernel library by source-archive
  digest at the commit pinned in `pyproject.toml`. `make lock` regenerates
  the sets; the package itself installs with `--no-deps`. Toolchain, action
  and interpreter pins move to their newest releases.

- Native surface documentation is now a compiler gate, not a habit: the crate
  denies `missing_docs`, `missing_debug_implementations` and `unsafe_code`, and
  denies rustdoc's broken and private intra-doc links and invalid Rust code
  blocks. `cargo doc --no-deps` joins the local `rust` target and the hosted
  `rust` job, so a public item that ships without documentation fails the build
  rather than accumulating as debt for the next reader.

- Studio portfolio descriptor schema ratified at version 1.1.0 after
  downstream review, before any consumer adoption (1.0.0 superseded
  unconsumed): canonical JSON Schema published in-repository with a strict
  unknown-field policy, explicit source repository, nullable lifecycle
  evidence pointer, nullable versioned control-intent reference, ratified
  capability item shape, and a machine-protection object (independent
  final-veto owner with availability `not_assessed`) replacing the former
  boolean flag.
