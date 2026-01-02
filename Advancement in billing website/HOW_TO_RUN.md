# 🚀 How to Run the Restaurant Billing System

## Quick Start (5 Steps)

### Step 1: Install Python Dependencies
Open terminal/command prompt in the project folder and run:
```bash
pip install -r requirements.txt
```

### Step 2: Configure MySQL Password
1. Open `config.py` file
2. Find line 5: `'password': '',`
3. Add your MySQL password between the quotes:
   ```python
   'password': 'your_mysql_password',
   ```
   Example: `'password': 'mypassword123',`

### Step 3: Make Sure MySQL is Running
- MySQL server must be running on your computer
- If not installed, download from: https://dev.mysql.com/downloads/

### Step 4: Initialize Database
Run this command:
```bash
python database.py
```
You should see: **"Database initialized successfully!"**

### Step 5: Start the Application
Run this command:
```bash
python app.py
```
You should see: **"Running on http://127.0.0.1:5000"**

## 🌐 Access the Application

1. **Open your web browser**
2. **Go to:** `http://localhost:5000`
3. **For Admin Panel:** Click "Admin Login" or go to `http://localhost:5000/admin/login`
   - Username: `admin`
   - Password: `admin123`

## ✅ What You Should See

- **Billing Page**: Food items selection interface
- **Admin Login**: Login page for admin access
- **Admin Dashboard**: After login, you'll see tabs for:
  - Food Items Management
  - Settings (GST & Discount)
  - Reports
  - All Bills

## 🐛 Troubleshooting

### Error: "Error connecting to MySQL"
**Solution:**
- Check if MySQL server is running
- Verify password in `config.py` is correct
- Test MySQL connection: `mysql -u root -p`

### Error: "ModuleNotFoundError: No module named 'flask'"
**Solution:**
```bash
pip install flask mysql-connector-python
```

### Error: "Port 5000 already in use"
**Solution:**
- Close other applications using port 5000, OR
- Edit `app.py` last line, change to:
  ```python
  app.run(debug=True, host='0.0.0.0', port=5001)
  ```
- Then access at: `http://localhost:5001`

### Error: "Database doesn't exist"
**Solution:**
- Run `python database.py` again
- Check MySQL is running

## 📋 Complete Command Sequence

Copy and paste these commands one by one:

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Initialize database (after configuring password in config.py)
python database.py

# 3. Run the application
python app.py
```

## 🎯 First Time Setup Checklist

- [ ] Python 3.8+ installed
- [ ] MySQL installed and running
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] MySQL password added in `config.py`
- [ ] Database initialized (`python database.py`)
- [ ] Application started (`python app.py`)
- [ ] Browser opened to `http://localhost:5000`

## 💡 Tips

- Keep the terminal window open while the app is running
- Press `Ctrl+C` in terminal to stop the server
- Admin credentials are in `config.py` (change them for security!)
- All data is stored in MySQL database `restaurant_billing`

---

**That's it! Your Restaurant Billing System is now running! 🎉**

