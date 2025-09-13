// Smart AI Farming Assistant - JavaScript
let currentLanguage = 'english';

// Translation data
const translations = {
    english: {
        'hero-title': 'Your Smart Farming Companion',
        'hero-subtitle': 'Get weather predictions, crop recommendations, disease detection, and government scheme information in your language.',
        'get-started': 'Get Started',
        'chat-now': 'Chat Now',
        'weather': 'Weather',
        'crops': 'Crops',
        'diseases': 'Diseases',
        'features-title': 'Key Features',
        'weather-prediction': 'Weather Prediction',
        'weather-desc': 'Get accurate rainfall and temperature forecasts for your area',
        'crop-recommendation': 'Crop Recommendation',
        'crop-desc': 'Get the best crop suggestions based on your soil and weather',
        'disease-detection': 'Disease Detection',
        'disease-desc': 'Identify plant diseases and get treatment recommendations',
        'market-prices': 'Market Prices',
        'market-desc': 'Check current crop prices and market trends',
        'gov-schemes': 'Government Schemes',
        'gov-desc': 'Learn about available government schemes and benefits',
        'ai-chatbot': 'AI Chatbot',
        'chatbot-desc': 'Get instant answers in Hindi, Gujarati, or English',
        'quick-actions': 'Quick Actions',
        'check-weather': 'Check Weather',
        'recommend-crop': 'Recommend Crop',
        'detect-disease': 'Detect Disease',
        'check-prices': 'Check Prices',
        'soil-type': 'Soil Type',
        'clay-soil': 'Clay Soil',
        'sandy-soil': 'Sandy Soil',
        'loamy-soil': 'Loamy Soil',
        'ph-level': 'pH Level',
        'humidity': 'Humidity (%)',
        'sunlight-hours': 'Sunlight Hours',
        'predict-weather': 'Predict Weather',
        'rainfall-level': 'Rainfall Level',
        'low-rainfall': 'Low Rainfall',
        'medium-rainfall': 'Medium Rainfall',
        'high-rainfall': 'High Rainfall',
        'temperature': 'Temperature (°C)',
        'get-recommendations': 'Get Recommendations',
        'about': 'About',
        'about-desc': 'Smart AI Farming Assistant helps farmers with weather prediction, crop recommendations, and agricultural guidance.',
        'features': 'Features',
        'weather-forecast': 'Weather Forecast',
        'crop-suggestions': 'Crop Suggestions',
        'disease-detection': 'Disease Detection',
        'market-info': 'Market Information',
        'support': 'Support',
        'support-desc': 'Available in Hindi, Gujarati, and English',
        'offline-mode': 'Works offline with SMS support',
        'all-rights': 'All rights reserved.',
        'home': 'Home',
        'chat': 'Chat',
        'disease': 'Disease',
        'offline': 'Offline'
    },
    hindi: {
        'hero-title': 'आपका स्मार्ट कृषि सहयोगी',
        'hero-subtitle': 'अपनी भाषा में मौसम भविष्यवाणी, फसल सिफारिश, बीमारी पहचान और सरकारी योजना जानकारी प्राप्त करें।',
        'get-started': 'शुरू करें',
        'chat-now': 'अभी चैट करें',
        'weather': 'मौसम',
        'crops': 'फसलें',
        'diseases': 'बीमारियां',
        'features-title': 'मुख्य विशेषताएं',
        'weather-prediction': 'मौसम भविष्यवाणी',
        'weather-desc': 'अपने क्षेत्र के लिए सटीक बारिश और तापमान पूर्वानुमान प्राप्त करें',
        'crop-recommendation': 'फसल सिफारिश',
        'crop-desc': 'अपनी मिट्टी और मौसम के आधार पर सबसे अच्छी फसल सुझाव प्राप्त करें',
        'disease-detection': 'बीमारी पहचान',
        'disease-desc': 'पौधों की बीमारियों की पहचान करें और उपचार सुझाव प्राप्त करें',
        'market-prices': 'बाजार भाव',
        'market-desc': 'वर्तमान फसल कीमतें और बाजार रुझान देखें',
        'gov-schemes': 'सरकारी योजनाएं',
        'gov-desc': 'उपलब्ध सरकारी योजनाओं और लाभों के बारे में जानें',
        'ai-chatbot': 'AI चैटबॉट',
        'chatbot-desc': 'हिंदी, गुजराती या अंग्रेजी में तुरंत उत्तर प्राप्त करें',
        'quick-actions': 'त्वरित कार्य',
        'check-weather': 'मौसम जांचें',
        'recommend-crop': 'फसल सुझाएं',
        'detect-disease': 'बीमारी पहचानें',
        'check-prices': 'कीमतें जांचें',
        'soil-type': 'मिट्टी का प्रकार',
        'clay-soil': 'चिकनी मिट्टी',
        'sandy-soil': 'बलुई मिट्टी',
        'loamy-soil': 'दोमट मिट्टी',
        'ph-level': 'pH स्तर',
        'humidity': 'नमी (%)',
        'sunlight-hours': 'धूप के घंटे',
        'predict-weather': 'मौसम भविष्यवाणी करें',
        'rainfall-level': 'बारिश का स्तर',
        'low-rainfall': 'कम बारिश',
        'medium-rainfall': 'मध्यम बारिश',
        'high-rainfall': 'अधिक बारिश',
        'temperature': 'तापमान (°C)',
        'get-recommendations': 'सुझाव प्राप्त करें',
        'about': 'के बारे में',
        'about-desc': 'स्मार्ट AI कृषि सहायक किसानों को मौसम भविष्यवाणी, फसल सिफारिश और कृषि मार्गदर्शन में मदद करता है।',
        'features': 'विशेषताएं',
        'weather-forecast': 'मौसम पूर्वानुमान',
        'crop-suggestions': 'फसल सुझाव',
        'disease-detection': 'बीमारी पहचान',
        'market-info': 'बाजार जानकारी',
        'support': 'सहायता',
        'support-desc': 'हिंदी, गुजराती और अंग्रेजी में उपलब्ध',
        'offline-mode': 'SMS सहायता के साथ ऑफलाइन काम करता है',
        'all-rights': 'सभी अधिकार सुरक्षित।',
        'home': 'होम',
        'chat': 'चैट',
        'disease': 'बीमारी',
        'offline': 'ऑफलाइन'
    },
    gujarati: {
        'hero-title': 'તમારો સ્માર્ટ કૃષિ સહાયક',
        'hero-subtitle': 'તમારી ભાષામાં હવામાન આગાહી, ફસલ ભલામણ, બીમારી ઓળખ અને સરકારી યોજના માહિતી મેળવો.',
        'get-started': 'શરૂ કરો',
        'chat-now': 'હમણાં ચેટ કરો',
        'weather': 'હવામાન',
        'crops': 'ફસલો',
        'diseases': 'બીમારીઓ',
        'features-title': 'મુખ્ય વિશેષતાઓ',
        'weather-prediction': 'હવામાન આગાહી',
        'weather-desc': 'તમારા વિસ્તાર માટે સચોટ વરસાદ અને તાપમાન આગાહી મેળવો',
        'crop-recommendation': 'ફસલ ભલામણ',
        'crop-desc': 'તમારી માટી અને હવામાનના આધારે શ્રેષ્ઠ ફસલ સૂચનો મેળવો',
        'disease-detection': 'બીમારી ઓળખ',
        'disease-desc': 'છોડની બીમારીઓ ઓળખો અને સારવાર સૂચનો મેળવો',
        'market-prices': 'બજાર ભાવ',
        'market-desc': 'વર્તમાન ફસલ કિંમતો અને બજાર વલણો તપાસો',
        'gov-schemes': 'સરકારી યોજનાઓ',
        'gov-desc': 'ઉપલબ્ધ સરકારી યોજનાઓ અને લાભો વિશે જાણો',
        'ai-chatbot': 'AI ચેટબોટ',
        'chatbot-desc': 'હિંદી, ગુજરાતી અથવા અંગ્રેજીમાં તાત્કાલિક જવાબો મેળવો',
        'quick-actions': 'ઝડપી ક્રિયાઓ',
        'check-weather': 'હવામાન તપાસો',
        'recommend-crop': 'ફસલ ભલામણ કરો',
        'detect-disease': 'બીમારી ઓળખો',
        'check-prices': 'કિંમતો તપાસો',
        'soil-type': 'માટીનો પ્રકાર',
        'clay-soil': 'માટીની માટી',
        'sandy-soil': 'રેતાળ માટી',
        'loamy-soil': 'દોમટ માટી',
        'ph-level': 'pH સ્તર',
        'humidity': 'ભેજ (%)',
        'sunlight-hours': 'સૂર્યપ્રકાશ કલાકો',
        'predict-weather': 'હવામાન આગાહી કરો',
        'rainfall-level': 'વરસાદનું સ્તર',
        'low-rainfall': 'ઓછો વરસાદ',
        'medium-rainfall': 'મધ્યમ વરસાદ',
        'high-rainfall': 'વધુ વરસાદ',
        'temperature': 'તાપમાન (°C)',
        'get-recommendations': 'ભલામણો મેળવો',
        'about': 'વિશે',
        'about-desc': 'સ્માર્ટ AI કૃષિ સહાયક કિસાનોને હવામાન આગાહી, ફસલ ભલામણ અને કૃષિ માર્ગદર્શનમાં મદદ કરે છે.',
        'features': 'વિશેષતાઓ',
        'weather-forecast': 'હવામાન આગાહી',
        'crop-suggestions': 'ફસલ સૂચનો',
        'disease-detection': 'બીમારી ઓળખ',
        'market-info': 'બજાર માહિતી',
        'support': 'સહાયતા',
        'support-desc': 'હિંદી, ગુજરાતી અને અંગ્રેજીમાં ઉપલબ્ધ',
        'offline-mode': 'SMS સહાયતા સાથે ઓફલાઇન કામ કરે છે',
        'all-rights': 'બધા અધિકારો સુરક્ષિત.',
        'home': 'ઘર',
        'chat': 'ચેટ',
        'disease': 'બીમારી',
        'offline': 'ઓફલાઇન'
    }
};

