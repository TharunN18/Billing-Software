# Quick Setup Guide

## 🚀 Quick Start (5 Minutes)

### Step 1: Install MySQL
- Download and install MySQL from [mysql.com](https://dev.mysql.com/downloads/)
- Remember your MySQL root password

### Step 2: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Database
1. Open `config.py`
2. Update the MySQL password:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'YOUR_MYSQL_PASSWORD',  # ← Change this
    'database': 'restaurant_billing'
}
```

### Step 4: Initialize Database
```bash
python database.py
```
You should see: "Database initialized successfully!"

### Step 5: Run the Application
```bash
python app.py
```

### Step 6: Open in Browser
- Go to: `http://localhost:5000`
- Admin Login: `admin` / `admin123`

## ✅ Verification Checklist

- [ ] MySQL is installed and running
- [ ] Python dependencies installed (`pip install -r requirements.txt`)
- [ ] Database password updated in `config.py`
- [ ] Database initialized (`python database.py` - no errors)
- [ ] Application runs (`python app.py` - shows "Running on http://...")
- [ ] Can access billing page in browser
- [ ] Can login to admin panel

## 🐛 Common Issues

**"Error connecting to MySQL"**
- Check MySQL is running
- Verify password in `config.py`
- Try: `mysql -u root -p` to test connection

**"ModuleNotFoundError: No module named 'flask'"**
- Run: `pip install -r requirements.txt`

**"Port 5000 already in use"**
- Change port in `app.py` last line: `app.run(port=5001)`

**"Database doesn't exist"**
- Run: `python database.py` again

## 📝 Next Steps

1. Login to admin panel
2. Add some food items
3. Set GST and Discount rates
4. Generate a test bill
5. View reports

Enjoy your Restaurant Billing System! 🎉

