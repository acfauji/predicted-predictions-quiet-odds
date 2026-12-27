#!/usr/bin/env python3
"""Sandbox entrypoint: copy PREDICTED.json to /output/PREDICTED.json (byte-identical)."""
import os, shutil, sys

def main():
    src = "/bot/PREDICTED.json"
    if not os.path.exists(src):
        src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "PREDICTED.json")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/PREDICTED.json")
    return 0

if __name__ == "__main__":
    sys.exit(main())
