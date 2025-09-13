// Plant Disease Detection JavaScript
let currentLanguage = 'english';
let selectedFile = null;

// Disease database
const diseaseDatabase = {
    'rust': {
        name: 'Rust',
        symptoms: 'Orange or brown spots on leaves, yellowing of leaves, premature leaf drop',
        treatment: 'Apply fungicide containing copper or sulfur, remove infected leaves, improve air circulation',
        prevention: 'Crop rotation, resistant varieties, proper spacing, avoid overhead watering',
        natural_remedy: 'Neem oil spray, baking soda solution (1 tsp per liter water), garlic spray'
    },
    'blight': {
        name: 'Blight',
        symptoms: 'Dark spots on leaves and stems, wilting of plants, rapid plant death',
        treatment: 'Copper-based fungicide, remove infected parts immediately, avoid overhead watering',
        prevention: 'Crop rotation, resistant varieties, proper spacing, good drainage',
        natural_remedy: 'Garlic spray, copper sulfate solution, compost tea'
    },
    'powdery_mildew': {
        name: 'Powdery Mildew',
        symptoms: 'White powdery coating on leaves, stunted growth, leaf distortion',
        treatment: 'Sulfur-based fungicide, improve air circulation, reduce humidity',
        prevention: 'Good air circulation, proper spacing, resistant varieties, avoid overcrowding',
        natural_remedy: 'Milk spray (1:10 ratio), baking soda solution, neem oil'
    },
    'wilt': {
        name: 'Wilt',
        symptoms: 'Sudden wilting, yellowing of leaves, plant death, vascular discoloration',
        treatment: 'Remove infected plants immediately, improve soil drainage, use resistant varieties',
        prevention: 'Use resistant varieties, improve soil drainage, avoid plant stress, proper irrigation',
        natural_remedy: 'Trichoderma application, proper irrigation, soil solarization'
    },
    'root_rot': {
        name: 'Root Rot',
        symptoms: 'Wilting, yellowing, stunted growth, root discoloration, plant collapse',
        treatment: 'Improve drainage, reduce watering, apply fungicide to soil, remove affected plants',
        prevention: 'Good drainage, avoid overwatering, use well-draining soil, proper spacing',
        natural_remedy: 'Cinnamon powder, proper drainage, beneficial bacteria'
    },
    'healthy': {
        name: 'Healthy Plant',
        symptoms: 'No visible disease symptoms, normal growth, green leaves',
        treatment: 'Continue regular care and maintenance',
        prevention: 'Maintain good plant health, proper nutrition, regular monitoring',
        natural_remedy: 'Regular watering, proper nutrition, good soil health'
    }
};

// Language change functionality
function changeLanguage() {
    const selector = document.getElementById('language-selector');
    currentLanguage = selector.value;
    updateTranslations();
}

function updateTranslations() {
    // Update UI elements based on language
    const elements = document.querySelectorAll('[data-translate]');
    elements.forEach(element => {
        const key = element.getAttribute('data-translate');
        // Add translation logic here if needed
    });
}

// File upload handling
document.getElementById('image-input').addEventListener('change', function(e) {
    const file = e.target.files[0];
    if (file) {
        selectedFile = file;
        showImagePreview(file);
    }
});

// Drag and drop functionality
const uploadArea = document.getElementById('upload-area');

uploadArea.addEventListener('dragover', function(e) {
    e.preventDefault();
    uploadArea.classList.add('drag-over');
});

uploadArea.addEventListener('dragleave', function(e) {
    e.preventDefault();
    uploadArea.classList.remove('drag-over');
});

uploadArea.addEventListener('drop', function(e) {
    e.preventDefault();
    uploadArea.classList.remove('drag-over');
    
    const files = e.dataTransfer.files;
    if (files.length > 0) {
        selectedFile = files[0];
        showImagePreview(files[0]);
    }
});

function showImagePreview(file) {
    const reader = new FileReader();
    reader.onload = function(e) {
        document.getElementById('preview-img').src = e.target.result;
        document.getElementById('upload-area').style.display = 'none';
        document.getElementById('image-preview').style.display = 'block';
    };
    reader.readAsDataURL(file);
}

function clearImage() {
    selectedFile = null;
    document.getElementById('image-input').value = '';
    document.getElementById('upload-area').style.display = 'block';
    document.getElementById('image-preview').style.display = 'none';
    document.getElementById('results-section').style.display = 'none';
}

// Disease detection
async function detectDisease() {
    if (!selectedFile) {
        alert('Please select an image first.');
        return;
    }
    
    const formData = new FormData();
    formData.append('file', selectedFile);
    
    // Show loading state
    const detectBtn = document.querySelector('.btn-primary');
    const originalText = detectBtn.innerHTML;
    detectBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Detecting...';
    detectBtn.disabled = true;
    
    try {
        const response = await fetch('/detect_disease', {
            method: 'POST',
            body: formData
        });
        
        const result = await response.json();
        displayResults(result);
        
    } catch (error) {
        console.error('Error:', error);
        alert('Error detecting disease. Please try again.');
    } finally {
        // Reset button state
        detectBtn.innerHTML = originalText;
        detectBtn.disabled = false;
    }
}

