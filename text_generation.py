from transformers import pipeline

classifier = pipeline(
    "text-generation",
    model="gpt2"
)

prompts = [
    "Artificial intelligence",
    "Once upon a time",
    "Python programming",
    "The future of technology"
]

for prompt in prompts:
    result = classifier(prompt, max_length=50)
    
    print("Prompt:", prompt)
    print(result[0]["generated_text"])
    print()