
from kobra.tokenizer import KobraBPETokenizer

tokenizer = KobraBPETokenizer.load("tokenizer.json")

text = 'print("Hello World")'

tokens = tokenizer.encode(text)
decoded = tokenizer.decode(tokens)

print("ORYGINAŁ:", text)
print("TOKENY:", tokens)
print("DECODE:", decoded)

print("ZGODNOŚĆ:", text == decoded)
