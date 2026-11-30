const chatBox = document.getElementById("chat-box");
const userInput = document.getElementById("user-input");
const sendBtn = document.getElementById("send-btn");
const chatForm = document.getElementById("chat-form");

async function sendMessage(event) {

    event.preventDefault();

    const message = userInput.value.trim();

    if (!message) return;

    // Remove welcome screen
    const welcome = document.querySelector(".welcome-message");

    if (welcome) {
        welcome.remove();
    }

    // Display user message
    const userMessage = document.createElement("div");

    userMessage.className = "message user-message";
    userMessage.textContent = message;

    chatBox.appendChild(userMessage);

    userInput.value = "";

    // Create bot response container
    const botMessage = document.createElement("div");

    botMessage.className = "message bot-message";

    chatBox.appendChild(botMessage);

    // Thinking animation
    botMessage.innerHTML = `
        <span class="thinking">
            Friendly Bot is thinking
            <span>.</span><span>.</span><span>.</span>
        </span>
    `;

    sendBtn.disabled = true;

    chatBox.scrollTop = chatBox.scrollHeight;

    try {

        // Connect to Flask streaming endpoint
        const response = await fetch("/stream", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify({
                message: message
            })

        });

        if (!response.ok) {

            const error = await response.json();

            throw new Error(error.error || "Server error");

        }

        if (!response.body) {
            throw new Error("Streaming is not supported.");
        }

        // Read streaming response
        const reader = response.body.getReader();

        const decoder = new TextDecoder();

        let fullResponse = "";

        // Remove thinking animation
        botMessage.textContent = "";

        while (true) {

            const { done, value } = await reader.read();

            if (done) break;

            const chunk = decoder.decode(value, {
                stream: true
            });

            fullResponse += chunk;

            botMessage.textContent = fullResponse;

            chatBox.scrollTop = chatBox.scrollHeight;

        }

        fullResponse += decoder.decode();

        botMessage.textContent = fullResponse || "No response received.";

    }

    catch (error) {

        botMessage.textContent =
            "Sorry! Something went wrong: " + error.message;

        console.error("Friendly Bot Error:", error);

    }

    finally {

        sendBtn.disabled = false;

        userInput.focus();

        chatBox.scrollTop = chatBox.scrollHeight;

    }

}

// Handle form submission
chatForm.addEventListener("submit", sendMessage);