// Offline Mode JavaScript
let offlineData = null;

// Offline data storage
const offlineCropData = {
    'wheat': {
        name: 'Wheat',
        season: 'Rabi',
        soil: 'Loamy, Clay',
        temperature: '15-25°C',
        rainfall: '30-60 cm',
        ph: '6.0-7.5',
        planting: 'October-November',
        harvesting: 'March-April',
        tips: 'Requires well-drained soil, avoid waterlogging'
    },
    'rice': {
        name: 'Rice',
        season: 'Kharif',
        soil: 'Clay, Loamy',
        temperature: '20-35°C',
        rainfall: '100-200 cm',
        ph: '5.5-7.0',
        planting: 'June-July',
        harvesting: 'October-November',
        tips: 'Requires standing water, good for waterlogged areas'
    },
    'maize': {
        name: 'Maize',
        season: 'Kharif',
        soil: 'Loamy, Sandy',
        temperature: '18-27°C',
        rainfall: '50-100 cm',
        ph: '6.0-7.0',
        planting: 'June-July',
        harvesting: 'September-October',
        tips: 'Good for areas with moderate rainfall'
    },
    'cotton': {
        name: 'Cotton',
        season: 'Kharif',
        soil: 'Sandy, Loamy',
        temperature: '21-30°C',
        rainfall: '50-100 cm',
        ph: '5.8-8.0',
        planting: 'May-June',
        harvesting: 'October-December',
        tips: 'Requires warm climate, good drainage'
    },
    'sugarcane': {
        name: 'Sugarcane',
        season: 'Kharif',
        soil: 'Loamy, Clay',
        temperature: '20-30°C',
        rainfall: '100-150 cm',
        ph: '6.0-7.5',
        planting: 'February-March',
        harvesting: 'December-March',
        tips: 'Long duration crop, requires consistent moisture'
    }
};

const offlineDiseaseData = {
    'rust': {
        name: 'Rust',
        symptoms: 'Orange or brown spots on leaves, yellowing of leaves',
        treatment: 'Apply fungicide, remove infected leaves, improve air circulation',
        prevention: 'Crop rotation, resistant varieties, proper spacing',
        natural_remedy: 'Neem oil spray, baking soda solution'
    },
    'blight': {
        name: 'Blight',
        symptoms: 'Dark spots on leaves and stems, wilting of plants',
        treatment: 'Copper-based fungicide, remove infected parts',
        prevention: 'Avoid overhead watering, crop rotation, resistant varieties',
        natural_remedy: 'Garlic spray, copper sulfate solution'
    },
    'powdery_mildew': {
        name: 'Powdery Mildew',
        symptoms: 'White powdery coating on leaves, stunted growth',
        treatment: 'Sulfur-based fungicide, improve air circulation',
        prevention: 'Good air circulation, proper spacing, resistant varieties',
        natural_remedy: 'Milk spray, baking soda solution'
    },
    'wilt': {
        name: 'Wilt',
        symptoms: 'Sudden wilting, yellowing of leaves, plant death',
        treatment: 'Remove infected plants, improve soil drainage',
        prevention: 'Use resistant varieties, improve soil drainage, avoid plant stress',
        natural_remedy: 'Trichoderma application, proper irrigation'
    },
    'root_rot': {
        name: 'Root Rot',
        symptoms: 'Wilting, yellowing, stunted growth, root discoloration',
        treatment: 'Improve drainage, reduce watering, apply fungicide to soil',
        prevention: 'Good drainage, avoid overwatering, use well-draining soil',
        natural_remedy: 'Cinnamon powder, proper drainage'
    }
};

const offlineSchemeData = {
    'pm_kisan': {
        name: 'PM Kisan Samman Nidhi',
        description: '₹6000 per year income support',
        eligibility: 'Small and marginal farmers (up to 2 hectares)',
        benefits: 'Direct benefit transfer, 3 installments per year',
        apply: 'Online application on PM Kisan portal',
        contact: '1800-180-1551'
    },
    'kcc': {
        name: 'Kisan Credit Card',
        description: 'Low interest rate loans',
        eligibility: 'All farmers (individual/joint)',
        benefits: '2% interest subsidy, up to ₹3 lakh',
        apply: 'Apply at nearest bank',
        contact: 'Contact bank branch'
    },
    'pmfby': {
        name: 'PM Fasal Bima Yojana',
        description: 'Crop insurance protection',
        eligibility: 'All farmers',
        benefits: 'Compensation for crop loss',
        apply: 'Apply at bank/cooperative society',
        contact: '1800-180-1551'
    },
    'soil_health': {
        name: 'Soil Health Card Scheme',
        description: 'Free soil testing',
        eligibility: 'All farmers',
        benefits: 'Soil quality report',
        apply: 'Apply at agriculture department',
        contact: 'Contact agriculture officer'
    }
};

