// Smart AI Farming Chatbot - JavaScript
let currentLanguage = 'english';
let isListening = false;
let recognition = null;
let chatHistory = [];

// Chat translations
const chatTranslations = {
    english: {
        'placeholder': 'Ask me about farming...',
        'weather': 'Weather',
        'crops': 'Crops',
        'diseases': 'Diseases',
        'schemes': 'Schemes',
        'prices': 'Prices',
        'clear-chat': 'Clear Chat',
        'download-chat': 'Download Chat',
        'attach-image': 'Attach Image',
        'share-location': 'Share Location',
        'home': 'Home',
        'chat': 'Chat',
        'disease': 'Disease',
        'offline': 'Offline'
    },
    hindi: {
        'placeholder': 'कृषि के बारे में पूछें...',
        'weather': 'मौसम',
        'crops': 'फसलें',
        'diseases': 'बीमारियां',
        'schemes': 'योजनाएं',
        'prices': 'कीमतें',
        'clear-chat': 'चैट साफ करें',
        'download-chat': 'चैट डाउनलोड करें',
        'attach-image': 'छवि संलग्न करें',
        'share-location': 'स्थान साझा करें',
        'home': 'होम',
        'chat': 'चैट',
        'disease': 'बीमारी',
        'offline': 'ऑफलाइन'
    },
    gujarati: {
        'placeholder': 'કૃષિ વિશે પૂછો...',
        'weather': 'હવામાન',
        'crops': 'ફસલો',
        'diseases': 'બીમારીઓ',
        'schemes': 'યોજનાઓ',
        'prices': 'કિંમતો',
        'clear-chat': 'ચેટ સાફ કરો',
        'download-chat': 'ચેટ ડાઉનલોડ કરો',
        'attach-image': 'છબી જોડો',
        'share-location': 'સ્થાન શેર કરો',
        'home': 'ઘર',
        'chat': 'ચેટ',
        'disease': 'બીમારી',
        'offline': 'ઓફલાઇન'
    }
};

// Initialize speech recognition
function initSpeechRecognition() {
    if ('webkitSpeechRecognition' in window) {
        recognition = new webkitSpeechRecognition();
    } else if ('SpeechRecognition' in window) {
        recognition = new SpeechRecognition();
    }
    
    if (recognition) {
        recognition.continuous = false;
        recognition.interimResults = false;
        recognition.lang = getLanguageCode(currentLanguage);
        
        recognition.onstart = function() {
            isListening = true;
            updateVoiceButton();
        };
        
        recognition.onresult = function(event) {
            const transcript = event.results[0][0].transcript;
            document.getElementById('chat-input').value = transcript;
            sendMessage();
        };
        
        recognition.onerror = function(event) {
            console.error('Speech recognition error:', event.error);
            isListening = false;
            updateVoiceButton();
        };
        
        recognition.onend = function() {
            isListening = false;
            updateVoiceButton();
        };
    }
}

function getLanguageCode(language) {
    const codes = {
        'english': 'en-US',
        'hindi': 'hi-IN',
        'gujarati': 'gu-IN'
    };
    return codes[language] || 'en-US';
}

// Language change functionality
function changeChatLanguage() {
    const selector = document.getElementById('chat-language-selector');
    currentLanguage = selector.value;
    updateChatTranslations();
    
    if (recognition) {
        recognition.lang = getLanguageCode(currentLanguage);
    }
}

function updateChatTranslations() {
    const elements = document.querySelectorAll('[data-translate]');
    elements.forEach(element => {
        const key = element.getAttribute('data-translate');
        if (chatTranslations[currentLanguage] && chatTranslations[currentLanguage][key]) {
            element.textContent = chatTranslations[currentLanguage][key];
        }
    });
    
    // Update placeholder
    const chatInput = document.getElementById('chat-input');
    if (chatInput) {
        chatInput.placeholder = chatTranslations[currentLanguage]['placeholder'];
    }
}

// Voice input functionality
function toggleVoiceInput() {
    if (!recognition) {
        alert('Speech recognition not supported in this browser.');
        return;
    }
    
    if (isListening) {
        recognition.stop();
    } else {
        recognition.start();
    }
}

function updateVoiceButton() {
    const voiceBtn = document.getElementById('voice-btn');
    if (isListening) {
        voiceBtn.classList.add('listening');
        voiceBtn.innerHTML = '<i class="fas fa-stop"></i>';
    } else {
        voiceBtn.classList.remove('listening');
        voiceBtn.innerHTML = '<i class="fas fa-microphone"></i>';
    }
}

// Chat functionality
function sendMessage() {
    const chatInput = document.getElementById('chat-input');
    const message = chatInput.value.trim();
    
    if (message === '') return;
    
    // Add user message to chat
    addMessageToChat(message, 'user');
    chatInput.value = '';
    
    // Send to backend
    sendToBackend(message);
}

