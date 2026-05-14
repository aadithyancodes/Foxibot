const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const chatBox = document.getElementById("chatBox");

function getCSRFToken() {
    const tokenInput = document.querySelector("[name=csrfmiddlewaretoken]");
    return tokenInput.value;
}

function addMessage(message, type) {
    const messageDiv = document.createElement("div");
    messageDiv.classList.add("message");

    if (type === "user") {
        messageDiv.classList.add("user-message");
    } else {
        messageDiv.classList.add("bot-message");
    }

    messageDiv.textContent = message;
    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;
}

chatForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const userMessage = messageInput.value.trim();

    if (!userMessage) {
        return;
    }

    addMessage(userMessage, "user");
    messageInput.value = "";

    addMessage("FoxiBot is typing...", "bot");

    try {
        const response = await fetch("/chat/", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCSRFToken(),
            },
            body: JSON.stringify({
                message: userMessage,
            }),
        });

        const data = await response.json();

        const typingMessage = chatBox.lastChild;
        typingMessage.remove();

        if (data.reply) {
            addMessage(data.reply, "bot");
        } else if (data.error) {
            addMessage(data.error, "bot");
        } else {
            addMessage("Sorry, something went wrong.", "bot");
        }

    } catch (error) {
        const typingMessage = chatBox.lastChild;
        typingMessage.remove();

        addMessage("Network error. Please check the server.", "bot");
    }
});