/* ============================================
   AI Career Chatbot - JavaScript
   ============================================ */

document.addEventListener('DOMContentLoaded', function () {
    const chatMessages = document.getElementById('chat-messages');
    const chatInput = document.getElementById('chat-input');
    const chatSendBtn = document.getElementById('chat-send-btn');
    const quickReplyContainer = document.getElementById('quick-replies');

    if (!chatMessages || !chatInput || !chatSendBtn) return;

    // ---------- Send Message ----------
    function sendMessage() {
        const message = chatInput.value.trim();
        if (!message) return;

        // Add user message to chat
        appendMessage('user', message);
        chatInput.value = '';

        // Show typing indicator
        showTypingIndicator();

        // Send to backend
        const csrfToken = window.getCookie ? window.getCookie('csrftoken') : '';

        fetch('/chatbot/api/', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': csrfToken,
            },
            body: JSON.stringify({ message: message }),
        })
        .then(function (response) { return response.json(); })
        .then(function (data) {
            hideTypingIndicator();
            appendMessage('bot', data.response);

            // Show quick replies if available
            if (data.suggestions && data.suggestions.length > 0) {
                showQuickReplies(data.suggestions);
            }
        })
        .catch(function (error) {
            hideTypingIndicator();
            appendMessage('bot', 'Sorry, something went wrong. Please try again.');
            console.error('Chat error:', error);
        });
    }

    // ---------- Append Message to Chat ----------
    function appendMessage(sender, text) {
        const messageDiv = document.createElement('div');
        messageDiv.className = 'message ' + sender;

        const avatarDiv = document.createElement('div');
        avatarDiv.className = 'message-avatar';

        if (sender === 'bot') {
            avatarDiv.innerHTML = '<i class="fas fa-robot"></i>';
        } else {
            avatarDiv.innerHTML = '<i class="fas fa-user"></i>';
        }

        const bubbleDiv = document.createElement('div');
        bubbleDiv.className = 'message-bubble';
        // Support line breaks in bot responses
        bubbleDiv.innerHTML = text.replace(/\n/g, '<br>');

        messageDiv.appendChild(avatarDiv);
        messageDiv.appendChild(bubbleDiv);
        chatMessages.appendChild(messageDiv);

        scrollToBottom();
    }

    // ---------- Typing Indicator ----------
    function showTypingIndicator() {
        const typingDiv = document.createElement('div');
        typingDiv.id = 'typing-indicator';
        typingDiv.className = 'message bot';
        typingDiv.innerHTML = `
            <div class="message-avatar"><i class="fas fa-robot"></i></div>
            <div class="typing-indicator">
                <div class="typing-dot"></div>
                <div class="typing-dot"></div>
                <div class="typing-dot"></div>
            </div>
        `;
        chatMessages.appendChild(typingDiv);
        scrollToBottom();
    }

    function hideTypingIndicator() {
        const indicator = document.getElementById('typing-indicator');
        if (indicator) indicator.remove();
    }

    // ---------- Quick Replies ----------
    function showQuickReplies(suggestions) {
        if (!quickReplyContainer) return;

        quickReplyContainer.innerHTML = '';
        suggestions.forEach(function (text) {
            const btn = document.createElement('button');
            btn.className = 'quick-reply-btn';
            btn.textContent = text;
            btn.addEventListener('click', function () {
                chatInput.value = text;
                sendMessage();
                quickReplyContainer.innerHTML = '';
            });
            quickReplyContainer.appendChild(btn);
        });
    }

    // ---------- Scroll to Bottom ----------
    function scrollToBottom() {
        chatMessages.scrollTop = chatMessages.scrollHeight;
    }

    // ---------- Event Listeners ----------
    chatSendBtn.addEventListener('click', sendMessage);

    chatInput.addEventListener('keypress', function (e) {
        if (e.key === 'Enter') {
            e.preventDefault();
            sendMessage();
        }
    });

    // Focus the input on load
    chatInput.focus();
});
