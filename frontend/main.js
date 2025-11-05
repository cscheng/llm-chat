// Keep track of the conversation history in memory
const messages = [];

const input = document.querySelector("input");
const chat = document.querySelector("#chat");
const userMessageTemplate = document.querySelector("#user-message-template");
const assistantMessageTemplate = document.querySelector("#assistant-message-template");

function receiveMessage(message) {
    // Add the assistant message to the conversation history
    messages.push(message);

    // Add the assistant message to the chat UI
    const assistantMessage = assistantMessageTemplate.content.cloneNode(true);
    assistantMessage.querySelector('.message-content').textContent = message.content;
    chat.appendChild(assistantMessage);
}

function sendMessage(message) {
    // Add the user message to the conversation history
    messages.push({ role: "user", content: message });

    // Add the user message to the chat UI
    const userMessage = userMessageTemplate.content.cloneNode(true);
    userMessage.querySelector('.message-content').textContent = message;
    chat.appendChild(userMessage);

    // Clear the input field
    input.value = "";

    // Request a chat completion based on the current conversation from the backend API
    fetch("http://localhost:8001/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
        },
        body: JSON.stringify({ messages }),
    })
    .then(response => response.json())
    .then(receiveMessage);
}

// Focus the input field when the page loads
input.focus();

document.querySelector("form").addEventListener("submit", (event) => {
    event.preventDefault();
    sendMessage(input.value);
});
