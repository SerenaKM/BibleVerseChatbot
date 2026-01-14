const chatMessages = document.querySelector(".chat-messages");
const chatInputForm = document.querySelector(".chat-input-form");
const chatInput = document.querySelector(".chat-input");
const clearChatButton = document.querySelector(".clear-chat-button");

function createChatMessageElement(message) {
  const wrapper = document.createElement("div");
  wrapper.classList.add("message");
  wrapper.classList.add(message.sender === "Chatbot" ? "blue-bg" : "gray-bg");

  // Create sender div
  const senderDiv = document.createElement("div");
  senderDiv.classList.add("message-sender");
  senderDiv.textContent = message.sender;

  // Create text div
  const textDiv = document.createElement("div");
  textDiv.classList.add("message-text");
  textDiv.textContent = message.text;

  // Create timestamp div
  const timeDiv = document.createElement("div");
  timeDiv.classList.add("message-timestamp");
  timeDiv.textContent = message.timestamp;

  wrapper.append(senderDiv, textDiv, timeDiv);
  return wrapper;
}

let messageSender = "User";
const updateMessageSender = (name) => {
  messageSender = name;
};

// Send message async function
const sendMessage = async (e) => {
  e.preventDefault();

  // Add user message to chat
  const message = {
    sender: messageSender,
    text: chatInput.value,
    timestamp: new Date().toLocaleString("en-NZ", {
      hour: "numeric",
      minute: "numeric",
      hour12: true,
    }),
  };

  // Display in chat messages
  const messageElement = createChatMessageElement(message);
  chatMessages.appendChild(messageElement);

  // Try to call the api
  try {
    // Call api
    const res = await fetch(
      `/api/chat?q=${encodeURIComponent(chatInput.value)}`
    );
    const data = await res.json();

    // Add each version as a separate bot response to the chat
    for (const [version, verse] of Object.entries(data)) {
      const botMessage = {
        sender: "Chatbot",
        text: `${version}: ${verse}`,
        timestamp: new Date().toLocaleString("en-NZ", {
          hour: "numeric",
          minute: "numeric",
          hour12: true,
        }),
      };

      const botElement = createChatMessageElement(botMessage);
      chatMessages.appendChild(botElement);
    }
    // Catch any invalid user input
  } catch {
    const botMessage = {
      sender: "Chatbot",
      text: "Sorry I don't understand! Check for spelling errors and ensure that the input is in the correct 'Book chapter: verse' format",
      timestamp: new Date().toLocaleString("en-NZ", {
        hour: "numeric",
        minute: "numeric",
        hour12: true,
      }),
    };

    // Display in chat messages
    const botElement = createChatMessageElement(botMessage);
    chatMessages.appendChild(botElement);
  }

  // Clear input field
  chatInputForm.reset();

  // Scroll to last message
  chatMessages.scrollTop = chatMessages.scrollHeight;
};

chatInputForm.addEventListener("submit", sendMessage);

clearChatButton.addEventListener("click", () => {
  chatMessages.textContent = "";
});
