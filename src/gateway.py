"""Local LLM gateway stub."""

from __future__ import annotations
import argparse

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prompt", default="Hello from local gateway")
    args = parser.parse_args()
    print("Local LLM Gateway starter")
    print("Route request to local model, else fallback.")
    print("Prompt:", args.prompt)

if __name__ == "__main__":
    main()
