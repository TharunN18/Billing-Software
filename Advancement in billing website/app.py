from flask import Flask, render_template, request, jsonify, session, redirect, url_for, send_file, send_from_directory
import mysql.connector
from mysql.connector import Error
from database import get_db_connection, init_database
from config import DB_CONFIG, SECRET_KEY
import hashlib
from datetime import datetime, date
import uuid
import os
from werkzeug.utils import secure_filename
from werkzeug.security import safe_join

app = Flask(__name__)
app.secret_key = SECRET_KEY

# Configure upload folder
UPLOAD_FOLDER = 'static/uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'webp'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 5 * 1024 * 1024  # 5MB max file size

# Create upload folder if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Initialize database on startup
init_database()

# Helper Functions
def hash_password(password):
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()

def get_setting(key, default_value):
    """Get setting value from database"""
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("SELECT setting_value FROM settings WHERE setting_key = %s", (key,))
            result = cursor.fetchone()
            cursor.close()
            conn.close()
            return float(result[0]) if result else default_value
    except:
        pass
    return default_value

def generate_bill_number():
    """Generate unique bill number"""
    return f"BILL-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"

# Routes
@app.route('/')
def index():
    """Home page - redirect to billing"""
    return redirect(url_for('billing'))

@app.route('/billing')
def billing():
    """Billing page"""
    return render_template('billing.html')

@app.route('/manifest.json')
def manifest():
    """PWA Manifest"""
    return send_file('static/manifest.json', mimetype='application/json')

@app.route('/static/js/service-worker.js')
def service_worker():
    """Service Worker"""
    return send_file('static/js/service-worker.js', mimetype='application/javascript')

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    """Admin login"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if username and password:
            hashed_password = hash_password(password)
            try:
                conn = get_db_connection()
                if conn:
                    cursor = conn.cursor(dictionary=True)
                    cursor.execute(
                        "SELECT * FROM admin WHERE username = %s AND password = %s",
                        (username, hashed_password)
                    )
                    admin = cursor.fetchone()
                    cursor.close()
                    conn.close()
                    
                    if admin:
                        session['admin_logged_in'] = True
                        session['admin_username'] = username
                        return redirect(url_for('admin_dashboard'))
                    else:
                        return render_template('admin_login.html', error='Invalid credentials')
            except Error as e:
                return render_template('admin_login.html', error='Database error')
        
        return render_template('admin_login.html', error='Please enter username and password')
    
    return render_template('admin_login.html')

@app.route('/admin/logout')
def admin_logout():
    """Admin logout"""
    session.clear()
    return redirect(url_for('admin_login'))

@app.route('/admin/dashboard')
def admin_dashboard():
    """Admin dashboard"""
    if not session.get('admin_logged_in'):
        return redirect(url_for('admin_login'))
    
    return render_template('admin_dashboard.html')

# API Routes - Food Items
@app.route('/api/food-items', methods=['GET'])
def get_food_items():
    """Get all food items"""
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM food_items ORDER BY name")
            items = cursor.fetchall()
            cursor.close()
            conn.close()
            return jsonify(items)
    except Error as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/food-items', methods=['POST'])
def add_food_item():
    """Add new food item"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    # Handle form data (for image upload) or JSON
    if request.content_type and 'multipart/form-data' in request.content_type:
        name = request.form.get('name')
        price = request.form.get('price')
        category = request.form.get('category', '')
        description = request.form.get('description', '')
        image_path = None
        
        # Handle image upload
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(f"{uuid.uuid4()}_{file.filename}")
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                image_path = f"uploads/{filename}"
    else:
        data = request.json
        name = data.get('name')
        price = data.get('price')
        category = data.get('category', '')
        description = data.get('description', '')
        image_path = data.get('image_path', None)
    
    if not name or not price:
        return jsonify({'error': 'Name and price are required'}), 400
    
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO food_items (name, price, category, description, image_path) VALUES (%s, %s, %s, %s, %s)",
                (name, price, category, description, image_path)
            )
            conn.commit()
            item_id = cursor.lastrowid
            cursor.close()
            conn.close()
            return jsonify({'id': item_id, 'message': 'Food item added successfully', 'image_path': image_path}), 201
    except Error as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/food-items/<int:item_id>', methods=['PUT'])
