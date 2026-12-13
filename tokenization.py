import tiktoken

encoder = tiktoken.encoding_for_model('gpt-4o')

text1 = "AI Predicts the output"
text2 = "भारत सरकार के राजपत्र में यह अधिसूचना हिन्दी"

print("Vocab Size", encoder.n_vocab)

tokens1 = encoder.encode(text1)
tokens2 = encoder.encode(text2)


print("Tokens in English", tokens1)
print("Tokens in Hindi", tokens2)

decoded1  = encoder.decode(tokens1)
decoded2  = encoder.decode(tokens2)

print(decoded1)
print(decoded2)