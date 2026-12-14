
from pathlib import Path
import hashlib
import re

ROOT = Path(__file__).resolve().parent
REGISTRY = ROOT / "blocks" / "README.md"
SOURCE_DIR = ROOT / "blocks" / "ru"
OUTPUT = ROOT / "dist" / "qupath-gui-strings_ru.properties"

EXPECTED_BLOCKS = 24
EXPECTED_KEYS = 894
EXPECTED_LINES = 1083

# Read block names in the approved registry order.
registry = REGISTRY.read_text(encoding="utf-8")

blocks = re.findall(
    r"^\|\s*(B\d{2}(?:\.\d{2})?_[a-z0-9_]+)\s*\|",
    registry,
    flags=re.MULTILINE,
)

if len(blocks) != EXPECTED_BLOCKS:
    raise SystemExit(f"ERROR: Expected 24 blocks, found {len(blocks)}")

if len(set(blocks)) != EXPECTED_BLOCKS:
    raise SystemExit("ERROR: Duplicate blocks in registry")

# Assemble original bytes without transformations.
parts = []

for index, block in enumerate(blocks, start=1):
    path = SOURCE_DIR / f"{block}.properties"

    if not path.is_file():
        raise SystemExit(f"ERROR: Missing file: {path}")

    data = path.read_bytes()
    parts.append(data)

    print(f"[{index:02d}/{EXPECTED_BLOCKS}] {path.name}")

result = b"".join(parts)

# Basic assembly checks.
text = result.decode("utf-8")
lines = text.splitlines()

keys = [
    line.split(" = ", 1)[0]
    for line in lines
    if re.match(r"^[^\s#!][^=]* = ", line)
]

if len(keys) != EXPECTED_KEYS:
    raise SystemExit(f"ERROR: Expected 894 keys, found {len(keys)}")

if len(set(keys)) != EXPECTED_KEYS:
    raise SystemExit("ERROR: Duplicate property keys")

if len(lines) != EXPECTED_LINES:
    raise SystemExit(f"ERROR: Expected 1083 lines, found {len(lines)}")

# Write the assembled resource.
OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_bytes(result)

# Calculate artifact fingerprints.
sha256 = hashlib.sha256(result).hexdigest()

git_header = f"blob {len(result)}\0".encode("ascii")
git_blob = hashlib.sha1(git_header + result).hexdigest()

print("\nBUILD PASS")
print(f"Blocks:   {len(blocks)}")
print(f"Keys:     {len(keys)}")
print(f"Unique:   {len(set(keys))}")
print(f"Lines:    {len(lines)}")
print(f"Bytes:    {len(result)}")
print(f"SHA-256:  {sha256}")
print(f"Git blob: {git_blob}")
print(f"Output:   {OUTPUT}")
