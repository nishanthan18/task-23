from transformers import pipeline

unmasker = pipeline("fill-mask")

text = "Hugging Face is creating a <mask>."

result = unmasker(text)

for item in result:
    print(item["sequence"])