// Modal functions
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

// Show crop guide
function showCropGuide() {
    openModal('crop-guide-modal');
    const content = document.getElementById('crop-guide-content');
    
    let html = '<div class="crop-guide-grid">';
    for (const [key, crop] of Object.entries(offlineCropData)) {
        html += `
            <div class="crop-card">
                <h4>${crop.name}</h4>
                <div class="crop-details">
                    <p><strong>Season:</strong> ${crop.season}</p>
                    <p><strong>Soil:</strong> ${crop.soil}</p>
                    <p><strong>Temperature:</strong> ${crop.temperature}</p>
                    <p><strong>Rainfall:</strong> ${crop.rainfall}</p>
                    <p><strong>pH:</strong> ${crop.ph}</p>
                    <p><strong>Planting:</strong> ${crop.planting}</p>
                    <p><strong>Harvesting:</strong> ${crop.harvesting}</p>
                    <p><strong>Tips:</strong> ${crop.tips}</p>
                </div>
            </div>
        `;
    }
    html += '</div>';
    content.innerHTML = html;
}

// Show disease database
function showDiseaseDatabase() {
    openModal('disease-modal');
    const content = document.getElementById('disease-content');
    
    let html = '<div class="disease-grid">';
    for (const [key, disease] of Object.entries(offlineDiseaseData)) {
        html += `
            <div class="disease-card">
                <h4>${disease.name}</h4>
                <div class="disease-details">
                    <p><strong>Symptoms:</strong> ${disease.symptoms}</p>
                    <p><strong>Treatment:</strong> ${disease.treatment}</p>
                    <p><strong>Prevention:</strong> ${disease.prevention}</p>
                    <p><strong>Natural Remedy:</strong> ${disease.natural_remedy}</p>
                </div>
            </div>
        `;
    }
    html += '</div>';
    content.innerHTML = html;
}

// Show government schemes
function showGovernmentSchemes() {
    openModal('schemes-modal');
    const content = document.getElementById('schemes-content');
    
    let html = '<div class="schemes-grid">';
    for (const [key, scheme] of Object.entries(offlineSchemeData)) {
        html += `
            <div class="scheme-card">
                <h4>${scheme.name}</h4>
                <div class="scheme-details">
                    <p><strong>Description:</strong> ${scheme.description}</p>
                    <p><strong>Eligibility:</strong> ${scheme.eligibility}</p>
                    <p><strong>Benefits:</strong> ${scheme.benefits}</p>
                    <p><strong>How to Apply:</strong> ${scheme.apply}</p>
                    <p><strong>Contact:</strong> ${scheme.contact}</p>
                </div>
            </div>
        `;
    }
    html += '</div>';
    content.innerHTML = html;
}

// Show SMS service
function showSMSService() {
    openModal('sms-modal');
}

// SMS form handling
document.getElementById('sms-form').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const phoneNumber = document.getElementById('phone-number').value;
    const messageType = document.getElementById('message-type').value;
    const language = document.getElementById('sms-language').value;
    
    // Generate message based on type
    const message = generateSMSMessage(messageType, language);
    
    try {
        const response = await fetch('/send_sms', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                phone_number: phoneNumber,
                message: message,
                language: language
            })
        });
        
        const result = await response.json();
        displaySMSResult(result);
    } catch (error) {
        console.error('Error:', error);
        displaySMSResult({ status: 'error', message: 'Failed to send SMS. Please try again.' });
    }
});

