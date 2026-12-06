# Create a function named calculate_bill().

# Requirements:
# --------------

# - Parameters: price, quantity, discount.
# - Default quantity should be 1.
# - Default discount should be 0.
# - Calculate the total after discount.
# - Return the final amount.


# Test these calls:
# ------------------

# calculate_bill(500)
# calculate_bill(500, 2)
# calculate_bill(500, 2, 10)
# calculate_bill(price=1000, quantity=3, discount=20)

# Expected results:
# ------------------

# 500
# 1000
# 900
# 2400

def calculate_bill(price,quantity = 1,discount = 0):
  amount = price * quantity
  final_amount = amount - (discount/100*amount) 
  # final_amount = amount - (1 - discount/100)
  return final_amount

print(calculate_bill(500)) # required parameter
print(calculate_bill(500, 2)) #default arguments 
print(calculate_bill(500, 2, 10)) #positional arguments
print(calculate_bill(price=1000, quantity=3, discount=20)) #keyword arguments

