# Day 2 · Tue Dec 1 · Python by doing with pandas

**Win condition:** `python day02/summary.py` prints a clean summary of `data/orders.csv`, and the code is on GitHub.
**Rule for weeks 1–2:** you type all the code yourself. If you're stuck for 20 minutes, send me the full error, your code and what you tried.

## The story

You do the analytics for a small online seller that ships to 8 Indian cities. Every morning the owner asks three questions: *How many orders? How much money? What is stuck?* By tonight your script answers all three. In Week 2 an AI agent will use this same script.

## Time plan (about 3.5 hours)

| Block | Time | Work |
| --- | --- | --- |
| Warm-up | 10 min | SQL problem below |
| Step 1 | 10 min | Set up the folders and pandas |
| Step 2 | 45 min | Python drills: `PRACTICE.md` sections 1–5 (★ core first) |
| Step 3 | 30 min | pandas drills: `PRACTICE.md` sections 6–9 (★ core first) |
| Mid-day | 15 min | Type "mid-day" to Claude for Day 1's quiz |
| Step 4 | 60 min | Part C: the summary function (C1–C7) |
| Step 5 | 10 min | Part D: commit and push |
| Bonus | 20–30 min | Only after the win condition is met |
| End of day | 15 min | Check-in and 5-question quiz with Claude |

---

## The data: `data/orders.csv`

50 synthetic orders from November 2026, with no real customers or personal data.

| Column | Type | Meaning | Example |
| --- | --- | --- | --- |
| order_id | whole number | Unique order number, 1001 to 1050 | 1042 |
| order_date | text (a date) | Date the order was placed | 2026-11-17 |
| customer_id | text | Anonymous customer code | C016 |
| city | text | Delivery city (8 cities) | Hyderabad |
| category | text | Product category (6 categories) | Apparel |
| quantity | whole number | Units ordered, 1 to 4 | 1 |
| unit_price_inr | whole number | Price per unit in ₹ | 2309 |
| status | text | Delivered, In Transit, Delayed, Cancelled or Returned | Delayed |
| courier | text | Delhivery, Blue Dart, Ekart, DTDC or India Post | Blue Dart |
| promised_date | text (a date) | Date delivery was promised | 2026-11-23 |
| delivered_date | text (a date) | Actual delivery date; blank if not delivered | 2026-11-21 |

---

## Warm-up: SQL (10 min)

You have a table `orders(order_id, city, status, quantity, unit_price_inr)`.

Write **one query** that returns each `status` with:
- `orders`: the number of orders
- `revenue`: the total of `quantity * unit_price_inr`

Keep only statuses with **5 or more orders**, and show the **highest revenue first**.

The output has this shape (the numbers are yours to find):

```
status      | orders | revenue
------------+--------+--------
...         |   ...  |   ...
```

Save your query as a comment at the top of `day02/summary.py`. You'll do the same thing in pandas in the bonus.

---

## Step 1: Set up (10 min)

```
ai-engineer-journey/
├── PROGRESS.md
├── requirements.txt
├── data/
│   └── orders.csv
└── day02/
    ├── EXERCISES.md        ← this file
    ├── PRACTICE.md         ← drills for each concept
    ├── basics.py           ← PRACTICE sections 1–5
    ├── inspect_orders.py   ← PRACTICE sections 6–9
    └── summary.py          ← Part C (the win condition)
```

1. Put the files in the folders shown above.
2. In the VS Code terminal, at the repo root: activate your venv, then `pip install pandas`.
3. Add a line `pandas` to `requirements.txt`.
4. Check that it worked: `python -c "import pandas; print(pandas.__version__)"`

> Always run your scripts from the **repo root** (`ai-engineer-journey`) so that the path `data/orders.csv` resolves.

---

## Part A: Python basics in `day02/basics.py` (40 min)

> **Updated:** do the full drill set in `PRACTICE.md` (sections 1–5) instead. It covers everything in A1–A5, plus more practice for each concept.

Copy this data into the top of `basics.py`:

