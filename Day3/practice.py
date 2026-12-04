print("omsakthisaimm")
class Parcel:
    def __init__(self, city: str, weight_kg: int) -> None:
        self.city = city
        self.weight_kg = weight_kg

    def cost(self, rate_per_kg: float) -> float:
        return self.weight_kg * rate_per_kg

    def summary(self) -> str:
        return f"Parcel to {self.city}, {self.weight_kg} kg"

p = Parcel("Pune", 5)
print(p.summary(), "| cost:", p.cost(50))

#Expected: Parcel to Pune, 5 kg | cost: 250
#############################################################
#Start of next exercise
#P2 · Pydantic model with rules + dropdown
from typing import Literal
from pydantic import BaseModel, Field, ValidationError

class Book(BaseModel):
    title: str = Field(min_length=3)
    price: float = Field(gt=0)
    format: Literal["paperback", "ebook"]

print(Book(title="Python Basics", price=299, format="ebook").model_dump())

#Expected: {'title': 'Python Basics', 'price': 299.0, 'format': 'ebook'}
############################################################################
#Start of next exercise
#P3 · Catch every problem

try:
    Book(title="Py", price=-5, format="ebook")
except ValidationError as e:
    for err in e.errors():
        print(err["loc"][0], "-", err["msg"])

#Expected:

#title - String should have at least 3 characters
#price - Input should be greater than 0
##########################################################
#Start of next exercise
#P4 · Row numbers with enumerate

names = ["Anita", "Ravi", "Priya"]
for i, name in enumerate(names, start=1):
    print(i, name)

#Expected: 1 Anita · 2 Ravi · 3 Priya
###########################################################################
#start of next exercise
#P5 · Mini check of 3 rows

books = [
    {"title": "Python Basics", "price": 299, "format": "ebook"},
    {"title": "SQL Made Easy", "price": -10, "format": "paperback"},
    {"title": "AI for Shops",  "price": 450, "format": "paperback"},
]
good = []
rejected = []
for i, row in enumerate(books, start=1):
    try:
        good.append(Book(**row))
    except ValidationError:
        rejected.append(i)
        print(f"Row {i} rejected")
print(f"Valid {len(good)} | Rejected {len(rejected)}")

#Expected: Row 2 rejected then Valid 2 | Rejected 1
