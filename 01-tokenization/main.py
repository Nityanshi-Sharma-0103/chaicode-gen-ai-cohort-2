import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hello, I am Nityanshi Sharma"
tokens = enc.encode(text)

print("Tokens : ", tokens)