// Language change functionality
function changeLanguage() {
    const selector = document.getElementById('language-selector');
    currentLanguage = selector.value;
    updateTranslations();
}

function updateTranslations() {
    const elements = document.querySelectorAll('[data-translate]');
    elements.forEach(element => {
        const key = element.getAttribute('data-translate');
        if (translations[currentLanguage] && translations[currentLanguage][key]) {
            element.textContent = translations[currentLanguage][key];
        }
    });
}

// Modal functionality
function openModal(modalId) {
    document.getElementById(modalId).style.display = 'block';
    document.body.style.overflow = 'hidden';
}

function closeModal(modalId) {
    document.getElementById(modalId).style.display = 'none';
    document.body.style.overflow = 'auto';
}

// Close modal when clicking outside
window.onclick = function(event) {
    const modals = document.querySelectorAll('.modal');
    modals.forEach(modal => {
        if (event.target === modal) {
            modal.style.display = 'none';
            document.body.style.overflow = 'auto';
        }
    });
}

// Feature functions
function openWeatherPrediction() {
    openModal('weather-modal');
}

function openCropRecommendation() {
    openModal('crop-modal');
}

function openDiseaseDetection() {
    window.location.href = '/disease';
}

function openMarketPrices() {
    openModal('market-modal');
    loadMarketPrices();
}

