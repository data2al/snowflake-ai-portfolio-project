from __future__ import annotations

import csv
import random
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "data" / "generated"
OUT_DIR.mkdir(parents=True, exist_ok=True)

REGIONS = ["East", "West", "Central", "South"]
SEGMENTS = ["Enterprise", "Mid-Market", "SMB"]
STATUSES = ["paid", "paid", "paid", "pending", "refunded"]


def daterange(start: date, count: int) -> list[date]:
    return [start + timedelta(days=i) for i in range(count)]


def write_customers() -> list[str]:
    ids = []
    path = OUT_DIR / "customers.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["customer_id", "customer_name", "email", "region", "segment", "signup_date"])
        for idx in range(1, 51):
            customer_id = f"C{idx:04d}"
            ids.append(customer_id)
            writer.writerow(
                [
                    customer_id,
                    f"Customer {idx}",
                    f"customer{idx}@example.com",
                    random.choice(REGIONS),
                    random.choice(SEGMENTS),
                    date(2025, 1, 1) + timedelta(days=random.randint(0, 250)),
                ]
            )
    return ids


def write_orders(customer_ids: list[str]) -> None:
    path = OUT_DIR / "orders.csv"
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["order_id", "customer_id", "order_date", "amount", "status"])
        order_num = 1
        for order_date in daterange(date(2025, 7, 1), 180):
            for _ in range(random.randint(1, 5)):
                writer.writerow(
                    [
                        f"O{order_num:05d}",
                        random.choice(customer_ids),
                        order_date.isoformat(),
                        round(random.uniform(250, 4000), 2),
                        random.choice(STATUSES),
                    ]
                )
                order_num += 1


if __name__ == "__main__":
    customer_ids = write_customers()
    write_orders(customer_ids)
    print(f"Sample data written to {OUT_DIR}")
