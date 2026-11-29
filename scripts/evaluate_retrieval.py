"""Build paired evidence packs and verify exported passages against Git source."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = {
    'uploads': ('Add file uploads to an embedded chatbot.', ['C03', 'C15', 'T38']),
    'sdk': ('The SDK changed and replies are announced twice.', ['C18', 'C21', 'T18', 'T55']),
    'handoff': ('Reduce the number of customers asking for a human.', ['C17', 'C22', 'T50', 'T57', 'U06']),
}


def evidence_packs(dataset, output):
    rows = {}
    for name in ['knowledge_chunks', 'catalogue']:
        for line in (dataset / f'{name}.jsonl').read_text().splitlines():
            row = json.loads(line)
            rows[row['id']] = row
    revision = json.loads((dataset / 'provenance.json').read_text())['source_commit']
    output.mkdir(parents=True, exist_ok=True)
    for case, (prompt, seeds) in CASES.items():
        pending = ['C00', 'C01', 'C02', 'C20', *seeds]
        selected = {}
        while pending:
            identifier = pending.pop()
            if identifier in selected:
                continue
            row = rows[identifier]
            if row['source_commit'] != revision:
                raise ValueError(f'Mixed source revision at {identifier}')
            selected[identifier] = row
            pending.extend(row['dependencies'])
        packs = {'markdown': [], 'dataset': []}
        for identifier, row in sorted(selected.items()):
            source = subprocess.check_output(['git', 'show', revision + ':' + row['source_path']], cwd=ROOT).decode()
            lines = source.splitlines(keepends=True)
            passage = ''.join(lines[row['source_start_line'] - 1:row['source_end_line']])
            if passage != row['text'] or not re.search(r'\b' + identifier + r'\b', passage.splitlines()[0]):
                raise ValueError(f'Passage mismatch for {identifier}')
            for view, content in [('markdown', passage), ('dataset', row['text'])]:
                packs[view].append({'id': identifier, 'source': row['source_url'], 'text': content})
        for view, passages in packs.items():
            pack = {'request': prompt, 'revision': revision, 'passages': passages}
            (output / f'{case}-{view}.json').write_text(json.dumps(pack, indent=2, ensure_ascii=False))
        print(case, len(selected), ','.join(sorted(selected)), 'identical source passages')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('dataset', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    evidence_packs(args.dataset, args.output)