function openGovernmentSchemes() {
    openModal('schemes-modal');
    loadGovernmentSchemes();
}

function openChatbot() {
    window.location.href = '/chatbot';
}

function scrollToSection(sectionId) {
    document.getElementById(sectionId).scrollIntoView({ behavior: 'smooth' });
}

// Weather prediction form
document.getElementById('weather-form')?.addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const formData = {
        soil_type: document.getElementById('soil-type').value,
        ph_level: parseFloat(document.getElementById('ph-level').value),
        humidity: parseFloat(document.getElementById('humidity').value),
        sunlight_hours: parseFloat(document.getElementById('sunlight-hours').value)
    };

    try {
        const response = await fetch('/predict_weather', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        const result = await response.json();
        displayWeatherResult(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('weather-result', 'Failed to predict weather. Please try again.');
    }
});

function displayWeatherResult(result) {
    const resultDiv = document.getElementById('weather-result');
    resultDiv.innerHTML = `
        <h4>Weather Prediction Results</h4>
        <div class="result-item">
            <strong>Predicted Rainfall:</strong> ${result.rainfall} mm
        </div>
        <div class="result-item">
            <strong>Predicted Temperature:</strong> ${result.temperature}°C
        </div>
        <div class="result-item">
            <strong>Recommendation:</strong> Based on the predicted weather, consider planting crops suitable for ${result.rainfall > 50 ? 'high' : result.rainfall > 25 ? 'medium' : 'low'} rainfall conditions.
        </div>
    `;
}

