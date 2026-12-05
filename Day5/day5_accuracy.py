expected  = {"invoice_no": "INV-101", "customer": "Ravi Traders", "amount": 4500.0, "date": "2026-12-01"}
extracted = {"invoice_no": "INV-101", "customer": "Ravi Trader",  "amount": 4500.0, "date": "2026-12-01"}
for key in expected:
    print(key, expected[key], extracted[key])

correct = 0
for key in expected:
    if expected[key] == extracted.get(key):
        correct = correct + 1

print(correct)

def field_accuracy(expected: dict, extracted: dict) -> float:
    correct = 0                                   # 4 spaces: inside the function
    for key in expected:                          # 4 spaces: inside the function
        if expected[key] == extracted.get(key):   # 8 spaces: inside the loop
            correct = correct + 1                 # 12 spaces: inside the if
    return correct / len(expected)                # 4 spaces: after the loop ends

print(field_accuracy(expected, extracted))  
#######################################################
#start of new exercise
#Exercise 2: accuracy across 3 documents
pairs = [
    ({"invoice_no": "INV-101", "customer": "Ravi Traders", "amount": 4500.0},
     {"invoice_no": "INV-101", "customer": "Ravi Traders", "amount": 4500.0}),
    ({"invoice_no": "INV-102", "customer": "Meena Stores", "amount": 1200.0},
     {"invoice_no": "INV-102", "customer": "Meena Store",  "amount": 1200.0}),
    ({"invoice_no": "INV-103", "customer": "Kumar & Co",   "amount": 980.0},
     {"invoice_no": "INV-103", "customer": "Kumar & Co",   "amount": 890.0}),
]
for expected_doc, extracted_doc in pairs:
    print(expected_doc["invoice_no"])
# Step 3: count the matches in one document
def count_correct(expected: dict, extracted: dict) -> int:
    correct = 0
    for key in expected:
        if expected[key] == extracted.get(key):
            correct = correct + 1
    return correct

# Step 4: add up the totals
total_correct = 0
total_fields = 0

for expected_doc, extracted_doc in pairs:
    correct = count_correct(expected_doc, extracted_doc)
    total = len(expected_doc)
    total_correct = total_correct + correct
    total_fields = total_fields + total
    print(f"{expected_doc['invoice_no']}: {correct}/{total}")

overall = total_correct / total_fields
print(f"Overall: {total_correct}/{total_fields} = {overall:.1%}")