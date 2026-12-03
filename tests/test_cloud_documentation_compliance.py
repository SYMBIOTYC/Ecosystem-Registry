import csv
import tempfile
import unittest
from pathlib import Path

from tools.cloud_documentation_compliance import validate_inventory


class CloudDocumentationComplianceTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.inventory = self.root / "repositories.csv"
        self.mappings = self.root / "documentation-mappings.csv"
        self.readme = self.root / "README.md"

    def tearDown(self):
        self.temp.cleanup()

    def write_csv(self, path, headers, rows):
        with path.open("w", encoding="utf-8", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=headers)
            writer.writeheader()
            writer.writerows(rows)

    def set_valid_state(self):
        self.write_csv(self.inventory, ["owner", "repository", "visibility"], [
            {"owner": "SYMBIOTYC", "repository": "SYMBIOTYC/GROUP", "visibility": "public"},
        ])
        self.write_csv(self.mappings, [
            "repository", "visibility", "mapping_status", "sector_wiki_url", "evidence",
        ], [{
            "repository": "SYMBIOTYC/GROUP",
            "visibility": "public",
            "mapping_status": "VERIFIED",
            "sector_wiki_url": "https://github.com/SYMBIOTYC/SYMBIOTYC-CLOUD-WIKI/blob/main/Architecture/Compute-Infrastructure/README.md",
            "evidence": "Verified Compute Infrastructure index",
        }])
        self.readme.write_text(
            "## SYMBIOTYC Cloud — Documentation & Integration\n"
            "[Public API Wiki](https://github.com/SYMBIOTYC/CLOUD)\n"
            "[Public Site](https://symbiotyc.github.io/CLOUD/)\n",
            encoding="utf-8",
        )

    def test_verified_mapping_and_canonical_readme_contract_pass(self):
        self.set_valid_state()
        self.assertEqual(validate_inventory(self.inventory, self.mappings, self.readme), [])

    def test_missing_mapping_row_is_reported(self):
        self.set_valid_state()
        self.write_csv(self.mappings, [
            "repository", "visibility", "mapping_status", "sector_wiki_url", "evidence",
        ], [])
        errors = validate_inventory(self.inventory, self.mappings, self.readme)
        self.assertTrue(any("missing documentation mapping" in error for error in errors))

    def test_new_repository_requires_verified_sector_mapping(self):
        self.set_valid_state()
        base = '"owner","repository","visibility"\n"SYMBIOTYC","SYMBIOTYC/GROUP","public"\n'
        self.write_csv(self.inventory, ["owner", "repository", "visibility"], [
            {"owner": "SYMBIOTYC", "repository": "SYMBIOTYC/GROUP", "visibility": "public"},
            {"owner": "SpineAnimator", "repository": "SpineAnimator/New-Service", "visibility": "private"},
        ])
        self.write_csv(self.mappings, [
            "repository", "visibility", "mapping_status", "sector_wiki_url", "evidence",
        ], [
            {"repository": "SYMBIOTYC/GROUP", "visibility": "public", "mapping_status": "VERIFIED",
             "sector_wiki_url": "https://github.com/SYMBIOTYC/SYMBIOTYC-CLOUD-WIKI/blob/main/Architecture/Compute-Infrastructure/README.md",
             "evidence": "Verified"},
            {"repository": "SpineAnimator/New-Service", "visibility": "private", "mapping_status": "UNMAPPED",
             "sector_wiki_url": "", "evidence": "Pending sector owner review"},
        ])
        errors = validate_inventory(self.inventory, self.mappings, self.readme, base_inventory_text=base)
        self.assertTrue(any("new repository requires VERIFIED sector mapping" in error for error in errors))

    def test_mapping_visibility_must_match_inventory(self):
        self.set_valid_state()
        self.write_csv(self.mappings, [
            "repository", "visibility", "mapping_status", "sector_wiki_url", "evidence",
        ], [{
            "repository": "SYMBIOTYC/GROUP", "visibility": "private", "mapping_status": "VERIFIED",
            "sector_wiki_url": "https://github.com/SYMBIOTYC/SYMBIOTYC-CLOUD-WIKI/blob/main/Architecture/Compute-Infrastructure/README.md",
            "evidence": "Verified",
        }])
        errors = validate_inventory(self.inventory, self.mappings, self.readme)
        self.assertTrue(any("visibility mismatch" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
