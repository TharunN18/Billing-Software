// Billing System JavaScript - Enhanced with Category Grouping

let foodItems = [];
let selectedItems = [];
let gstPercentage = 18;
let discountPercentage = 0;
let currentBillId = null;
let currentCategory = 'all';
let categories = [];

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    loadFoodItems();
    loadSettings();
    setupSearch();
});

// Load Food Items
async function loadFoodItems() {
    try {
        const response = await fetch('/api/food-items');
        foodItems = await response.json();
        
        // Extract unique categories
        categories = [...new Set(foodItems.map(item => item.category || 'Uncategorized'))].sort();
        createCategoryTabs();
        displayFoodItems(foodItems);
    } catch (error) {
        console.error('Error loading food items:', error);
        document.getElementById('foodItemsList').innerHTML = 
            '<div class="col-12"><div class="alert alert-danger">Error loading food items</div></div>';
    }
}

// Create Category Tabs
function createCategoryTabs() {
    const tabsContainer = document.getElementById('categoryTabs');
    const allTab = tabsContainer.querySelector('[data-category="all"]');
    
    // Clear existing tabs except "All"
    const existingTabs = tabsContainer.querySelectorAll('.category-tab:not([data-category="all"])');
    existingTabs.forEach(tab => tab.remove());
    
    // Add category tabs
    categories.forEach(category => {
        const tab = document.createElement('button');
        tab.className = 'category-tab';
        tab.setAttribute('data-category', category);
        tab.onclick = () => filterByCategory(category);
        
        // Get icon based on category
        const icon = getCategoryIcon(category);
        tab.innerHTML = `${icon} ${category}`;
        
        tabsContainer.appendChild(tab);
    });
}

// Get Category Icon
function getCategoryIcon(category) {
    const icons = {
        'Drinks': '<i class="bi bi-cup-hot"></i>',
        'South Indian Breakfast': '<i class="bi bi-egg-fried"></i>',
        'Lunch - Veg': '<i class="bi bi-bowl"></i>',
        'Fried Rice - Veg': '<i class="bi bi-rice"></i>',
        'Fried Rice - Non Veg': '<i class="bi bi-rice"></i>',
        'Biryani': '<i class="bi bi-fire"></i>',
        'Non Veg Main Course': '<i class="bi bi-droplet"></i>',
        'Starters': '<i class="bi bi-stars"></i>',
        'Desserts': '<i class="bi bi-cake"></i>',
        'Snacks': '<i class="bi bi-bag"></i>',
        'Roti/Naan': '<i class="bi bi-circle"></i>',
        'Soups': '<i class="bi bi-thermometer"></i>'
    };
    return icons[category] || '<i class="bi bi-grid"></i>';
}

// Filter by Category
function filterByCategory(category) {
    currentCategory = category;
    
    // Update active tab
    document.querySelectorAll('.category-tab').forEach(tab => {
        tab.classList.remove('active');
        if (tab.getAttribute('data-category') === category) {
            tab.classList.add('active');
        }
    });
    
    // Filter and display items
    let filteredItems = foodItems;
    if (category !== 'all') {
        filteredItems = foodItems.filter(item => item.category === category);
    }
    
    displayFoodItems(filteredItems);
}

