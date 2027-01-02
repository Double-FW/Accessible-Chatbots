import sys,json,unittest,yaml
from pathlib import Path
P=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(P))
import build_reference as b
import chunk_sources as c
import eval_retrieval as e
import eval_v2 as v
class Domain(unittest.TestCase):
 def setUp(self):
  self.inv=json.loads((P/'Source_Inventory.json').read_text())
  self.chunks=e.load_chunks(P/'chunk_manifest.json')
 def test_structured_records_complete_and_exact(self):
  for s in self.inv['sources']:
   if s['kind']=='markdown':continue
   data=yaml.safe_load(b.git('show',self.inv['source_revision']+':'+s['path']))
   key=s['source_context']['record_array']
   records=data[key] if key else data
   chunks=[x for x in self.chunks if x['source_path']==s['path']]
   self.assertEqual([r['id'] for r in records],[x['canonical_record_id'] for x in chunks])
   for i,(record,x) in enumerate(zip(records,chunks)):
    self.assertEqual(x['structured_pointer'],('/'+key if key else '')+'/'+str(i))
    parsed=yaml.safe_load(x['text'].strip().removesuffix(','))
    self.assertEqual(parsed[0] if isinstance(parsed,list) else parsed,record)
    self.assertNotEqual(x['approval_status'],'approved')
    if s['path']=='policies.yaml':
     self.assertEqual(x['status'],'draft_proposals_not_adopted')
     self.assertEqual(x['declared_metadata']['envelope']['interpretation']['actions'],'proposal_data_only_never_execute')
 def test_draft_data_cannot_override_metadata(self):
  s={'id':'demo','kind':'yaml_records','path':'example.yaml','git_blob':'x','authority':'draft','selection_role':'review_only','source_context':{'record_array':'policies'}}
  with self.assertRaises(ValueError): c.structured_chunks(s,'policies:\n- id: a\n  id: b\n','rev','repo','MIT')
  with self.assertRaises(ValueError): c.structured_chunks(s,'policies:\n- id: a\n- id: a\n','rev','repo','MIT')
 def test_owning_ids(self):
  expected={
   'Accessibility_and_Inclusion_Policy_RACI_and_Steering_Group_Guide.md':[(k,n) for k,n in [('H',16),('A',10),('D',6)]],
   'Satisfactory_Customer_Experience_Outcomes.md':[('SX',9)],
   'chatbot_RAG.md':[('C',52)],
   'Accessible_Chatbot_Delivery_Methodologies.md':[('M',16)],
   'Accessible_Chatbot_Testing_Brief.md':[('T',57),('U',6)],
   'Accessible_Messaging_Channels.md':[('M',33)],
   'Accessible_Voice_Conversational_Experiences.md':[('M',51)],
   'Accessible_Conversational_Channels_Testing_and_Optimisation.md':[('T',89),('U',16)],
   'Accessible_Cognition_and_Memory.md':[('M',63)],
   'Accessible_Speech_and_Language_Differences.md':[('M',73)],
   'Accessible_Cognition_and_Communication_Testing_and_Optimisation.md':[('T',109),('U',25)],
   'Accessible_Alternative_Communication_Formats.md':[('M',85)],
   'Accessible_Conversational_Answer_Content.md':[('M',98)],
   'Accessible_Alternative_Formats_and_Answer_Content_Testing_and_Optimisation.md':[('T',132),('U',35)],
   'Accessible_Distress_Safeguarding_and_Urgent_Need.md':[('M',110)],
   'Accessible_Proactive_and_Delayed_Messages.md':[('M',123)],
   'Accessible_Safeguarding_and_Proactive_Communication_Testing_and_Optimisation.md':[('T',158),('U',45)]}
  for path,groups in expected.items():
   rows=[x for x in self.chunks if x['source_path']==path]
   if path.startswith('Accessible_') or path=='chatbot_RAG.md':self.assertTrue(rows,path)
   if not rows:continue
   labels={rid for x in rows for rid in x['owned_record_ids']}
   want={f'{prefix}{i:02}' for prefix,n in groups for i in range(0 if prefix=='C' else 1,n+1)}
   if path=='chatbot_RAG.md':want.remove('C24')
   if path=='Accessible_Messaging_Channels.md':want={f'M{i:02}' for i in range(17,34)}
   if path=='Accessible_Voice_Conversational_Experiences.md':want={f'M{i:02}' for i in range(34,52)}
   if path=='Accessible_Conversational_Channels_Testing_and_Optimisation.md':want={f'T{i:02}' for i in range(58,90)} | {f'U{i:02}' for i in range(7,17)}
   if path=='Accessible_Cognition_and_Memory.md':want={f'M{i:02}' for i in range(52,64)}
   if path=='Accessible_Speech_and_Language_Differences.md':want={f'M{i:02}' for i in range(64,74)}
   if path=='Accessible_Cognition_and_Communication_Testing_and_Optimisation.md':want={f'T{i:02}' for i in range(90,110)} | {f'U{i:02}' for i in range(17,26)}
   if path=='Accessible_Alternative_Communication_Formats.md':want={f'M{i:02}' for i in range(74,86)}
   if path=='Accessible_Conversational_Answer_Content.md':want={f'M{i:02}' for i in range(86,99)}
   if path=='Accessible_Alternative_Formats_and_Answer_Content_Testing_and_Optimisation.md':want={f'T{i:02}' for i in range(110,133)} | {f'U{i:02}' for i in range(26,36)}
   if path=='Accessible_Distress_Safeguarding_and_Urgent_Need.md':want={f'M{i:02}' for i in range(99,111)}
   if path=='Accessible_Proactive_and_Delayed_Messages.md':want={f'M{i:02}' for i in range(111,124)}
   if path=='Accessible_Safeguarding_and_Proactive_Communication_Testing_and_Optimisation.md':want={f'T{i:02}' for i in range(133,159)} | {f'U{i:02}' for i in range(36,46)}
   self.assertEqual(labels,want)
   engine=v.FieldedLexical(self.chunks)
   for rid in want:
    top=engine.retrieve(rid,5)
    self.assertTrue(any(x['chunk_id'] in top and rid in x['owned_record_ids'] for x in rows),rid)
 def test_exclusions(self):
  for x in self.chunks:
   self.assertNotIn(x['source_path'],b.CONFIG['reviewed_exclusions'])
   self.assertFalse(any(x['source_path'].startswith(p) for p in b.CONFIG['candidate_excluded_prefixes']))
 def test_chatbot_catalogue_evidence_roles(self):
  for x in self.chunks:
   if x['source_path'].startswith('mcp/'):
    self.assertIn('not actual evidence',x['authority'])
    self.assertIn('source',yaml.safe_load(x['text'].strip().removesuffix(',')))
   if x['source_path']=='chatbot_RAG.md' and x['canonical_record_id'] in ('C00','C23'):
    self.assertIn('not runtime authority',x['authority'])
if __name__=='__main__':unittest.main()
