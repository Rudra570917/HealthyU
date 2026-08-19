// Fitness Onboarding JavaScript

let currentStep = 1;
const totalSteps = 4;

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    // BMI calculation on input
    const heightInput = document.getElementById('height');
    const weightInput = document.getElementById('weight');
    const ageInput = document.getElementById('age');
    
    // Input restrictions - only allow numbers and one decimal point
    const restrictToNumbers = (e, allowDecimal = true) => {
        const char = e.key;
        const currentValue = e.target.value;
        
        // Allow control keys
        if (e.ctrlKey || e.metaKey || ['Backspace', 'Delete', 'ArrowLeft', 'ArrowRight', 'Tab'].includes(char)) {
            return;
        }
        
        // Allow only numbers
        if (!/^\d$/.test(char)) {
            // Allow decimal point only if enabled and not already present
            if (allowDecimal && char === '.' && !currentValue.includes('.')) {
                return;
            }
            e.preventDefault();
        }
    };
    
    // Restrict age to numbers only (no decimals)
    if (ageInput) {
        ageInput.addEventListener('keydown', (e) => restrictToNumbers(e, false));
        ageInput.addEventListener('paste', (e) => {
            e.preventDefault();
            const pastedText = (e.clipboardData || window.clipboardData).getData('text');
            const cleanedText = pastedText.replace(/[^\d]/g, '');
            document.execCommand('insertText', false, cleanedText);
        });
    }
    
    // Restrict height to numbers and one decimal
    if (heightInput) {
        heightInput.addEventListener('keydown', (e) => restrictToNumbers(e, true));
        heightInput.addEventListener('paste', (e) => {
            e.preventDefault();
            const pastedText = (e.clipboardData || window.clipboardData).getData('text');
            const cleanedText = pastedText.replace(/[^\d.]/g, '');
            // Ensure only one decimal point
            const parts = cleanedText.split('.');
            const finalText = parts.length > 1 ? parts[0] + '.' + parts.slice(1).join('') : cleanedText;
            document.execCommand('insertText', false, finalText);
        });
        heightInput.addEventListener('input', calculateBMI);
    }
    
    // Restrict weight to numbers and one decimal
    if (weightInput) {
        weightInput.addEventListener('keydown', (e) => restrictToNumbers(e, true));
        weightInput.addEventListener('paste', (e) => {
            e.preventDefault();
            const pastedText = (e.clipboardData || window.clipboardData).getData('text');
            const cleanedText = pastedText.replace(/[^\d.]/g, '');
            // Ensure only one decimal point
            const parts = cleanedText.split('.');
            const finalText = parts.length > 1 ? parts[0] + '.' + parts.slice(1).join('') : cleanedText;
            document.execCommand('insertText', false, finalText);
        });
        weightInput.addEventListener('input', calculateBMI);
    }
    
    // Calculate on load if values exist
    if (heightInput && weightInput && heightInput.value && weightInput.value) {
        calculateBMI();
    }
    
    // Form validation
    const form = document.getElementById('onboardingForm');
    if (form) {
        form.addEventListener('submit', validateForm);
    }
});

// Calculate and display BMI
function calculateBMI() {
    const height = parseFloat(document.getElementById('height').value);
    const weight = parseFloat(document.getElementById('weight').value);
    
    if (height > 0 && weight > 0) {
        const heightInMeters = height / 100;
        const bmi = (weight / (heightInMeters * heightInMeters)).toFixed(1);
        
        document.getElementById('bmiValue').textContent = bmi;
        
        let category = '';
        let color = '';
        
        if (bmi < 18.5) {
            category = 'Underweight';
            color = '#3b82f6';
        } else if (bmi < 25) {
            category = 'Normal Weight';
            color = '#10b981';
        } else if (bmi < 30) {
            category = 'Overweight';
            color = '#f59e0b';
        } else {
            category = 'Obese';
            color = '#ef4444';
        }
        
        const categoryElement = document.getElementById('bmiCategory');
        categoryElement.textContent = category;
        categoryElement.style.color = color;
        
        document.getElementById('bmiValue').style.color = color;
    } else {
        document.getElementById('bmiValue').textContent = '--';
        document.getElementById('bmiCategory').textContent = 'Enter your details';
        document.getElementById('bmiCategory').style.color = '#666';
    }
}

// Navigate to next step
function nextStep() {
    // Validate current step
    if (!validateCurrentStep()) {
        return;
    }
    
    if (currentStep < totalSteps) {
        // Hide current step
        document.querySelector(`.form-step[data-step="${currentStep}"]`).classList.remove('active');
        document.querySelector(`.progress-step[data-step="${currentStep}"]`).classList.remove('active');
        
        // Show next step
        currentStep++;
        document.querySelector(`.form-step[data-step="${currentStep}"]`).classList.add('active');
        document.querySelector(`.progress-step[data-step="${currentStep}"]`).classList.add('active');
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }
}

