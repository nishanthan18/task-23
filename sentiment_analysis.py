from transformers import pipeline

classifier = pipeline("sentiment-analysis")

texts = [
    "This is good product",
    "The product quality is bad",
    "The food was amazing",
    "I am disappointed with the output",
    "They gave a good explanation"
]

for text in texts:
    result = classifier(text)
    print(text, "->", result)