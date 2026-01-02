// Admin Dashboard JavaScript

let currentEditingItemId = null;

// Initialize
document.addEventListener('DOMContentLoaded', function() {
    loadFoodItems();
    loadSettings();
    loadBills();
    loadTotalRevenue();
    
    // Set today's date as default for reports
    document.getElementById('reportDate').value = new Date().toISOString().split('T')[0];
    loadDailyReport();
});

// Load Food Items
async function loadFoodItems() {
    try {
        const response = await fetch('/api/food-items');
        const items = await response.json();
        displayFoodItems(items);
    } catch (error) {
        console.error('Error loading food items:', error);
        document.getElementById('foodItemsTable').innerHTML = 
            '<tr><td colspan="6" class="text-center text-danger">Error loading food items</td></tr>';
    }
}

// Display Food Items
function displayFoodItems(items) {
    const tbody = document.getElementById('foodItemsTable');
    
    if (items.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="text-center text-muted">No food items. Add your first item!</td></tr>';
        return;
    }
    
    tbody.innerHTML = items.map(item => {
        const imageUrl = item.image_path ? `/static/${item.image_path}` : 'https://via.placeholder.com/50x50?text=No+Image';
        return `
        <tr>
            <td>${item.id}</td>
            <td><img src="${imageUrl}" alt="${escapeHtml(item.name)}" style="width: 50px; height: 50px; object-fit: cover; border-radius: 4px;" onerror="this.src='https://via.placeholder.com/50x50?text=No+Image'"></td>
            <td>${escapeHtml(item.name)}</td>
            <td>₹${parseFloat(item.price).toFixed(2)}</td>
            <td>${escapeHtml(item.category || '-')}</td>
            <td>${escapeHtml((item.description || '-').substring(0, 30))}${item.description && item.description.length > 30 ? '...' : ''}</td>
            <td>
                <button class="btn btn-sm btn-primary" onclick="editItem(${item.id})">
                    <i class="bi bi-pencil"></i> Edit
                </button>
                <button class="btn btn-sm btn-danger" onclick="deleteItem(${item.id}, '${escapeHtml(item.name)}')">
                    <i class="bi bi-trash"></i> Delete
                </button>
            </td>
        </tr>
    `;
    }).join('');
}

// Add Item Modal
document.getElementById('addItemModal').addEventListener('hidden.bs.modal', function() {
    document.getElementById('itemForm').reset();
    document.getElementById('itemId').value = '';
    document.getElementById('itemImagePath').value = '';
    document.getElementById('imagePreview').innerHTML = '';
    currentEditingItemId = null;
    document.getElementById('itemModalTitle').textContent = 'Add Food Item';
});

// Preview Image
function previewImage(input) {
    const preview = document.getElementById('imagePreview');
    preview.innerHTML = '';
    
    if (input.files && input.files[0]) {
        const reader = new FileReader();
        reader.onload = function(e) {
            preview.innerHTML = `<img src="${e.target.result}" style="max-width: 200px; max-height: 200px; border-radius: 8px; margin-top: 10px;">`;
        };
        reader.readAsDataURL(input.files[0]);
    }
}

// Save Item
async function saveItem() {
    const name = document.getElementById('itemName').value.trim();
    const price = document.getElementById('itemPrice').value;
    const category = document.getElementById('itemCategory').value.trim();
    const description = document.getElementById('itemDescription').value.trim();
    const itemId = document.getElementById('itemId').value;
    const imageFile = document.getElementById('itemImage').files[0];
    const existingImagePath = document.getElementById('itemImagePath').value;
    
    if (!name || !price) {
        alert('Name and price are required');
        return;
    }
    
    const url = itemId ? `/api/food-items/${itemId}` : '/api/food-items';
    const method = itemId ? 'PUT' : 'POST';
    
    try {
        let response;
        
        // If image file is selected, use FormData
        if (imageFile) {
            const formData = new FormData();
            formData.append('name', name);
            formData.append('price', price);
            formData.append('category', category);
            formData.append('description', description);
            formData.append('image', imageFile);
            if (existingImagePath) {
                formData.append('image_path', existingImagePath);
            }
            
            response = await fetch(url, {
                method: method,
                body: formData
            });
        } else {
            // Use JSON if no image
            response = await fetch(url, {
                method: method,
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    name,
                    price: parseFloat(price),
                    category,
                    description,
                    image_path: existingImagePath || null
                })
            });
        }
        
        const result = await response.json();
        
        if (response.ok) {
            const modal = bootstrap.Modal.getInstance(document.getElementById('addItemModal'));
            modal.hide();
            loadFoodItems();
            alert('Item saved successfully!');
        } else {
            alert('Error: ' + (result.error || 'Unknown error'));
        }
    } catch (error) {
        console.error('Error saving item:', error);
        alert('Error saving item. Please try again.');
    }
}

