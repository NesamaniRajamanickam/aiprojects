import pandas as pd
from requests import head
df = pd.read_csv(r"C:\Users\nesam\OneDrive\Documents\aiprojects\orders.csv")
#print(df.head(5))
print (type(df))

###################################
#Start of new exercise
#PL2 ★ Print df.head(), then df.head(3). 
# Then print the order_ids of the last 2 rows as a Python list.
#print(df.head(3))
print(df.tail(2)['order_id'].tolist())
######################################
#start of new exercise
#PL3 ★ Print the column names as a Python list.
# Print all column names as a Python list
print(df.columns.tolist())
#####################################
#start of new exercise
#PL4 ★ Print the first 3 cities as a list. 

print(df["city"].head(3).tolist())
# Then print the first 3 rows of only order_id and status. Note the double brackets.
print(df[["order_id", "status"]].head(3))
######################################
#start of new exercise
#PL5 ○ Read the file again, loading only order_id, city and status (look up usecols). Print the shape.
import pandas as pd

# Read only the required columns
df1 = pd.read_csv(
    r"C:\Users\nesam\OneDrive\Documents\aiprojects\orders.csv",
    usecols=["order_id", "city", "status"]
)

# Print the shape
print(df.shape)
#############################################
#start of new exercise
#PL6 ★ Display order 1042 with selected columns
#Use loc to filter the row based on order_id and select only the required columns.
# Select order 1042 and display only 4 columns
print(df.columns.tolist())
print(df.loc[df["order_id"] == 1042,
             ["order_id", "city", "status", "courier"]])
###########################################################

# 7. Shape

#############################################################
#S1 ★ Print df.shape.
print(df.shape)
#########################################################
#start of new exercise
# Unpack DataFrame shape into two variables
rows, cols = df.shape

# Print a sentence
print(f"The DataFrame has {rows} rows and {cols} columns.")
#######################################################
#start of new exercise
#S3 ★ Print the number of rows with len(), then the number of columns.
print(len(df))
print(len(df.columns))
#########################################################
#start of new exercise
#S4 ★ Print the shape of only the Delivered orders, then only the Delayed orders.
# Print the shape of Delivered orders
print(df[df["status"] == "Delivered"].shape)

# Print the shape of Delayed orders
print(df[df["status"] == "Delayed"].shape)
#############################################################
#8 · Types
#############################################################
#T1 ★ Print df.dtypes. ✔ Exactly 3 columns are whole numbers (int64): order_id, quantity, unit_price_inr. 
# The other 8 are text. 
# ❓ In a comment, write which 3 text columns are really dates.
# Print the data types of all columns
print(df.dtypes)
#comments
"""
order_date – Date when the order was placed.
promised_date – Expected delivery date.
delivered_date – Actual delivery date."""
############################################
#T2 ★ Run df.info() and read the Non-Null Count column. 
# How many orders have a delivered_date?
# Display DataFrame information
df.info()
print(df["delivered_date"].count()) #34
#############################################
#T4 ★ On a copy of df, convert the 3 date columns with pd.to_datetime(), then print their dtypes. 
# ✔ All 3 show datetime64[...]: [us] in pandas 3, [ns] in pandas 2.
# Create a copy of the original DataFrame
df_copy = df.copy()

# Convert order_date into datetime
df_copy["order_date"] = pd.to_datetime(df_copy["order_date"])

# Convert promised_date into datetime
df_copy["promised_date"] = pd.to_datetime(df_copy["promised_date"])

# Convert delivered_date into datetime
df_copy["delivered_date"] = pd.to_datetime(df_copy["delivered_date"])

# Print the data types of the 3 date columns
print(df_copy[["order_date", "promised_date", "delivered_date"]].dtypes)
##########################################################################
# 9 · Missing values
#########################################################################
#M1 ★ Print the missing-value count for every column
# Count missing values in every column
print(df.isnull().sum())
#######################################################################
#Start of new exercise
#M2 ★ Print only the columns that have missing values.
# Get missing-value count for each column
missing_values = df.isnull().sum()

# Print only columns having missing values
print(missing_values[missing_values > 0])
##################################################
#M4 ★ Print the order_id(s) with a missing city, 
# then the order_id(s) with a missing courier, each as a list.
# Print order_id where city is missing
print(df.loc[df["city"].isnull(), "order_id"].tolist())

# Print order_id where courier is missing
print(df.loc[df["courier"].isnull(), "order_id"].tolist())
###########################################################
#M5 ★ For the rows where delivered_date is missing, count the orders per status. 
# Then count how many Delivered orders have no delivered_date.
# Select rows where delivered_date is missing
missing_delivery = df[df["delivered_date"].isnull()]

# Count orders for each status
print(missing_delivery["status"].value_counts())

# Count Delivered orders that have no delivered_date
print(
    missing_delivery[missing_delivery["status"] == "Delivered"].shape[0]
)

# The 16 blank delivered_dates are not errors because these orders
# are In Transit, Delayed or Cancelled, not Delivered.

# The 2 real data problems are:
# Missing city for order_id 1013
# Missing courier for order_id 1034
######################################################
#start of new exercise
#M7 ★ The dropna trap: print len(df.dropna()).

#❓ What percentage of the data would dropna() throw away? 
# Why would that be a bad decision for this seller?
# Drop all rows containing at least one missing value
print(len(df.dropna()))
"""
Your dataset has 50 rows. Even though only 18 missing values exist across the columns, dropna() removes entire rows containing missing values.

In this dataset:
- 1 row has missing city.
- 1 row has missing courier.
- 16 rows have missing delivered_date.
Therefore, 18 rows are removed, leaving 32 rows."""