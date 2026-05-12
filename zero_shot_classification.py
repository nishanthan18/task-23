from transformers import pipeline

classifier = pipeline("zero-shot-classification")

text = "I love playing cricket"

labels = ["sports", "technology", "politics"]

result = classifier(text, candidate_labels=labels)

print(result)