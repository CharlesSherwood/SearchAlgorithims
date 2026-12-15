"""Phase 1: basic correctness tests for the three search algorithms."""

import sys
from pathlib import Path

# Lets this file import algorithms.py from the repository root.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from algorithms import (
    iterative_binary_search,
    recursive_binary_search,
    sequential_search,
)

 
def run_search(name, values, target):
    """Run one algorithm with the call format it expects."""
    if name == "Recursive binary search":
        return recursive_binary_search(values, target, 0, len(values) - 1)
    if name == "Iterative binary search":
        return iterative_binary_search(values, target)
    return sequential_search(values, target)


ALGORITHM_NAMES = [
    "Recursive binary search",
    "Iterative binary search",
    "Sequential search",
]


def result_is_acceptable(values, target, index):
    """A found index must hold the target; -1 is only valid if absent."""
    if index == -1:
        return target not in values
    return 0 <= index < len(values) and values[index] == target


def run_test_case(case_name, values, target):
    """Run all three algorithms on one case and print labeled results."""
    print(f"\n{case_name}")
    print(f"  List: {values}  Target: {target}")
    all_ok = True
    for name in ALGORITHM_NAMES:
        index = run_search(name, values, target)
        found = index != -1
        ok = result_is_acceptable(values, target, index)
        all_ok = all_ok and ok
        print(
            f"  {name:<25} found={found!s:<5} index={index:<3} "
            f"{'PASS' if ok else 'FAIL'}"
        )
    return all_ok


def main():
    values = [3, 5, 8, 12, 14, 18, 21]
    values.sort()
    present_target = 12
    absent_target = 9

    cases = [
        ("Target in the middle", values, present_target),
        ("Target not present", values, absent_target),
        ("First element", values, values[0]),
        ("Last element", values, values[-1]),
        ("One-element list, target present", [7], 7),
        ("One-element list, target absent", [7], 4),
        ("Empty list", [], 5),
        ("Duplicate values", [2, 4, 4, 4, 9, 9, 15], 4),
    ]

    results = [run_test_case(name, vals, tgt) for name, vals, tgt in cases]

    print(f"\n{sum(results)} of {len(results)} test cases passed.")
    if all(results):
        print("All algorithms passed Phase 1. Continue to Phase 2.")
    else:
        print("At least one case failed. Fix it before Phase 2.")


if __name__ == "__main__":
    main()
