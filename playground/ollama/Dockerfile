FROM ollama/ollama:latest

ARG MODEL

# `ollama pull` only works if the server is running in the background,
# so we wait for it to be ready before pulling the model
RUN ollama serve & \
    until ollama list > /dev/null 2>&1; do \
      sleep 1; \
    done && \
    ollama pull $MODEL
