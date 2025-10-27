const BACKEND_URL = window.BACKEND_URL || 'http://127.0.0.1:5000';
const chatWindow = document.getElementById('chatWindow');
const chatText = document.getElementById('chatText');
const sendBtn = document.getElementById('sendBtn');

function appendBubble(text, who = 'bot') {
  const div = document.createElement('div');
  div.className = `bubble ${who}`;
  div.textContent = text;
  chatWindow.appendChild(div);
  chatWindow.scrollTop = chatWindow.scrollHeight;
}

async function sendMessage() {
  const message = chatText.value.trim();
  if (!message) return;
  appendBubble(message, 'user');
  chatText.value = '';

  try {
  const res = await fetch(`${BACKEND_URL}/api/chat`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message, user_id: 'demo-user' })
    });
    const data = await res.json();
    appendBubble(data.reply || 'No response');
  } catch (err) {
    appendBubble('Error reaching server. Is backend running?', 'bot');
    console.error(err);
  }
}

sendBtn.addEventListener('click', sendMessage);
chatText.addEventListener('keydown', (e) => {
  if (e.key === 'Enter') sendMessage();
});

// Production form
const prodForm = document.getElementById('prodForm');
const prodMsg = document.getElementById('prodMsg');

prodForm.addEventListener('submit', async (e) => {
  e.preventDefault();
  const formData = new FormData(prodForm);
  const payload = Object.fromEntries(formData.entries());
  try {
  const res = await fetch(`${BACKEND_URL}/api/production`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    const data = await res.json();
    if (data.ok) {
      prodMsg.textContent = `Saved task ${payload.order_id} ✓`;
      prodForm.reset();
    } else {
      prodMsg.textContent = 'Failed to save task';
    }
  } catch (err) {
    prodMsg.textContent = 'Server error. Is backend running?';
    console.error(err);
  }
});

// Greeting message
appendBubble('Hello! I can answer garment queries and log details to Excel. Ask me about sizes, prices, order status, or place a new order.');
