from transformers import pipeline

summarizer = pipeline("summarization")

text = """
Artificial Intelligence helps machines learn from data and
perform tasks like humans. It is widely used in healthcare,
education, finance, and automation.
"""

result = summarizer(text, max_length=40, min_length=10)

print(result[0]["summary_text"])