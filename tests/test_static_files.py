import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED_PATHS = {
    "CHANGELOG.md", "CITATION.cff", "COPYRIGHT.md", "LICENSE", "MANIFEST.sha256", "NOTICE",
    "README.md", "README.pt-BR.md", "TERMS_OF_ACCESS.md", "THIRD_PARTY_NOTICES.md",
    "docs/coverage.md", "docs/limitations.md", "docs/references.md", "docs/reproduction.md",
    "examples/synthetic/negative.ttl", "examples/synthetic/positive.ttl",
    "examples/synthetic/service_parameters.json", "examples/synthetic/transmittance.json",
    "ontology/profile.ttl", "queries/synthetic-measurements.rq", "requirements-lock.txt",
    "requirements.txt", "sbom.json", "scripts/run_engine_checks.py", "shapes/profile.shacl.ttl",
    "src/__init__.py", "src/cli.py", "src/core.py", "src/engine_validation.py",
    "tests/test_core.py", "tests/test_static_files.py",
}
LOCAL_ROOTS = {".git", ".venv"}


def package_tree_paths(root):
    root = Path(root)
    result = set()
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(root)
        if rel.parts[0] in LOCAL_ROOTS:
            continue
        if "__pycache__" in rel.parts or path.suffix == ".pyc":
            continue
        result.add(rel.as_posix())
    return result


class StaticFileTests(unittest.TestCase):
    def test_citation_fields_license_and_author(self):
        cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
        self.assertIn('given-names: "Willian A T"', cff)
        self.assertIn('family-names: "de Sousa"', cff)
        self.assertIn('title: "Experimental Metrology Semantic Profile"', cff)
        self.assertIn('version: "0.1.0-draft.8"', cff)
        self.assertIn("license: Apache-2.0", cff)
        self.assertNotIn("date-released:", cff)
        self.assertTrue((ROOT / "LICENSE").is_file())
        self.assertIn("Apache License", (ROOT / "LICENSE").read_text(encoding="utf-8"))
        terms = (ROOT / "TERMS_OF_ACCESS.md").read_text(encoding="utf-8")
        self.assertIn("Apache-2.0", terms)

    def test_sbom_has_unique_component_refs_and_closed_dependencies(self):
        sbom = json.loads((ROOT / "sbom.json").read_text(encoding="utf-8"))
        self.assertEqual(sbom["bomFormat"], "CycloneDX")
        self.assertEqual(sbom["specVersion"], "1.6")
        self.assertEqual(sbom["metadata"]["component"]["version"], "0.1.0-draft.8")
        self.assertEqual(sbom["metadata"]["component"]["licenses"][0]["expression"], "Apache-2.0")
        self.assertEqual(len(sbom["components"]), 8)
        refs = [item["bom-ref"] for item in sbom["components"]]
        self.assertEqual(len(refs), len(set(refs)))
        self.assertTrue(all("hashes" not in item for item in sbom["components"]))
        ref_set = set(refs)
        self.assertTrue(all(dep["ref"] in ref_set for dep in sbom["dependencies"]))
        self.assertTrue(all(ref in ref_set for dep in sbom["dependencies"] for ref in dep.get("dependsOn", [])))
        self.assertFalse(any(item["name"] == "tg15:run" for item in sbom["metadata"]["properties"]))

    def test_s01_to_s07_are_documented(self):
        coverage = (ROOT / "docs/coverage.md").read_text(encoding="utf-8")
        self.assertTrue(all(f"S0{i}" in coverage for i in range(1, 8)))

    def test_s06_service_parameter_fixture(self):
        sys.path.insert(0, str(ROOT / "src"))
        from core import service_parameter
        fixture = json.loads((ROOT / "examples/synthetic/service_parameters.json").read_text(encoding="utf-8"))
        self.assertTrue(all(service_parameter(item) for item in fixture["parameters"]))

    def test_exact_package_allowlist(self):
        self.assertEqual(package_tree_paths(ROOT), EXPECTED_PATHS)

    def test_development_tree_exclusion_is_narrow(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for rel in ["README.md", "tests/test_core.py", ".venv/lib/python/site.py", ".git/config", "tests/__pycache__/test.pyc", ".extra-hidden", "unexpected.txt"]:
                p = root / rel
                p.parent.mkdir(parents=True, exist_ok=True)
                p.write_text("synthetic", encoding="utf-8")
            self.assertEqual(package_tree_paths(root), {"README.md", "tests/test_core.py", ".extra-hidden", "unexpected.txt"})

    def test_documented_local_links_resolve(self):
        import re
        for rel in ["README.md", "README.pt-BR.md", "docs/reproduction.md"]:
            text = (ROOT / rel).read_text(encoding="utf-8")
            for target in re.findall(r"\[[^\]]+\]\(([^)]+)\)", text):
                if "://" in target or target.startswith("#"):
                    continue
                self.assertTrue((ROOT / rel).parent.joinpath(target).resolve().is_file(), f"{rel}: {target}")

    def test_readme_language_and_localization_label(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        localized = (ROOT / "README.pt-BR.md").read_text(encoding="utf-8")
        self.assertTrue(readme.startswith("# Experimental Metrology Semantic Profile"))
        self.assertIn("README.pt-BR.md", readme)
        self.assertTrue(localized.startswith("# Tradução em português brasileiro"))


if __name__ == "__main__":
    unittest.main()
