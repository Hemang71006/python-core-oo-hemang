"""
Problem: Application Configuration Loader
Author: Hemang
Date: 04-12-2026

Load application configuration from a dict with safe defaults and JSON output.
"""

import json
import logging
from dataclasses import asdict, dataclass, field, fields, replace
from typing import Any

logger = logging.getLogger(__name__)


@dataclass
class Config:
    """Represent application configuration with safe defaults."""

    host: str = "localhost"
    port: int = 8080
    debug: bool = False
    tags: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "Config":
        """Build a Config from a dict, ignoring and logging unknown keys."""
        valid = {item.name for item in fields(cls)}
        unknown = set(data) - valid
        if unknown:
            logger.warning(
                "ignoring unknown config keys: %s", ", ".join(sorted(unknown))
            )
        known = {key: value for key, value in data.items() if key in valid}
        return cls(**known)

    def to_json(self) -> str:
        """Return the configuration as a JSON string."""
        return json.dumps(asdict(self))


def main() -> None:
    """Run the configuration loader example."""
    logging.basicConfig(level=logging.WARNING, format="%(levelname)s: %(message)s")

    text = '{"host": "prod.db", "port": 5432, "extra": 1}'
    cfg = Config.from_dict(json.loads(text))

    print(cfg)
    print(replace(cfg, debug=True).debug)


if __name__ == "__main__":
    main()