```python
order_ids = [1001, 1002, 1003, 1004, 1005]

orders = [
    {"order_id": 1001, "city": "Pune", "category": "Beauty", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"},
    {"order_id": 1002, "city": "Bengaluru", "category": "Apparel", "quantity": 1, "unit_price_inr": 2229, "status": "Delivered"},
    {"order_id": 1003, "city": "Delhi", "category": "Home & Kitchen", "quantity": 4, "unit_price_inr": 2879, "status": "Delivered"},
    {"order_id": 1042, "city": "Hyderabad", "category": "Apparel", "quantity": 1, "unit_price_inr": 2309, "status": "Delayed"},
]
```

### A1 · Lists (5 min)
Using `order_ids`, print: how many IDs there are, the first ID, the last ID, the list after you add `1006`, the first 3 IDs (use a slice), and whether `1042` is in the list.

Expected output:
```
5
1001
1005
[1001, 1002, 1003, 1004, 1005, 1006]
[1001, 1002, 1003]
False
```

### A2 · Dictionaries (5 min)
Take the first order from `orders`. Then:
1. Print its city.
2. Change its status to `"Returned"`.
3. Add a new key, `"courier"`, with the value `"India Post"`.
4. Print the whole dictionary, then only its keys.

Expected first line: `Pune`. The last line lists 7 keys.

> A2 changes `orders[0]` itself. Run A2 **after** A3–A5, or copy the order first with `orders[0].copy()`. Why does this matter? Be ready to explain it at the quiz.

### A3 · Loops and if (10 min)
1. Loop over `orders` and print one line per order:
   ```
   Order 1001 - Delivered - Pune
   Order 1002 - Delivered - Bengaluru
   Order 1003 - Delivered - Delhi
   Order 1042 - Delayed - Hyderabad
   ```
2. Loop again, but print only the orders that are **not** Delivered:
   ```
   ALERT: Order 1042 is Delayed (Hyderabad)
   ```

### A4 · Functions with type hints (10 min)
Write `line_total(quantity: int, unit_price: float) -> float`.
- It returns quantity × unit price.
- If the quantity is negative, it raises `ValueError("quantity must be 0 or more")`. This is input validation, a production habit.

Use it in a loop to print each order's total and then the grand total:
```
1001: 758
1002: 2229
1003: 11516
1042: 2309
Grand total: 16812
```
Then call `line_total(-1, 100)` inside `try/except ValueError` and print the error message.

### A5 · Count by hand (10 min)
Write `count_by_status(orders: list[dict]) -> dict[str, int]`. It loops over the orders and counts each status in a dictionary.

Expected: `{'Delivered': 3, 'Delayed': 1}`

> Remember how much code A5 took. In the bonus, pandas does it in one line.

---

## Part B: Load and inspect in `day02/summary.py` (30 min)

> **Updated:** do the full drill set in `PRACTICE.md` (sections 6–9, in `day02/inspect_orders.py`) instead. It covers everything in B1–B5, plus more practice for each concept.

### B1 · Load
`import pandas as pd`, read `data/orders.csv` into `df`, and print `df.shape`.
✔ Check: `(50, 11)`

### B2 · Look
Print the first 5 rows, the last 3 rows and the list of column names.

### B3 · Types
Print `df.info()` (or `df.dtypes`). Text columns show as `object` in pandas 2 or `str` in pandas 3.
❓ Answer in a comment: **which columns hold dates but are stored as text?** Why could that be a problem later?

### B4 · Missing values
Print the number of missing values per column.
✔ Check: **3 columns** have missing values.
❓ Answer in a comment: **which missing values are real data problems, and which are expected?** Hint: think about orders that haven't been delivered yet.

### B5 · Unique values
Print the unique values of `status` and the number of unique cities.
✔ Check: 5 statuses and 8 cities.

---

## Part C: The summary function in `day02/summary.py` (60 min)

