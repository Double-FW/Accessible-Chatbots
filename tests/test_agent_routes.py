from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]


class RouteTests(unittest.TestCase):
    def test_prompt_and_feature_routes(self):
        prompt = (ROOT / 'Reusable generation prompt.md').read_text()
        self.assertIn('[chatbot_RAG.md](chatbot_RAG.md)', prompt)
        self.assertTrue((ROOT / 'chatbot_RAG.md').is_file())
        self.assertIn('recursively expand', prompt)
        policy = (ROOT / 'AGENTS.md').read_text()
        for route in ('charts) `C14`', '`C15` for downloads', '`C16` for spoken responses'):
            self.assertIn(route, policy)

    def test_upload_dependency_closure(self):
        source = (ROOT / 'chatbot_RAG.md').read_text()
        graph = {key: re.findall(r'C\d{2}', deps) for key, deps in
                 re.findall(r'^(C\d{2}) \|[^\n]+\n\nTags:[^\n]*?Dependencies: ([^.]+)', source, re.M)}
        pending, seen = ['C15'], set()
        while pending:
            key = pending.pop()
            if key not in seen:
                seen.add(key)
                pending.extend(graph[key])
        self.assertEqual(seen, set('C03 C04 C05 C06 C07 C09 C11 C12 C14 C15 C19'.split()))


    def test_cognition_communication_routes(self):
        source = (ROOT / 'chatbot_RAG.md').read_text()
        labels = re.findall(r'^C(\d{2}) \|', source, re.M)
        self.assertEqual(labels, [f'{i:02}' for i in range(24)] + [f'{i:02}' for i in range(25, 53)])
        prompt = (ROOT / 'Reusable generation prompt.md').read_text()
        policy = (ROOT / 'AGENTS.md').read_text()
        for route in ('C33–C35', 'C36–C37', 'C38', 'C39–C41', 'C42–C44', 'C45', 'C46–C48', 'C49–C51', 'C52'):
            self.assertIn(route, prompt)
            self.assertIn(route, policy)