// Crop recommendation form
document.getElementById('crop-form')?.addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const formData = {
        soil_type: document.getElementById('crop-soil-type').value,
        rainfall_level: document.getElementById('rainfall-level').value,
        temperature: parseFloat(document.getElementById('temperature').value)
    };

    try {
        const response = await fetch('/get_crop_recommendations', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(formData)
        });
        
        const result = await response.json();
        displayCropResult(result);
    } catch (error) {
        console.error('Error:', error);
        displayError('crop-result', 'Failed to get crop recommendations. Please try again.');
    }
});

function displayCropResult(result) {
    const resultDiv = document.getElementById('crop-result');
    const recommendations = result.recommendations.map(crop => 
        `<span class="crop-tag">${crop.charAt(0).toUpperCase() + crop.slice(1)}</span>`
    ).join(' ');
    
    resultDiv.innerHTML = `
        <h4>Recommended Crops</h4>
        <div class="crop-recommendations">
            ${recommendations}
        </div>
        <div class="result-item">
            <strong>Soil Type:</strong> ${result.soil_type.replace('_', ' ')}
        </div>
        <div class="result-item">
            <strong>Rainfall Level:</strong> ${result.rainfall_level.replace('_', ' ')}
        </div>
    `;
}

// Market prices loading
async function loadMarketPrices() {
    try {
        const response = await fetch('/get_market_prices');
        const prices = await response.json();
        displayMarketPrices(prices);
    } catch (error) {
        console.error('Error:', error);
        displayError('market-prices-display', 'Failed to load market prices. Please try again.');
    }
}

function displayMarketPrices(prices) {
    const displayDiv = document.getElementById('market-prices-display');
    let html = '<div class="market-prices-grid">';
    
    for (const [crop, data] of Object.entries(prices)) {
        const trendIcon = data.trend === 'up' ? '📈' : data.trend === 'down' ? '📉' : '➡️';
        html += `
            <div class="price-card">
                <h4>${crop.charAt(0).toUpperCase() + crop.slice(1)}</h4>
                <div class="price">₹${data.price}/${data.unit}</div>
                <div class="trend ${data.trend}">
                    ${trendIcon} ${data.change}
                </div>
            </div>
        `;
    }
    
    html += '</div>';
    displayDiv.innerHTML = html;
}

// Government schemes loading
async function loadGovernmentSchemes() {
    try {
        const response = await fetch(`/get_government_schemes?language=${currentLanguage}`);
        const schemes = await response.json();
        displayGovernmentSchemes(schemes);
    } catch (error) {
        console.error('Error:', error);
        displayError('schemes-display', 'Failed to load government schemes. Please try again.');
    }
}

function displayGovernmentSchemes(schemes) {
    const displayDiv = document.getElementById('schemes-display');
    let html = '<div class="schemes-grid">';
    
    for (const [key, scheme] of Object.entries(schemes)) {
        html += `
            <div class="scheme-card">
                <h4>${scheme.name}</h4>
                <p><strong>Description:</strong> ${scheme.description}</p>
                <p><strong>Eligibility:</strong> ${scheme.eligibility}</p>
                <p><strong>Benefits:</strong> ${scheme.benefits}</p>
                <p><strong>How to Apply:</strong> ${scheme.apply}</p>
                <p><strong>Contact:</strong> ${scheme.contact}</p>
            </div>
        `;
    }
    
    html += '</div>';
    displayDiv.innerHTML = html;
}

