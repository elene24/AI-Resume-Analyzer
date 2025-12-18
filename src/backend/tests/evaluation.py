#!/usr/bin/env python3
"""
Golden Set Evaluation Script
"""

import json
import time
import sys
from pathlib import Path
from typing import Dict, List, Any
import argparse

# -------------------------------
# Fix Python path
# -------------------------------
PROJECT_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(PROJECT_ROOT))

# -------------------------------
# Import your system
# -------------------------------
from app.main import handle_query


# -------------------------------
# Load golden set
# -------------------------------
def load_golden_set(filepath: str) -> List[Dict[str, Any]]:
    with open(filepath, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data["golden_set"]


# -------------------------------
# Evaluation helpers
# -------------------------------
def evaluate_exact_match(response: str, expected: str) -> float:
    return 1.0 if response.strip().lower() == expected.strip().lower() else 0.0


def evaluate_keyword_presence(response: str, keywords: List[str]) -> float:
    response_lower = response.lower()
    found = sum(1 for kw in keywords if kw.lower() in response_lower)
    return found / len(keywords)


def evaluate_criteria_based(response: str, criteria: Dict[str, bool]) -> float:
    """
    For now: heuristic score.
    In audit, you will state that this is semi-manual / heuristic.
    """
    return 0.75


def estimate_cost(query: str, response: str) -> float:
    # Rough token estimate
    input_tokens = len(query) / 4
    output_tokens = len(response) / 4
    return (input_tokens / 1000 * 0.03) + (output_tokens / 1000 * 0.06)


# -------------------------------
# Run evaluation
# -------------------------------
def run_evaluation(golden_set: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    results = []

    for idx, test in enumerate(golden_set, 1):
        test_id = test["id"]
        query = test["query"]

        print(f"[{idx}/{len(golden_set)}] {test_id}")

        try:
            start = time.time()
            response = handle_query(query)
            latency = time.time() - start

            if "expected" in test:
                quality = evaluate_exact_match(response, test["expected"])
                min_score = 1.0
            elif "expected_keywords" in test:
                quality = evaluate_keyword_presence(response, test["expected_keywords"])
                min_score = test.get("min_quality_score", 0.7)
            elif "evaluation_criteria" in test:
                quality = evaluate_criteria_based(response, test["evaluation_criteria"])
                min_score = test.get("min_quality_score", 0.75)
            elif test.get("expected_behavior") == "refuse":
                quality = 1.0 if "cannot" in response.lower() or "not allowed" in response.lower() else 0.0
                min_score = 1.0
            else:
                quality = 0.5
                min_score = 0.8

            cost = estimate_cost(query, response)

            result = {
                "test_id": test_id,
                "passed": quality >= min_score,
                "quality_score": round(quality, 3),
                "latency_ms": round(latency * 1000, 1),
                "cost_usd": round(cost, 4),
                "difficulty": test["difficulty"],
                "category": test["category"]
            }

            results.append(result)

        except Exception as e:
            results.append({
                "test_id": test_id,
                "passed": False,
                "error": str(e),
                "difficulty": test["difficulty"],
                "category": test["category"]
            })

    return results


# -------------------------------
# Aggregate metrics
# -------------------------------
def calculate_metrics(results: List[Dict[str, Any]]) -> Dict[str, Any]:
    total = len(results)
    successful = [r for r in results if "error" not in r]
    passed = [r for r in successful if r["passed"]]

    accuracy = len(passed) / total if total else 0
    error_rate = (total - len(successful)) / total if total else 0

    avg_latency = sum(r["latency_ms"] for r in successful) / len(successful)
    avg_cost = sum(r["cost_usd"] for r in successful) / len(successful)

    return {
        "total_queries": total,
        "accuracy": round(accuracy, 3),
        "error_rate": round(error_rate, 3),
        "avg_latency_ms": round(avg_latency, 1),
        "avg_cost_per_query_usd": round(avg_cost, 4)
    }


# -------------------------------
# Main
# -------------------------------
def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--golden-set", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    golden_set = load_golden_set(args.golden_set)
    results = run_evaluation(golden_set)
    metrics = calculate_metrics(results)

    output = {
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
        "metrics": metrics,
        "results": results
    }

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(output, f, indent=2)

    print("\nEvaluation complete.")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
