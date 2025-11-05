from transformers import pipeline

text_generator = pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct")
messages = [
    {"role": "user", "content": "What's the capital of France?"},
]
output = text_generator(messages)
print(output)
