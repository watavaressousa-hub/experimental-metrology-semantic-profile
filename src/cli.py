import json
import sys
from pathlib import Path
from core import validate_legacy_shape


def main(path):
    record = json.loads(Path(path).read_text(encoding="utf-8"))
    errors = validate_legacy_shape(record)
    print(json.dumps({"valid": not errors, "errors": errors, "provenance": record.get("provenance")}, indent=2))
    return 0 if not errors else 1


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("usage: python src/cli.py <synthetic-json-file>")
    raise SystemExit(main(sys.argv[1]))
