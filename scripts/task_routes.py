"""Generate the README navigation and the dataset's equivalent machine-readable map."""
from pathlib import Path
import argparse
import json

ROUTES = [
    dict(task='Design an interaction', start=['C02'], conditional='Add C03 for an entry point or C04 for a modal.', output='Behaviour contract with observable outcomes'),
    dict(task='Implement a chatbot', start=['C23'], conditional='Use the complete-chatbot route and add every enabled feature.', output='Integrated implementation and verification checklist'),
    dict(task='Assess a deployment', start=['C20', 'C21', 'M15'], conditional='Add C18 for SDK changes and the tests for every affected feature.', output='Release assessment with evidence and outstanding checks'),
    dict(task='Investigate a live journey', start=['C22', 'M16', 'T57'], conditional='For handoff add C17, T50 and U06.', output='Investigation and decision record'),
]
CORE = ['C00', 'C01', 'C02', 'C20']
START = '<!-- task-routes:start -->'
END = '<!-- task-routes:end -->'


def navigation():
    rows = ['| Task | Starting records | Conditional guidance | Output |', '| --- | --- | --- | --- |']
    for route in ROUTES:
        rows.append('| {} | {} | {} | {} |'.format(route['task'], ', '.join(route['start']), route['conditional'], route['output']))
    return START + '\n' + '\n'.join(rows) + '\n' + END


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    path = Path(__file__).resolve().parents[1] / 'README.md'
    before, rest = path.read_text().split(START)
    old, after = rest.split(END)
    expected = before + navigation() + after
    if args.check and expected != path.read_text():
        raise SystemExit('Regenerate README navigation with python scripts/task_routes.py')
    if not args.check:
        path.write_text(expected)
