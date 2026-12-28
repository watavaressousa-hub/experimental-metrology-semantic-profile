"""CLI entry point for the RDF, OWL-RL, SHACL, and SPARQL validation suite.

Inputs are a candidate root and optional JSON output path. Outputs are a summary
and optional machine-readable report. Example:
python scripts/run_engine_checks.py --json-out evidence/engine.json
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from engine_validation import main


if __name__ == "__main__":
    raise SystemExit(main())
