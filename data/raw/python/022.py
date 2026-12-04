"""Summarize expenses by month and category from validated records."""
from collections import defaultdict
from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class Expense:
    spent_on: date
    category: str
    amount: float
    note: str = ""


def monthly_totals(expenses: list[Expense]) -> dict[tuple[int, int, str], float]:
    totals: dict[tuple[int, int, str], float] = defaultdict(float)
    for expense in expenses:
        if not expense.category.strip():
            raise ValueError("expense category cannot be blank")
        if expense.amount < 0:
            raise ValueError("expense amount cannot be negative")
        key = (expense.spent_on.year, expense.spent_on.month, expense.category.strip())
        totals[key] += expense.amount
    return dict(sorted(totals.items()))


def format_report(totals: dict[tuple[int, int, str], float]) -> str:
    lines = ["Monthly expense report"]
    for (year, month, category), amount in totals.items():
        lines.append(f"{year}-{month:02d} | {category:<16} | {amount:8.2f}")
    return "\n".join(lines)


def main() -> None:
    entries = [
        Expense(date(2026, 6, 2), "Travel", 12.40, "Bus ticket"),
        Expense(date(2026, 6, 8), "Food", 8.90, "Lunch"),
        Expense(date(2026, 6, 12), "Travel", 4.20, "Train"),
        Expense(date(2026, 7, 1), "Food", 11.00, "Groceries"),
    ]
    print(format_report(monthly_totals(entries)))


if __name__ == "__main__":
    main()
