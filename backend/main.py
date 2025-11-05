import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from openai import OpenAI
from pydantic import BaseModel

app = FastAPI()

# Backend runs on localhost:8001 and frontend on localhost:8000,
# so we need to allow cross-origin requests:
# https://fastapi.tiangolo.com/tutorial/cors/
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# `LLM_URL` and `LLM_MODEL` environment variables are set by Docker:
# https://docs.docker.com/ai/compose/models-and-compose/#short-syntax
client = OpenAI(
    api_key="",
    base_url=os.environ["LLM_URL"],
)

# The `LLM_MODEL` value sometimes doesn't exactly match the model ID
# that's accepted by the API. In this case, the lowercase value works,
# but otherwise use `client.models.list()` to fetch the correct model ID.
model = os.environ["LLM_MODEL"].lower()


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


@app.post("/chat")
def chat(request: ChatRequest) -> Message:
    # Include a system prompt to guide the model's behavior
    messages = [{"role": "system", "content": "You are a helpful assistant."}] + [
        message.model_dump() for message in request.messages
    ]
    chat_completion = client.chat.completions.create(messages=messages, model=model)
    message = chat_completion.choices[0].message
    return Message(role=message.role, content=message.content)
