# Topic 6: Virtual Environments and pip

## Learning Objectives

After completing this topic, a learner can:

- Create and activate isolated Python environments with `venv`.
- Install packages with pip and record exact dependency versions.
- Separate runtime dependencies from optional development tools.
- Diagnose incompatible dependency requirements and choose a valid fix.
- Audit package vulnerabilities and install from a hash-locked file.

## Core Concepts

### Virtual Environments

A virtual environment keeps a project's packages separate from system Python
and other projects. Create one with `python -m venv .venv`, activate it for
work, and use `python -m pip` so pip targets the active interpreter. Each
project should use an environment that can be recreated independently.

### Dependency Installation and Version Pinning

`pip freeze` records installed package versions. Saving those exact pins makes
it possible to reproduce a tested package set on another machine.
`requirements.txt` is useful for capturing the direct and transitive packages
in a working environment.

### Runtime and Developer Dependencies

Runtime dependencies are needed by the application. Optional development
dependencies such as test and lint tools can be installed with a package extra
when doing development, and omitted from a production installation.

### Dependency Conflicts and Constraints

Two packages can require incompatible versions of the same dependency. A
constraints file cannot make contradictory requirements compatible. Resolve
the conflict by updating a package that supports the new version or selecting
compatible package releases, then verify the installed set with `pip check`.

### Security Audits and Hash-Locked Installation

`pip-audit` checks package versions against vulnerability data. Version pins
select releases; hashes additionally verify the downloaded artifacts.
`pip-compile --generate-hashes` creates a complete lock, and
`pip install --require-hashes` enforces its hashes during installation.

## Problems

1. **P01 — New Developer Onboarding Environment**
   Create an isolated environment, install `requests`, and verify the active
   interpreter and installed packages.
2. **P02 — Reproducible Build for Deployment**
   Capture a package set with `pip freeze`, recreate it in a fresh environment,
   and compare normalized pins.
3. **P03 — Separating Runtime and Developer Dependencies**
   Declare runtime requirements and an optional `dev` extra in `pyproject.toml`
   and verify both installation modes.
4. **P04 — Resolving a Dependency Conflict**
   Reproduce opposing `urllib3` requirements, inspect `pip check`, and resolve
   the conflict with a compatible legacy SDK release.
5. **P05 — Supply-Chain Security Audit and Hash-Locked Install**
   Audit dependencies, upgrade vulnerable versions, generate a hash lock, and
   verify a `--require-hashes` installation.

## Folder Structure

```text
t06-virtual-environments-and-pip/
├── README.md
├── t06-p01-new-developer-onboarding-environment/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/onboarding_environment/
├── t06-p02-reproducible-build-for-deployment/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   ├── requirements.txt
│   └── src/reproducible_build/
├── t06-p03-separating-runtime-and-developer-dependencies/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   └── src/dependency_groups/
├── t06-p04-resolving-a-dependency-conflict/
│   ├── README.md
│   ├── pyproject.toml
│   ├── requirements-dev.txt
│   ├── packages/
│   └── src/dependency_conflict/
└── t06-p05-supply-chain-security-audit-and-hash-locked-install/
    ├── README.md
    ├── pyproject.toml
    ├── requirements-dev.txt
    ├── requirements.txt
    ├── requirements.lock
    └── src/supply_chain_audit/
```

The dependency audit workflow is in
`.github/workflows/t06-dependency-audit.yml`. Virtual environments, caches and
generated build files are local artifacts and are not committed.
