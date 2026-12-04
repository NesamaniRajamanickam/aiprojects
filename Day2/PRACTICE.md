# Day 2 · Practice drills, concept by concept

These drills replace **Part A and Part B** of `EXERCISES.md`. When you're done, continue with **Part C** there.

- ★ = core: do these first (about 75 minutes in total)
- ○ = extra: only if you have time
- Every expected output below was run against the real data. If yours is different, the gap is in your code.

| File you type into | Sections |
| --- | --- |
| `day02/basics.py` | 1 Lists · 2 Dicts · 3 Loops · 4 `line_total()` · 5 `count_by_status()` |
| `day02/inspect_orders.py` | 6 Load · 7 Shape · 8 Types · 9 Missing values |

> ⚠ Never name a file `pandas.py` or `inspect.py`. Python would import your file instead of the real library, and you'd get confusing errors.

**Tip:** put `print("--- L1 ---")` before each drill so the output stays readable.

---

## Data for sections 1–5: copy into the top of `basics.py`

```python
order_ids = [1001, 1002, 1003, 1004, 1005]
prices = [379, 2229, 2879, 2309]

orders = [
    {"order_id": 1001, "city": "Pune", "category": "Beauty", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"},
    {"order_id": 1002, "city": "Bengaluru", "category": "Apparel", "quantity": 1, "unit_price_inr": 2229, "status": "Delivered"},
    {"order_id": 1003, "city": "Delhi", "category": "Home & Kitchen", "quantity": 4, "unit_price_inr": 2879, "status": "Delivered"},
    {"order_id": 1042, "city": "Hyderabad", "category": "Apparel", "quantity": 1, "unit_price_inr": 2309, "status": "Delayed"},
]
```

---

## 1 · Lists (about 12 min)

**Know this (R bridge):** Python counts from **0**, not 1, so `x[0]` is the first item and `x[-1]` is the last. In a slice `x[a:b]`, the end `b` is **not** included. Docs: [Python tutorial: lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)

**L1 ★** Using `order_ids`, print how many IDs there are, the first ID and the last ID.
```
5
1001
1005
```

**L2 ★** Print the first 3 IDs, the last 2 IDs, and every second ID (start, stop, step).
```
[1001, 1002, 1003]
[1004, 1005]
[1001, 1003, 1005]
```

**L3 ★** Work on a copy: `ids = order_ids.copy()`. Add `1006` at the end, insert `1000` at the start, remove `1003`, then print `ids`.
```
[1000, 1001, 1002, 1004, 1005, 1006]
```

**L4 ★** Is `1042` in `order_ids`? Is `1002`?
```
False
True
```

**L5 ★** Using `prices`, print: the prices sorted highest first, the maximum, the minimum, the sum, and the average rounded to 2 decimals.
```
[2879, 2309, 2229, 379]
2879
379
7796
1949.0
```

**L6 ○** Build a **new list** of each price with 18% GST added, rounded to 2 decimals, in **one line** (a list comprehension).
```
[447.22, 2630.22, 3397.22, 2724.62]
```

*Be ready to answer:* what's the difference between a list and a tuple?

---

## 2 · Dictionaries (about 12 min)

**Know this (R bridge):** a dict is like a **named list** in R: `order["city"]` in Python, `order$city` in R. Keys must be unique. Docs: [Python tutorial: dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)

Start with this:
```python
order = {"order_id": 1001, "city": "Pune", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"}
```

**D1 ★** Print the city and the quantity.
```
Pune
2
```

**D2 ★** Read the key `"courier"`, which doesn't exist, in three ways:
1. with `.get()`
2. with `.get()` and a default of `"unknown"`
3. with square brackets inside `try/except KeyError`, printing the error

```
None
unknown
KeyError: 'courier'
```

**D3 ★** Change the status to `"Returned"`, add `"courier": "India Post"`, then print the whole dict.
```
{'order_id': 1001, 'city': 'Pune', 'quantity': 2, 'unit_price_inr': 379, 'status': 'Returned', 'courier': 'India Post'}
```

**D4 ★** Print the list of keys. Then loop over `.items()` and print each pair as `key: value`.
```
['order_id', 'city', 'quantity', 'unit_price_inr', 'status', 'courier']
order_id: 1001
city: Pune
quantity: 2
unit_price_inr: 379
status: Returned
courier: India Post
```