// Display Food Items - Grouped by Category
function displayFoodItems(items) {
    const container = document.getElementById('foodItemsList');
    
    if (items.length === 0) {
        container.innerHTML = '<div class="col-12"><div class="empty-state"><i class="bi bi-inbox"></i><p>No items found</p></div></div>';
        return;
    }
    
    // Group items by category
    const groupedItems = {};
    items.forEach(item => {
        const category = item.category || 'Uncategorized';
        if (!groupedItems[category]) {
            groupedItems[category] = [];
        }
        groupedItems[category].push(item);
    });
    
    // Build HTML with category sections
    let html = '';
    
    Object.keys(groupedItems).sort().forEach(category => {
        const categoryItems = groupedItems[category];
        const icon = getCategoryIcon(category);
        
        html += `
            <div class="category-section" data-category="${category}">
                <div class="category-header">
                    <h4 class="category-title">
                        ${icon}
                        <span>${category}</span>
                        <span class="category-count">${categoryItems.length} items</span>
                    </h4>
                </div>
                <div class="row g-3 category-items">
        `;
        
        categoryItems.forEach(item => {
            const imageUrl = item.image_path ? `/static/${item.image_path}` : 'https://via.placeholder.com/200x150/667eea/ffffff?text=' + encodeURIComponent(item.name.substring(0, 10));
            const isSelected = selectedItems.find(si => si.id === item.id);
            
            html += `
                <div class="col-6 col-md-4 col-lg-3">
                    <div class="food-item-card ${isSelected ? 'selected' : ''}" onclick="selectItem(${item.id})">
                        <div class="food-item-badge">₹${parseFloat(item.price).toFixed(2)}</div>
                        <div class="food-item-image">
                            <img src="${imageUrl}" alt="${escapeHtml(item.name)}" 
                                 onerror="this.src='https://via.placeholder.com/200x150/667eea/ffffff?text=' + encodeURIComponent('${escapeHtml(item.name.substring(0, 10))}')">
                            <div class="food-item-overlay">
                                <i class="bi bi-plus-circle"></i>
                            </div>
                        </div>
                        <div class="food-item-info">
                            <h6 class="food-item-name">${escapeHtml(item.name)}</h6>
                            ${item.description ? `<p class="food-item-desc">${escapeHtml(item.description)}</p>` : ''}
                        </div>
                        ${isSelected ? `<div class="selected-badge"><i class="bi bi-check-circle-fill"></i> ${isSelected.quantity}x</div>` : ''}
                    </div>
                </div>
            `;
        });
        
        html += `
                </div>
            </div>
        `;
    });
    
    container.innerHTML = html;
    
    // Add scroll animations
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, { threshold: 0.1 });
    
    document.querySelectorAll('.category-section').forEach(section => {
        section.style.opacity = '0';
        section.style.transform = 'translateY(20px)';
        section.style.transition = 'all 0.5s ease';
        observer.observe(section);
    });
}

// Select Item
function selectItem(itemId) {
    const item = foodItems.find(i => i.id === itemId);
    if (!item) return;
    
    const existingItem = selectedItems.find(i => i.id === itemId);
    if (existingItem) {
        existingItem.quantity += 1;
        existingItem.total_price = existingItem.quantity * existingItem.price;
    } else {
        selectedItems.push({
            id: item.id,
            name: item.name,
            price: parseFloat(item.price),
            quantity: 1,
            total_price: parseFloat(item.price)
        });
    }
    
    // Add visual feedback
    const card = event.target.closest('.food-item-card');
    if (card) {
        card.classList.add('selected');
        card.style.transform = 'scale(0.95)';
        setTimeout(() => {
            card.style.transform = '';
        }, 200);
    }
    
    updateSelectedItemsDisplay();
    calculateBill();
    
    // Update display to show selected badge
    displayFoodItems(currentCategory === 'all' ? foodItems : foodItems.filter(item => item.category === currentCategory));
}

// Update Selected Items Display
function updateSelectedItemsDisplay() {
    const container = document.getElementById('selectedItems');
    const itemCount = selectedItems.reduce((sum, item) => sum + item.quantity, 0);
    document.getElementById('itemCount').textContent = itemCount;
    
    if (selectedItems.length === 0) {
        container.innerHTML = `
            <div class="empty-cart">
                <i class="bi bi-cart-x"></i>
                <p class="text-muted">No items selected</p>
            </div>
        `;
        document.getElementById('generateBill').disabled = true;
        return;
    }
    
    document.getElementById('generateBill').disabled = false;
    
    container.innerHTML = selectedItems.map((item, index) => `
        <div class="selected-item animate-in">
            <div class="selected-item-content">
                <div class="selected-item-info">
                    <strong class="selected-item-name">${escapeHtml(item.name)}</strong>
                    <div class="selected-item-details">
                        <span class="price">₹${item.price.toFixed(2)}</span>
                        <span class="multiply">×</span>
                        <span class="quantity">${item.quantity}</span>
                        <span class="equals">=</span>
                        <span class="total">₹${item.total_price.toFixed(2)}</span>
                    </div>
                </div>
                <div class="quantity-controls">
                    <button onclick="decreaseQuantity(${index})" class="qty-btn qty-decrease" title="Decrease">
                        <i class="bi bi-dash"></i>
                    </button>
                    <span class="quantity-display">${item.quantity}</span>
                    <button onclick="increaseQuantity(${index})" class="qty-btn qty-increase" title="Increase">
                        <i class="bi bi-plus"></i>
                    </button>
                    <button onclick="removeItem(${index})" class="qty-btn qty-remove" title="Remove">
                        <i class="bi bi-trash"></i>
                    </button>
                </div>
            </div>
        </div>
    `).join('');
}

// Increase Quantity
function increaseQuantity(index) {
    event.stopPropagation();
    selectedItems[index].quantity += 1;
    selectedItems[index].total_price = selectedItems[index].quantity * selectedItems[index].price;
    updateSelectedItemsDisplay();
    calculateBill();
    displayFoodItems(currentCategory === 'all' ? foodItems : foodItems.filter(item => item.category === currentCategory));
}

