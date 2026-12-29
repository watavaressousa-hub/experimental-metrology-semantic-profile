# Reproduction

## Requirements

Use Python 3.12 or later. `requirements-lock.txt` pins the package versions used by the demonstration. The validation record must report the exact Python and dependency versions for each run; a result for one runtime and archive hash does not establish compatibility for others. The package code does not download dependencies.

## Run the package checks

From a fresh extraction or source checkout, run the commands from the package root. Keep generated evidence outside that root. The commands below create the documented local virtual environment; a local `.venv` and the `.git` directory of a checkout are allowed during development checks. All other unlisted files remain unexpected. The distributable ZIP is checked separately against its exact file inventory.

On POSIX:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements-lock.txt
python -m pip check
python -m unittest discover -s tests -v
python src/cli.py examples/synthetic/transmittance.json
python scripts/run_engine_checks.py --json-out /tmp/tg15-engine.json
```

On Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-lock.txt
python -m pip check
python -m unittest discover -s tests -v
python src/cli.py examples/synthetic/transmittance.json
python scripts/run_engine_checks.py --json-out "$env:TEMP\tg15-engine.json"
```

Use a package source approved for the execution environment. Run the checks in the same extracted archive that is identified by the recorded SHA-256.

The engine script parses all Turtle files, applies OWL-RL to a fresh graph, validates SHACL with `meta_shacl=True`, evaluates each negative case independently, rejects malformed shapes through Meta-SHACL, and runs the demonstration query before and after inference.

For comparable results, extract the same archive into two clean directories and run the checks in each. Record the operating system, Python version, dependency versions, command exit codes, and exact archive SHA-256 with the outputs. A result for one archive hash does not establish a result for another hash.
