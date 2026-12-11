# Algorithm Visualizer

A pygame animation demo for bubble sort, with a tested breadth-first pathfinding helper.

## Features

- Animated bubble sort
- Grid BFS path finder
- Keyboard quit support

## Tech stack

Python 3.10+ and pygame-ce (a pygame-compatible distribution).

## Installation

```console
python -m pip install -r requirements.txt
```

## Usage

```console
python main.py
```

## How it works

The sort yields a snapshot after each swap for rendering. The BFS helper explores four-neighbor grid cells using a queue and parent links.

## Project structure

```text
main.py
tests/
```

## Running the tests

```console
python -m pytest
```

## Possible improvements

- Add Dijkstra and A* visual modes
- Add pause, speed, and array-size controls

## License (MIT)

See [LICENSE](LICENSE).
