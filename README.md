# Systems portfolio

Three Python examples covering checkpoint verification, key-value log replay and movie ranking.

[Try the interactive example ↗](https://shourya251206.github.io/Shourya251206/#systems)

![Illustrative example using sample data](https://raw.githubusercontent.com/Shourya251206/Shourya251206/main/systems.gif)

```mermaid
flowchart LR
    Commands --> Replay --> State
```



These three small Python prototypes cover checkpoint recovery, command replay, and recommendation ranking. Run the examples below from the repository root with Python 3.11 or newer. They use only the standard library.

```sh
python3 -m doctest -v README.md
```

## [Aegis](aegis.py) · Choose a checkpoint to resume from

A completed training step has a local checkpoint file and a SHA-256 digest recorded when it was saved. Recovery tries the highest step first. If its file is missing or its contents have changed, recovery tries the previous step. A result of `None` means training must start from scratch.

```pycon
>>> from aegis import recovery_step
>>> from hashlib import sha256
>>> from pathlib import Path
>>> from tempfile import TemporaryDirectory
>>> saved = {10: sha256(b"step 10").hexdigest(), 20: sha256(b"step 20").hexdigest()}
>>> with TemporaryDirectory() as directory:
...     folder = Path(directory)
...     _ = (folder / "10.ckpt").write_bytes(b"step 10")
...     _ = (folder / "20.ckpt").write_bytes(b"step 20")
...     intact = recovery_step(folder, saved)
...     _ = (folder / "20.ckpt").write_bytes(b"partial")
...     damaged = recovery_step(folder, saved)
...     (folder / "10.ckpt").unlink()
...     exhausted = recovery_step(folder, saved)
>>> intact, damaged, exhausted
(20, 10, None)

```

## [TitanDB](titandb.py) · Replay key-value commands in order

This in-memory reference model defines what the future Go storage engine should return after applying an ordered log. A later put replaces an earlier value. Deleting an absent key leaves the state unchanged.

```pycon
>>> from titandb import replay
>>> log = [("put", "model", "v1"), ("put", "model", "v2"), ("put", "draft", "v1")]
>>> replay(log)
{'model': 'v2', 'draft': 'v1'}
>>> replay(log + [("delete", "draft"), ("delete", "draft")])
{'model': 'v2'}

```

## [Velocity](velocity.py) · Rank movies by interaction count

The first recommendation baseline counts one interaction per input movie ID. It ranks movies by count and breaks ties by ascending numeric ID so the same history always produces the same ranking.

```pycon
>>> from velocity import popular_movies
>>> popular_movies([8, 5, 3, 8, 5, 3, 8], 3)
[8, 3, 5]
>>> popular_movies([8, 5, 3, 8, 5, 3, 8], 2)
[8, 3]
>>> popular_movies([], 5), popular_movies([8], 0)
([], [])

```
