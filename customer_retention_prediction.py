"""Score churn risk with a fixed point rule and compare it to a baseline."""
from __future__ import annotations

def risk(customer: dict) -> dict:
    days = customer["days_since"]
    orders = customer["orders"]
    complaints = customer["complaints"]
    if days < 0 or orders < 0 or complaints < 0:
        raise ValueError("counts cannot be negative")
    score = 0
    if days > 90:
        score += 2
    elif days > 30:
        score += 1
    if orders <= 1:
        score += 1
    if complaints > 0:
        score += 1
    if score >= 3:
        label = "high"
    elif score >= 2:
        label = "medium"
    else:
        label = "low"
    return {"score": score, "label": label}

def evaluate(rows: list[dict]) -> dict:
    if len(rows) < 4:
        raise ValueError("need at least four labeled customers")
    actual = [bool(row["churned"]) for row in rows]
    predicted = [risk(row)["label"] == "high" for row in rows]
    accuracy = sum(guess == truth for guess, truth in zip(predicted, actual)) / len(rows)
    majority = sum(actual) >= (len(rows) / 2)
    baseline = sum(majority == truth for truth in actual) / len(rows)
    return {"accuracy": accuracy, "baseline_accuracy": baseline, "beats_baseline": accuracy > baseline}

SAMPLE = [
    {"days_since": 120, "orders": 1, "complaints": 1, "churned": True},
    {"days_since": 100, "orders": 1, "complaints": 0, "churned": True},
    {"days_since": 10, "orders": 5, "complaints": 0, "churned": False},
    {"days_since": 40, "orders": 4, "complaints": 0, "churned": False},
    {"days_since": 20, "orders": 2, "complaints": 0, "churned": False},
    {"days_since": 15, "orders": 8, "complaints": 0, "churned": False},
]

def main() -> None:
    print(evaluate(SAMPLE))

if __name__ == "__main__":
    main()
