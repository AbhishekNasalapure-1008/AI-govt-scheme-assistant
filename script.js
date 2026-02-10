// Chat functionality
class ChatBot {
    constructor() {
        this.chatMessages = document.getElementById('chatMessages');
        this.messageInput = document.getElementById('messageInput');
        this.sendButton = document.getElementById('sendButton');
        this.isWaiting = false; // Track if waiting for bot response

        this.init();
    }

    init() {
        // Event listeners
        this.sendButton.addEventListener('click', () => this.sendMessage());

        // Enter key to send message
        this.messageInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });

        // Focus input on load
        this.messageInput.focus();
    }

    sendMessage() {
        const message = this.messageInput.value.trim();

        // Validate input and check if already waiting
        if (message === '' || this.isWaiting) return;

        // Set waiting state
        this.isWaiting = true;
        this.disableInput();

        // Add user message
        this.addMessage(message, 'user');

        // Clear input
        this.messageInput.value = '';

        // Show typing indicator
        this.showTypingIndicator();

        // Get bot response (no setTimeout, let the async function handle timing)
        this.getBotResponse(message);
    }

    addMessage(text, sender) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;

        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        avatar.textContent = sender === 'user' ? '👤' : '🤖';

        const content = document.createElement('div');
        content.className = 'message-content';

        // Support basic HTML formatting
        if (text.includes('<')) {
            content.innerHTML = text;
        } else {
            content.textContent = text;
        }

        messageDiv.appendChild(avatar);
        messageDiv.appendChild(content);

        this.chatMessages.appendChild(messageDiv);
        this.scrollToBottom();
    }

    showTypingIndicator() {
        const typingDiv = document.createElement('div');
        typingDiv.className = 'message bot-message';
        typingDiv.id = 'typingIndicator';

        const avatar = document.createElement('div');
        avatar.className = 'message-avatar';
        avatar.textContent = '🤖';

        const indicator = document.createElement('div');
        indicator.className = 'message-content typing-indicator';
        indicator.innerHTML = '<div class="typing-dot"></div><div class="typing-dot"></div><div class="typing-dot"></div>';

        typingDiv.appendChild(avatar);
        typingDiv.appendChild(indicator);

        this.chatMessages.appendChild(typingDiv);
        this.scrollToBottom();
    }

    removeTypingIndicator() {
        const indicator = document.getElementById('typingIndicator');
        if (indicator) {
            indicator.remove();
        }
    }

    disableInput() {
        this.messageInput.disabled = true;
        this.sendButton.disabled = true;
        this.messageInput.placeholder = 'Bot is typing...';
    }

    enableInput() {
        this.messageInput.disabled = false;
        this.sendButton.disabled = false;
        this.messageInput.placeholder = 'Type your message here...';
        this.messageInput.focus();
        this.isWaiting = false;
    }

    async getBotResponse(userMessage) {
        try {
            // Send POST request to backend
            const response = await fetch('http://localhost:8000/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    message: userMessage
                })
            });

            // Check if response is ok
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            // Parse JSON response
            const data = await response.json();

            // Remove typing indicator
            this.removeTypingIndicator();

            // Display the 'reply' field from the response
            if (data.reply) {
                this.addMessage(data.reply, 'bot');
            } else {
                throw new Error('No reply field in response');
            }

        } catch (error) {
            console.error('Error communicating with backend:', error);

            // Remove typing indicator
            this.removeTypingIndicator();

            // Show user-friendly error message
            const errorMessage = 'Sorry, I\'m having trouble connecting to the server. Please make sure the backend is running on http://localhost:8000 and try again.';
            this.addMessage(errorMessage, 'bot');
        } finally {
            // Re-enable input
            this.enableInput();
        }
    }

    scrollToBottom() {
        this.chatMessages.scrollTop = this.chatMessages.scrollHeight;
    }
}

// Initialize chatbot when DOM is loaded
document.addEventListener('DOMContentLoaded', () => {
    new ChatBot();
});
