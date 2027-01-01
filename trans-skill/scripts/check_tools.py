#!/usr/bin/env python3
"""检测 tlate 和 kaeris 是否可用。"""
import shutil
import subprocess
import sys


def check_cli(name, version_cmd):
    path = shutil.which(name)
    if not path:
        return {"available": False, "path": None, "version": None}
    try:
        r = subprocess.run(version_cmd, capture_output=True, text=True, timeout=10)
        ver = r.stdout.strip() or r.stderr.strip()
        return {"available": True, "path": path, "version": ver[:120]}
    except Exception as e:
        return {"available": True, "path": path, "version": str(e)}


def main():
    results = {
        "tlate": check_cli("tlate", ["tlate", "--version"]),
        "kaeris": check_cli("kaeris", ["kaeris", "--version"]),
    }
    for name, info in results.items():
        status = "OK" if info["available"] else "MISSING"
        print(f"{name}: {status}")
        if info["available"]:
            print(f"  path: {info['path']}")
            if info["version"]:
                print(f"  version: {info['version']}")
        else:
            print(f"  install: pip install {name}")
    return 0 if any(r["available"] for r in results.values()) else 1


if __name__ == "__main__":
    sys.exit(main())