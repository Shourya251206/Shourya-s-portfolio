"""Select a training checkpoint using the digests recorded at save time."""

from hashlib import file_digest
from pathlib import Path


def recovery_step(folder: Path, digests: dict[int, str]) -> int | None:
    """Return the latest verified step, or None if training must start over."""
    for step in sorted(digests, reverse=True):
        try:
            with (folder / f"{step}.ckpt").open("rb") as checkpoint:
                actual = file_digest(checkpoint, "sha256").hexdigest()
        except FileNotFoundError:
            continue
        if actual == digests[step]:
            return step
    return None