**D5 ○** Remove `"courier"` with `.pop()`. Print the removed value, then the number of keys left.
```
India Post
5
```

**D6 ★** Build a **lookup dict** `orders_by_id` from the `orders` list using a loop: the key is the order_id and the value is the whole order. Print its keys, then the status and city of order 1042.
```
[1001, 1002, 1003, 1042]
Delayed
Hyderabad
```
> 💡 This is the seed of your Week 2 agent tool: *"Where is order 1042?"*

**D7 ★** The copy trap. Start fresh with `order = {"order_id": 1001, "city": "Pune", "status": "Delivered"}`. Then:
1. Set `a = order` and `b = order.copy()`.
2. Set `a["city"] = "Mumbai"`.
3. Print `order["city"]` and `b["city"]`.

```
Mumbai
Pune
```
Write a comment explaining **why** `order` changed but `b` didn't.

*Be ready to answer:* why is looking up a key in a dict fast, even with a million keys?

---

## 3 · Loops and if (about 15 min)

**Know this (R bridge):** `for o in orders:` works like `for (o in orders)` in R, but Python uses a **colon and indentation** instead of `{ }`. Docs: [Python tutorial: control flow](https://docs.python.org/3/tutorial/controlflow.html)

**P1 ★** Loop over `orders` and print each order_id.
```
1001
1002
1003
1042
```

**P2 ★** Print one line per order using an f-string.
```
Order 1001 - Delivered - Pune
Order 1002 - Delivered - Bengaluru
Order 1003 - Delivered - Delhi
Order 1042 - Delayed - Hyderabad
```

**P3 ★** Number the orders starting from 1, using `enumerate`.
```
1. Order 1001
2. Order 1002
3. Order 1003
4. Order 1042
```

**P4 ★** Use `if/else`: print `OK` for Delivered orders and `ALERT` with the status for every other order.
```
1001: OK
1002: OK
1003: OK
1042: ALERT - Delayed
```

**P5 ○** Use `if/elif/else` to label each order by quantity: 1 is `single`, 2 to 3 is `small`, 4 or more is `bulk`.
```
1001: small
1002: single
1003: bulk
1042: single
```

**P6 ★** In one loop, add up the total units across all orders and count the Apparel orders.
```
8
2
```

**P7 ○** In **one line** (a list comprehension), make a list of the cities of Delivered orders.
```
['Pune', 'Bengaluru', 'Delhi']
```

**P8 ○** Find the **first** order that isn't Delivered, print it, and stop the loop with `break`.
```
First problem order: 1042
```

*Be ready to answer:* what does `enumerate` give you that a plain `for` loop doesn't?

---

## 4 · Functions: `line_total()` (about 15 min)

**Know this (R bridge):** `def name(arg: type) -> return_type:` is like `name <- function(arg)` in R. Python doesn't enforce **type hints**, but editors, tests and teammates rely on them. Docs: [Python tutorial: defining functions](https://docs.python.org/3/tutorial/controlflow.html#defining-functions)

**F1 ★** Write `line_total(quantity: int, unit_price: float) -> float`, which returns quantity × unit price. Test it with 2 × 379, then 0 × 379.
```
758
0
```

**F2 ★** Use it in a loop over `orders` to print each order's total, then the grand total.
```
1001: 758
1002: 2229
1003: 11516
1042: 2309
Grand total: 16812
```

**F3 ○** Add a **default argument** `discount_pct: float = 0.0` and round the result to 2 decimals. Test it with 2 × 379 at 10% off, then 4 × 2879 at 5% off.
```
682.2
10940.2
```
> After this change, F1 and F2 print with `.0`, such as `758.0`. That's expected.

**F4 ★** Add **input validation**: a negative quantity raises `ValueError("quantity must be 0 or more")`, and a unit price of 0 or less raises `ValueError("unit_price must be more than 0")`. Test `line_total(-1, 100)` and `line_total(1, 0)` inside `try/except` and print each message.
```
Error: quantity must be 0 or more
Error: unit_price must be more than 0
```

**F5 ○** Add a one-line docstring, then `print(line_total.__doc__)`. Your own sentence is printed.

**F6 ○** Write `total_with_gst(quantity: int, unit_price: float, gst_rate: float = 0.18) -> float`. It must **call `line_total`**, not repeat its maths, and round to 2 decimals. Test it with 1 × 2229, then 4 × 2879 at 12%.
```
2630.22
12897.92
```

*Be ready to answer:* why use type hints if Python doesn't enforce them?

---

## 5 · Counting: `count_by_status()` (about 12 min)

**Know this (R bridge):** this is `table(df$status)` or dplyr `count(status)`, built by hand with a dict. Doing it once by hand shows you what pandas does for you.

**C1 ★** Write `count_by_status(orders: list[dict]) -> dict[str, int]`, which counts how many orders have each status.
```
{'Delivered': 3, 'Delayed': 1}
```

**C2 ★** Rewrite it the other way. If you used `if status in counts: ... else: ...`, now use `counts.get(status, 0) + 1`, or the reverse. The output should be the same as C1. Keep the version you find clearer, and write why in a comment.

**C3 ★** Make it general: `count_by(orders: list[dict], key: str) -> dict[str, int]`. Test it with `"category"`, then `"city"`.
```
{'Beauty': 1, 'Apparel': 2, 'Home & Kitchen': 1}
{'Pune': 1, 'Bengaluru': 1, 'Delhi': 1, 'Hyderabad': 1}
```

**C4 ○** Write `revenue_by_status(orders: list[dict]) -> dict[str, float]`. It **reuses `line_total()`** and adds up revenue for each status.
```
{'Delivered': 14503.0, 'Delayed': 2309.0}
```

**C5 ○** Print the category counts sorted from **highest count first**, using `sorted(..., key=..., reverse=True)`.
```
Apparel 2
Beauty 1
Home & Kitchen 1
```

**C6 ○** Edge case: what does `count_by_status([])` return? Predict it first, then run it.
```
{}
```

*Be ready to answer:* how could you count without writing a loop? (Look up `collections.Counter`.)

---

## Sections 6–9: `day02/inspect_orders.py` with `data/orders.csv`

Start the file with `import pandas as pd`. Run it from the repo root: `python day02/inspect_orders.py`.
Docs: [pandas in 10 minutes](https://pandas.pydata.org/docs/user_guide/10min.html) · [pandas for R users](https://pandas.pydata.org/docs/getting_started/comparison/comparison_with_r.html)

## 6 · Load (about 10 min)

**PL1 ★** Read the CSV into `df` and print `type(df)`.
```
<class 'pandas.DataFrame'>
```
(pandas 2 prints `<class 'pandas.core.frame.DataFrame'>`. Both are fine.)

**PL2 ★** Print `df.head()`, then `df.head(3)`. Then print the **order_ids** of the last 2 rows as a Python list.
✔ The first 3 rows are 1001 Pune, 1002 Bengaluru and 1003 Delhi, all Delivered. The last 2 IDs are `[1049, 1050]`.

**PL3 ★** Print the column names as a Python list.
```
['order_id', 'order_date', 'customer_id', 'city', 'category', 'quantity', 'unit_price_inr', 'status', 'courier', 'promised_date', 'delivered_date']
```

**PL4 ★** Print the first 3 cities as a list. Then print the first 3 rows of **only** `order_id` and `status`. Note the double brackets.
```
['Pune', 'Bengaluru', 'Delhi']
   order_id     status
0      1001  Delivered
1      1002  Delivered
2      1003  Delivered
```

**PL5 ○** Read the file again, loading **only** `order_id`, `city` and `status` (look up `usecols`). Print the shape.
```
(50, 3)
```

**PL6 ★** Show the one row for order 1042, with only `order_id`, `city`, `status` and `courier`.
```
    order_id       city   status    courier
41      1042  Hyderabad  Delayed  Blue Dart
```

**PL7 ○** Try reading `"data/ordrs.csv"` inside `try/except` and print the **name** of the error type.
```
FileNotFoundError
```

## 7 · Shape (about 6 min)

**Know this:** `df.shape` is R's `dim(df)`, and `len(df)` is `nrow(df)`.

**S1 ★** Print `df.shape`.
```
(50, 11)
```

**S2 ★** Unpack the shape into `rows, cols`, then print a sentence.
```
50 rows, 11 columns
```

**S3 ★** Print the number of rows with `len()`, then the number of columns.
```
50
11
```

**S4 ★** Print the shape of only the Delivered orders, then only the Delayed orders.
```
(30, 11)
(6, 11)
```

**S5 ○** Print the shape after keeping only the `city` and `status` columns.
```
(50, 2)
```

## 8 · Types (about 10 min)

**Know this:** `df.dtypes` and `df.info()` are R's `str(df)`. Text columns show as `object` in pandas 2 and `str` in pandas 3.

**T1 ★** Print `df.dtypes`.
✔ Exactly 3 columns are whole numbers (`int64`): `order_id`, `quantity`, `unit_price_inr`. The other 8 are text.
❓ In a comment, write **which 3 text columns are really dates**.

**T2 ★** Run `df.info()` and read the **Non-Null Count** column. How many orders have a delivered_date?
```
34
```

**T3 ○** Print the Python type of one quantity value and one order_date value, using `df.loc[0, "quantity"]` and `df.loc[0, "order_date"]`.
```
<class 'numpy.int64'>
<class 'str'>
```

**T4 ★** On a **copy** of `df`, convert the 3 date columns with `pd.to_datetime()`, then print their dtypes.
✔ All 3 show `datetime64[...]`: `[us]` in pandas 3, `[ns]` in pandas 2.

**T5 ○** Using the converted copy, work out the days between `order_date` and `promised_date` for every order (look up `.dt.days`). Print the minimum and the maximum.
```
3 6
```
> 💡 Week 2's delay calculator needs exactly this date arithmetic.

**T6 ○** Run `.describe()` on `quantity` and `unit_price_inr`.
✔ The mean quantity is 2.1 and the most expensive unit is ₹22,559. ❓ The mean price (₹2,306) is far above the median (₹1,004). Why? Answer in a comment.

## 9 · Missing values (about 12 min)

**Know this:** `df.isna().sum()` is R's `colSums(is.na(df))`. Not every blank is an error: a blank can **mean** something. Docs: [pandas: missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)

**M1 ★** Print the missing-value count for every column.
✔ `city 1`, `courier 1`, `delivered_date 16`, and every other column 0.

**M2 ★** Print **only** the columns that have missing values.
```
city               1
courier            1
delivered_date    16
```

**M3 ○** Print the **percentage** missing per column, rounded to 1 decimal, only where it's above 0.
```
city               2.0
courier            2.0
delivered_date    32.0
```

**M4 ★** Print the order_id(s) with a missing city, then the order_id(s) with a missing courier, each as a list.
```
[1013]
[1034]
```

**M5 ★** For the rows where `delivered_date` is missing, count the orders per status. Then count how many **Delivered** orders have no delivered_date.
```
In Transit    6
Delayed       6
Cancelled     4
0
```
❓ Write a comment: **are the 16 blank delivered_dates errors?** And which 2 blanks are real data problems?

**M6 ○** On a copy, fill the missing city with `"Unknown"` and the missing courier with `"Unassigned"`. Check that both now have 0 missing, then print the city of order 1013.
```
[0, 0]
Unknown
```
Leave `delivered_date` alone. Its blanks carry meaning.

**M7 ★** The dropna trap: print `len(df.dropna())`.
```
33
```
❓ What percentage of the data would `dropna()` throw away? Why would that be a bad decision for this seller?

*Be ready to answer:* when should you fill missing values, and when should you leave them alone?

---

## Your scorecard

Tick each drill as you finish it. ★ = 39 core drills, ○ = 19 extra drills.

| Section | ★ core | ○ extra | Done |
| --- | --- | --- | --- |
| 1 Lists | L1–L5 (5) | L6 | |
| 2 Dicts | D1–D4, D6, D7 (6) | D5 | |
| 3 Loops | P1–P4, P6 (5) | P5, P7, P8 | |
| 4 `line_total()` | F1, F2, F4 (3) | F3, F5, F6 | |
| 5 `count_by_status()` | C1–C3 (3) | C4–C6 | |
| 6 Load | PL1–PL4, PL6 (5) | PL5, PL7 | |
| 7 Shape | S1–S4 (4) | S5 | |
| 8 Types | T1, T2, T4 (3) | T3, T5, T6 | |
| 9 Missing | M1, M2, M4, M5, M7 (5) | M3, M6 | |

Then go to **Part C** in `EXERCISES.md` (the summary function). That's today's win condition.
