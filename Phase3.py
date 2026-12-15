"""Phase 3: measure median runtimes of the three search algorithms."""

import csv
import random
import statistics
import sys
import time
from pathlib import Path

# Lets this file import algorithms.py from the repository root.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from algorithms import (
    iterative_binary_search,
    recursive_binary_search,
    sequential_search,
)

DATA_SIZES = [5_000, 50_000, 100_000, 150_000, 1_000_000]
NUMBER_OF_TRIALS = 10
RESULTS_FILE = Path(__file__).resolve().parent / "results.csv"


def time_search(search_function, *arguments):
    """Return (index, elapsed microseconds) for one search call only."""
    start = time.perf_counter()
    index = search_function(*arguments)
    elapsed_microseconds = (time.perf_counter() - start) * 1_000_000
    return index, elapsed_microseconds


def verify_result(values, target, index):
    """Any returned index must hold the target; -1 means it is absent."""
    if index != -1:
        assert values[index] == target
    else:
        assert target not in values


def run_trial(size):
    """Run one trial; all algorithms share the same list and target."""
    # Setup happens before any timer starts.
    values = sorted(random.randint(1, 1_000_000) for _ in range(size))
    if random.random() < 0.5:
        target = random.choice(values)
    else:
        target = 1_000_001  # outside the generated range, so absent

    index, recursive_us = time_search(
        recursive_binary_search, values, target, 0, len(values) - 1
    )
    verify_result(values, target, index)

    index, iterative_us = time_search(iterative_binary_search, values, target)
    verify_result(values, target, index)

    index, sequential_us = time_search(sequential_search, values, target)
    verify_result(values, target, index)

    return recursive_us, iterative_us, sequential_us


def main():
    rows = []
    for size in DATA_SIZES:
        recursive_times, iterative_times, sequential_times = [], [], []
        for _ in range(NUMBER_OF_TRIALS):
            recursive_us, iterative_us, sequential_us = run_trial(size)
            recursive_times.append(recursive_us)
            iterative_times.append(iterative_us)
            sequential_times.append(sequential_us)

        # Confirm every required trial was recorded before using the data.
        assert len(recursive_times) == NUMBER_OF_TRIALS
        assert len(iterative_times) == NUMBER_OF_TRIALS
        assert len(sequential_times) == NUMBER_OF_TRIALS

        rows.append(
            (
                size,
                statistics.median(recursive_times),
                statistics.median(iterative_times),
                statistics.median(sequential_times),
            )
        )

    print(f"{'Size':>10} {'Recursive (us)':>16} {'Iterative (us)':>16} {'Sequential (us)':>16}")
    for size, rec, itr, seq in rows:
        print(f"{size:>10,} {rec:>16.2f} {itr:>16.2f} {seq:>16.2f}")

    with open(RESULTS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(
            ["data_size", "recursive_binary_us", "iterative_binary_us", "sequential_us"]
        )
        for size, rec, itr, seq in rows:
            writer.writerow([size, f"{rec:.2f}", f"{itr:.2f}", f"{seq:.2f}"])
    print(f"\nSaved medians of {NUMBER_OF_TRIALS} trials to {RESULTS_FILE.name}")


if __name__ == "__main__":
    main()
