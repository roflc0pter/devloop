"""Validates profiles against the profile schema.

With no arguments it checks the example and fixture profiles; pass paths to check your own.
A file named .devloop.local.yml is checked as a per-project override, where `version` is optional.
"""
import json, pathlib, sys
import yaml
from jsonschema import Draft202012Validator

root = pathlib.Path(__file__).resolve().parent.parent
schema = json.loads((root / "plugins/devloop/foundation/profile.schema.json").read_text())
validator = Draft202012Validator(schema)
override_validator = Draft202012Validator({**schema, "required": []})
files = [pathlib.Path(a).expanduser().resolve() for a in sys.argv[1:]] or [root / "plugins/devloop/examples/profile.example.yml", *sorted((root / "fixtures/profiles").glob("*.yml"))]
failed = False


def name(f):
    return f.relative_to(root) if f.is_relative_to(root) else f


for f in files:
    data = json.loads(json.dumps(yaml.safe_load(f.read_text()), default=str))  # YAML dates become ISO strings
    v = override_validator if f.name == ".devloop.local.yml" else validator
    errors = sorted(v.iter_errors(data), key=lambda e: list(e.path))
    for e in errors:
        failed = True
        print(f"{name(f)}: {'/'.join(map(str, e.path)) or '<root>'}: {e.message}")
    if not errors:
        print(f"{name(f)}: ok")
sys.exit(1 if failed else 0)
