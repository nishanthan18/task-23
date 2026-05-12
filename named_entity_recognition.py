from transformers import pipeline

ner = pipeline("ner", grouped_entities=True)

text = "Elon Musk is the CEO of Tesla."

result = ner(text)

print(result)