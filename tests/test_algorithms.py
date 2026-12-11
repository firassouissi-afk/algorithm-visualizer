"""Tests for sorting snapshots and grid pathfinding."""

from main import bfs_path, bubble_sort_steps


def test_sort_snapshots_end_sorted():
    """The last emitted snapshot contains the sorted values."""
    assert list(bubble_sort_steps([3, 1, 2]))[-1] == [1, 2, 3]


def test_bfs_finds_path_around_obstacle():
    """BFS finds a path without entering blocked cells."""
    grid = [[0, 1, 0], [0, 0, 0]]
    path = bfs_path(grid, (0, 0), (0, 2))
    assert path[0] == (0, 0) and path[-1] == (0, 2)
    assert all(grid[row][column] == 0 for row, column in path)
