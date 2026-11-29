"""Validate and query the portable accessibility catalogue with Python 3.10+."""
import argparse
import hashlib
import json
from pathlib import Path
import re
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
REPOSITORY = "https://github.com/Double-FW/Accessible-Chatbots"
REGISTERS = ("policies", "controls", "risks", "evidence")
TYPES = dict(zip(REGISTERS, ("policy", "control", "risk", "evidence_requirement")))


def read(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def load():
    manifest = read("mcp/catalogue.json")
    return {service: read(path) for service, path in manifest["services"].items()}


def lookup(catalogue, identifier):
    for register in REGISTERS:
        for record in catalogue[register]:
            if record["id"] == identifier:
                return record
    for rule in catalogue["agent-behaviour"]["rules"]:
        if rule["id"] == identifier:
            return rule
    return {"status": "unknown_object", "id": identifier}


def retrieval_units(catalogue):
    for register in REGISTERS:
        for record in catalogue[register]:
            yield {
                "id": record["id"],
                "title": record["title"],
                "summary": record["description"],
                "keywords": re.findall(r"[\w-]+", record["title"].lower()),
                "topic": record["title"],
                "authority_level": record["authority"],
                "retrieval_priority": 100 if register in ("controls", "policies") else 80,
                "related_documents": list(dict.fromkeys(source["path"] for source in record["source"])),
                "related_objects": record["related_objects"],
                "language": "en-GB",
                "licence": "MIT",
                "record_type": record["type"],
                "record": record,
            }


def validate(catalogue):
    """Report every integrity failure that can be checked from the repository."""
    errors = []
    ids = {}
    for name in REGISTERS:
        for record in catalogue[name]:
            identifier = record["id"]
            if identifier in ids:
                errors.append(f"Duplicate ID {identifier}")
            ids[identifier] = record
            if record["type"] != TYPES[name]:
                errors.append(f"{identifier}: wrong object type")
            for field in ("id", "title", "description", "owner", "accountable_party", "source_authority",
                          "risk_level", "confidence", "source", "review_cycle"):
                if not record.get(field):
                    errors.append(f"{identifier}: missing {field}")
            cycle = record["review_cycle"]
            if not cycle["review_frequency"] or not cycle["expiry_conditions"] or "last_reviewed" not in cycle:
                errors.append(f"{identifier}: incomplete review cycle")
            if record["authority"] != "guidance":
                errors.append(f"{identifier}: unsupported authority")
            for source in record["source"]:
                file = ROOT / source["path"]
                first, last = source["start_line"], source["end_line"]
                url = f"{REPOSITORY}/blob/{source['revision']}/{quote(source['path'])}#L{first}-L{last}"
                lines = file.read_text(encoding="utf-8").splitlines() if file.is_file() else []
                digest = hashlib.sha256("\n".join(lines[first-1:last]).encode()).hexdigest()
                if (not 1 <= first <= last <= len(lines)
                        or lines[first-1] != source["heading"]
                        or digest != source["section_sha256"]
                        or source["url"] != url
                        or not re.fullmatch(r"[0-9a-f]{40}", source["revision"])):
                    errors.append(f"{identifier}: stale or invalid source {source['path']}:{first}")
    for identifier, record in ids.items():
        for target in record["related_objects"]:
            if target not in ids:
                errors.append(f"{identifier}: unknown related object {target}")
        for target in record["evidence_required"]:
            if ids.get(target, {}).get("type") != "evidence_requirement":
                errors.append(f"{identifier}: unknown evidence requirement {target}")
        if record["type"] == "control":
            parent = ids.get(record["policy_id"], {})
            if identifier not in parent.get("control_ids", []) or not record["evidence_required"]:
                errors.append(f"{identifier}: missing policy or evidence linkage")
            for target in record["evidence_required"]:
                if identifier not in ids.get(target, {}).get("control_ids", []):
                    errors.append(f"{identifier}: missing reciprocal evidence link {target}")
        if record["type"] == "risk" and (
                not record["mitigated_by"] or any(
                    ids.get(target, {}).get("type") != "control"
                    or identifier not in ids[target]["related_objects"] for target in record["mitigated_by"])):
            errors.append(f"{identifier}: missing reciprocal mitigation")
        if record["type"] == "evidence_requirement" and not record["methods_required"]:
            errors.append(f"{identifier}: missing test method")
    entities = catalogue["ontology"]["entities"]
    for subject, _, target in catalogue["ontology"]["relationships"]:
        if subject not in entities or target not in entities:
            errors.append(f"Undefined ontology entity in {subject} → {target}")
    inventory = read("repository_inventory.yaml")
    asset_fields = ("title", "summary", "keywords", "topic", "authority_level",
                    "retrieval_priority", "related_documents")
    paths = {asset["path"] for asset in inventory["assets"]}
    if len(paths) != len(inventory["assets"]):
        errors.append("Duplicate inventory path")
    for asset in inventory["assets"]:
        if (not (ROOT / asset["path"]).is_file() or any(field not in asset for field in asset_fields)
                or set(asset["related_documents"]) - paths):
            errors.append(f"Incomplete inventory entry {asset['path']}")
    for rule in catalogue["agent-behaviour"]["rules"]:
        if f"## {rule['source_section']}\n" not in (ROOT / "AGENTS.md").read_text(encoding="utf-8"):
            errors.append(f"{rule['id']}: unknown AGENTS.md source section")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    command = parser.add_subparsers(dest="command", required=True)
    command.add_parser("validate")
    command.add_parser("export", help="Write one retrieval record per JSONL line to stdout")
    query = command.add_parser("get", help="Look up one exact object ID")
    query.add_argument("id")
    args = parser.parse_args()
    catalogue = load()
    if args.command == "validate":
        errors = validate(catalogue)
        if errors:
            parser.exit(1, "\n".join(errors) + "\n")
        print("Catalogue validation passed.")
    elif args.command == "export":
        for unit in retrieval_units(catalogue):
            print(json.dumps(unit, ensure_ascii=False))
    else:
        record = lookup(catalogue, args.id)
        print(json.dumps(record, ensure_ascii=False, indent=2))
        if record.get("status") == "unknown_object":
            parser.exit(1)


if __name__ == "__main__":
    main()
