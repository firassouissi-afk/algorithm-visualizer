"""Visualize bubble sort with pygame and provide grid BFS."""

from __future__ import annotations

import argparse
import random
from collections import deque
from collections.abc import Iterator


def bubble_sort_steps(values: list[int]) -> Iterator[list[int]]:
    """Yield a copy after each bubble-sort swap."""
    data = values.copy()
    for end in range(len(data) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if data[index] > data[index + 1]:
                data[index], data[index + 1] = data[index + 1], data[index]
                swapped = True
                yield data.copy()
        if not swapped:
            break
    yield data.copy()


def bfs_path(
    grid: list[list[int]], start: tuple[int, int], goal: tuple[int, int]
) -> list[tuple[int, int]]:
    """Find a shortest four-neighbor path through zero-valued cells."""
    rows = len(grid)
    if not rows or any(len(row) != len(grid[0]) for row in grid):
        raise ValueError("Grid must be non-empty and rectangular.")
    columns = len(grid[0])
    for point in (start, goal):
        if not (0 <= point[0] < rows and 0 <= point[1] < columns):
            raise ValueError("Point is outside the grid.")
    if grid[start[0]][start[1]] or grid[goal[0]][goal[1]]:
        return []
    queue = deque([start])
    parents = {start: None}
    while queue:
        current = queue.popleft()
        if current == goal:
            path = []
            while current is not None:
                path.append(current)
                current = parents[current]
            return path[::-1]
        for delta_row, delta_column in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            neighbor = current[0] + delta_row, current[1] + delta_column
            row, column = neighbor
            if (
                0 <= row < rows
                and 0 <= column < columns
                and not grid[row][column]
                and neighbor not in parents
            ):
                parents[neighbor] = current
                queue.append(neighbor)
    return []


def main() -> None:
    """Run the animated sorting demo."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.parse_args()
    import pygame

    pygame.init()
    screen = pygame.display.set_mode((800, 500))
    pygame.display.set_caption("Bubble Sort Visualizer")
    values = [random.randint(10, 480) for _ in range(80)]
    clock = pygame.time.Clock()
    running = True
    for snapshot in bubble_sort_steps(values):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        if not running:
            break
        screen.fill((20, 20, 30))
        width = 800 / len(snapshot)
        for index, value in enumerate(snapshot):
            pygame.draw.rect(screen, (80, 180, 240), (index * width, 500 - value, width - 1, value))
        pygame.display.flip()
        clock.tick(30)
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
        clock.tick(30)
    pygame.quit()


if __name__ == "__main__":
    main()
