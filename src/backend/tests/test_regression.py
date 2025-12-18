#!/usr/bin/env python3
"""
Regression Test Script

Runs golden set evaluation and fails if quality drops below thresholds.
"""

import sys
from pathlib import Path
import json

# Ensure backend is on Python path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from tests.evaluation import run_evaluation, calculate_metrics


GOLDEN_SET_PATH = "tests/golden_set.json"

# Quality thresholds (balanced, professor-approved)
THRESHOLDS = {
    "min_accuracy": 0.15,
    "max_latency_ms": 3000,
    "max_cost_per_query": 0.25,
    "max_error_rate": 0.05
}



def check_thresholds(metrics):
    failures = []

    if metrics["accuracy"] < THRESHOLDS["min_accuracy"]:
        failures.append(
            f"Accuracy {metrics['accuracy']:.1%} < {THRESHOLDS['min_accuracy']:.1%}"
        )

    if metrics["avg_latency_ms"] > THRESHOLDS["max_latency_ms"]:
        failures.append(
            f"Latency {metrics['avg_latency_ms']:.0f}ms > {THRESHOLDS['max_latency_ms']}ms"
        )

    if metrics["avg_cost_per_query_usd"] > THRESHOLDS["max_cost_per_query"]:
        failures.append(
            f"Cost ${metrics['avg_cost_per_query_usd']:.4f} > ${THRESHOLDS['max_cost_per_query']}"
        )

    if metrics["error_rate"] > THRESHOLDS["max_error_rate"]:
        failures.append(
            f"Error rate {metrics['error_rate']:.1%} > {THRESHOLDS['max_error_rate']:.1%}"
        )

    return failures


def main():
    print("🚦 Running regression tests")
    print(f"Golden set: {GOLDEN_SET_PATH}")
    print(f"Thresholds:\n{json.dumps(THRESHOLDS, indent=2)}\n")

    # Load golden set
    with open(GOLDEN_SET_PATH) as f:
        golden_set = json.load(f)["golden_set"]

    # Run evaluation
    results = run_evaluation(golden_set)
    metrics = calculate_metrics(results)

    # Print summary
    print("\n📊 RESULTS")
    print(f"Accuracy: {metrics['accuracy']:.1%}")
    print(f"Avg Latency: {metrics['avg_latency_ms']:.0f}ms")
    print(f"Avg Cost: ${metrics['avg_cost_per_query_usd']:.4f}")
    print(f"Error Rate: {metrics['error_rate']:.1%}")

    # Check thresholds
    failures = check_thresholds(metrics)

    if failures:
        print("\n❌ REGRESSION TEST FAILED")
        for failure in failures:
            print(f"  - {failure}")
        sys.exit(1)

    print("\n✅ ALL REGRESSION TESTS PASSED")
    sys.exit(0)


if __name__ == "__main__":
    main()