function generateSMSMessage(type, language) {
    const messages = {
        'weather': {
            'english': 'Weather Update: Current conditions are favorable for farming. Check local weather for detailed forecast.',
            'hindi': 'मौसम अपडेट: वर्तमान स्थिति कृषि के लिए अनुकूल है। विस्तृत पूर्वानुमान के लिए स्थानीय मौसम जांचें।',
            'gujarati': 'હવામાન અપડેટ: વર્તમાન પરિસ્થિતિઓ ખેતી માટે અનુકૂળ છે. વિગતવાર આગાહી માટે સ્થાનિક હવામાન તપાસો.'
        },
        'crop-tips': {
            'english': 'Crop Tip: Ensure proper irrigation and soil moisture. Monitor for pests and diseases regularly.',
            'hindi': 'फसल सुझाव: उचित सिंचाई और मिट्टी की नमी सुनिश्चित करें। कीटों और बीमारियों की नियमित निगरानी करें।',
            'gujarati': 'ફસલ ટિપ: યોગ્ય સિંચાઈ અને માટીની ભેજની ખાતરી કરો. કીટકો અને રોગોની નિયમિત નિરીક્ષણ કરો.'
        },
        'disease-info': {
            'english': 'Disease Alert: Watch for signs of rust, blight, and powdery mildew. Apply preventive measures.',
            'hindi': 'बीमारी चेतावनी: जंग, ब्लाइट और पाउडरी मिल्ड्यू के लक्षणों पर नजर रखें। निवारक उपाय करें।',
            'gujarati': 'રોગ ચેતવણી: જંગ, બ્લાઇટ અને પાઉડરી મિલ્ડ્યુના ચિહ્નો માટે જુઓ. નિવારક પગલાં લો.'
        },
        'scheme-info': {
            'english': 'Scheme Info: PM Kisan, KCC, and Fasal Bima schemes available. Contact agriculture office for details.',
            'hindi': 'योजना जानकारी: PM किसान, KCC और फसल बीमा योजनाएं उपलब्ध हैं। विवरण के लिए कृषि कार्यालय से संपर्क करें।',
            'gujarati': 'યોજના માહિતી: PM કિસાન, KCC અને ફસલ બીમા યોજનાઓ ઉપલબ્ધ છે. વિગતો માટે કૃષિ કાર્યાલયનો સંપર્ક કરો.'
        },
        'market-prices': {
            'english': 'Market Update: Check local mandi for current prices. Wheat: ₹2200/qtl, Rice: ₹1800/qtl, Cotton: ₹6500/qtl',
            'hindi': 'बाजार अपडेट: वर्तमान कीमतों के लिए स्थानीय मंडी जांचें। गेहूं: ₹2200/क्विंटल, चावल: ₹1800/क्विंटल, कपास: ₹6500/क्विंटल',
            'gujarati': 'બજાર અપડેટ: વર્તમાન કિંમતો માટે સ્થાનિક મંડી તપાસો. ઘઉં: ₹2200/ક્વિન્ટલ, ચોખા: ₹1800/ક્વિન્ટલ, કપાસ: ₹6500/ક્વિન્ટલ'
        }
    };
    
    return messages[type][language] || messages[type]['english'];
}

function displaySMSResult(result) {
    const resultDiv = document.getElementById('sms-result');
    if (result.status === 'success') {
        resultDiv.innerHTML = `
            <div class="success-message">
                <i class="fas fa-check-circle"></i>
                SMS sent successfully!
            </div>
        `;
    } else {
        resultDiv.innerHTML = `
            <div class="error-message">
                <i class="fas fa-exclamation-circle"></i>
                ${result.message || 'Failed to send SMS'}
            </div>
        `;
    }
}

// Connection check
function checkConnection() {
    if (navigator.onLine) {
        // Redirect to main page if online
        window.location.href = '/';
    } else {
        alert('Still offline. Please check your internet connection.');
    }
}

// Monitor connection status
window.addEventListener('online', function() {
    // Show online notification
    const notification = document.createElement('div');
    notification.className = 'connection-notification online';
    notification.innerHTML = `
        <i class="fas fa-wifi"></i>
        <span>You're back online!</span>
        <button onclick="this.parentElement.remove()">×</button>
    `;
    document.body.insertBefore(notification, document.body.firstChild);
    
    // Auto-redirect after 3 seconds
    setTimeout(() => {
        window.location.href = '/';
    }, 3000);
});

window.addEventListener('offline', function() {
    // Show offline notification
    const notification = document.createElement('div');
    notification.className = 'connection-notification offline';
    notification.innerHTML = `
        <i class="fas fa-wifi-slash"></i>
        <span>You're offline. Using offline mode.</span>
        <button onclick="this.parentElement.remove()">×</button>
    `;
    document.body.insertBefore(notification, document.body.firstChild);
});

// Initialize offline mode
document.addEventListener('DOMContentLoaded', function() {
    // Check if we're offline
    if (!navigator.onLine) {
        console.log('Running in offline mode');
    }
    
    // Load offline data if available
    loadOfflineData();
});

