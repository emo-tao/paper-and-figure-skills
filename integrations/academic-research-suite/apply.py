"""Preview or install the manuscript checks in ARS-Codex 3.24.2."""
import argparse
import hashlib
from pathlib import Path
import shutil
import tempfile


BASE_SHA256 = "44fe00bcd78d82e68fb048cf48ca5d9a1cf4450bb303c65c96d0680ab913a8a9"
HEADING = "## Local manuscript checks"
ANCHOR = "## Output Defaults\n"


def read_regular(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a regular file: {path}")
    return path.read_bytes()


def plan(raw):
    decoded = raw.decode("utf-8-sig")
    nl = "\r\n" if "\r\n" in decoded else "\n"
    text = decoded.replace("\r\n", "\n")
    if "\r" in text or text.replace("\n", nl) != decoded:
        raise ValueError("Mixed or unsupported line endings.")
    header = text.partition("\n---\n")[0].splitlines()
    if "name: academic-research-suite" not in header or '  version: "3.24.2"' not in header:
        raise ValueError("Expected academic-research-suite version 3.24.2.")
    if text.count("\n" + ANCHOR) != 1:
        raise ValueError("Missing or ambiguous Output Defaults heading.")

    fragment = Path(__file__).with_name("manuscript-checks.md")
    block = fragment.read_text(encoding="utf-8-sig").rstrip("\n") + "\n\n"
    if not block.startswith(HEADING + "\n\n") or "\n## " in block:
        raise ValueError("Unexpected manuscript-checks.md structure.")
    installed = HEADING in text
    if installed and (text.count(HEADING) != 1 or "\n" + block + ANCHOR not in text):
        raise ValueError("An existing manuscript section conflicts with this patch.")
    base = text.replace(block + ANCHOR, ANCHOR)
    if hashlib.sha256(base.encode()).hexdigest() != BASE_SHA256:
        raise ValueError("Other changes found. Review and merge the fragment manually.")

    anchor = ANCHOR.replace("\n", nl).encode()
    addition = block.replace("\n", nl).encode() + anchor
    original = raw.replace(addition, anchor, 1)
    patched = original.replace(anchor, addition, 1)
    return original, patched, block


def run(target, apply):
    if target.name != "SKILL.md":
        raise ValueError("Point to the ARS SKILL.md file.")
    raw = read_regular(target)
    original, patched, block = plan(raw)
    backup = target.with_name("SKILL.md.before-manuscript-checks.bak")
    if (backup.exists() or backup.is_symlink()) and read_regular(backup) != original:
        raise ValueError("Backup differs from the original. Nothing overwritten.")
    if raw == patched:
        print("Already installed. No changes.")
        return
    if not apply:
        print("Preview only. Insert before '## Output Defaults':\n")
        print(block.rstrip())
        return

    if not backup.exists():
        with backup.open("xb") as handle:
            handle.write(original)
        shutil.copymode(target, backup)
    handle = tempfile.NamedTemporaryFile(dir=target.parent, delete=False)
    temp = Path(handle.name)
    try:
        with handle:
            handle.write(patched)
        shutil.copymode(target, temp)
        if read_regular(target) != raw or read_regular(backup) != original:
            raise ValueError("Target or backup changed during installation. Stopped.")
        temp.replace(target)
    finally:
        temp.unlink(missing_ok=True)
    print("Installed. Backup:", backup.name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("target", type=Path, help="Path to the ARS SKILL.md")
    parser.add_argument("--apply", action="store_true", help="Back up and update the target")
    args = parser.parse_args()
    try:
        run(args.target, args.apply)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
