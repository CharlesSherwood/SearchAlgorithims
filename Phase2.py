"""Phase 2: randomized tests with a controlled present/absent target."""

import random
import sys
from pathlib import Path

# Lets this file import algorithms.py from the repository root.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from algorithms import (
    iterative_binary_search,
    recursive_binary_search,
    sequential_search,
)


def result_is_acceptable(values, target, index, expected_to_be_present):
    """Check a result against the list and the intended outcome."""
    if index == -1:
        return (not expected_to_be_present) and target not in values
    # With duplicates, any index holding the target is correct.
    return expected_to_be_present and values[index] == target


def main():
    values = [random.randint(1, 100) for _ in range(20)]
    values.sort()

    if random.random() < 0.5:
        target = random.choice(values)
        expected_to_be_present = True
    else:
        target = 101  # values are 1-100, so 101 is guaranteed absent
        expected_to_be_present = False

    print(f"Sorted list: {values}")
    print(f"Target: {target}")
    print(f"Intended to be {'present' if expected_to_be_present else 'absent'}")

    results = {
        "Recursive binary search": recursive_binary_search(
            values, target, 0, len(values) - 1
        ),
        "Iterative binary search": iterative_binary_search(values, target),
        "Sequential search": sequential_search(values, target),
    }

    all_ok = True
    for name, index in results.items():
        ok = result_is_acceptable(values, target, index, expected_to_be_present)
        all_ok = all_ok and ok
        print(f"  {name:<25} index={index:<3} {'acceptable' if ok else 'NOT acceptable'}")

    print("All results acceptable." if all_ok else "A result was NOT acceptable.")


if __name__ == "__main__":
    main()
