import re

text = "The quick brown fox jumps over the lazy dog"
pattern = r"quick"

match = re.match(pattern, text)
if match:
    print("Match found:", match.group())
else:
    print("No match")