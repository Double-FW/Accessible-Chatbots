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
    return sections(TESTS, texts[TESTS], {'T50', 'U06'}, record)
