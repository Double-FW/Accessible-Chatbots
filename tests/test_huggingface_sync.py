"""Exercise faithful exports and failure paths without publishing to a live dataset."""
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('publisher', ROOT/'scripts/publish_huggingface.py')
publisher = importlib.util.module_from_spec(spec)
spec.loader.exec_module(publisher)

class SyncTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)
        self.repo = self.base/'repo'
        self.repo.mkdir()
        config = json.loads((ROOT/'huggingface/export-config.json').read_text())
        for name in config['files']:
            result = subprocess.run(['git','-C',str(ROOT),'show','HEAD:'+name], capture_output=True)
            if result.returncode == 0:
                (self.repo/name).write_bytes(result.stdout)
        for name in ['scripts','huggingface']:
            shutil.copytree(ROOT/name,self.repo/name,ignore=shutil.ignore_patterns('__pycache__'))
        self.git('init','-q')
        self.git('config','user.name','Exporter test')
        self.git('config','user.email','test@example.invalid')
        self.commit()
        self.out=self.base/'output'

    def git(self,*args):
        return subprocess.check_output(['git','-C',str(self.repo),*args],stderr=subprocess.DEVNULL)
    def commit(self):
        self.git('add','.')
        self.git('commit','-qm','Test fixture')
    def export(self, ok=True):
        r=subprocess.run(['python3',str(self.repo/'scripts/export_huggingface.py'),'--output',str(self.out)],capture_output=True,text=True)
        if ok: self.assertEqual(r.returncode,0,r.stderr)
        else: self.assertNotEqual(r.returncode,0)
        return r

    def test_exact_documents_dependency_integrity_and_repeatability(self):
        self.export()
        before={p.name:p.read_bytes() for p in self.out.iterdir()}
        docs=[json.loads(x) for x in (self.out/'documents.jsonl').read_text().splitlines()]
        for doc in docs:
            self.assertEqual(doc['text'].encode(), self.git('show','HEAD:'+doc['source_path']))
        chunks=[json.loads(x) for x in (self.out/'knowledge_chunks.jsonl').read_text().splitlines()]
        self.assertEqual([r["id"] for r in chunks], [f"C{i:02}" for i in range(24)] + [f"C{i:02}" for i in range(25, 53)])
        ids={r['id'] for r in chunks}
        self.assertTrue(all(set(r['dependencies'])<=ids for r in chunks))
        self.export()
        self.assertEqual(before,{p.name:p.read_bytes() for p in self.out.iterdir()})

    def test_channel_documents_required_and_proposed(self):
        paths = {
            'Accessible_Conversational_Channels_Testing_and_Optimisation.md',
            'Accessible_Messaging_Channels.md',
            'Accessible_Voice_Conversational_Experiences.md',
        }
        config = json.loads((self.repo/'huggingface/export-config.json').read_text())
        self.assertTrue(paths <= set(config['files']))
        self.assertTrue(paths <= set(config['required_files']))
        self.export()
        docs = [json.loads(x) for x in (self.out/'documents.jsonl').read_text().splitlines()]
        self.assertEqual({r['source_path'] for r in docs}, set(config['files']) - {'LICENSE'})
        proposed = 'proposed_guidance_not_adopted_or_product_tested'
        self.assertEqual({r['source_path'] for r in docs if r['review_status'] == proposed}, paths)
        for r in docs:
            if r['source_path'] in paths:
                self.assertIn('Not run', r['text'])
                self.assertEqual(r['dataset_version'], '0.6.0')
        chunks = [json.loads(x) for x in (self.out/'knowledge_chunks.jsonl').read_text().splitlines()]
        self.assertEqual({r['id'] for r in chunks if r['review_status'] == proposed},
                         {f'C{i:02}' for i in range(25, 53)})
        for path in sorted(paths):
            with self.subTest(missing=path):
                (self.repo/path).unlink()
                self.commit()
                self.export(ok=False)
                self.git('reset', '--hard', 'HEAD~1')

    def test_evaluator_and_project_evidence_excluded(self):
        for path in ('rag/assurance/eval_holdback.json', 'rag/assurance/eval_v2_challenge.json',
                     'rag/assurance/eval_v2_results.json', 'mcp/evidence/project_record.json',
                     'LGIR_S_Design_Thinking_for_Accessible_Chat.md', 'Accessible_Cognition_and_Memory.md',
                     'Accessible_Speech_and_Language_Differences.md', 'Accessible_Cognition_and_Communication_Testing_and_Optimisation.md',
                     'Accessible_Alternative_Communication_Formats.md', 'Accessible_Conversational_Answer_Content.md', 'Accessible_Alternative_Formats_and_Answer_Content_Testing_and_Optimisation.md'):
            fixture = self.repo/path
            fixture.parent.mkdir(parents=True, exist_ok=True)
            fixture.write_text('EXCLUDED_FIXTURE_MARKER')
        self.commit()
        self.export()
        manifest = json.loads((self.out/'provenance.json').read_text())
        config = json.loads((self.repo/'huggingface/export-config.json').read_text())
        self.assertEqual({r['path'] for r in manifest['files']}, set(config['files']))
        self.assertFalse(manifest['external_linked_content_fetched'])
        self.assertEqual({p.name for p in self.out.iterdir()}, set(publisher.MANAGED))
        for name in publisher.MANAGED:
            self.assertNotIn('EXCLUDED_FIXTURE_MARKER', (self.out/name).read_text())

    def test_invalid_dependency_blocks_export(self):
        p=self.repo/'chatbot_RAG.md'
        p.write_text(p.read_text().replace('Dependencies: none.','Dependencies: C99.',1))
        self.commit();self.export(ok=False)

    def test_deleted_optional_document_is_removed(self):
        (self.repo/'Inclusive_Chatbot_Interface_Reference.md').unlink()
        self.commit();self.export()
        docs=[json.loads(x) for x in (self.out/'documents.jsonl').read_text().splitlines()]
        self.assertFalse(any(r['source_path']=='Inclusive_Chatbot_Interface_Reference.md' for r in docs))

    def test_missing_required_source_and_changed_license_block(self):
        (self.repo/'AGENTS.md').unlink()
        self.commit();self.export(ok=False)
        self.git('reset','--hard','HEAD~1')
        (self.repo/'LICENSE').write_text('Unapproved licence')
        self.commit();self.export(ok=False)

    def test_unapproved_file_is_not_exported(self):
        (self.repo/'private-notes.md').write_text('Not approved for export')
        self.commit();self.export()
        self.assertNotIn('private-notes.md',(self.out/'documents.jsonl').read_text())

    def test_publisher_skips_identical_files_and_preserves_unmanaged_files(self):
        self.export()
        api=Mock();api.repo_info.return_value.sha='destination-head'
        def download(**kw): return str(self.out/kw['filename'])
        with patch.object(publisher,'public_source'):
            result=publisher.publish(self.out,'test-token',api,download)
        self.assertIn('No changes',result)
        api.create_commit.assert_not_called()
        def absent(**kw): raise FileNotFoundError()
        with patch.object(publisher,'public_source'):
            publisher.publish(self.out,'test-token',api,absent)
        args=api.create_commit.call_args.kwargs
        self.assertEqual(args['parent_commit'],'destination-head')
        self.assertEqual({op.path_in_repo for op in args['operations']},set(publisher.MANAGED))
        self.assertNotIn('.gitattributes',{op.path_in_repo for op in args['operations']})
        api.update_repo_settings.assert_not_called()

    def test_private_source_and_missing_token_block(self):
        with patch.object(publisher,'public_source',side_effect=RuntimeError('Private')):
            with self.assertRaises(RuntimeError): publisher.publish(self.out,'test-token')
        with patch.object(publisher,'public_source'):
            with self.assertRaises(RuntimeError): publisher.publish(self.out,None)

if __name__ == '__main__': unittest.main()
