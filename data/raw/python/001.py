from collections import Counter
import re
def word_counts(text: str) -> Counter:
    return Counter(re.findall(r"\b[\w]+\b", text.casefold()))
print(word_counts("Tea tea toast"))
