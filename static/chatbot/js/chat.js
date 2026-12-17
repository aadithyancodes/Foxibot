
const chatForm = document.getElementById("chatForm");
const messageInput = document.getElementById("messageInput");
const chatBox = document.getElementById("chatBox");

function getCSRFToken() {
    const tokenInput = document.querySelector(
        "[name=csrfmiddlewaretoken]"
    );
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

    return messageDiv;
}

chatForm.addEventListener("submit", async function (event) {
    event.preventDefault();

    const userMessage = messageInput.value.trim();

    if (!userMessage) return;

    addMessage(userMessage, "user");
    messageInput.value = "";

    // Create an empty bot message for streaming
    const botMessage = addMessage("", "bot");

    const sendButton = chatForm.querySelector("button");
    sendButton.disabled = true;
    messageInput.disabled = true;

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

        if (!response.ok) {
            let errorMessage = "Something went wrong.";

            try {
                const data = await response.json();
                errorMessage = data.error || errorMessage;
            } catch (_) {}

            throw new Error(errorMessage);
        }

        if (!response.body) {
            throw new Error("Streaming is not supported by this browser.");
        }

        const reader = response.body.getReader();
        const decoder = new TextDecoder();

        let buffer = "";
        let streamFinished = false;

        while (!streamFinished) {
            const { value, done } = await reader.read();

            if (done) {
                streamFinished = true;
            } else {
                buffer += decoder.decode(value, { stream: true });
            }

            const events = buffer.split("\n\n");
            buffer = events.pop() || "";

            for (const eventText of events) {
                let eventType = "message";
                let eventData = "";

                for (const line of eventText.split("\n")) {
                    if (line.startsWith("event:")) {
                        eventType = line.slice(6).trim();
                    }

                    if (line.startsWith("data:")) {
                        eventData += line.slice(5).trim();
                    }
                }

                if (!eventData) continue;

                const data = JSON.parse(eventData);

                if (eventType === "message") {
                    botMessage.textContent += data.text;
                    chatBox.scrollTop = chatBox.scrollHeight;
                }

                if (eventType === "error") {
                    botMessage.textContent +=
                        "\n" + (data.message || "Something went wrong.");
                }
            }
        }

        if (!botMessage.textContent.trim()) {
            botMessage.textContent = "Sorry, no response was received.";
        }

    } catch (error) {
        botMessage.textContent =
            error.message || "Network error. Please try again.";
    } finally {
        sendButton.disabled = false;
        messageInput.disabled = false;
        messageInput.focus();
    }
});