def update_food_item(item_id):
    """Update food item"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    # Handle form data (for image upload) or JSON
    if request.content_type and 'multipart/form-data' in request.content_type:
        name = request.form.get('name')
        price = request.form.get('price')
        category = request.form.get('category', '')
        description = request.form.get('description', '')
        image_path = request.form.get('image_path', None)
        
        # Handle image upload
        if 'image' in request.files:
            file = request.files['image']
            if file and file.filename != '' and allowed_file(file.filename):
                # Delete old image if exists
                try:
                    conn = get_db_connection()
                    if conn:
                        cursor = conn.cursor()
                        cursor.execute("SELECT image_path FROM food_items WHERE id = %s", (item_id,))
                        old_image = cursor.fetchone()
                        if old_image and old_image[0]:
                            old_path = os.path.join('static', old_image[0])
                            if os.path.exists(old_path):
                                os.remove(old_path)
                        cursor.close()
                        conn.close()
                except:
                    pass
                
                filename = secure_filename(f"{uuid.uuid4()}_{file.filename}")
                filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
                file.save(filepath)
                image_path = f"uploads/{filename}"
    else:
        data = request.json
        name = data.get('name')
        price = data.get('price')
        category = data.get('category', '')
        description = data.get('description', '')
        image_path = data.get('image_path', None)
    
    if not name or not price:
        return jsonify({'error': 'Name and price are required'}), 400
    
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            if image_path:
                cursor.execute(
                    "UPDATE food_items SET name = %s, price = %s, category = %s, description = %s, image_path = %s WHERE id = %s",
                    (name, price, category, description, image_path, item_id)
                )
            else:
                cursor.execute(
                    "UPDATE food_items SET name = %s, price = %s, category = %s, description = %s WHERE id = %s",
                    (name, price, category, description, item_id)
                )
            conn.commit()
            cursor.close()
            conn.close()
            return jsonify({'message': 'Food item updated successfully', 'image_path': image_path})
    except Error as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/food-items/<int:item_id>', methods=['DELETE'])
def delete_food_item(item_id):
    """Delete food item"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM food_items WHERE id = %s", (item_id,))
            conn.commit()
            cursor.close()
            conn.close()
            return jsonify({'message': 'Food item deleted successfully'})
    except Error as e:
        return jsonify({'error': str(e)}), 500

# API Routes - Settings (GST & Discount)
@app.route('/api/settings', methods=['GET'])
def get_settings():
    """Get GST and Discount settings"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM settings")
            settings = {row['setting_key']: row['setting_value'] for row in cursor.fetchall()}
            cursor.close()
            conn.close()
            return jsonify(settings)
    except Error as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/settings', methods=['PUT'])
def update_settings():
    """Update GST and Discount settings"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    data = request.json
    gst = data.get('gst_percentage')
    discount = data.get('discount_percentage')
    
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            if gst is not None:
                cursor.execute(
                    "UPDATE settings SET setting_value = %s WHERE setting_key = 'gst_percentage'",
                    (str(gst),)
                )
            if discount is not None:
                cursor.execute(
                    "UPDATE settings SET setting_value = %s WHERE setting_key = 'discount_percentage'",
                    (str(discount),)
                )
            conn.commit()
            cursor.close()
            conn.close()
            return jsonify({'message': 'Settings updated successfully'})
    except Error as e:
        return jsonify({'error': str(e)}), 500

# API Routes - Bills
@app.route('/api/bills', methods=['POST'])
def create_bill():
    """Create new bill"""
    data = request.json
    items = data.get('items', [])
    gst_percentage = get_setting('gst_percentage', 18)
    discount_percentage = get_setting('discount_percentage', 0)
    
    if not items:
        return jsonify({'error': 'No items in bill'}), 400
    
    # Calculate totals
    subtotal = sum(item['total_price'] for item in items)
    gst_amount = (subtotal * gst_percentage) / 100
    discount_amount = (subtotal * discount_percentage) / 100
    final_amount = subtotal + gst_amount - discount_amount
    
    bill_number = generate_bill_number()
    
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            # Insert bill
            cursor.execute(
                """INSERT INTO bills (bill_number, total_amount, gst_amount, discount_amount, final_amount)
                   VALUES (%s, %s, %s, %s, %s)""",
                (bill_number, subtotal, gst_amount, discount_amount, final_amount)
            )
            bill_id = cursor.lastrowid
            
            # Insert bill items
            for item in items:
                cursor.execute(
                    """INSERT INTO bill_items (bill_id, food_item_id, food_item_name, quantity, unit_price, total_price)
                       VALUES (%s, %s, %s, %s, %s, %s)""",
                    (bill_id, item['id'], item['name'], item['quantity'], item['price'], item['total_price'])
                )
            
            conn.commit()
            cursor.close()
            conn.close()
            return jsonify({
                'bill_id': bill_id,
                'bill_number': bill_number,
                'message': 'Bill created successfully'
            }), 201
    except Error as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bills', methods=['GET'])
