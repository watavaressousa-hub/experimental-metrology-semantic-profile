# Experimental Metrology Semantic Profile

Version: `0.1.0-draft.8`

This package provides an experimental semantic profile, validation shapes, Python checks, queries, and synthetic examples for optical metrology concepts. It explores how quantity kinds, units, measurement roles, operating geometry, uncertainty, and provenance can be represented and checked together.

The namespace `https://example.org/tg15/profile/v0.1/` is reserved for examples. It is not an official CCPR, SIDF, KCDB, BIPM, CIE, or institutional vocabulary.

## Scope

The package contains original code and documentation, a demonstration ontology, SHACL shapes, SPARQL queries, and invented synthetic data. The examples do not contain service records or real measurement results. They illustrate selected cases for spectral density, responsivity, transmittance, haze, directional response, chromaticity, rational exponents, and synthetic service parameters.

This profile is experimental. Its calculations and validation rules apply only to the documented examples. It does not establish general unit-system behavior, scientific or institutional endorsement, standards compliance, calibration capability, or metrological traceability.

## Reproduce the checks

Use Python 3.12 or later and install the pinned dependencies from `requirements-lock.txt`. The validation record identifies the exact Python and dependency versions used for each run. A result applies only to the tested runtime and the archive hash recorded with it.

```sh
python -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip check
python -m unittest discover -s tests -v
python src/cli.py examples/synthetic/transmittance.json
python scripts/run_engine_checks.py --json-out /path/outside/package/engine.json
```

In Windows PowerShell, replace the activation command with `.\.venv\Scripts\Activate.ps1` and choose an output path outside the extracted package, such as `C:\evidence\engine.json`. Run the commands from the package root. A source checkout may contain local `.venv` and `.git` directories; other unlisted files remain unexpected. The distributable archive has its own exact file inventory check.

See [Coverage](docs/coverage.md), [Limitations](docs/limitations.md), [References](docs/references.md), and [Reproduction](docs/reproduction.md) for the checks and their boundaries.

## Authorship and license

Author: Willian A T de Sousa. The original and synthetic project content is licensed under the Apache License, Version 2.0. Third-party dependencies retain their own licenses; they are referenced and are not bundled. See [COPYRIGHT.md](COPYRIGHT.md), [NOTICE](NOTICE), [TERMS_OF_ACCESS.md](TERMS_OF_ACCESS.md), and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

A Brazilian Portuguese translation of this README is available in [README.pt-BR.md](README.pt-BR.md).