// Navigate to previous step
function prevStep() {
    if (currentStep > 1) {
        // Hide current step
        document.querySelector(`.form-step[data-step="${currentStep}"]`).classList.remove('active');
        document.querySelector(`.progress-step[data-step="${currentStep}"]`).classList.remove('active');
        
        // Show previous step
        currentStep--;
        document.querySelector(`.form-step[data-step="${currentStep}"]`).classList.add('active');
        document.querySelector(`.progress-step[data-step="${currentStep}"]`).classList.add('active');
        
        // Scroll to top
        window.scrollTo({ top: 0, behavior: 'smooth' });
    }
}

// Validate current step
function validateCurrentStep() {
    if (currentStep === 1) {
        // Validate physical metrics
        const height = parseFloat(document.getElementById('height').value);
        const weight = parseFloat(document.getElementById('weight').value);
        const age = parseInt(document.getElementById('age').value);
        const gender = document.getElementById('gender').value;
        
        if (!height || isNaN(height) || height < 100 || height > 250) {
            showError('Please enter a valid height between 100-250 cm');
            return false;
        }
        
        if (!weight || isNaN(weight) || weight < 30 || weight > 300) {
            showError('Please enter a valid weight between 30-300 kg');
            return false;
        }
        
        if (!age || isNaN(age) || age < 10 || age > 120) {
            showError('Please enter a valid age between 10-120 years');
            return false;
        }
        
        if (!gender) {
            showError('Please select your gender');
            return false;
        }
    } else if (currentStep === 2) {
        // Validate experience
        const experience = document.querySelector('input[name="experience"]:checked');
        
        if (!experience) {
            showError('Please select your fitness experience level');
            return false;
        }
    } else if (currentStep === 3) {
        // Validate goals
        const goal = document.querySelector('input[name="fitness_goal"]:checked');
        
        if (!goal) {
            showError('Please select your fitness goal');
            return false;
        }
    } else if (currentStep === 4) {
        // Validate schedule
        const schedule = document.querySelectorAll('input[name="weekly_schedule"]:checked');
        
        if (schedule.length === 0) {
            showError('Please select at least one workout day');
            return false;
        }
    }
    
    return true;
}

// Validate entire form before submission
function validateForm(e) {
    // Validate all steps
    for (let step = 1; step <= totalSteps; step++) {
        currentStep = step;
        if (!validateCurrentStep()) {
            e.preventDefault();
            
            // Navigate to the invalid step
            document.querySelectorAll('.form-step').forEach(el => el.classList.remove('active'));
            document.querySelectorAll('.progress-step').forEach(el => el.classList.remove('active'));
            document.querySelector(`.form-step[data-step="${step}"]`).classList.add('active');
            document.querySelector(`.progress-step[data-step="${step}"]`).classList.add('active');
            
            window.scrollTo({ top: 0, behavior: 'smooth' });
            return false;
        }
    }
    
    return true;
}

// Show error message
function showError(message) {
    // Remove existing error if any
    const existingError = document.querySelector('.step-error');
    if (existingError) {
        existingError.remove();
    }
    
    // Create error element
    const errorDiv = document.createElement('div');
    errorDiv.className = 'step-error';
    errorDiv.style.cssText = `
        background: #fee;
        color: #c33;
        padding: 12px 15px;
        margin-bottom: 20px;
        border-radius: 8px;
        border-left: 4px solid #c33;
        animation: slideDown 0.3s ease;
    `;
    errorDiv.textContent = message;
    
    // Insert at the top of current step
    const currentStepElement = document.querySelector(`.form-step[data-step="${currentStep}"]`);
    currentStepElement.insertBefore(errorDiv, currentStepElement.firstChild);
    
    // Auto-remove after 5 seconds
    setTimeout(() => {
        if (errorDiv.parentNode) {
            errorDiv.style.animation = 'slideUp 0.3s ease';
            setTimeout(() => errorDiv.remove(), 300);
        }
    }, 5000);
}

// Add CSS animation for error
const style = document.createElement('style');
style.textContent = `
    @keyframes slideDown {
        from {
            opacity: 0;
            transform: translateY(-10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes slideUp {
        from {
            opacity: 1;
            transform: translateY(0);
        }
        to {
            opacity: 0;
            transform: translateY(-10px);
        }
    }
`;
document.head.appendChild(style);
