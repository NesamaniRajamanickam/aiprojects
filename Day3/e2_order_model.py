from pydantic import BaseModel, Field, ValidationError
from typing import Literal
#create class Order
class Order(BaseModel):
    order_id: int = Field(gt=0)
    customer: str = Field(min_length=2, max_length=50)
    amount: float = Field(gt=0)
    status: Literal["pending", "shipped", "delivered", "cancelled"]
order1 =Order(order_id=1041, customer="Anita", amount=1250, status="delivered")
print(order1.model_dump())

##############################################
#Testing your model with different cases


"""
# Case                 Prediction   Actual
# 1 amount = -50        error      ______
# 2 status = "lost"     error      ______
# 3 customer missing    error      ______
# 4 amount = "abc"      error      ______
# 5 order_id = 0        error      ______
# 6 amount = "250.50"   Ok         ______
# My score: __ / 6
"""
#Case 1: amount = -50
#order1 =Order(order_id=1041, customer="Anita", amount=-50, status="delivered")
#print(order1.model_dump())

#Case 2: status = "lost"
#order1 =Order(order_id=1041, customer="Anita", amount=1250, status="lost")
#print(order1.model_dump())

#Case 3: customer missing
#order1 =Order(order_id=1041, amount=1250, status="lost")
#print(order1.model_dump())

#Case 4: amount = "abc"
#order1 =Order(order_id=1041, customer="Anita", amount=1250, status="delivered")
#print(order1.model_dump())

#Case 5: order_id = 0
#order1 =Order(order_id=0, customer="Anita", amount=1250, status="delivered")
#print(order1.model_dump())

#Case 6: amount = "250.50"
#order1 =Order(order_id=1041, customer="Anita", amount=250.0, status="delivered")
#print(order1.model_dump())

#Final report after testing all cases:
# Case                 Prediction   Actual
# 1 amount = -50        error      error 
# 2 status = "lost"     error      error 
# 3 customer missing    error      error 
# 4 amount = "abc"      error      error 
# 5 order_id = 0        error      error 
# 6 amount = "250.50"   Ok         Ok
# My score: 6 / 6

############################################
# e3
###############################################
#Case 3: delete customer="Anita", completely, and put the status back to "delivered"
#Case3 = Order(order_id=1041, amount=1250, status="delivered")
#print(Case3.model_dump())

#Case 4: amount="abc"
#case4 =Order(order_id=1041, customer="Anita", amount="abc", status="delivered")
#print(case4.model_dump())

#Case 6: amount="250.50" with quotes
case6 =Order(order_id=1041, customer="Anita", amount="250.50", status="delivered")
print(case6.model_dump())

# Final report after testing all cases:
# Case                 Prediction   Actual
# 1 amount = -50        error       ERROR - Input should be greater than 0
# 2 status = "lost"     error       ERROR - Input should be 'pending', 'shipped', 'delivered' or 'cancelled'
# 3 customer missing    error       ERROR - Field required
# 4 amount = "abc"      error       ERROR - Input should be a valid number
# 5 order_id = 0        error       ERROR - Input should be greater than 0
# 6 amount = "250.50"   Ok          Ok     Pydantic can automatically convert a string to a float
# My score: 6 / 6