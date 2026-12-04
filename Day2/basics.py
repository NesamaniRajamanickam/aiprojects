order_ids = [1001, 1002, 1003, 1004, 1005]
prices = [379, 2229, 2879, 2309]

orders = [
    {"order_id": 1001, "city": "Pune", "category": "Beauty", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"},
    {"order_id": 1002, "city": "Bengaluru", "category": "Apparel", "quantity": 1, "unit_price_inr": 2229, "status": "Delivered"},
    {"order_id": 1003, "city": "Delhi", "category": "Home & Kitchen", "quantity": 4, "unit_price_inr": 2879, "status": "Delivered"},
    {"order_id": 1042, "city": "Hyderabad", "category": "Apparel", "quantity": 1, "unit_price_inr": 2309, "status": "Delayed"},
]
#print(order_ids)
#########################################
"""
1 · Lists (about 12 min)

Know this (R bridge): Python counts from 0, not 1, so x[0] is the first item and x[-1] is the last. In a slice x[a:b], the end b is not included. Docs: Python tutorial: lists

L1 ★ Using order_ids, print how many IDs there are, the first ID and the last ID.
"""

print(len(order_ids))
print(order_ids[0])
print(order_ids[-1])
############################################
#Start of next exercise
"""
L2 ★ Print the first 3 IDs, the last 2 IDs, and every second ID (start, stop, step)."""
print(order_ids[0:3])
print(order_ids[-2:])
print(order_ids[::2])

##########################################
#start of next exercise
"""
L3 ★ L3 ★ Work on a copy: ids = order_ids.copy(). 
Add 1006 at the end, 
insert 1000 at the start, 
remove 1003, then print ids."""

# Create a copy of the original list
ids = order_ids.copy()

# Add 1006 at the end
ids.append(1006)

# Insert 1000 at the beginning (index 0)
ids.insert(0, 1000)

# Remove 1003 from the list
ids.remove(1003)

# Print the updated list
print(ids)
####################################
#start of next exercise


"""L4 ★ Is 1042 in order_ids? Is 1002?"""
print(1042 in order_ids)
print(1002 in order_ids)
#################################
################################
"""Using prices, print: the prices sorted highest first, 
the maximum, the minimum, 
the sum, and the average rounded to 2 decimals."""
# Sort prices from highest to lowest
print("Sorted (highest first):", sorted(prices, reverse=True))

# Find maximum price
print("Maximum:", max(prices))

# Find minimum price
print("Minimum:", min(prices))

# Calculate total
print("Sum:", sum(prices))

# Calculate average and round to 2 decimal places
print("Average:", round(sum(prices) / len(prices), 2))

#########################################
# 2. Dictionaries
#########################################
order = {"order_id": 1001, "city": "Pune", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"}
#D1 ★ Print the city and quantity
print(order["city"])
print(order["quantity"])
#####################################
"""
D2 ★ Read the key "courier", which doesn't exist, in three ways:

1.with .get()
2.with .get() and a default of "unknown"
3.with square brackets inside try/except KeyError, printing the error"""

#1.with .get()
print(order.get("courier"))

#2.with .get() and a default of "unknown"
print(order.get("courier", "unknown"))

#3.with square brackets inside try/except KeyError, printing the error
try:
    print(order["courier"])

except KeyError as e:
    print("Error:", e)

############################################
#start of next exercise
"""D3 ★ Update the existing status to "Returned" and add a new key-value pair "courier": "India Post"."""
# Update the existing status
order["status"] = "Returned"

# Add a new key-value pair
order["courier"] = "India Post"

# Print the updated dictionary
print(order)

#######################################
#start of next exercise
#D4 ★ Print dictionary keys and loop through .items()
# 1. Print the list of keys
print(list(order.keys()))

# 2. Loop through dictionary items
for key, value in order.items():
    print(f"{key}: {value}")

############################################
#start of next exercise
#D5 ○ Remove "courier" using .pop()
order = {
    "order_id": 1001,
    "city": "Pune",
    "quantity": 2,
    "unit_price_inr": 379,
    "status": "Returned",
    "courier": "India Post"
}

# Remove courier and store its value
removed_value = order.pop("courier")

# Print the removed value
print("Removed value:", removed_value)

# Print the number of remaining keys
print("Number of keys left:", len(order))

###########################################
#start of next exercise
#D6 ★ Build a lookup dict orders_by_id from the orders list using a loop: the key is the order_id and the value is the whole order. Print its keys, then the status and city of order 1042.
orders = [
    {"order_id": 1001, "city": "Pune", "category": "Beauty", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"},
    {"order_id": 1002, "city": "Bengaluru", "category": "Apparel", "quantity": 1, "unit_price_inr": 2229, "status": "Delivered"},
    {"order_id": 1003, "city": "Delhi", "category": "Home & Kitchen", "quantity": 4, "unit_price_inr": 2879, "status": "Delivered"},
    {"order_id": 1042, "city": "Hyderabad", "category": "Apparel", "quantity": 1, "unit_price_inr": 2309, "status": "Delayed"},
]

# Create an empty dictionary
orders_by_id = {}

# Loop through each order
for order in orders:

    # Use order_id as the key and the whole order as the value
    orders_by_id[order["order_id"]] = order

# Print all keys
print("Order IDs:", list(orders_by_id.keys()))

# Get the status of order 1042
print("Status:", orders_by_id[1042]["status"])

# Get the city of order 1042
print("City:", orders_by_id[1042]["city"])

###############################################
#start of next exercise
"""D7 ★ The copy trap. Start fresh with order = {"order_id": 1001, "city": "Pune", "status": "Delivered"}. Then:

1.Set a = order and b = order.copy().
2.Set a["city"] = "Mumbai".
3.Print order["city"] and b["city"].
"""
# Start with a dictionary
order = {"order_id": 1001, "city": "Pune", "status": "Delivered"}

# Assign the same dictionary to a
a = order

# Create a separate copy of the dictionary
b = order.copy()

# Change the city using a
a["city"] = "Mumbai"

# Print the city from both dictionaries
print(order["city"])
print(b["city"])
###############################

##########################
#3.Loops and if
##########################
#P1 ★ Loop over orders and print each order_id.

orders = [
    {"order_id": 1001, "city": "Pune", "category": "Beauty", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"},
    {"order_id": 1002, "city": "Bengaluru", "category": "Apparel", "quantity": 1, "unit_price_inr": 2229, "status": "Delivered"},
    {"order_id": 1003, "city": "Delhi", "category": "Home & Kitchen", "quantity": 4, "unit_price_inr": 2879, "status": "Delivered"},
    {"order_id": 1042, "city": "Hyderabad", "category": "Apparel", "quantity": 1, "unit_price_inr": 2309, "status": "Delayed"},
]

# Loop through each order
for order in orders:

    # Print the order ID
    print(order["order_id"])
###################################
# P2 ★ Print one line per order using an f-string
# Loop through each order
for order in orders:

    # Print order details using an f-string
    print(f"Order ID: {order['order_id']}, City: {order['city']}, Status: {order['status']}")
###################################
#P3 ★ Number the orders starting from 1, using enumerate.
# Loop through orders with numbering starting from 1
for number, order in enumerate(orders, start=1):

    # Print the number and order ID
    print(f"{number}. Order ID: {order['order_id']}")

##########################################
#P4 ★ Use if/else: print OK for Delivered orders and ALERT with the status for every other order.
# Loop through each order
for order in orders:

    # Check whether the order is Delivered
    if order["status"] == "Delivered":

        # Print OK for Delivered orders
        print(f"Order {order['order_id']}: OK")

    else:

        # Print ALERT and the actual status
        print(f"Order {order['order_id']}: ALERT - {order['status']}")

##################################################
# Start of next exercise
#P5 ○ Use if/elif/else to classify orders by quantity
#Requirements:
#- Quantity = 1 → single
#- Quantity = 2 or 3 → small
#- Quantity = 4 or more → bulk

for order in orders:
    quantity = order["quantity"]

    if quantity == 1:
        print(f"Order {order['order_id']}: single")
    elif quantity in [2, 3]:
        print(f"Order {order['order_id']}: small")
    else:
        print(f"Order {order['order_id']}: bulk")

###################################################

#Start of next exercise
#P6 ★ Calculate total units and count Apparel orders
# Initialize total units to 0
total_units = 0

# Initialize Apparel order count to 0
apparel_count = 0

# Loop through all orders
for order in orders:

    # Add the quantity of each order
    total_units += order["quantity"]

    # Check whether the category is Apparel
    if order["category"] == "Apparel":
        apparel_count += 1

# Print the results
print("Total units:", total_units)
print("Apparel orders:", apparel_count)
##########################################
#start of next exercise
#P7 ○ In one line (a list comprehension), make a list of the cities of Delivered orders.
delivered_cities = [order["city"] for order in orders if order["status"] == "Delivered"]

print(delivered_cities)
#########################################
#Start of next exercise
#P8 ○ Find the first order that isn't Delivered using break
# Loop through each order
for order in orders:

    # Check whether the status is not Delivered
    if order["status"] != "Delivered":

        # Print the first order that isn't Delivered
        print(order)

        # Stop the loop
        break

#################################################
# 4. Functions
#############################################

#start of next exercise
#F1 ★ Write line_total(quantity: int, unit_price: float) -> float, 
# which returns quantity × unit price. 
# Test it with 2 × 379, then 0 × 379.
def line_total(quantity: int, unit_price: float) -> float:
    return quantity * unit_price

print(line_total(2, 379))
print(line_total(0, 379))
#######################################
# F2 ★ Use it in a loop over orders to print each order's total, then the grand total.
# Function to calculate order total
def line_total(quantity: int, unit_price: float) -> float:
    return quantity * unit_price

# Initialize grand total
grand_total = 0

# Loop through each order
for order in orders:

    # Calculate the current order total
    total = line_total(order["quantity"], order["unit_price_inr"])

    # Print order ID and its total
    print(f"Order {order['order_id']}: ₹{total}")

    # Add current order total to grand total
    grand_total += total

# Print the grand total
print(f"Grand Total: ₹{grand_total}")
#####################################
#Start of next exercise
#F3 ○ Add a default argument discount_pct: float = 0.0 and round the result to 2 decimals. 
#Test it with 2 × 379 at 10% off, then 4 × 2879 at 5% off.
# Define the function with a default discount of 0%
def line_total(
    quantity: int,
    unit_price: float,
    discount_pct: float = 0.0
) -> float:

    # Calculate the original total
    total = quantity * unit_price

    # Calculate the discount amount
    discount = total * (discount_pct / 100)

    # Subtract discount from original total
    final_total = total - discount

    # Round the final result to 2 decimal places
    return round(final_total, 2)


# Test 1: 2 items × ₹379 with 10% discount
print(line_total(2, 379, 10))

# Test 2: 4 items × ₹2879 with 5% discount
print(line_total(4, 2879, 5))
##################################################
# F4 ★ Add input validation: a negative quantity raises ValueError("quantity must be 0 or more"), 
# and a unit price of 0 or less raises ValueError("unit_price must be more than 0"). 
# Test line_total(-1, 100) and line_total(1, 0) inside try/except and print each message.
def line_total(quantity: int, unit_price: float) -> float:
    if quantity < 0:
        raise ValueError("quantity must be 0 or more")
    if unit_price <= 0:
        raise ValueError("unit_price must be more than 0")
    return quantity * unit_price


try:
    line_total(-1, 100)
except ValueError as err:
    print(err)

try:
    line_total(1, 0)
except ValueError as err:
    print(err)

#############################################
#F5 ○ Add a one-line docstring, then print(line_total.__doc__). Your own sentence is printed.
def line_total(quantity: int, unit_price: float) -> float:
    """Calculate the total price for a given quantity and unit price."""
    if quantity < 0:
        raise ValueError("quantity must be 0 or more")
    if unit_price <= 0:
        raise ValueError("unit_price must be more than 0")
    return quantity * unit_price


print(line_total.__doc__)
##########################################################
#F6 ○ Write total_with_gst(quantity: int, unit_price: float, gst_rate: float = 0.18) -> float. 
# It must call line_total, not repeat its maths, and round to 2 decimals. 
# Test it with 1 × 2229, then 4 × 2879 at 12%.
def line_total(quantity: int, unit_price: float) -> float:
    """Calculate the total price for a given quantity and unit price."""
    if quantity < 0:
        raise ValueError("quantity must be 0 or more")
    if unit_price <= 0:
        raise ValueError("unit_price must be more than 0")
    return quantity * unit_price


def total_with_gst(quantity: int, unit_price: float, gst_rate: float = 0.18) -> float:
    """Calculate the total price including GST, rounded to 2 decimal places."""
    subtotal = line_total(quantity, unit_price)
    return round(subtotal * (1 + gst_rate), 2)


print(total_with_gst(1, 2229))
print(total_with_gst(4, 2879, 0.12))

###########################################
# Counting
#C1 ★ Write count_by_status(orders: list[dict]) -> dict[str, int], which counts how many orders have each status.

orders = [
    {"order_id": 1001, "city": "Pune", "category": "Beauty", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"},
    {"order_id": 1002, "city": "Bengaluru", "category": "Apparel", "quantity": 1, "unit_price_inr": 2229, "status": "Delivered"},
    {"order_id": 1003, "city": "Delhi", "category": "Home & Kitchen", "quantity": 4, "unit_price_inr": 2879, "status": "Delivered"},
    {"order_id": 1042, "city": "Hyderabad", "category": "Apparel", "quantity": 1, "unit_price_inr": 2309, "status": "Delayed"},
]


def count_by_status(orders: list[dict]) -> dict[str, int]:
    """Count how many orders have each status."""
    counts: dict[str, int] = {}
    for order in orders:
        status = order["status"]
        counts[status] = counts.get(status, 0) + 1
    return counts


print(count_by_status(orders))
###########################################
#start of next exercise
#C2 ★ Rewrite it the other way. If you used if status in counts: ... else: ..., now use counts.get(status, 0) + 1, 
# or the reverse. The output should be the same as C1. 
# Keep the version you find clearer, and write why in a comment.
orders = [
    {"order_id": 1001, "city": "Pune", "category": "Beauty", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"},
    {"order_id": 1002, "city": "Bengaluru", "category": "Apparel", "quantity": 1, "unit_price_inr": 2229, "status": "Delivered"},
    {"order_id": 1003, "city": "Delhi", "category": "Home & Kitchen", "quantity": 4, "unit_price_inr": 2879, "status": "Delivered"},
    {"order_id": 1042, "city": "Hyderabad", "category": "Apparel", "quantity": 1, "unit_price_inr": 2309, "status": "Delayed"},
]


# Rewritten version using if/else (since C1 used .get())
def count_by_status_if_else(orders: list[dict]) -> dict[str, int]:
    """Count how many orders have each status."""
    counts: dict[str, int] = {}
    for order in orders:
        status = order["status"]
        if status in counts:
            counts[status] += 1
        else:
            counts[status] = 1
    return counts


# Kept version: counts.get(status, 0) + 1 is clearer because it expresses the
# increment in a single idiomatic line without branching logic.
def count_by_status(orders: list[dict]) -> dict[str, int]:
    """Count how many orders have each status."""
    counts: dict[str, int] = {}
    for order in orders:
        status = order["status"]
        counts[status] = counts.get(status, 0) + 1
    return counts


print(count_by_status_if_else(orders))
print(count_by_status(orders))
#######################################################
# start of next exercise
#C3 ★ Make it general: count_by(orders: list[dict], key: str) -> dict[str, int]. 
# Test it with "category", then "city".
orders = [
    {"order_id": 1001, "city": "Pune", "category": "Beauty", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"},
    {"order_id": 1002, "city": "Bengaluru", "category": "Apparel", "quantity": 1, "unit_price_inr": 2229, "status": "Delivered"},
    {"order_id": 1003, "city": "Delhi", "category": "Home & Kitchen", "quantity": 4, "unit_price_inr": 2879, "status": "Delivered"},
    {"order_id": 1042, "city": "Hyderabad", "category": "Apparel", "quantity": 1, "unit_price_inr": 2309, "status": "Delayed"},
]


def count_by(orders: list[dict], key: str) -> dict[str, int]:
    """Count how many orders share each value for the given key."""
    counts: dict[str, int] = {}
    for order in orders:
        value = order[key]
        counts[value] = counts.get(value, 0) + 1
    return counts


print(count_by(orders, "category"))
print(count_by(orders, "city"))
###################################################
#C4 ○ Write revenue_by_status(orders: list[dict]) -> dict[str, float]. 
# It reuses line_total() and adds up revenue for each status.
orders = [
    {"order_id": 1001, "city": "Pune", "category": "Beauty", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"},
    {"order_id": 1002, "city": "Bengaluru", "category": "Apparel", "quantity": 1, "unit_price_inr": 2229, "status": "Delivered"},
    {"order_id": 1003, "city": "Delhi", "category": "Home & Kitchen", "quantity": 4, "unit_price_inr": 2879, "status": "Delivered"},
    {"order_id": 1042, "city": "Hyderabad", "category": "Apparel", "quantity": 1, "unit_price_inr": 2309, "status": "Delayed"},
]


def line_total(quantity: int, unit_price: float) -> float:
    """Calculate the total price for a given quantity and unit price."""
    if quantity < 0:
        raise ValueError("quantity must be 0 or more")
    if unit_price <= 0:
        raise ValueError("unit_price must be more than 0")
    return quantity * unit_price


def revenue_by_status(orders: list[dict]) -> dict[str, float]:
    """Sum the total revenue for each order status."""
    revenue: dict[str, float] = {}
    for order in orders:
        status = order["status"]
        total = line_total(order["quantity"], order["unit_price_inr"])
        revenue[status] = revenue.get(status, 0.0) + total
    return revenue


print(revenue_by_status(orders))
#############################################
#start of next exercise
#C5 ○ Print the category counts sorted from highest count first, using sorted(..., key=..., reverse=True).
orders = [
    {"order_id": 1001, "city": "Pune", "category": "Beauty", "quantity": 2, "unit_price_inr": 379, "status": "Delivered"},
    {"order_id": 1002, "city": "Bengaluru", "category": "Apparel", "quantity": 1, "unit_price_inr": 2229, "status": "Delivered"},
    {"order_id": 1003, "city": "Delhi", "category": "Home & Kitchen", "quantity": 4, "unit_price_inr": 2879, "status": "Delivered"},
    {"order_id": 1042, "city": "Hyderabad", "category": "Apparel", "quantity": 1, "unit_price_inr": 2309, "status": "Delayed"},
]


def count_by(orders: list[dict], key: str) -> dict[str, int]:
    """Count how many orders share each value for the given key."""
    counts: dict[str, int] = {}
    for order in orders:
        value = order[key]
        counts[value] = counts.get(value, 0) + 1
    return counts


category_counts = count_by(orders, "category")
sorted_categories = sorted(category_counts.items(), key=lambda item: item[1], reverse=True)

for category, count in sorted_categories:
    print(f"{category}: {count}")
#######################################################
#Start of next exercise
#C6 ○ Edge case: what does count_by_status([]) return? Predict it first, then run it.
def count_by_status(orders: list[dict]) -> dict[str, int]:
    """Count how many orders have each status."""
    counts: dict[str, int] = {}
    for order in orders:
        status = order["status"]
        counts[status] = counts.get(status, 0) + 1
    return counts


print(count_by_status([]))
########################################