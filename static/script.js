// =========================================================
// ELEMENTS
// =========================================================

const chatBox =
    document.getElementById("chat-box");

const userInput =
    document.getElementById("user-input");

const sendButton =
    document.getElementById("send-button");

const clearButton =
    document.getElementById("clear-button");

const characterCount =
    document.getElementById("character-count");


// =========================================================
// ENTER KEY
// =========================================================

userInput.addEventListener(
    "keydown",
    function(event) {

        if (
            event.key === "Enter"
            &&
            !event.shiftKey
        ) {

            event.preventDefault();

            sendMessage();

        }

    }
);


// =========================================================
// CHARACTER COUNTER
// =========================================================

userInput.addEventListener(
    "input",
    function() {

        const length =
            userInput.value.length;

        characterCount.textContent =
            `${length}/500`;

    }
);


// =========================================================
// CURRENT TIME
// =========================================================

function getCurrentTime() {

    const now =
        new Date();

    return now.toLocaleTimeString(
        [],
        {
            hour: "2-digit",
            minute: "2-digit"
        }
    );

}


// =========================================================
// ESCAPE HTML
// =========================================================

function escapeHTML(text) {

    const div =
        document.createElement("div");

    div.textContent =
        text;

    return div.innerHTML;

}


// =========================================================
// ADD MESSAGE
// =========================================================

function addMessage(
    message,
    sender
) {

    const messageDiv =
        document.createElement("div");


    messageDiv.classList.add(
        "message",
        sender === "user"
            ? "user-message"
            : "bot-message"
    );


    if (sender === "bot") {

        messageDiv.innerHTML = `

            <div class="avatar">
                🤖
            </div>

            <div class="message-content">

                <p>
                    ${escapeHTML(message)}
                </p>

                <span class="time">
                    ${getCurrentTime()}
                </span>

            </div>

        `;

    } else {

        messageDiv.innerHTML = `

            <div class="message-content">

                <p>
                    ${escapeHTML(message)}
                </p>

                <span class="time">
                    ${getCurrentTime()}
                </span>

            </div>

        `;

    }


    chatBox.appendChild(
        messageDiv
    );

    scrollToBottom();

}


// =========================================================
// TYPING ANIMATION
// =========================================================

function showTyping() {

    removeTyping();


    const typingDiv =
        document.createElement("div");


    typingDiv.id =
        "typing";


    typingDiv.classList.add(
        "message",
        "bot-message"
    );


    typingDiv.innerHTML = `

        <div class="avatar">
            🤖
        </div>

        <div class="message-content">

            <div class="typing">

                <span></span>
                <span></span>
                <span></span>

            </div>

        </div>

    `;


    chatBox.appendChild(
        typingDiv
    );

    scrollToBottom();

}


// =========================================================
// REMOVE TYPING
// =========================================================

function removeTyping() {

    const typing =
        document.getElementById(
            "typing"
        );


    if (typing) {

        typing.remove();

    }

}


// =========================================================
// SCROLL TO BOTTOM
// =========================================================

function scrollToBottom() {

    chatBox.scrollTop =
        chatBox.scrollHeight;

}


// =========================================================
// SET CHAT CONTROLS
// =========================================================

function setChatControls(
    disabled
) {

    sendButton.disabled =
        disabled;

    userInput.disabled =
        disabled;

}


// =========================================================
// SEND MESSAGE
// =========================================================

async function sendMessage() {

    const message =
        userInput.value.trim();


    // Don't send empty messages

    if (!message) {

        userInput.focus();

        return;

    }


    // Don't allow messages above 500 characters

    if (message.length > 500) {

        addMessage(
            "Please keep your message under 500 characters.",
            "bot"
        );

        return;

    }


    // Display user message

    addMessage(
        message,
        "user"
    );


    // Clear input

    userInput.value = "";

    characterCount.textContent =
        "0/500";


    // Disable controls

    setChatControls(
        true
    );


    // Show typing indicator

    showTyping();


    try {

        const response =
            await fetch(
                "/chat",
                {
                    method: "POST",

                    headers: {
                        "Content-Type":
                            "application/json"
                    },

                    body: JSON.stringify({
                        message: message
                    })
                }
            );


        // Check server response

        if (!response.ok) {

            throw new Error(
                `Server returned ${response.status}`
            );

        }


        const data =
            await response.json();


        removeTyping();


        // Check response

        if (
            data
            &&
            data.response
        ) {

            addMessage(
                data.response,
                "bot"
            );

        } else {

            addMessage(
                "I received an empty response. Please try again.",
                "bot"
            );

        }


    } catch (error) {

        removeTyping();


        addMessage(
            "Sorry, I couldn't connect to the server. Please make sure the Flask application is running and try again.",
            "bot"
        );


        console.error(
            "Chat error:",
            error
        );

    }


    // Enable controls again

    setChatControls(
        false
    );


    userInput.focus();

}


// =========================================================
// SUGGESTED QUESTION
// =========================================================

function sendSuggestion(
    message
) {

    if (
        userInput.disabled
    ) {

        return;

    }


    userInput.value =
        message;


    characterCount.textContent =
        `${message.length}/500`;


    sendMessage();

}


// =========================================================
// CLEAR CHAT
// =========================================================

function clearChat() {

    const confirmed =
        window.confirm(
            "Are you sure you want to clear the chat?"
        );


    if (!confirmed) {

        return;

    }


    chatBox.innerHTML = `

        <div class="message bot-message">

            <div class="avatar">
                🤖
            </div>

            <div class="message-content">

                <p>
                    Chat cleared! 👋
                </p>

                <p>
                    How can I help you today?
                </p>

                <span class="time">
                    ${getCurrentTime()}
                </span>

            </div>

        </div>

    `;


    userInput.value = "";

    characterCount.textContent =
        "0/500";


    userInput.focus();

    scrollToBottom();

}


// =========================================================
// CLEAR BUTTON EVENT
// =========================================================

clearButton.addEventListener(
    "click",
    clearChat
);


// =========================================================
// WINDOW LOAD
// =========================================================

window.addEventListener(
    "load",
    function() {

        userInput.focus();

        scrollToBottom();

    }
);