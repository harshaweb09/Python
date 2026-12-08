# Problem statement: Build a function that accepts any number of products and their prices as keyword arguments, then calculates the total order value.

def calculate_order_total(**items):
  total = 0
  
  for price in items.values():
    total += price
  return total

print(calculate_order_total(rice=60, milk=30))
print(calculate_order_total(rice=60, milk=30, bread=40))
print(calculate_order_total())
