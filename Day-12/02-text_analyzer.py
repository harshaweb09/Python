#Python Coding Challenge — Text Analyzer
#---------------------------------------

def get_user_input():
  while True:
    text = input("\nEnter a sentence: ").strip()
    if not text:
      print("\nSentence cannot be empty")
      continue
    else:
      return text

text = get_user_input()
print(f"\nCleaned sentence: {text}")
print(f"Uppercase: {text.upper()}")
print(f"Lowercase: {text.lower()}")
print(f"Count of 'a': {text.count("a")}")
print(f"Starts with Python: {text.startswith("Python")}")
print(f"Replaced sentence: {text.replace("Java","python")}")
print(f"Words: {text.split()}")
print(f"Hyphen joined: {'-'.join(text.split())}\n")
