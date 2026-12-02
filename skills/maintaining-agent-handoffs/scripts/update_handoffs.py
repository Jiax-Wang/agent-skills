"""Write a reviewed handoff/index plan under one local lock, rejecting stale inputs."""

import argparse
import base64
from contextlib import contextmanager
import hashlib
import json
import os
from pathlib import Path
import re
import tempfile


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.exists() else None


def target(root, relative):
    path = Path(relative)
    if not relative or "\\" in relative or path.is_absolute() or path.drive or ".." in path.parts:
        raise ValueError("Use a relative path with forward slashes: " + relative)
    resolved = (root / path).resolve()
    if path.suffix != ".md" or not resolved.is_relative_to(root):
        raise ValueError("Target must be a Markdown file inside the shared root: " + relative)
    return resolved


@contextmanager
def write_lock(root):
    # ponytail: one short lock per shared root; split only if writes measurably block.
    with (root / ".handoff-write.lock").open("a+b") as handle:
        if os.fstat(handle.fileno()).st_size == 0:
            handle.write(b"\0")
            handle.flush()
        handle.seek(0)
        if os.name == "nt":
            import msvcrt
            acquire = lambda: msvcrt.locking(handle.fileno(), msvcrt.LK_NBLCK, 1)
            release = lambda: msvcrt.locking(handle.fileno(), msvcrt.LK_UNLCK, 1)
        else:
            import fcntl
            acquire = lambda: fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
            release = lambda: fcntl.flock(handle, fcntl.LOCK_UN)
        try:
            acquire()
        except OSError as error:
            raise RuntimeError("Shared root is busy or cannot be locked; no documents written.") from error
        try:
            yield
        finally:
            handle.seek(0)
            release()


def atomic_write(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, name = tempfile.mkstemp(prefix=".handoff-", suffix=".tmp", dir=path.parent)
    temporary = Path(name)
    try:
        with os.fdopen(descriptor, "wb") as handle:
            handle.write(data)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)


def apply_plan(root, plan):
    checks, writes = {}, {}
    for item in plan.get("checks", []) + plan["updates"]:
        path = target(root, item["path"])
        expected = item["expected_sha256"]
        if expected is not None and not re.fullmatch(r"[0-9a-f]{64}", expected):
            raise ValueError("Invalid expected_sha256 for " + item["path"])
        if path in checks and checks[path] != expected:
            raise ValueError("Conflicting input hashes: " + item["path"])
        checks[path] = expected
    for item in plan["updates"]:
        path = target(root, item["path"])
        if path in writes:
            raise ValueError("Duplicate update: " + item["path"])
        writes[path] = item["content"].encode("utf-8")
    if not writes:
        raise ValueError("Plan has no updates.")

    with write_lock(root):
        pending = root / ".handoff-write.pending.json"
        if pending.exists():
            raise RuntimeError("An incomplete write exists; inspect it and use --recover before retrying.")
        for path, expected in checks.items():
            if digest(path) != expected:
                raise RuntimeError("Input changed; reread and merge before retrying: " + str(path))
        records = [dict(path=path.relative_to(root).as_posix(),
                        old_b64=base64.b64encode(path.read_bytes()).decode("ascii") if path.exists() else None,
                        new_sha256=hashlib.sha256(data).hexdigest()) for path, data in writes.items()]
        atomic_write(pending, json.dumps(records, ensure_ascii=False).encode("utf-8"))
        # Each replacement is atomic; the journal blocks future writers after a partial batch.
        for path, data in writes.items():
            atomic_write(path, data)
        for record in records:
            if digest(target(root, record["path"])) != record["new_sha256"]:
                raise RuntimeError("Write verification failed; incomplete-write journal retained.")
        pending.unlink()
    return len(writes)


def recover(root):
    """Roll an interrupted batch back only while each file still matches old or planned bytes."""
    with write_lock(root):
        pending = root / ".handoff-write.pending.json"
        records = json.loads(pending.read_text(encoding="utf-8"))
        originals = {}
        for record in records:
            path = target(root, record["path"])
            data = base64.b64decode(record["old_b64"], validate=True) if record["old_b64"] is not None else None
            old_hash = hashlib.sha256(data).hexdigest() if data is not None else None
            if path in originals or digest(path) not in (old_hash, record["new_sha256"]):
                raise RuntimeError("Recovery conflict; preserve files and inspect manually: " + str(path))
            originals[path] = data
        for path, data in originals.items():
            if data is None:
                path.unlink(missing_ok=True)
            else:
                atomic_write(path, data)
        for path, data in originals.items():
            if digest(path) != (hashlib.sha256(data).hexdigest() if data is not None else None):
                raise RuntimeError("Recovery verification failed; journal retained.")
        pending.unlink()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, help="Already verified shared docs/handoffs root")
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--plan", type=Path, help="UTF-8 JSON containing updates and optional read checks")
    mode.add_argument("--recover", action="store_true", help="Roll back an inspected incomplete batch")
    arguments = parser.parse_args()
    root = Path(arguments.root).resolve(strict=True)
    if arguments.recover:
        recover(root)
        print("Incomplete batch rolled back; reread current documents before planning new updates.")
    else:
        count = apply_plan(root, json.loads(arguments.plan.read_text(encoding="utf-8-sig")))
        print(f"Verified {count} document writes.")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, RuntimeError) as error:
        raise SystemExit(str(error))