// Edit Item
async function editItem(itemId) {
    try {
        const response = await fetch('/api/food-items');
        const items = await response.json();
        const item = items.find(i => i.id === itemId);
        
        if (item) {
            document.getElementById('itemId').value = item.id;
            document.getElementById('itemName').value = item.name;
            document.getElementById('itemPrice').value = item.price;
            document.getElementById('itemCategory').value = item.category || '';
            document.getElementById('itemDescription').value = item.description || '';
            document.getElementById('itemImagePath').value = item.image_path || '';
            document.getElementById('itemModalTitle').textContent = 'Edit Food Item';
            currentEditingItemId = itemId;
            
            // Show existing image if available
            const preview = document.getElementById('imagePreview');
            if (item.image_path) {
                preview.innerHTML = `<img src="/static/${item.image_path}" style="max-width: 200px; max-height: 200px; border-radius: 8px; margin-top: 10px;">`;
            } else {
                preview.innerHTML = '';
            }
            
            const modal = new bootstrap.Modal(document.getElementById('addItemModal'));
            modal.show();
        }
    } catch (error) {
        console.error('Error loading item:', error);
        alert('Error loading item details');
    }
}

// Delete Item
async function deleteItem(itemId, itemName) {
    if (!confirm(`Are you sure you want to delete "${itemName}"?`)) {
        return;
    }
    
    try {
        const response = await fetch(`/api/food-items/${itemId}`, {
            method: 'DELETE'
        });
        
        const result = await response.json();
        
        if (response.ok) {
            loadFoodItems();
            alert('Item deleted successfully!');
        } else {
            alert('Error: ' + (result.error || 'Unknown error'));
        }
    } catch (error) {
        console.error('Error deleting item:', error);
        alert('Error deleting item. Please try again.');
    }
}

// Load Settings
async function loadSettings() {
    try {
        const response = await fetch('/api/settings');
        if (response.ok) {
            const settings = await response.json();
            document.getElementById('gstPercentage').value = settings.gst_percentage || 18;
            document.getElementById('discountPercentage').value = settings.discount_percentage || 0;
        }
    } catch (error) {
        console.error('Error loading settings:', error);
    }
}

// Save Settings
document.getElementById('settingsForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const gst = parseFloat(document.getElementById('gstPercentage').value);
    const discount = parseFloat(document.getElementById('discountPercentage').value);
    
    if (gst < 0 || gst > 100 || discount < 0 || discount > 100) {
        alert('GST and Discount must be between 0 and 100');
        return;
    }
    
    try {
        const response = await fetch('/api/settings', {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                gst_percentage: gst,
                discount_percentage: discount
            })
        });
        
        const result = await response.json();
        
        if (response.ok) {
            alert('Settings saved successfully!');
        } else {
            alert('Error: ' + (result.error || 'Unknown error'));
        }
    } catch (error) {
        console.error('Error saving settings:', error);
        alert('Error saving settings. Please try again.');
    }
});

// Load Daily Report
async function loadDailyReport() {
    const date = document.getElementById('reportDate').value || new Date().toISOString().split('T')[0];
    
    try {
        const response = await fetch(`/api/reports/daily-sales?date=${date}`);
        const report = await response.json();
        
        if (response.ok) {
            displayDailyReport(report);
        } else {
            document.getElementById('dailyReportContent').innerHTML = 
                '<div class="alert alert-danger">Error loading report</div>';
        }
    } catch (error) {
        console.error('Error loading daily report:', error);
        document.getElementById('dailyReportContent').innerHTML = 
            '<div class="alert alert-danger">Error loading report</div>';
    }
}

