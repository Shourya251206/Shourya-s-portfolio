"""In-memory reference model for an ordered key-value command log."""

from collections.abc import Iterable


def replay(commands: Iterable[tuple[str, ...]]) -> dict[str, str]:
    """Apply put and delete commands to an empty store in the given order."""
    state = {}
    for command in commands:
        match command:
            case ("put", str(key), str(value)):
                state[key] = value
            case ("delete", str(key)):
                state.pop(key, None)
            case _:
                raise ValueError(f"invalid command: {command!r}")
    return state
