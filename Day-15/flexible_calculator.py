#Practice of variable length positional arguments or arbitarty positional arguments

# Independent coding challenge: Flexible Calculator Using *args

# Requirements:
# ----------------

# 1. Accept any number of positional numeric arguments using *args.
# 2. Calculate their sum.
# 3. Calculate their average.
# 4. Return both results.
# 5. Handle the case where the user provides no numbers.

def calculate_total(*nums):
  total = 0
  length = len(nums)
  for num in nums:
    total += num
  if length == 0:
    average = 0
  else:
    average = total / length
  return((total,average))

print(calculate_total(10, 20))
print(calculate_total(10, 20, 30, 40))
print(calculate_total(5, 10, 15, 20, 25))
print(calculate_total())



