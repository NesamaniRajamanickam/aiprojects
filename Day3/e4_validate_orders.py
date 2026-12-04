from typing import Literal
from pydantic import BaseModel, Field, ValidationError


# PART 1: the blank form (only the 4 boxes)
class Order(BaseModel):
    order_id: int = Field(gt=0)
    customer: str = Field(min_length=2, max_length=50)
    amount: float = Field(gt=0)
    status: Literal["pending", "shipped", "delivered", "cancelled"]


# PART 2: the data (NOT indented)
rows = [
    {"order_id": 1041, "customer": "Anita",   "amount": 1250.0,   "status": "delivered"},
    {"order_id": 1042, "customer": "Ravi",    "amount": 499.5,    "status": "shipped"},
    {"order_id": 1043, "customer": "Priya",   "amount": -50,      "status": "pending"},
    {"order_id": 1044, "customer": "Kumar",   "amount": 899.0,    "status": "lost"},
    {"order_id": 1045, "customer": "Meena",   "amount": 2100.0,   "status": "pending"},
    {"order_id": 0,    "customer": "Arjun",   "amount": 350.0,    "status": "shipped"},
    {"order_id": 1047, "customer": "S",       "amount": 120.0,    "status": "cancelled"},
    {"order_id": 1048, "customer": "Lakshmi", "amount": "250.50", "status": "delivered"},
    {"order_id": 1049, "customer": "Farah",   "amount": 760.0,    "status": "shipped"},
    {"order_id": 1050, "customer": "Divya",   "amount": 1500.0,   "status": "pending"},
]


# PART 3: the checking routine
def validate_orders(rows: list[dict]) -> tuple[list[Order], list[str]]:
    good = []
    errors = []
    for i, row in enumerate(rows, start=1):
        try:
            good.append(Order.model_validate(row))
        except ValidationError as e:
            for err in e.errors():
                field = err["loc"][0]
                message = err["msg"]
                errors.append(f"Row {i} (order {row['order_id']}): {field} - {message}")
    return good, errors


# PART 4: run it and print the report
good, errors = validate_orders(rows)

for message in errors:
    print(message)

total = len(rows)
rejected = total - len(good)
print(f"Checked {total} | Valid {len(good)} | Rejected {rejected} | Reject rate {rejected / total:.0%}")