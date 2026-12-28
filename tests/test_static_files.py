import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class StaticFileTests(unittest.TestCase):
    def test_citation_fields_license_and_author(self):
        cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn('given-names: "Willian A T"', cff)
        self.assertIn('family-names: "de Sousa"', cff)
        self.assertIn("license: Apache-2.0", cff)
        self.assertNotIn("date-released:", cff)
        self.assertTrue((ROOT / "LICENSE").is_file())
        self.assertIn("Apache License", (ROOT / "LICENSE").read_text(encoding="utf-8"))
        terms = (ROOT / "TERMS_OF_ACCESS.md").read_text(encoding="utf-8")
        self.assertIn("Apache-2.0", terms)
        self.assertIn("aceitação desta versão e do hash exato", terms)

    def test_sbom_has_unique_component_refs_and_closed_dependencies(self):
        sbom = json.loads((ROOT / "sbom.json").read_text(encoding="utf-8"))
        self.assertEqual(sbom["bomFormat"], "CycloneDX")
        self.assertEqual(sbom["specVersion"], "1.6")
        self.assertEqual(len(sbom["components"]), 8)
        refs = [item["bom-ref"] for item in sbom["components"]]
        self.assertEqual(len(refs), len(set(refs)))
        self.assertTrue(all("hashes" not in item for item in sbom["components"]))
        ref_set = set(refs)
        self.assertTrue(all(dep["ref"] in ref_set for dep in sbom["dependencies"]))
        self.assertTrue(all(ref in ref_set for dep in sbom["dependencies"] for ref in dep.get("dependsOn", [])))

    def test_s01_to_s07_are_documented(self):
        coverage = (ROOT / "docs/coverage.md").read_text(encoding="utf-8")
        self.assertTrue(all(f"S0{i}" in coverage for i in range(1, 8)))

    def test_s06_service_parameter_fixture(self):
        sys.path.insert(0, str(ROOT / "src"))
        from core import service_parameter
        fixture = json.loads((ROOT / "examples/synthetic/service_parameters.json").read_text(encoding="utf-8"))
        self.assertTrue(all(service_parameter(item) for item in fixture["parameters"]))


if __name__ == "__main__":
    unittest.main()