### C1 · New column
Add a column `line_total` = `quantity` × `unit_price_inr`. Use **no loop**: one line, for the whole column at once. (This is dplyr's `mutate()`.)
❓ Compare it with A4: why is this better for 50,000 rows?

### C2 · Filter
Make `delayed = df[...]` with the delayed orders only, and print their `order_id`, `city`, `courier` and `promised_date`. (This is dplyr's `filter()`.)
✔ Check: 6 rows, and order **1042** is one of them.

### C3 · Decide like a consultant
Write a comment that starts `# Net revenue rule:` and says which statuses count towards net revenue (Delivered? In Transit? Delayed? Cancelled? Returned?) and why. There is no single right answer; what matters is being able to defend your rule to a client.

### C4 · The main function
Write `summarize_orders(path: str) -> dict`. It reads the file and returns a dictionary with these keys:

| Key | Meaning |
| --- | --- |
| `total_orders` | number of orders |
| `gross_revenue_inr` | sum of `line_total` over all orders |
| `net_revenue_inr` | sum of `line_total` using your C3 rule |
| `avg_order_value_inr` | gross revenue ÷ total orders, rounded to 2 decimals |
| `delayed_orders` | number of orders with status Delayed |
| `missing_values` | a dict of column → missing count, only for columns with more than 0 |

> The function **returns** data and does **not print**. That way, in Week 2, an agent can call it as a tool.

### C5 · Print it neatly
Write `print_summary(summary: dict) -> None`. Show rupees with commas: `f"₹{value:,.0f}"`.

Target shape (your numbers go where the dots are):
```
Orders summary · data/orders.csv
--------------------------------
Total orders        50
Gross revenue       ₹...
Net revenue         ₹...   (rule: ...)
Avg order value     ₹...
Delayed orders      ...
Missing values      city ..., courier ..., delivered_date ...
```

### C6 · Handle a wrong path
Inside `summarize_orders`, catch `FileNotFoundError` and raise a clear message instead, or return early with one. Test it once with `"data/ordrs.csv"`. You should see a one-line message like `File not found: data/ordrs.csv. Check the path.` and **no** long traceback.

### C7 · Run block
End the file with:
```python
if __name__ == "__main__":
    ...
```
Inside it, call `summarize_orders("data/orders.csv")` and then `print_summary(...)`.
❓ Be ready to explain what this line does. It's a likely quiz question.

---

## Part D: Ship (10 min)

```
python day02/summary.py
git add PROGRESS.md requirements.txt data/orders.csv day02/
git commit -m "Day 2: orders summary with pandas"
git push
```
Open your repo on GitHub and check that `day02/` is there. **Never** add `.env`.

---

## Bonus (only after the win condition is met)

| # | Task | dplyr / SQL twin |
| --- | --- | --- |
| X1 | Number of orders per status | `count(status)` / `GROUP BY status` |
| X2 | Revenue per status, highest first. Does it match your SQL warm-up? | `group_by() \|> summarise()` |
| X3 | The top 3 cities by revenue | `arrange(desc()) \|> head(3)` |
| X4 | Delayed orders per courier. Which courier causes the most delays? | `filter() \|> count(courier)` |

**Consultant angle (X4):** write one sentence that you'd say to the seller, for example "Move Hyderabad orders from courier X to courier Y because…". This kind of advice is what clients pay for.

---

## R → pandas cheat sheet

| R / dplyr | pandas |
| --- | --- |
| `read.csv("x.csv")` | `pd.read_csv("x.csv")` |
| `dim(df)`, `nrow(df)` | `df.shape`, `len(df)` |
| `head(df)`, `str(df)` | `df.head()`, `df.info()` |
| `summary(df)` | `df.describe()` |
| `colSums(is.na(df))` | `df.isna().sum()` |
| `df$status` | `df["status"]` |
| `unique(df$status)` | `df["status"].unique()` |
| `mutate(total = q * p)` | `df["total"] = df["q"] * df["p"]` |
| `filter(status == "Delayed")` | `df[df["status"] == "Delayed"]` |
| `sum(df$total)`, `mean(...)` | `df["total"].sum()`, `.mean()` |

## Production habits checklist (today's version)

- [ ] Every function has type hints
- [ ] Bad input gives a clear message (A4 ValueError, C6 wrong path)
- [ ] Functions return data; printing happens separately
- [ ] Relative paths only (`data/orders.csv`), never `C:\Users\...`
- [ ] Nothing secret in the code; `.env` stays out of git

## Done checklist (this sets your completion %)

| Step | Done when |
| --- | --- |
| 1 Setup | pandas imports; the folders match the tree above |
| 2 Part A | A1–A5 print the expected output |
| 3 Part B | B1–B5 run; the two ❓ comments are answered |
| 4 Part C | `summarize_orders` and `print_summary` work; the wrong path gives a clean message |
| 5 Ship | `day02/` is visible on GitHub |

**At the end of the day, send Claude:** the output of `python day02/summary.py` and your GitHub repo link. If your folder is connected, Claude runs it and checks it directly.
