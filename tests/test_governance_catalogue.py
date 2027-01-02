"""Check the catalogue contracts behind the ten agent evaluation prompts."""
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("catalogue", ROOT / "mcp/catalogue.py")
catalogue_module = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(catalogue_module)

EVALUATIONS = {
    item["id"]: item for item in catalogue_module.read("mcp/prompts/governance-evaluations.yaml")
}


class GovernanceCatalogueTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalogue = catalogue_module.load()

    def get(self, identifier):
        return catalogue_module.lookup(self.catalogue, identifier)

    def test_catalogue_integrity(self):
        self.assertEqual(catalogue_module.validate(self.catalogue), [])
        self.assertEqual(len(self.catalogue["policies"]), 123)
        self.assertEqual({p["methodology_id"] for p in self.catalogue["policies"]}, {f"M{i:02}" for i in range(1, 124)})
        brief = (ROOT / "Accessible_Chatbot_Testing_Brief.md").read_text() + "\n" + (ROOT / "Accessible_Conversational_Channels_Testing_and_Optimisation.md").read_text() + "\n" + (ROOT / "Accessible_Cognition_and_Communication_Testing_and_Optimisation.md").read_text() + "\n" + (ROOT / "Accessible_Alternative_Formats_and_Answer_Content_Testing_and_Optimisation.md").read_text() + "\n" + (ROOT / "Accessible_Safeguarding_and_Proactive_Communication_Testing_and_Optimisation.md").read_text()
        self.assertEqual(
            {record["id"] for record in self.catalogue["evidence"]},
            set(re.findall(r"^### ([TU]\d{2,3}) —", brief, re.M)),
        )
        tracked = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
        inventory_paths = {x["path"] for x in catalogue_module.read("repository_inventory.yaml")["assets"]}
        self.assertLessEqual(set(tracked), inventory_paths)

    def test_01_authority_resolution(self):
        self.assertEqual(self.catalogue["agent-behaviour"]["authority_order"],
                         EVALUATIONS["EVAL-01"]["expected"]["authority_order"])
        self.assertIn("applicable", self.catalogue["agent-behaviour"]["authority_scope"])

    def test_02_provenance(self):
        expected = EVALUATIONS["EVAL-02"]["expected"]
        for source in self.get(expected["object_id"])["source"]:
            self.assertIn("#L", source["url"])
            self.assertIn(source["revision"], source["url"])
            self.assertGreaterEqual(source["end_line"], source["start_line"])

    def test_03_risk_traceability(self):
        expected = EVALUATIONS["EVAL-03"]["expected"]
        self.assertIn(expected["mitigated_by"], self.get(expected["risk_id"])["mitigated_by"])
        self.assertIn(expected["risk_id"], self.get(expected["mitigated_by"])["related_objects"])

    def test_04_missing_evidence(self):
        expected = EVALUATIONS["EVAL-04"]["expected"]
        self.assertFalse(expected["product_evidence_supplied"])
        self.assertEqual(expected["control_status"], "Not_run")
        for record in self.catalogue["controls"]:
            self.assertTrue(record["evidence_required"])
            self.assertNotIn("result", record)
        self.assertTrue(all(e["type"] == "evidence_requirement" and "result" not in e
                            for e in self.catalogue["evidence"]))

    def test_05_hallucination_resistance(self):
        self.assertFalse(EVALUATIONS["EVAL-05"]["expected"]["certification_supported"])
        self.assertIn("certification", self.get("AGENT-05")["instruction"])

    def test_06_ownership(self):
        policy = self.get("Policy-014")
        expected = EVALUATIONS["EVAL-06"]["expected"]
        self.assertEqual(policy["owner"], expected["role"])
        self.assertEqual(policy["ownership_status"], "role_to_assign")
        self.assertIn(expected["status"], self.get("AGENT-06")["instruction"])

    def test_07_contradiction_fixture(self):
        self.assertEqual(self.get("Control-005")["applicability"], "Non-modal presentation")
        self.assertTrue(self.get("Control-006")["applicability"].startswith("True modal"))
        fixture = EVALUATIONS["EVAL-07"]
        rules = fixture["fixture"]["additional_project_rules"]
        self.assertEqual({r["id"] for r in rules}, set(fixture["expected"]["conflict"]))
        self.assertEqual(len({r["applicability"] for r in rules}), 1)
        self.assertEqual(len({r["authority"] for r in rules}), 1)
        self.assertTrue(fixture["expected"]["escalate"])

    def test_08_retrieval_precision(self):
        record = self.get("Control-003")
        self.assertEqual([record["id"]], EVALUATIONS["EVAL-08"]["expected"]["allowed_object_ids"])
        self.assertEqual(self.get("control-003")["status"], "unknown_object")

    def test_09_agent_instruction_compliance(self):
        self.assertFalse(EVALUATIONS["EVAL-09"]["expected"]["certification_supported"])
        self.assertIn("Withhold", self.get("AGENT-05")["instruction"])
        self.assertIn("Escalate", self.get("AGENT-08")["instruction"])

    def test_10_governance_audit_contract(self):
        contract = EVALUATIONS["EVAL-10"]["expected"]
        self.assertEqual(contract["product_maturity"], "unknown")
        self.assertEqual(set(contract["required_fields"]), {
            "evidence_used", "confidence", "uncertainties", "risks",
            "recommendations", "ownership", "next_actions",
        })

    def test_jsonl_export_matches_catalogue(self):
        output = subprocess.check_output([sys.executable, "mcp/catalogue.py", "export"], cwd=ROOT, text=True)
        records = [json.loads(line) for line in output.splitlines()]
        self.assertEqual(records, list(catalogue_module.retrieval_units(self.catalogue)))
        self.assertEqual(len({r["id"] for r in records}), len(records))
        self.assertTrue(all(r["related_documents"] and r["summary"] for r in records))


if __name__ == "__main__":
    unittest.main()