function sendQuickMessage(type) {
    const messages = {
        'weather': 'Tell me about weather prediction',
        'crop': 'Recommend crops for my farm',
        'disease': 'Help me identify plant diseases',
        'schemes': 'Show me government schemes',
        'prices': 'What are the current market prices?'
    };
    
    const message = messages[type] || type;
    addMessageToChat(message, 'user');
    sendToBackend(message);
}

async function sendToBackend(message) {
    try {
        const response = await fetch('/chatbot_api', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
                language: currentLanguage
            })
        });
        
        const data = await response.json();
        addMessageToChat(data.response, 'ai');
        
        // Add to chat history
        chatHistory.push({
            user: message,
            ai: data.response,
            timestamp: new Date().toISOString(),
            language: currentLanguage
        });
        
    } catch (error) {
        console.error('Error:', error);
        addMessageToChat('Sorry, I am having trouble connecting. Please try again.', 'ai');
    }
}

function addMessageToChat(message, sender) {
    const chatMessages = document.getElementById('chat-messages');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${sender}-message`;
    
    const time = new Date().toLocaleTimeString();
    
    if (sender === 'user') {
        messageDiv.innerHTML = `
            <div class="message-content">
                <div class="message-text">${message}</div>
                <div class="message-time">${time}</div>
            </div>
            <div class="message-avatar">
                <i class="fas fa-user"></i>
            </div>
        `;
    } else {
        messageDiv.innerHTML = `
            <div class="message-avatar">
                <i class="fas fa-seedling"></i>
            </div>
            <div class="message-content">
                <div class="message-text">${message}</div>
                <div class="message-time">${time}</div>
            </div>
        `;
    }
    
    chatMessages.appendChild(messageDiv);
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

// Chat actions
function clearChat() {
    const chatMessages = document.getElementById('chat-messages');
    chatMessages.innerHTML = `
        <div class="message ai-message">
            <div class="message-avatar">
                <i class="fas fa-seedling"></i>
            </div>
            <div class="message-content">
                <div class="message-text">
                    Hello! I'm your Smart Farming Assistant. How can I help you today?
                </div>
                <div class="message-time">Just now</div>
            </div>
        </div>
    `;
    chatHistory = [];
}

function downloadChat() {
    if (chatHistory.length === 0) {
        alert('No chat history to download.');
        return;
    }
    
    const chatData = {
        timestamp: new Date().toISOString(),
        language: currentLanguage,
        messages: chatHistory
    };
    
    const dataStr = JSON.stringify(chatData, null, 2);
    const dataBlob = new Blob([dataStr], {type: 'application/json'});
    
    const link = document.createElement('a');
    link.href = URL.createObjectURL(dataBlob);
    link.download = `farming-chat-${new Date().toISOString().split('T')[0]}.json`;
    link.click();
}

// Image and location functionality
function attachImage() {
    document.getElementById('image-input').click();
}

function handleImageUpload(event) {
    const file = event.target.files[0];
    if (file) {
        // In a real implementation, you would upload the image and send it to the backend
        addMessageToChat(`[Image: ${file.name}]`, 'user');
        addMessageToChat('I can see you\'ve shared an image. In a full implementation, I would analyze this image for plant diseases or other agricultural issues.', 'ai');
    }
}

function attachLocation() {
    if (navigator.geolocation) {
        navigator.geolocation.getCurrentPosition(
            function(position) {
                const lat = position.coords.latitude;
                const lng = position.coords.longitude;
                addMessageToChat(`[Location: ${lat.toFixed(4)}, ${lng.toFixed(4)}]`, 'user');
                addMessageToChat('Thank you for sharing your location. I can now provide more accurate weather predictions and crop recommendations for your area.', 'ai');
            },
            function(error) {
                console.error('Geolocation error:', error);
                addMessageToChat('Unable to get your location. Please enable location services or share your location manually.', 'ai');
            }
        );
    } else {
        addMessageToChat('Geolocation is not supported by this browser.', 'ai');
    }
}

// Keyboard shortcuts
document.addEventListener('keydown', function(event) {
    if (event.key === 'Enter' && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
});

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    initSpeechRecognition();
    updateChatTranslations();
    
    // Focus on input
    const chatInput = document.getElementById('chat-input');
    if (chatInput) {
        chatInput.focus();
    }
});

// Add CSS for chat-specific styling
const chatStyles = `
    .chat-main {
        margin-top: 80px;
        padding: 2rem 0;
        min-height: calc(100vh - 160px);
    }
    
    .chat-container {
        max-width: 800px;
        margin: 0 auto;
        background: white;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        overflow: hidden;
    }
    
    .chat-controls {
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    
    .voice-btn {
        background: #4CAF50;
        color: white;
        border: none;
        border-radius: 50%;
        width: 40px;
        height: 40px;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .voice-btn:hover {
        background: #45a049;
        transform: scale(1.1);
    }
    
    .voice-btn.listening {
        background: #f44336;
        animation: pulse 1s infinite;
    }
    
    @keyframes pulse {
        0% { transform: scale(1); }
        50% { transform: scale(1.1); }
        100% { transform: scale(1); }
    }
    
    .chat-header {
        background: linear-gradient(45deg, #4CAF50, #45a049);
        color: white;
        padding: 1.5rem 2rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
    }
    
    .chat-info {
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    
    .ai-avatar {
        width: 50px;
        height: 50px;
        background: rgba(255, 255, 255, 0.2);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
    }
    
    .ai-info h3 {
        margin: 0;
        font-size: 1.2rem;
    }
    
    .status {
        font-size: 0.9rem;
        opacity: 0.8;
    }
    
    .chat-actions {
        display: flex;
        gap: 0.5rem;
    }
    
    .action-btn {
        background: rgba(255, 255, 255, 0.2);
        color: white;
        border: none;
        border-radius: 8px;
        padding: 8px 12px;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .action-btn:hover {
        background: rgba(255, 255, 255, 0.3);
    }
    
    .chat-messages {
        height: 400px;
        overflow-y: auto;
        padding: 1rem;
        background: #f8f9fa;
    }
    
    .message {
        display: flex;
        margin-bottom: 1rem;
        gap: 0.5rem;
    }
    
    .user-message {
        flex-direction: row-reverse;
    }
    
    .message-avatar {
        width: 35px;
        height: 35px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.9rem;
        flex-shrink: 0;
    }
    
    .ai-message .message-avatar {
        background: #4CAF50;
        color: white;
    }
    
    .user-message .message-avatar {
        background: #2196F3;
        color: white;
    }
    
    .message-content {
        max-width: 70%;
        background: white;
        padding: 1rem;
        border-radius: 15px;
        box-shadow: 0 2px 10px rgba(0, 0, 0, 0.1);
    }
    
    .user-message .message-content {
        background: #2196F3;
        color: white;
    }
    
    .message-text {
        margin-bottom: 0.5rem;
        line-height: 1.5;
    }
    
    .message-time {
        font-size: 0.8rem;
        opacity: 0.7;
        text-align: right;
    }
    
    .quick-actions-chat {
        display: flex;
        gap: 0.5rem;
        padding: 1rem;
        background: #f8f9fa;
        border-top: 1px solid #e0e0e0;
        overflow-x: auto;
    }
    
    .quick-action-btn {
        background: white;
        border: 2px solid #e0e0e0;
        border-radius: 25px;
        padding: 0.5rem 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
        cursor: pointer;
        transition: all 0.3s ease;
        white-space: nowrap;
        flex-shrink: 0;
    }
    
    .quick-action-btn:hover {
        border-color: #4CAF50;
        color: #4CAF50;
    }
    
    .chat-input-container {
        padding: 1rem;
        background: white;
        border-top: 1px solid #e0e0e0;
    }
    
    .chat-input-wrapper {
        display: flex;
        gap: 0.5rem;
        margin-bottom: 0.5rem;
    }
    
    .chat-input-wrapper input {
        flex: 1;
        padding: 12px 16px;
        border: 2px solid #e0e0e0;
        border-radius: 25px;
        font-size: 1rem;
        outline: none;
        transition: all 0.3s ease;
    }
    
    .chat-input-wrapper input:focus {
        border-color: #4CAF50;
    }
    
    .send-btn {
        background: #4CAF50;
        color: white;
        border: none;
        border-radius: 50%;
        width: 45px;
        height: 45px;
        display: flex;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .send-btn:hover {
        background: #45a049;
        transform: scale(1.1);
    }
    
    .input-actions {
        display: flex;
        gap: 0.5rem;
        justify-content: center;
    }
    
    .input-action-btn {
        background: #f8f9fa;
        border: 1px solid #e0e0e0;
        border-radius: 8px;
        padding: 8px 12px;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .input-action-btn:hover {
        background: #e9ecef;
        border-color: #4CAF50;
        color: #4CAF50;
    }
    
    @media (max-width: 768px) {
        .chat-container {
            margin: 0 1rem;
        }
        
        .chat-messages {
            height: 300px;
        }
        
        .message-content {
            max-width: 85%;
        }
        
        .quick-actions-chat {
            flex-wrap: wrap;
        }
    }
`;

// Inject chat styles
const chatStyleSheet = document.createElement('style');
chatStyleSheet.textContent = chatStyles;
document.head.appendChild(chatStyleSheet);
