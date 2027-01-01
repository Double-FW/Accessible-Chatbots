import importlib.util,json,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("nav",ROOT/"mcp/render_governance_catalogue.py")
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
class HumanGovernanceTests(unittest.TestCase):
    def test_reproducible(self):
        self.assertEqual(mod.render(),(ROOT/mod.OUTPUT).read_text())
    def test_repository_root_link_in_register_description(self):
        self.assertEqual(mod.cell("[channel guide](Accessible_Conversational_Channels_Testing_and_Optimisation.md)"),
                         "[channel guide](../../Accessible_Conversational_Channels_Testing_and_Optimisation.md)")
        self.assertEqual(mod.cell("[external](https://example.com)"), "[external](https://example.com)")
    def test_source_drift_fails(self):
        with tempfile.TemporaryDirectory() as d:
            r=Path(d);p=r/next(iter(mod.PINS));p.parent.mkdir(parents=True);p.write_text("changed")
            with self.assertRaisesRegex(ValueError,"Source changed"):mod.render(r)
    def test_not_ingested(self):
        hf=json.loads((ROOT/"huggingface/export-config.json").read_text())
        rag=json.loads((ROOT/"rag/assurance/source_selection.json").read_text())
        self.assertNotIn(mod.OUTPUT,hf["files"])
        self.assertNotIn(mod.OUTPUT,{s["path"] for s in rag["sources"]})
        self.assertTrue(any(mod.OUTPUT.startswith(p) for p in rag["candidate_excluded_prefixes"]))