function displayResults(result) {
    const disease = result.disease;
    const confidence = result.confidence;
    const diseaseInfo = diseaseDatabase[disease] || diseaseDatabase['healthy'];
    
    // Update result elements
    document.getElementById('disease-name').textContent = diseaseInfo.name;
    document.getElementById('confidence').textContent = `Confidence: ${confidence}%`;
    document.getElementById('symptoms').textContent = diseaseInfo.symptoms;
    document.getElementById('treatment').textContent = diseaseInfo.treatment;
    document.getElementById('prevention').textContent = diseaseInfo.prevention;
    document.getElementById('natural-remedy').textContent = diseaseInfo.natural_remedy;
    
    // Update severity bar
    const severity = Math.min(100, Math.max(0, confidence));
    document.getElementById('severity-fill').style.width = `${severity}%`;
    
    // Show results section
    document.getElementById('results-section').style.display = 'block';
    
    // Scroll to results
    document.getElementById('results-section').scrollIntoView({ behavior: 'smooth' });
}

// Load disease database
function loadDiseaseDatabase() {
    const diseaseGrid = document.getElementById('disease-grid');
    let html = '';
    
    for (const [key, disease] of Object.entries(diseaseDatabase)) {
        if (key === 'healthy') continue; // Skip healthy in the database view
        
        html += `
            <div class="disease-card" onclick="showDiseaseDetails('${key}')">
                <div class="disease-icon">
                    <i class="fas fa-bug"></i>
                </div>
                <h4>${disease.name}</h4>
                <p>${disease.symptoms.substring(0, 100)}...</p>
                <button class="view-details-btn">View Details</button>
            </div>
        `;
    }
    
    diseaseGrid.innerHTML = html;
}

function showDiseaseDetails(diseaseKey) {
    const disease = diseaseDatabase[diseaseKey];
    
    // Create modal or update existing content
    const modal = document.createElement('div');
    modal.className = 'modal';
    modal.innerHTML = `
        <div class="modal-content">
            <div class="modal-header">
                <h3>${disease.name}</h3>
                <span class="close" onclick="this.parentElement.parentElement.parentElement.remove()">&times;</span>
            </div>
            <div class="modal-body">
                <div class="disease-details">
                    <div class="detail-section">
                        <h5><i class="fas fa-exclamation-triangle"></i> Symptoms</h5>
                        <p>${disease.symptoms}</p>
                    </div>
                    <div class="detail-section">
                        <h5><i class="fas fa-pills"></i> Treatment</h5>
                        <p>${disease.treatment}</p>
                    </div>
                    <div class="detail-section">
                        <h5><i class="fas fa-shield-alt"></i> Prevention</h5>
                        <p>${disease.prevention}</p>
                    </div>
                    <div class="detail-section">
                        <h5><i class="fas fa-leaf"></i> Natural Remedies</h5>
                        <p>${disease.natural_remedy}</p>
                    </div>
                </div>
            </div>
        </div>
    `;
    
    document.body.appendChild(modal);
    modal.style.display = 'block';
}

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    loadDiseaseDatabase();
    updateTranslations();
});

