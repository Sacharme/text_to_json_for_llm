// JavaScript for AI JSON Prompt Builder - pixeldojo.ai style

let currentMode = 'text';
let formData = {};

// Initialize app
document.addEventListener('DOMContentLoaded', () => {
    loadCategories('text');
    setupEventListeners();
});

// Setup event listeners
function setupEventListeners() {
    // Mode buttons
    document.querySelectorAll('.nav-item').forEach(btn => {
        btn.addEventListener('click', (e) => {
            const mode = e.currentTarget.dataset.mode;
            switchMode(mode);
        });
    });

    // Clear button
    document.getElementById('clearBtn').addEventListener('click', clearForm);

    // Copy button
    document.getElementById('copyBtn').addEventListener('click', copyJSON);

    // Download button
    document.getElementById('downloadBtn').addEventListener('click', downloadJSON);
}

// Switch mode
function switchMode(mode) {
    currentMode = mode;
    formData = {};

    // Update active button
    document.querySelectorAll('.nav-item').forEach(btn => {
        btn.classList.remove('active');
    });
    document.querySelector(`[data-mode="${mode}"]`).classList.add('active');

    // Load categories for new mode
    loadCategories(mode);
}

// Load categories from server
async function loadCategories(mode) {
    try {
        const response = await fetch(`/api/categories/${mode}`);
        const categories = await response.json();
        renderForm(categories);
    } catch (error) {
        console.error('Error loading categories:', error);
        showToast('Error loading categories', 'error');
    }
}

// Render form based on categories
function renderForm(categories) {
    const formContent = document.getElementById('formContent');
    formContent.innerHTML = '';

    for (const [categoryName, categoryData] of Object.entries(categories)) {
        const categoryDiv = document.createElement('div');
        categoryDiv.className = 'category';

        const categoryTitle = document.createElement('h3');
        categoryTitle.className = 'category-title';
        categoryTitle.textContent = categoryName;
        categoryDiv.appendChild(categoryTitle);

        // Initialize category in formData
        if (!formData[categoryName]) {
            formData[categoryName] = {};
        }

        // Create fields
        for (const [fieldKey, fieldLabel] of Object.entries(categoryData.fields)) {
            const formGroup = document.createElement('div');
            formGroup.className = 'form-group';

            const label = document.createElement('label');
            label.className = 'form-label';
            label.textContent = fieldLabel;
            formGroup.appendChild(label);

            const input = document.createElement('input');
            input.type = 'text';
            input.className = 'form-input';
            input.placeholder = `Enter ${fieldLabel.toLowerCase()}...`;
            input.dataset.category = categoryName;
            input.dataset.field = fieldKey;

            // Add input event listener
            input.addEventListener('input', (e) => {
                updateFormData(categoryName, fieldKey, e.target.value);
            });

            formGroup.appendChild(input);
            categoryDiv.appendChild(formGroup);
        }

        formContent.appendChild(categoryDiv);
    }

    updateJSON();
    updateFieldCount();
}

// Update form data
function updateFormData(category, field, value) {
    if (!formData[category]) {
        formData[category] = {};
    }
    formData[category][field] = value;
    updateJSON();
    updateFieldCount();
}

// Update JSON output
async function updateJSON() {
    try {
        const response = await fetch('/api/convert', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                mode: currentMode,
                data: formData
            })
        });

        const result = await response.json();
        document.getElementById('jsonOutput').textContent = result.json;
    } catch (error) {
        console.error('Error converting to JSON:', error);
    }
}

// Update field count
function updateFieldCount() {
    let count = 0;
    document.querySelectorAll('.form-input').forEach(input => {
        if (input.value.trim()) {
            count++;
        }
    });
    document.getElementById('fieldCount').textContent = `${count} field${count !== 1 ? 's' : ''}`;
}

// Clear form
function clearForm() {
    formData = {};

    // Clear all inputs
    document.querySelectorAll('.form-input').forEach(input => {
        input.value = '';
    });

    updateJSON();
    updateFieldCount();
    showToast('All fields cleared');
}

// Copy JSON to clipboard
async function copyJSON() {
    const jsonText = document.getElementById('jsonOutput').textContent;

    try {
        await navigator.clipboard.writeText(jsonText);
        showToast('Copied to clipboard!');
    } catch (error) {
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = jsonText;
        textArea.style.position = 'fixed';
        textArea.style.left = '-999999px';
        document.body.appendChild(textArea);
        textArea.select();

        try {
            document.execCommand('copy');
            showToast('Copied to clipboard!');
        } catch (err) {
            console.error('Failed to copy:', err);
            showToast('Failed to copy', 'error');
        }

        document.body.removeChild(textArea);
    }
}

// Download JSON
function downloadJSON() {
    const jsonText = document.getElementById('jsonOutput').textContent;
    const blob = new Blob([jsonText], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${currentMode}_prompt_${Date.now()}.json`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    showToast('JSON downloaded!');
}

// Show toast notification
function showToast(message, type = 'success') {
    const toast = document.getElementById('toast');
    const toastMessage = document.getElementById('toastMessage');

    toastMessage.textContent = message;
    toast.classList.add('show');

    setTimeout(() => {
        toast.classList.remove('show');
    }, 3000);
}
