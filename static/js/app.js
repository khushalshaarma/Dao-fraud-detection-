// ==================== DOM Elements ====================
const analysisForm = document.getElementById('analysisForm');
const campaignText = document.getElementById('campaignText');
const charCount = document.getElementById('charCount');
const documentUpload = document.getElementById('documentUpload');
const uploadBtn = document.getElementById('uploadBtn');
const fileName = document.getElementById('fileName');
const analyzeBtn = document.getElementById('analyzeBtn');

const inputSection = document.getElementById('inputSection');
const resultsSection = document.getElementById('resultsSection');
const loadingOverlay = document.getElementById('loadingOverlay');

const scoreValue = document.getElementById('scoreValue');
const progressFill = document.getElementById('progressFill');
const riskBadge = document.getElementById('riskBadge');
const riskDescription = document.getElementById('riskDescription');
const summaryText = document.getElementById('summaryText');
const flagsList = document.getElementById('flagsList');
const proceedBtn = document.getElementById('proceedBtn');
const newAnalysisBtn = document.getElementById('newAnalysisBtn');

const statusBadge = document.getElementById('statusBadge');
const aiProvider = document.getElementById('aiProvider');
const systemStatus = document.getElementById('systemStatus');

// ==================== Character Counter ====================
campaignText.addEventListener('input', () => {
    const count = campaignText.value.length;
    charCount.textContent = count;
    
    // Visual feedback for length
    if (count < 100) {
        charCount.style.color = 'var(--warning)';
    } else if (count > 500) {
        charCount.style.color = 'var(--success)';
    } else {
        charCount.style.color = 'var(--text-secondary)';
    }
});

// ==================== File Upload Handler ====================
uploadBtn.addEventListener('click', () => {
    documentUpload.click();
});

documentUpload.addEventListener('change', (e) => {
    const file = e.target.files[0];
    if (file) {
        fileName.textContent = file.name;
        fileName.style.color = 'var(--cyber-green)';
        
        // Validate file size (16MB max)
        if (file.size > 16 * 1024 * 1024) {
            showNotification('File too large. Maximum size is 16MB.', 'error');
            documentUpload.value = '';
            fileName.textContent = 'No file chosen';
            fileName.style.color = 'var(--text-secondary)';
        }
        
        // Validate file type
        const validTypes = ['image/png', 'image/jpeg', 'image/jpg', 'application/pdf'];
        if (!validTypes.includes(file.type)) {
            showNotification('Invalid file type. Please upload PNG, JPG, or PDF.', 'error');
            documentUpload.value = '';
            fileName.textContent = 'No file chosen';
            fileName.style.color = 'var(--text-secondary)';
        }
    } else {
        fileName.textContent = 'No file chosen';
        fileName.style.color = 'var(--text-secondary)';
    }
});

// ==================== Form Submission ====================
analysisForm.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    // Validate campaign text
    const text = campaignText.value.trim();
    if (!text) {
        showNotification('Please enter a campaign description.', 'error');
        return;
    }
    
    if (text.length < 50) {
        showNotification('Campaign description is too short. Please provide more details.', 'error');
        return;
    }
    
    // Prepare form data
    const formData = new FormData(analysisForm);
    
    // Show loading
    showLoading();
    updateStatus('Analyzing...', false);
    
    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            body: formData
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const result = await response.json();
        
        if (result.success) {
            displayResults(result);
            updateStatus('Analysis Complete', true);
        } else {
            throw new Error(result.error || 'Analysis failed');
        }
    } catch (error) {
        console.error('Analysis error:', error);
        showNotification(`Analysis failed: ${error.message}`, 'error');
        updateStatus('Error', false);
    } finally {
        hideLoading();
    }
});

// ==================== Display Results ====================
function displayResults(result) {
    // Hide input, show results
    inputSection.style.display = 'none';
    resultsSection.style.display = 'block';
    
    // Scroll to results
    resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    
    // Animate trust score
    const score = result.trust_score;
    animateScore(score);
    
    // Update progress bar
    progressFill.style.width = `${score}%`;
    
    // Set progress bar color based on score
    if (score >= 70) {
        progressFill.style.background = 'linear-gradient(90deg, var(--success), var(--accent-green))';
    } else if (score >= 40) {
        progressFill.style.background = 'linear-gradient(90deg, var(--warning), var(--warning))';
    } else {
        progressFill.style.background = 'linear-gradient(90deg, var(--danger), var(--danger))';
    }
    
    // Update risk badge
    const risk = result.fraud_risk.toLowerCase();
    riskBadge.className = 'risk-badge ' + risk;
    
    const riskIcons = {
        'low': '✅',
        'medium': '⚠️',
        'high': '🚨'
    };
    
    const riskDescriptions = {
        'low': 'Campaign appears legitimate with minimal fraud indicators',
        'medium': 'Some concerns detected - additional verification recommended',
        'high': 'Significant fraud indicators detected - proceed with caution'
    };
    
    riskBadge.innerHTML = `
        <span class="risk-icon">${riskIcons[risk]}</span>
        <span class="risk-text">${result.fraud_risk} Risk</span>
    `;
    riskDescription.textContent = riskDescriptions[risk];
    
    // Update summary
    summaryText.textContent = result.summary;
    
    // Update flags
    flagsList.innerHTML = '';
    result.flags.forEach((flag, index) => {
        const li = document.createElement('li');
        li.textContent = flag;
        li.style.animationDelay = `${index * 0.1}s`;
        flagsList.appendChild(li);
    });
    
    // Update proceed button
    if (result.can_proceed) {
        proceedBtn.disabled = false;
        proceedBtn.title = 'Campaign meets criteria for DAO voting';
    } else {
        proceedBtn.disabled = true;
        proceedBtn.title = 'Campaign does not meet criteria - trust score must be > 70 or risk must be Low';
    }
    
    // Log metadata
    if (result.ai_score !== undefined) {
        console.log('Analysis Metadata:', {
            ai_score: result.ai_score,
            heuristic_adjustment: result.heuristic_adjustment,
            final_score: result.trust_score
        });
    }
}

