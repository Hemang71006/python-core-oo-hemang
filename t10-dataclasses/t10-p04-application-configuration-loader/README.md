# T10-P04: Application Configuration Loader

## Difficulty

Intermediate

## Industry Scenario

A service reads its configuration from a JSON blob supplied by the deployment
environment. The blob may miss some keys and may contain extra keys added by a
newer deployment. The loader must fill missing values with safe defaults,
ignore unknown keys without crashing, log a warning about them, and export the
effective configuration back to JSON.

## Problem Statement

Create a `Config` dataclass with `host`, `port`, `debug` and `tags` defaults.
Implement `Config.from_dict()` to build a config from a dictionary, `to_json()`
to serialize it, and use `dataclasses.replace()` to create a modified copy
without changing the original.

## Requirements

- Implement `Config.from_dict()`.
- Accept a dictionary and create a `Config` object.
- Use `dataclasses.fields()` to identify valid fields.
- Ignore unknown keys.
- Log a warning for unknown keys using the `logging` module.
- Implement `to_json()` using `dataclasses.asdict()` and `json.dumps()`.
- Use `dataclasses.replace()` to create a modified copy.
- Do not change the original configuration when using `replace`.
- Keep the implementation easy to understand.

## Concepts Learned

- Building objects from loosely typed dictionaries.
- Inspecting dataclass fields with `fields()`.
- Logging warnings instead of printing them.
- Serializing a dataclass with `asdict()` and `json.dumps()`.
- Copying with `replace()` while leaving the original untouched.

## Important Dataclass Features Used

- `fields()` lists the valid field names so unknown keys can be detected.
- `asdict()` converts the instance to a plain dict for JSON output.
- `replace()` returns a changed copy and never mutates the original.

## Sample Input

```python
import json
from dataclasses import replace

text = '{"host": "prod.db", "port": 5432, "extra": 1}'

cfg = Config.from_dict(json.loads(text))

print(cfg)
print(replace(cfg, debug=True).debug)
```

## Expected Output

```text
WARNING: ignoring unknown config keys: extra
Config(host='prod.db', port=5432, debug=False, tags=[])
True
```

## Implementation Explanation

`from_dict()` uses `fields(cls)` to collect the valid field names, computes the
unknown keys as the set difference, and logs a single warning listing them. It
then keeps only the recognised keys and passes them to the generated
`__init__`, so missing keys fall back to their defaults. `to_json()` serializes
`asdict(self)` with `json.dumps()`. The example loads a config that contains an
`extra` key, prints the warning and the resulting config, and shows that
`replace(cfg, debug=True)` produces a copy with `debug` set while the original
`cfg` keeps `debug=False`.

## Important Edge Cases

- Missing keys use the default values.
- Unknown keys are ignored and only produce a warning, never an error.
- `to_json()` produces valid JSON.
- `replace()` does not modify the original `Config`.
- Two `Config` instances do not share their default `tags` list.

## How to Run

From this problem folder:

```powershell
python src/app_config/config.py
```