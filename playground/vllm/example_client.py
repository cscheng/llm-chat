from openai import OpenAI

api_key = ""
base_url = "http://localhost:8000/v1"

client = OpenAI(
    api_key=api_key,
    base_url=base_url,
)

models = client.models.list()
model = models.data[0].id

messages = [{"role": "user", "content": "Who are you?"}]

chat_completion = client.chat.completions.create(
    messages=messages,
    model=model,
)
print(chat_completion)