// ==================== Animate Score ====================
function animateScore(targetScore) {
    let currentScore = 0;
    const increment = targetScore / 50; // 50 steps
    const duration = 1500; // 1.5 seconds
    const stepTime = duration / 50;
    
    const timer = setInterval(() => {
        currentScore += increment;
        if (currentScore >= targetScore) {
            currentScore = targetScore;
            clearInterval(timer);
        }
        scoreValue.textContent = Math.round(currentScore);
    }, stepTime);
}

// ==================== New Analysis Button ====================
newAnalysisBtn.addEventListener('click', () => {
    // Reset form
    analysisForm.reset();
    campaignText.value = '';
    charCount.textContent = '0';
    fileName.textContent = 'No file chosen';
    fileName.style.color = 'var(--text-secondary)';
    
    // Show input, hide results
    inputSection.style.display = 'block';
    resultsSection.style.display = 'none';
    
    // Scroll to top
    inputSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    
    updateStatus('Ready', true);
});

// ==================== Proceed Button ====================
proceedBtn.addEventListener('click', () => {
    // Mock DAO voting redirect
    showNotification('Proceeding to DAO Voting Platform...', 'success');
    
    // In a real application, this would redirect to the DAO voting interface
    setTimeout(() => {
        alert('🗳️ Campaign Approved for DAO Voting!\n\nIn a production environment, this would redirect to the decentralized voting interface where DAO members can review and vote on this campaign.');
    }, 1000);
});

// ==================== Utility Functions ====================
function showLoading() {
    loadingOverlay.style.display = 'flex';
    analyzeBtn.disabled = true;
}

function hideLoading() {
    loadingOverlay.style.display = 'none';
    analyzeBtn.disabled = false;
}

function updateStatus(status, success) {
    systemStatus.textContent = status;
    const dot = statusBadge.querySelector('.status-dot');
    
    if (success) {
        statusBadge.style.background = 'rgba(0, 217, 163, 0.1)';
        statusBadge.style.borderColor = 'var(--success)';
        dot.style.background = 'var(--success)';
    } else {
        statusBadge.style.background = 'rgba(255, 176, 32, 0.1)';
        statusBadge.style.borderColor = 'var(--warning)';
        dot.style.background = 'var(--warning)';
    }
}

function showNotification(message, type = 'info') {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    
    // Style notification
    Object.assign(notification.style, {
        position: 'fixed',
        top: '20px',
        right: '20px',
        padding: '16px 24px',
        background: type === 'error' ? 'rgba(255, 71, 87, 0.95)' : 
                    type === 'success' ? 'rgba(0, 217, 163, 0.95)' : 
                    'rgba(0, 102, 255, 0.95)',
        color: 'white',
        borderRadius: '12px',
        boxShadow: '0 8px 32px rgba(0, 0, 0, 0.3)',
        zIndex: '10000',
        fontWeight: '500',
        backdropFilter: 'blur(16px)',
        animation: 'slideInRight 0.3s ease-out'
    });
    
    document.body.appendChild(notification);
    
    // Remove after 4 seconds
    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s ease-out';
        setTimeout(() => notification.remove(), 300);
    }, 4000);
}

// Add notification animations
const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from {
            transform: translateX(400px);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOutRight {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(400px);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);

// ==================== Initialize ====================
async function initialize() {
    try {
        // Fetch system health
        const response = await fetch('/health');
        const health = await response.json();
        
        aiProvider.textContent = health.ai_provider.toUpperCase();
        updateStatus('Ready', true);
        
    } catch (error) {
        console.error('Failed to fetch system status:', error);
        aiProvider.textContent = 'Unknown';
        updateStatus('Error', false);
    }
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', initialize);

// ==================== Form Validation ====================
campaignText.addEventListener('blur', () => {
    const text = campaignText.value.trim();
    if (text && text.length < 50) {
        campaignText.style.borderColor = 'var(--warning)';
    } else if (text) {
        campaignText.style.borderColor = 'var(--success)';
    }
});

campaignText.addEventListener('focus', () => {
    campaignText.style.borderColor = 'var(--cyber-green)';
});

// ==================== Keyboard Shortcuts ====================
document.addEventListener('keydown', (e) => {
    // Ctrl/Cmd + Enter to submit form
    if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        if (inputSection.style.display !== 'none') {
            analysisForm.dispatchEvent(new Event('submit'));
        }
    }
    
    // Escape to start new analysis
    if (e.key === 'Escape' && resultsSection.style.display !== 'none') {
        newAnalysisBtn.click();
    }
});

// ==================== Prevent form resubmission ====================
window.addEventListener('beforeunload', (e) => {
    if (loadingOverlay.style.display === 'flex') {
        e.preventDefault();
        e.returnValue = 'Analysis in progress. Are you sure you want to leave?';
    }
});
