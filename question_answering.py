from transformers import pipeline

qa = pipeline("question-answering")

context = "Paris is the capital of France."

question = "What is the capital of France?"

result = qa(question=question, context=context)

print(result)