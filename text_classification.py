from transformers import pipeline

classifier = pipeline("text-classification")

texts = [
    "Machine learning is amazing",
    "I hate waiting"
]

for text in texts:
    result = classifier(text)

    print(text, "->", result)