// Display Daily Report
function displayDailyReport(report) {
    const summary = report.summary;
    const bills = report.bills || [];
    
    const html = `
        <div class="row mb-4">
            <div class="col-md-3">
                <div class="report-card">
                    <h6>Total Bills</h6>
                    <div class="value">${summary.total_bills || 0}</div>
                </div>
            </div>
            <div class="col-md-3">
                <div class="report-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
                    <h6>Total Revenue</h6>
                    <div class="value">₹${(summary.total_revenue || 0).toFixed(2)}</div>
                </div>
            </div>
            <div class="col-md-3">
                <div class="report-card" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
                    <h6>Total GST</h6>
                    <div class="value">₹${(summary.total_gst || 0).toFixed(2)}</div>
                </div>
            </div>
            <div class="col-md-3">
                <div class="report-card" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
                    <h6>Total Discount</h6>
                    <div class="value">₹${(summary.total_discount || 0).toFixed(2)}</div>
                </div>
            </div>
        </div>
        <h6>Bills for ${report.date}</h6>
        <div class="table-responsive">
            <table class="table table-sm">
                <thead>
                    <tr>
                        <th>Bill Number</th>
                        <th>Time</th>
                        <th>Total</th>
                        <th>Actions</th>
                    </tr>
                </thead>
                <tbody>
                    ${bills.length > 0 ? bills.map(bill => `
                        <tr>
                            <td>${bill.bill_number}</td>
                            <td>${bill.created_at}</td>
                            <td>₹${parseFloat(bill.final_amount).toFixed(2)}</td>
                            <td>
                                <button class="btn btn-sm btn-info" onclick="viewBillDetails(${bill.id})">
                                    <i class="bi bi-eye"></i> View
                                </button>
                            </td>
                        </tr>
                    `).join('') : '<tr><td colspan="4" class="text-center text-muted">No bills for this date</td></tr>'}
                </tbody>
            </table>
        </div>
    `;
    
    document.getElementById('dailyReportContent').innerHTML = html;
}

// Load Total Revenue
async function loadTotalRevenue() {
    try {
        const response = await fetch('/api/reports/total-revenue');
        const report = await response.json();
        
        if (response.ok) {
            displayTotalRevenue(report);
        } else {
            document.getElementById('totalRevenueContent').innerHTML = 
                '<div class="alert alert-danger">Error loading revenue</div>';
        }
    } catch (error) {
        console.error('Error loading total revenue:', error);
        document.getElementById('totalRevenueContent').innerHTML = 
            '<div class="alert alert-danger">Error loading revenue</div>';
    }
}

// Display Total Revenue
function displayTotalRevenue(report) {
    const html = `
        <div class="row">
            <div class="col-md-4 mb-3">
                <div class="card bg-primary text-white">
                    <div class="card-body text-center">
                        <h6>Total Bills</h6>
                        <h3>${report.total_bills || 0}</h3>
                    </div>
                </div>
            </div>
            <div class="col-md-4 mb-3">
                <div class="card bg-success text-white">
                    <div class="card-body text-center">
                        <h6>Total Revenue</h6>
                        <h3>₹${(report.total_revenue || 0).toFixed(2)}</h3>
                    </div>
                </div>
            </div>
            <div class="col-md-4 mb-3">
                <div class="card bg-info text-white">
                    <div class="card-body text-center">
                        <h6>Average Bill</h6>
                        <h3>₹${report.total_bills > 0 ? (report.total_revenue / report.total_bills).toFixed(2) : '0.00'}</h3>
                    </div>
                </div>
            </div>
        </div>
    `;
    
    document.getElementById('totalRevenueContent').innerHTML = html;
}

