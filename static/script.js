const form = document.getElementById("chatForm");
const input = document.getElementById("messageInput");
const messages = document.getElementById("messages");
const mode = document.getElementById("mode");
const sendButton = document.getElementById("sendButton");
const welcome = document.getElementById("welcome");

function addMessage(text, who, extraClass = "") {
  const item = document.createElement("div");
  item.className = `message ${who} ${extraClass}`.trim();
  item.textContent = text;
  messages.appendChild(item);
  item.scrollIntoView({ behavior: "smooth", block: "end" });
  return item;
}

document.querySelectorAll(".suggestion").forEach(button => {
  button.addEventListener("click", () => {
    input.value = button.dataset.prompt || "";
    if (button.dataset.mode) mode.value = button.dataset.mode;
    input.focus();
  });
});

input.addEventListener("input", () => {
  input.style.height = "auto";
  input.style.height = `${Math.min(input.scrollHeight, 130)}px`;
});

form.addEventListener("submit", async event => {
  event.preventDefault();
  const message = input.value.trim();
  if (!message) return;
  welcome.hidden = true;
  addMessage(message, "user");
  input.value = "";
  input.style.height = "auto";
  sendButton.disabled = true;
  const loading = addMessage("Thinking…", "assistant");
  try {
    const response = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message, mode: mode.value })
    });
    const data = await response.json();
    loading.remove();
    if (!response.ok) throw new Error(data.error || "Something went wrong.");
    addMessage(data.answer, "assistant");
  } catch (error) {
    loading.remove();
    addMessage(error.message, "assistant", "error");
  } finally {
    sendButton.disabled = false;
    input.focus();
  }
});
