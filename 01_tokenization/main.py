import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hello ! I am Joy."
tokens = enc.encode(text)

print("Tokens", tokens)
# Tokens [13225, 1073, 357, 939, 38005, 13]

decoded = enc.decode([13225, 1073, 357, 939, 38005, 13])
print("Decoded", decoded)
# Decoded Hello ! I am Joy.