function loadOfflineData() {
    // In a real implementation, this would load cached data
    console.log('Offline data loaded');
}

// Add CSS for offline-specific styling
const offlineStyles = `
    .offline-main {
        margin-top: 80px;
        padding: 2rem 0;
        min-height: calc(100vh - 160px);
    }
    
    .offline-status {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        color: #666;
    }
    
    .status-indicator {
        width: 10px;
        height: 10px;
        border-radius: 50%;
    }
    
    .status-indicator.offline {
        background: #f44336;
    }
    
    .status-indicator.online {
        background: #4CAF50;
    }
    
    .offline-hero {
        text-align: center;
        padding: 3rem 0;
        background: rgba(255, 255, 255, 0.1);
        border-radius: 20px;
        margin-bottom: 2rem;
    }
    
    .offline-icon {
        font-size: 4rem;
        color: #f44336;
        margin-bottom: 1rem;
    }
    
    .offline-hero h2 {
        color: white;
        margin-bottom: 1rem;
    }
    
    .offline-hero p {
        color: rgba(255, 255, 255, 0.9);
        font-size: 1.1rem;
    }
    
    .offline-features h3 {
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        font-size: 1.8rem;
    }
    
    .offline-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 1.5rem;
        margin-bottom: 3rem;
    }
    
    .offline-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
    }
    
    .offline-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
    }
    
    .card-icon {
        width: 60px;
        height: 60px;
        background: linear-gradient(45deg, #4CAF50, #45a049);
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 1rem;
        font-size: 1.5rem;
        color: white;
    }
    
    .offline-card h4 {
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    
    .offline-card p {
        color: #666;
        margin-bottom: 1.5rem;
        line-height: 1.5;
    }
    
    .offline-btn {
        background: #4CAF50;
        color: white;
        border: none;
        border-radius: 25px;
        padding: 10px 20px;
        cursor: pointer;
        transition: all 0.3s ease;
        font-weight: 500;
    }
    
    .offline-btn:hover {
        background: #45a049;
        transform: scale(1.05);
    }
    
    .connection-status {
        margin-top: 3rem;
    }
    
    .status-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
    }
    
    .status-card h4 {
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    
    .status-info {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 0.5rem;
        margin-bottom: 1rem;
    }
    
    .status-card p {
        color: #666;
        margin-bottom: 1.5rem;
    }
    
    .crop-guide-grid,
    .disease-grid,
    .schemes-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 1.5rem;
    }
    
    .crop-card,
    .disease-card,
    .scheme-card {
        background: #f8f9fa;
        border-radius: 15px;
        padding: 1.5rem;
        border-left: 4px solid #4CAF50;
    }
    
    .crop-card h4,
    .disease-card h4,
    .scheme-card h4 {
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    
    .crop-details p,
    .disease-details p,
    .scheme-details p {
        margin: 0.5rem 0;
        line-height: 1.5;
    }
    
    .success-message {
        background: #d4edda;
        color: #155724;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #28a745;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .error-message {
        background: #f8d7da;
        color: #721c24;
        padding: 1rem;
        border-radius: 8px;
        border-left: 4px solid #dc3545;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .connection-notification {
        position: fixed;
        top: 80px;
        left: 50%;
        transform: translateX(-50%);
        background: white;
        padding: 1rem 2rem;
        border-radius: 10px;
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.2);
        display: flex;
        align-items: center;
        gap: 1rem;
        z-index: 3000;
        animation: slideDown 0.3s ease;
    }
    
    .connection-notification.online {
        border-left: 4px solid #4CAF50;
    }
    
    .connection-notification.offline {
        border-left: 4px solid #f44336;
    }
    
    .connection-notification button {
        background: none;
        border: none;
        font-size: 1.2rem;
        cursor: pointer;
        margin-left: auto;
    }
    
    @keyframes slideDown {
        from { transform: translateX(-50%) translateY(-100%); }
        to { transform: translateX(-50%) translateY(0); }
    }
    
    @media (max-width: 768px) {
        .offline-grid {
            grid-template-columns: 1fr;
        }
        
        .crop-guide-grid,
        .disease-grid,
        .schemes-grid {
            grid-template-columns: 1fr;
        }
        
        .connection-notification {
            left: 1rem;
            right: 1rem;
            transform: none;
        }
    }
`;

// Inject offline styles
const offlineStyleSheet = document.createElement('style');
offlineStyleSheet.textContent = offlineStyles;
document.head.appendChild(offlineStyleSheet);
