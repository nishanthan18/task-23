from transformers import pipeline

extractor = pipeline("feature-extraction")

text = "Hugging Face is awesome"

result = extractor(text)

print(result)