// Error display function
function displayError(elementId, message) {
    const element = document.getElementById(elementId);
    element.innerHTML = `<div class="error-message">${message}</div>`;
}

// Offline functionality
function checkOnlineStatus() {
    if (!navigator.onLine) {
        showOfflineMessage();
    }
}

function showOfflineMessage() {
    const offlineDiv = document.createElement('div');
    offlineDiv.className = 'offline-banner';
    offlineDiv.innerHTML = `
        <div class="offline-content">
            <i class="fas fa-wifi"></i>
            <span>You're offline. Some features may not work.</span>
            <button onclick="this.parentElement.parentElement.remove()">×</button>
        </div>
    `;
    document.body.insertBefore(offlineDiv, document.body.firstChild);
}

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    updateTranslations();
    checkOnlineStatus();
    
    // Add smooth scrolling to all anchor links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({ behavior: 'smooth' });
            }
        });
    });
    
    // Add loading states to buttons
    document.querySelectorAll('button[type="submit"]').forEach(button => {
        button.addEventListener('click', function() {
            this.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Loading...';
            this.disabled = true;
        });
    });
});

// Add CSS for additional styling
const additionalStyles = `
    .crop-tag {
        display: inline-block;
        background: #4CAF50;
        color: white;
        padding: 4px 8px;
        border-radius: 12px;
        font-size: 0.8rem;
        margin: 2px;
    }
    
    .result-item {
        margin: 10px 0;
        padding: 8px 0;
        border-bottom: 1px solid #eee;
    }
    
    .result-item:last-child {
        border-bottom: none;
    }
    
    .market-prices-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
    }
    
    .price-card {
        background: #f8f9fa;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
        border: 2px solid #e0e0e0;
    }
    
    .price-card h4 {
        color: #2c3e50;
        margin-bottom: 0.5rem;
    }
    
    .price {
        font-size: 1.5rem;
        font-weight: bold;
        color: #4CAF50;
        margin: 0.5rem 0;
    }
    
    .trend {
        font-weight: 500;
    }
    
    .trend.up {
        color: #4CAF50;
    }
    
    .trend.down {
        color: #f44336;
    }
    
    .trend.stable {
        color: #ff9800;
    }
    
    .schemes-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 1.5rem;
    }
    
    .scheme-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 15px;
        border-left: 4px solid #4CAF50;
    }
    
    .scheme-card h4 {
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    
    .scheme-card p {
        margin: 0.5rem 0;
        line-height: 1.5;
    }
    
    .error-message {
        background: #ffebee;
        color: #c62828;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #f44336;
    }
    
    .offline-banner {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        background: #ff9800;
        color: white;
        z-index: 3000;
        padding: 10px;
    }
    
    .offline-content {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 10px;
        max-width: 1200px;
        margin: 0 auto;
    }
    
    .offline-content button {
        background: none;
        border: none;
        color: white;
        font-size: 1.2rem;
        cursor: pointer;
        margin-left: auto;
    }
`;

// Inject additional styles
const styleSheet = document.createElement('style');
styleSheet.textContent = additionalStyles;
document.head.appendChild(styleSheet);

// Update active navigation item
function updateActiveNav() {
    const currentPath = window.location.pathname;
    const navItems = document.querySelectorAll('.top-nav .nav-item');
    
    navItems.forEach(item => {
        item.classList.remove('active');
        const href = item.getAttribute('href');
        if (href === currentPath || (currentPath === '/' && href === '/')) {
            item.classList.add('active');
        }
    });
}

// Initialize the page
document.addEventListener('DOMContentLoaded', function() {
    changeLanguage();
    populateFormWithOfflineData();
    updateActiveNav();
});