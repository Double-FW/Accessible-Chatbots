import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import eval_v2 as e

def c(id, text, authority="guidance"):
    return dict(chunk_id=id, source_id=id, text=text, search_text=text,
                title=text, heading_path=[text], canonical_record_id=id,
                authority=authority, status="draft", selection_role="review_only")

def a(id, text, **meta):
    return dict(source_id=id, phrase=text, metadata=meta)

def q(id="q", groups=None, response="complete"):
    return dict(id=id, family=id, category="qualification", perspective="designer",
                question="Find support " + id, response=response, lenses=["Interpretable"],
                groups=groups if groups is not None else [
                    dict(id="first", alternatives=[a("A","relevant alpha"),a("C","alternative gamma")]),
                    dict(id="second", alternatives=[a("B","necessary beta")])],
                misleading=[a("D","proposal")], must=["Preserve scope."])

class V2(unittest.TestCase):
    def setUp(self):
        self.chunks=[c("A","relevant alpha"),c("B","necessary beta"),c("C","alternative gamma"),c("D","proposal","candidate proposal")]

    def test_complete_and_alternative(self):
        e.validate({"development":[q()]},self.chunks)
        row=e.score([q()],self.chunks,lambda query,k:["C","B"],(1,5))[0]
        self.assertEqual(row["complete@1"],0)
        self.assertEqual(row["complete@5"],1)
        self.assertEqual(row["recall@1"],0.5)

    def test_hit_not_complete(self):
        row=e.score([q()],self.chunks,lambda query,k:["A","D","C"],(1,5))[0]
        self.assertEqual(row["hit@5"],1)
        self.assertEqual(row["complete@5"],0)
        self.assertEqual(row["misleading@5"],1)
        self.assertEqual(row["missing_groups_at_5"],["second"])
        self.assertEqual(row["failure_at_5"],"mandatory_evidence_missing")

    def test_unknown_decision(self):
        case=q(groups=[],response="unavailable")
        case["category"]="no_answer"
        e.validate({"development":[case]},self.chunks)
        row=e.score([case],self.chunks,lambda query,k:[],(1,5))[0]
        self.assertIsNone(row["decision_correct"])
        self.assertNotIn("hit@5",row)
        row=e.score([case],self.chunks,lambda query,k:{"ids":[],"decision":"complete"},(1,5))[0]
        self.assertFalse(row["decision_correct"])
        row=e.score([case],self.chunks,lambda query,k:{"ids":[],"decision":"unavailable"},(1,5))[0]
        self.assertTrue(row["decision_correct"])

    def test_bad_metadata(self):
        case=q(groups=[dict(id="first",alternatives=[a("A","relevant",status="approved")])])
        with self.assertRaises(ValueError):
            e.validate({"development":[case]},self.chunks)

    def test_cross_split_family(self):
        first=q(); second=q("q2");second["family"]=first["family"]
        with self.assertRaises(ValueError):
            e.validate({"development":[first],"challenge":[second]},self.chunks)

    def test_bad_ranking(self):
        for result in (["A","A"],["Z"],{"ids":["A"],"decision":"approved"}):
            with self.assertRaises(ValueError):
                e.score([q()],self.chunks,lambda query,k:result,(1,5))

    def test_invalid_anchor(self):
        case=q();case["groups"][0]["alternatives"][0]["phrase"]="not present"
        with self.assertRaises(ValueError):
            e.validate({"development":[case]},self.chunks)

    def test_misleading_overlap(self):
        case=q();case["misleading"]=[a("A","relevant")]
        with self.assertRaises(ValueError):
            e.validate({"development":[case]},self.chunks)

    def test_fielded_and_fusion_determinism(self):
        for engine in [e.FieldedLexical(self.chunks),e.ConservativeFusion(self.chunks)]:
            first=engine.retrieve("relevant alpha",3)
            self.assertEqual(first,engine.retrieve("relevant alpha",3))
            self.assertEqual(len(first),len(set(first)))

    def test_approved_gate_uses_strongest_floors_without_changing_inputs(self):
        floors = {engine: {metric: 0.7 for metric in e.FLOOR_METRICS}
                  for engine in e.LEGACY_ENGINES}
        floors["bm25"]["mrr"] = 0.8
        floors["lexical_fusion"]["hit@5"] = 0.9
        original = copy.deepcopy(floors)
        strongest = e.strongest_historical_floors(floors)
        self.assertEqual(strongest["mrr"], 0.8)
        self.assertEqual(strongest["hit@5"], 0.9)
        self.assertEqual(strongest["recall@5"], 0.7)
        self.assertEqual(floors, original)
        self.assertEqual(e.floor_failures(strongest, strongest), [])
        self.assertTrue(e.floor_failures(dict(strongest, mrr=0.79), strongest))
        self.assertTrue(e.floor_failures(dict(strongest, mrr=None), strongest))
        self.assertTrue(e.floor_failures(dict(strongest, mrr=float("nan")), strongest))

    def test_approved_gate_fails_closed_for_incomplete_or_invalid_floors(self):
        floors = {engine: {metric: 0.7 for metric in e.FLOOR_METRICS}
                  for engine in e.LEGACY_ENGINES}
        bad = copy.deepcopy(floors)
        del bad["bm25"]["mrr"]
        with self.assertRaises(ValueError):
            e.strongest_historical_floors(bad)
        bad = copy.deepcopy(floors)
        del bad["bm25"]
        with self.assertRaises(ValueError):
            e.strongest_historical_floors(bad)
        bad = copy.deepcopy(floors)
        bad["bm25"]["mrr"] = True
        with self.assertRaises(ValueError):
            e.strongest_historical_floors(bad)

    def test_routed_owner_precedes_reference(self):
        owner = dict(c("owner", "Accessible service handoff"), canonical_record_id="M12", owned_record_ids=["M12"],
                     source_path="Accessible_Chatbot_Delivery_Methodologies.md")
        copies = [dict(c(str(i), "Speech alternatives handoff M12"), canonical_record_id=f"Control-{i:03}",
                       owned_record_ids=[f"Control-{i:03}"], document_type="structured_record",
                       record_ids=["M12"]) for i in range(8)]
        ranker = e.RoutedLexical([owner, *copies])
        self.assertEqual(ranker.retrieve("Find M12 speech alternatives", 3)[0], "owner")
        self.assertEqual(len(set(ranker.retrieve("Find M12 speech alternatives", 3))), 3)

    def test_routed_projection_keeps_provenance_out_of_substantive_search(self):
        record = dict(c("risk", '{"id":"Risk-001","description":"Consent for transfer","source":[{"heading":"foreign provenance term"}]}'),
                      document_type="structured_record")
        self.assertIn("Consent for transfer", e.RoutedLexical.substantive_text(record))
        self.assertNotIn("foreign provenance term", e.RoutedLexical.substantive_text(record))
        self.assertIn("foreign provenance term", record["text"])
        malformed = dict(record, text="not JSON but original")
        self.assertEqual(e.RoutedLexical.substantive_text(malformed), malformed["text"])

    def test_routed_channel_is_soft_and_multichannel(self):
        web = dict(c("web", "Common authentication recovery"), canonical_record_id="C02",
                   source_path="chatbot_RAG.md")
        voice = dict(c("voice", "Telephone screenless authentication recovery"), canonical_record_id="C29",
                     source_path="chatbot_RAG.md")
        engine = e.RoutedLexical([web, voice])
        self.assertEqual(engine.retrieve("Telephone authentication recovery", 2)[0], "voice")
        self.assertIn("web", engine.retrieve("Telephone authentication recovery", 2))
        self.assertEqual(engine.query_channels("SMS and telephone"), {"message", "voice"})
        self.assertEqual(engine.query_roles("user control of playback"), {"compact", "method", "reference"})
        self.assertEqual(engine.retrieve("Telephone authentication recovery", 0), [])

    def test_routed_rank_determinism_and_no_decision_inference(self):
        engine = e.RoutedLexical(self.chunks)
        a = engine.retrieve("necessary beta", 3)
        self.assertEqual(a, engine.retrieve("necessary beta", 3))
        self.assertIsInstance(a, list)
        self.assertEqual(len(a), len(set(a)))
        case = q()
        result = e.score([case], self.chunks, engine.retrieve)[0]
        self.assertIsNone(result["decision"])

if __name__=="__main__": unittest.main()