// Load Bills
async function loadBills() {
    const dateFilter = document.getElementById('billDateFilter').value;
    const url = dateFilter ? `/api/bills?date=${dateFilter}` : '/api/bills';
    
    try {
        const response = await fetch(url);
        const bills = await response.json();
        
        if (response.ok) {
            displayBills(bills);
        } else {
            document.getElementById('billsTable').innerHTML = 
                '<tr><td colspan="7" class="text-center text-danger">Error loading bills</td></tr>';
        }
    } catch (error) {
        console.error('Error loading bills:', error);
        document.getElementById('billsTable').innerHTML = 
            '<tr><td colspan="7" class="text-center text-danger">Error loading bills</td></tr>';
    }
}

// Display Bills
function displayBills(bills) {
    const tbody = document.getElementById('billsTable');
    
    if (bills.length === 0) {
        tbody.innerHTML = '<tr><td colspan="7" class="text-center text-muted">No bills found</td></tr>';
        return;
    }
    
    tbody.innerHTML = bills.map(bill => `
        <tr>
            <td>${bill.bill_number}</td>
            <td>${bill.created_at}</td>
            <td>₹${parseFloat(bill.total_amount).toFixed(2)}</td>
            <td>₹${parseFloat(bill.gst_amount).toFixed(2)}</td>
            <td>₹${parseFloat(bill.discount_amount).toFixed(2)}</td>
            <td><strong>₹${parseFloat(bill.final_amount).toFixed(2)}</strong></td>
            <td>
                <button class="btn btn-sm btn-info" onclick="viewBillDetails(${bill.id})">
                    <i class="bi bi-eye"></i> View Details
                </button>
            </td>
        </tr>
    `).join('');
}

// View Bill Details
async function viewBillDetails(billId) {
    try {
        const response = await fetch(`/api/bills/${billId}`);
        const bill = await response.json();
        
        if (response.ok && bill.id) {
            const itemsHtml = bill.items.map(item => `
                <tr>
                    <td>${escapeHtml(item.food_item_name)}</td>
                    <td>${item.quantity}</td>
                    <td>₹${parseFloat(item.unit_price).toFixed(2)}</td>
                    <td>₹${parseFloat(item.total_price).toFixed(2)}</td>
                </tr>
            `).join('');
            
            const html = `
                <div class="mb-3">
                    <strong>Bill Number:</strong> ${bill.bill_number}<br>
                    <strong>Date & Time:</strong> ${bill.created_at}
                </div>
                <table class="table table-bordered">
                    <thead>
                        <tr>
                            <th>Item</th>
                            <th>Quantity</th>
                            <th>Unit Price</th>
                            <th>Total</th>
                        </tr>
                    </thead>
                    <tbody>
                        ${itemsHtml}
                    </tbody>
                </table>
                <div class="mt-3">
                    <div class="d-flex justify-content-between">
                        <span>Subtotal:</span>
                        <span>₹${parseFloat(bill.total_amount).toFixed(2)}</span>
                    </div>
                    <div class="d-flex justify-content-between">
                        <span>GST:</span>
                        <span>₹${parseFloat(bill.gst_amount).toFixed(2)}</span>
                    </div>
                    <div class="d-flex justify-content-between">
                        <span>Discount:</span>
                        <span>₹${parseFloat(bill.discount_amount).toFixed(2)}</span>
                    </div>
                    <hr>
                    <div class="d-flex justify-content-between">
                        <strong>Final Amount:</strong>
                        <strong>₹${parseFloat(bill.final_amount).toFixed(2)}</strong>
                    </div>
                </div>
                <div class="mt-3">
                    <a href="/bill/${billId}" target="_blank" class="btn btn-primary">
                        <i class="bi bi-printer"></i> Print/Download Bill
                    </a>
                </div>
            `;
            
            document.getElementById('billDetailsContent').innerHTML = html;
            const modal = new bootstrap.Modal(document.getElementById('billDetailsModal'));
            modal.show();
        } else {
            alert('Bill not found');
        }
    } catch (error) {
        console.error('Error loading bill details:', error);
        alert('Error loading bill details');
    }
}

// Utility: Escape HTML
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