def get_bills():
    """Get all bills with optional date filter"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    date_filter = request.args.get('date')
    
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            if date_filter:
                cursor.execute(
                    "SELECT * FROM bills WHERE DATE(created_at) = %s ORDER BY created_at DESC",
                    (date_filter,)
                )
            else:
                cursor.execute("SELECT * FROM bills ORDER BY created_at DESC")
            bills = cursor.fetchall()
            
            # Convert datetime to string for JSON serialization
            for bill in bills:
                if bill['created_at']:
                    bill['created_at'] = bill['created_at'].strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.close()
            conn.close()
            return jsonify(bills)
    except Error as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/bills/<int:bill_id>', methods=['GET'])
def get_bill_details(bill_id):
    """Get bill details with items"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            # Get bill
            cursor.execute("SELECT * FROM bills WHERE id = %s", (bill_id,))
            bill = cursor.fetchone()
            
            if bill:
                # Get bill items
                cursor.execute("SELECT * FROM bill_items WHERE bill_id = %s", (bill_id,))
                items = cursor.fetchall()
                bill['items'] = items
                
                # Convert datetime
                if bill['created_at']:
                    bill['created_at'] = bill['created_at'].strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.close()
            conn.close()
            return jsonify(bill if bill else {'error': 'Bill not found'}), 200 if bill else 404
    except Error as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reports/daily-sales', methods=['GET'])
def get_daily_sales():
    """Get daily sales report"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    date_filter = request.args.get('date', date.today().isoformat())
    
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                """SELECT 
                    COUNT(*) as total_bills,
                    SUM(final_amount) as total_revenue,
                    SUM(total_amount) as total_subtotal,
                    SUM(gst_amount) as total_gst,
                    SUM(discount_amount) as total_discount
                   FROM bills 
                   WHERE DATE(created_at) = %s""",
                (date_filter,)
            )
            report = cursor.fetchone()
            
            # Get all bills for the day
            cursor.execute(
                "SELECT * FROM bills WHERE DATE(created_at) = %s ORDER BY created_at DESC",
                (date_filter,)
            )
            bills = cursor.fetchall()
            
            for bill in bills:
                if bill['created_at']:
                    bill['created_at'] = bill['created_at'].strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.close()
            conn.close()
            
            return jsonify({
                'date': date_filter,
                'summary': report,
                'bills': bills
            })
    except Error as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/reports/total-revenue', methods=['GET'])
def get_total_revenue():
    """Get total revenue across all time"""
    if not session.get('admin_logged_in'):
        return jsonify({'error': 'Unauthorized'}), 401
    
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute(
                """SELECT 
                    COUNT(*) as total_bills,
                    SUM(final_amount) as total_revenue,
                    SUM(total_amount) as total_subtotal,
                    SUM(gst_amount) as total_gst,
                    SUM(discount_amount) as total_discount
                   FROM bills"""
            )
            report = cursor.fetchone()
            cursor.close()
            conn.close()
            return jsonify(report)
    except Error as e:
        return jsonify({'error': str(e)}), 500

# Bill Print Route
@app.route('/bill/<int:bill_id>')
def print_bill(bill_id):
    """Print bill page"""
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM bills WHERE id = %s", (bill_id,))
            bill = cursor.fetchone()
            
            if bill:
                cursor.execute("SELECT * FROM bill_items WHERE bill_id = %s", (bill_id,))
                items = cursor.fetchall()
                
                if bill['created_at']:
                    bill['created_at'] = bill['created_at'].strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.close()
            conn.close()
            return render_template('print_bill.html', bill=bill if bill else None, items=items if bill else [])
    except Error as e:
        return render_template('print_bill.html', bill=None, error=str(e))

# API route to get bill for printing (public access)
@app.route('/api/bills/<int:bill_id>/print', methods=['GET'])
def get_bill_for_print(bill_id):
    """Get bill details for printing (public access)"""
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor(dictionary=True)
            cursor.execute("SELECT * FROM bills WHERE id = %s", (bill_id,))
            bill = cursor.fetchone()
            
            if bill:
                cursor.execute("SELECT * FROM bill_items WHERE bill_id = %s", (bill_id,))
                items = cursor.fetchall()
                bill['items'] = items
                
                if bill['created_at']:
                    bill['created_at'] = bill['created_at'].strftime('%Y-%m-%d %H:%M:%S')
            
            cursor.close()
            conn.close()
            return jsonify(bill if bill else {'error': 'Bill not found'}), 200 if bill else 404
    except Error as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

