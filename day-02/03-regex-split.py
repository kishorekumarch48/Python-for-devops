import re

text = "apple,banana,cherry,date"
pattern = r","

split_result = re.split(pattern, text)
print("Split result:", split_result)