// Add CSS for disease-specific styling
const diseaseStyles = `
    .disease-main {
        margin-top: 80px;
        padding: 2rem 0;
        min-height: calc(100vh - 160px);
    }
    
    .disease-hero {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 3rem;
        align-items: center;
        padding: 3rem 0;
        margin-bottom: 3rem;
    }
    
    .hero-content h2 {
        font-size: 2.5rem;
        font-weight: 700;
        color: white;
        margin-bottom: 1rem;
        line-height: 1.2;
    }
    
    .hero-content p {
        font-size: 1.2rem;
        color: rgba(255, 255, 255, 0.9);
        line-height: 1.6;
    }
    
    .disease-icons {
        display: flex;
        justify-content: center;
        gap: 2rem;
    }
    
    .disease-icon {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
    }
    
    .disease-icon:hover {
        transform: translateY(-10px);
    }
    
    .disease-icon i {
        font-size: 3rem;
        color: #4CAF50;
        margin-bottom: 1rem;
    }
    
    .disease-icon span {
        font-weight: 600;
        color: #2c3e50;
    }
    
    .upload-section {
        margin-bottom: 3rem;
    }
    
    .upload-container {
        max-width: 600px;
        margin: 0 auto;
    }
    
    .upload-area {
        border: 3px dashed #4CAF50;
        border-radius: 20px;
        padding: 3rem;
        text-align: center;
        background: rgba(255, 255, 255, 0.95);
        transition: all 0.3s ease;
        cursor: pointer;
    }
    
    .upload-area:hover,
    .upload-area.drag-over {
        border-color: #45a049;
        background: rgba(76, 175, 80, 0.1);
    }
    
    .upload-content i {
        font-size: 4rem;
        color: #4CAF50;
        margin-bottom: 1rem;
    }
    
    .upload-content h3 {
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    
    .upload-content p {
        color: #666;
        margin-bottom: 2rem;
    }
    
    .upload-btn {
        background: #4CAF50;
        color: white;
        border: none;
        border-radius: 25px;
        padding: 12px 24px;
        font-size: 1rem;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .upload-btn:hover {
        background: #45a049;
        transform: scale(1.05);
    }
    
    .image-preview {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 2rem;
        text-align: center;
    }
    
    .image-preview img {
        max-width: 100%;
        max-height: 400px;
        border-radius: 15px;
        margin-bottom: 1rem;
    }
    
    .preview-actions {
        display: flex;
        gap: 1rem;
        justify-content: center;
    }
    
    .results-section {
        margin-bottom: 3rem;
    }
    
    .results-container {
        max-width: 800px;
        margin: 0 auto;
    }
    
    .results-container h3 {
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        font-size: 2rem;
    }
    
    .result-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
    }
    
    .result-header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 2rem;
        padding-bottom: 1rem;
        border-bottom: 2px solid #e0e0e0;
    }
    
    .disease-info h4 {
        color: #2c3e50;
        font-size: 1.5rem;
        margin-bottom: 0.5rem;
    }
    
    .confidence {
        background: #4CAF50;
        color: white;
        padding: 4px 12px;
        border-radius: 15px;
        font-size: 0.9rem;
        font-weight: 500;
    }
    
    .severity-indicator {
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    
    .severity-label {
        font-weight: 500;
        color: #2c3e50;
    }
    
    .severity-bar {
        width: 100px;
        height: 8px;
        background: #e0e0e0;
        border-radius: 4px;
        overflow: hidden;
    }
    
    .severity-fill {
        height: 100%;
        background: linear-gradient(90deg, #4CAF50, #ff9800, #f44336);
        transition: width 0.3s ease;
    }
    
    .result-details {
        display: grid;
        gap: 1.5rem;
    }
    
    .detail-section {
        background: #f8f9fa;
        border-radius: 15px;
        padding: 1.5rem;
        border-left: 4px solid #4CAF50;
    }
    
    .detail-section h5 {
        color: #2c3e50;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 0.5rem;
    }
    
    .detail-section h5 i {
        color: #4CAF50;
    }
    
    .detail-section p {
        color: #666;
        line-height: 1.6;
        margin: 0;
    }
    
    .disease-database {
        margin-bottom: 3rem;
    }
    
    .disease-database h3 {
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        font-size: 2rem;
    }
    
    .disease-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
        gap: 1.5rem;
    }
    
    .disease-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 1.5rem;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s ease;
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
    }
    
    .disease-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
    }
    
    .disease-card .disease-icon {
        width: 60px;
        height: 60px;
        background: #f44336;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        margin: 0 auto 1rem;
        font-size: 1.5rem;
        color: white;
    }
    
    .disease-card h4 {
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    
    .disease-card p {
        color: #666;
        margin-bottom: 1.5rem;
        line-height: 1.5;
    }
    
    .view-details-btn {
        background: #4CAF50;
        color: white;
        border: none;
        border-radius: 20px;
        padding: 8px 16px;
        cursor: pointer;
        transition: all 0.3s ease;
    }
    
    .view-details-btn:hover {
        background: #45a049;
    }
    
    .tips-section {
        margin-bottom: 3rem;
    }
    
    .tips-section h3 {
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        font-size: 2rem;
    }
    
    .tips-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
        gap: 1.5rem;
    }
    
    .tip-card {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 15px;
        padding: 2rem;
        text-align: center;
        box-shadow: 0 5px 20px rgba(0, 0, 0, 0.1);
        transition: all 0.3s ease;
    }
    
    .tip-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
    }
    
    .tip-card i {
        font-size: 3rem;
        color: #4CAF50;
        margin-bottom: 1rem;
    }
    
    .tip-card h4 {
        color: #2c3e50;
        margin-bottom: 1rem;
    }
    
    .tip-card p {
        color: #666;
        line-height: 1.5;
    }
    
    @media (max-width: 768px) {
        .disease-hero {
            grid-template-columns: 1fr;
            text-align: center;
        }
        
        .disease-icons {
            flex-direction: column;
            align-items: center;
        }
        
        .result-header {
            flex-direction: column;
            gap: 1rem;
            text-align: center;
        }
        
        .preview-actions {
            flex-direction: column;
        }
    }
`;

// Inject disease styles
const diseaseStyleSheet = document.createElement('style');
diseaseStyleSheet.textContent = diseaseStyles;
document.head.appendChild(diseaseStyleSheet);
