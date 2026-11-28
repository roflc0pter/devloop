"""Validates the example and fixture profiles against the profile schema."""
import json, pathlib, sys
import yaml
from jsonschema import Draft202012Validator

root = pathlib.Path(__file__).resolve().parent.parent
schema = json.loads((root / "plugins/devloop/foundation/profile.schema.json").read_text())
validator = Draft202012Validator(schema)
files = [root / "plugins/devloop/examples/profile.example.yml", *sorted((root / "fixtures/profiles").glob("*.yml"))]
failed = False
for f in files:
    data = json.loads(json.dumps(yaml.safe_load(f.read_text()), default=str))  # YAML dates become ISO strings
    errors = sorted(validator.iter_errors(data), key=lambda e: list(e.path))
    for e in errors:
        failed = True
        print(f"{f.relative_to(root)}: {'/'.join(map(str, e.path)) or '<root>'}: {e.message}")
    if not errors:
        print(f"{f.relative_to(root)}: ok")
sys.exit(1 if failed else 0)
