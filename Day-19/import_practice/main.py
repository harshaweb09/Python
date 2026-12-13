import operations
from operations import subtract, multiply
import operations as ops
from operations import divide as div

if __name__ == "__main__":
  print("Entire Module Import")
  print(f"Addition : {operations.add(2,3)}")

  print("\nSpecific Functions Import")
  print(f"Subtraction : {subtract(2,3)}")
  print(f"Multiplication : {multiply(2,3)}")

  print("\nModule Alias Import")
  print(f"Addition : {ops.add(2,3)}")

  print("\nFunction Alias Import")
  print(f"Division : {div(2,3)}")
  print(f"Division : {div(2,0)}")
