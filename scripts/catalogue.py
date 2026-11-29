"""Extract complete guidance sections from the committed Markdown supplied by the exporter."""
import re

TESTS = 'Accessible_Chatbot_Testing_Brief.md'
METHODS = 'Accessible_Chatbot_Delivery_Methodologies.md'


def sections(path, source, wanted, record):
    lines = source.splitlines(keepends=True)
    headings = list(re.finditer(r'^([#]+) (.+)$', source, re.M))
    found = {}
    for index, heading in enumerate(headings):
        match = re.search(r'\b([MTU]\d{2}) — (.+)', heading[2])
        if not match or match[1] not in wanted:
            continue
        identifier, title = match.groups()
        if identifier in found:
            raise ValueError(f'Duplicate section {identifier}')
        start = source.count('\n', 0, heading.start())
        end = len(lines)
        for following in headings[index + 1:]:
            if len(following[1]) <= len(heading[1]):
                end = source.count('\n', 0, following.start())
                break
        kind = {'M': 'methodology', 'T': 'test', 'U': 'research'}[identifier[0]]
        found[identifier] = record(path, identifier, title, ''.join(lines[start:end]), kind, start + 1, end)
    if found.keys() != wanted:
        raise ValueError(f'Missing sections in {path}: {wanted - found.keys()}')
    return list(found.values())


def catalogue(texts, record):
    methods = {f'M{i:02}' for i in range(1, 17)}
    tests = {f'T{i:02}' for i in range(1, 58)}
    research = {f'U{i:02}' for i in range(1, 7)}
    return sections(METHODS, texts[METHODS], methods, record) + sections(TESTS, texts[TESTS], tests | research, record)


def identifiers(text):
    """Expand same-family ranges used in the source traceability tables."""
    result = set()
    for prefix, first, last in re.findall(r'\b([CMUT])(\d{2})(?:[–-]\1(\d{2}))?\b', text):
        result.update(f'{prefix}{n:02}' for n in range(int(first), int(last or first) + 1))
    return result


def add_links(records, texts):
    by_id = {row['id']: row for row in records}
    links = {key: set() for key in by_id}
    def connect(a, b):
        if a not in links or b not in links:
            raise ValueError(f'Unknown traceability link {a}, {b}')
        links[a].add(b)
        links[b].add(a)
    for row in records:
        key = row['id']
        if key.startswith('C'):
            tags = next(line for line in row['text'].splitlines() if line.startswith('Tags:'))
            for other in identifiers(tags.split('Dependencies:')[0] + tags.partition('Tests:')[2]):
                connect(key, other)
        elif key.startswith('U'):
            for other in identifiers(row['text'].partition('Related cases ')[2].partition('.')[0]):
                connect(key, other)
    for key, references in re.findall(r'^\| (M\d{2}) [^|]+\|([^|]+)\|', texts[TESTS], re.M):
        for other in identifiers(references):
            connect(key, other)
    for key, row in by_id.items():
        row['related_ids'] = sorted(links[key])
