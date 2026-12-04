#!/usr/bin/env python3
"""Lightweight zero-dependency .env configuration validator."""

import os
import sys


def validate_env(env_path: str = ".env", example_path: str = ".env.example") -> int:
    if not os.path.exists(example_path):
        print(f"Template file not found: {example_path}")
        return 1

    required_keys = []
    with open(example_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                required_keys.append(line.split("=", 1)[0].strip())

    defined_keys = set(os.environ.keys())
    if os.path.exists(env_path):
        with open(env_path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    if v.strip():
                        defined_keys.add(k.strip())

    missing = [k for k in required_keys if k not in defined_keys]
    if missing:
        print("Missing required environment variables:", ", ".join(missing))
        return 1

    print(f"All {len(required_keys)} environment variables are valid.")
    return 0


if __name__ == "__main__":
    sys.exit(validate_env())
