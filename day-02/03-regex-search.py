import re

text = "The rain in Spain stays mainly in the plain."
pattern = r"in"

search = re.search(pattern, text)
if search:
    print("Pattern found:", search.group())
else:
    print("Pattern not found")