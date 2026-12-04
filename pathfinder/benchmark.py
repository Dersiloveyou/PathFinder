import random
import time

from algorithms import ALGORITHMS
from grid import Grid

ROWS, COLS = 25, 40
RANDOM_MAPS = 50
REPEATS = 100


def empty_map():
    return Grid(ROWS, COLS)

def wall_with_gap():
    grid = Grid(ROWS, COLS)
    for r in range(ROWS):
        if r != 3:
            grid.add_wall((r, 20))
    return grid

def u_trap():
    grid = Grid(ROWS, COLS)
    for r in range(6, 19):
        grid.add_wall((r, 26))
    for c in range(26, 34):
        grid.add_wall((6, c))
        grid.add_wall((18, c))
    return grid


def random_map(density, seed):
    random.seed(seed)
    grid = Grid(ROWS, COLS)
    grid.random_walls(density)
    return grid

def run(algorithm_class, grid):
    finder = algorithm_class(grid)
    start = time.perf_counter()
    while not finder.finished:
        finder.step()
    return finder, (time.perf_counter() - start) * 1000

def measure(grids, repeats):
    result = {}
    for name, algorithm_class in ALGORITHMS.items():
        expanded = steps = elapsed = count = 0
        for grid in grids:
            for _ in range(repeats):
                finder, ms = run(algorithm_class, grid)
                elapsed += ms
                count += 1
            expanded += finder.expanded
            steps += len(finder.path) - 1
        result[name] = (expanded / len(grids), steps / len(grids), elapsed / count)
    return result

def main():
    cases = [("Пустая сетка", [empty_map()], REPEATS),
             ("Стена с проходом", [wall_with_gap()], REPEATS),
             ("U-образная преграда", [u_trap()], REPEATS)]
    for density in (0.15, 0.25, 0.35):
        grids = [random_map(density, seed) for seed in range(RANDOM_MAPS)]
        solvable = [g for g in grids if run(list(ALGORITHMS.values())[0], g)[0].found]
        cases.append(("Случайные, %d %% (карт с путём: %d из %d)" % (density * 100, len(solvable), RANDOM_MAPS),
                      solvable, 1))

    print("%-44s %-16s %10s %10s %10s" % ("Карта", "Алгоритм", "Раскрыто", "Шагов", "Время, мс"))
    for title, grids, repeats in cases:
        for name, (expanded, steps, ms) in measure(grids, repeats).items():
            print("%-44s %-16s %10.1f %10.1f %10.3f" % (title, name, expanded, steps, ms))


if __name__ == "__main__":
    main()