// Decrease Quantity
function decreaseQuantity(index) {
    event.stopPropagation();
    if (selectedItems[index].quantity > 1) {
        selectedItems[index].quantity -= 1;
        selectedItems[index].total_price = selectedItems[index].quantity * selectedItems[index].price;
        updateSelectedItemsDisplay();
        calculateBill();
        displayFoodItems(currentCategory === 'all' ? foodItems : foodItems.filter(item => item.category === currentCategory));
    } else {
        removeItem(index);
    }
}

// Remove Item
function removeItem(index) {
    event.stopPropagation();
    selectedItems.splice(index, 1);
    updateSelectedItemsDisplay();
    calculateBill();
    displayFoodItems(currentCategory === 'all' ? foodItems : foodItems.filter(item => item.category === currentCategory));
}

// Calculate Bill
function calculateBill() {
    const subtotal = selectedItems.reduce((sum, item) => sum + item.total_price, 0);
    const gstAmount = (subtotal * gstPercentage) / 100;
    const discountAmount = (subtotal * discountPercentage) / 100;
    const totalAmount = subtotal + gstAmount - discountAmount;
    
    document.getElementById('subtotal').textContent = `₹${subtotal.toFixed(2)}`;
    document.getElementById('gstAmount').textContent = `₹${gstAmount.toFixed(2)}`;
    document.getElementById('discountAmount').textContent = `-₹${discountAmount.toFixed(2)}`;
    document.getElementById('totalAmount').textContent = `₹${totalAmount.toFixed(2)}`;
}

// Generate Bill
document.getElementById('generateBill').addEventListener('click', async function() {
    if (selectedItems.length === 0) {
        alert('Please select at least one item');
        return;
    }
    
    const button = this;
    button.disabled = true;
    button.innerHTML = '<span class="spinner-border spinner-border-sm"></span> Generating...';
    
    try {
        const response = await fetch('/api/bills', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                items: selectedItems
            })
        });
        
        const result = await response.json();
        
        if (response.ok) {
            currentBillId = result.bill_id;
            
            document.getElementById('billNumberDisplay').textContent = result.bill_number;
            const totalAmount = selectedItems.reduce((sum, item) => sum + item.total_price, 0);
            const gstAmount = (totalAmount * gstPercentage) / 100;
            const discountAmount = (totalAmount * discountPercentage) / 100;
            const finalAmount = totalAmount + gstAmount - discountAmount;
            document.getElementById('billTotalDisplay').textContent = finalAmount.toFixed(2);
            
            const modal = new bootstrap.Modal(document.getElementById('billSuccessModal'));
            modal.show();
            
            selectedItems = [];
            updateSelectedItemsDisplay();
            calculateBill();
            displayFoodItems(currentCategory === 'all' ? foodItems : foodItems.filter(item => item.category === currentCategory));
        } else {
            alert('Error generating bill: ' + (result.error || 'Unknown error'));
        }
    } catch (error) {
        console.error('Error generating bill:', error);
        alert('Error generating bill. Please try again.');
    } finally {
        button.disabled = false;
        button.innerHTML = '<i class="bi bi-receipt"></i> Generate Bill';
    }
});

// Setup Search
function setupSearch() {
    const searchInput = document.getElementById('searchItems');
    const clearBtn = document.getElementById('clearSearchBtn');
    
    searchInput.addEventListener('input', function() {
        const searchTerm = this.value.toLowerCase();
        
        if (searchTerm.length > 0) {
            clearBtn.style.display = 'block';
            const filteredItems = foodItems.filter(item => 
                item.name.toLowerCase().includes(searchTerm) ||
                (item.category && item.category.toLowerCase().includes(searchTerm)) ||
                (item.description && item.description.toLowerCase().includes(searchTerm))
            );
            displayFoodItems(filteredItems);
        } else {
            clearBtn.style.display = 'none';
            filterByCategory(currentCategory);
        }
    });
}

// Clear Search
function clearSearch() {
    document.getElementById('searchItems').value = '';
    document.getElementById('clearSearchBtn').style.display = 'none';
    filterByCategory(currentCategory);
}

// Print Bill
function printBill() {
    if (currentBillId) {
        window.open(`/bill/${currentBillId}`, '_blank');
    }
}

// Download Bill
function downloadBill() {
    if (currentBillId) {
        window.open(`/bill/${currentBillId}`, '_blank');
    }
}

// Utility: Escape HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
