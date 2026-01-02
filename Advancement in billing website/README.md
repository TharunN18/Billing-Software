# 🍽️ Advanced Restaurant Billing System

A comprehensive, full-stack restaurant billing system built with Flask, MySQL, and Bootstrap. This project demonstrates real-world business logic and is perfect for showcasing on your resume.

## 🏆 Why This Project is Strong

- ✅ **Professional & Resume-Ready**: Looks impressive on your portfolio
- ✅ **Real Business Logic**: Handles actual restaurant operations
- ✅ **Full Stack Coverage**: Frontend, Backend, and Database
- ✅ **Interview-Ready**: Easy to explain and demonstrate
- ✅ **Expandable**: Can be extended with more features anytime

## 🔧 Tech Stack

- **Frontend**: HTML, CSS (Bootstrap 5), JavaScript
- **Backend**: Python - Flask
- **Database**: MySQL
- **Tools**: Git, GitHub, VS Code

## ✨ Features

### 👨‍💼 Admin Side
- **Secure Login**: Username and password authentication
- **Food Items Management**: Add, Update, Delete food items
- **Settings Management**: Configure GST and Discount percentages
- **Daily Sales Report**: View sales for any specific date
- **All Bills View**: Browse all generated bills with date filtering
- **Total Revenue**: View overall revenue statistics

### 🧾 Billing Side
- **Item Selection**: Select multiple food items
- **Auto Price Calculation**: Real-time price updates
- **Quantity Control**: Increase/decrease item quantities
- **GST & Discount Calculation**: Automatic tax and discount computation
- **Bill Generation**: Create bills with unique bill numbers
- **Database Storage**: All orders stored in MySQL database

### 📊 Advanced Features
- **Date-wise Bill History**: Filter and view bills by date
- **Total Revenue Calculation**: Comprehensive revenue analytics
- **Bill Number Generation**: Unique bill numbers for tracking
- **Responsive Design**: Works on desktop and mobile devices

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8 or higher
- MySQL Server
- pip (Python package manager)

### Step 1: Clone the Repository
```bash
git clone <your-repo-url>
cd "Advancement in billing website"
```

### Step 2: Install Python Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: Configure Database
1. Open `config.py` and update your MySQL credentials:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_mysql_password',  # Update this
    'database': 'restaurant_billing'
}
```

2. Make sure MySQL server is running on your system.

### Step 4: Initialize Database
Run the database initialization script:
```bash
python database.py
```
This will create the database and all required tables automatically.

### Step 5: Run the Application
```bash
python app.py
```

The application will start on `http://localhost:5000`

## 🔐 Default Admin Credentials

- **Username**: `admin`
- **Password**: `admin123`

⚠️ **Important**: Change the default password after first login for security!

## 📁 Project Structure

```
Advancement in billing website/
│
├── app.py                 # Main Flask application
├── config.py              # Configuration settings
├── database.py            # Database setup and connection
├── requirements.txt       # Python dependencies
├── README.md              # This file
│
├── templates/             # HTML templates
│   ├── billing.html       # Billing interface
│   ├── admin_login.html   # Admin login page
│   └── admin_dashboard.html # Admin dashboard
│
└── static/                # Static files
    ├── css/
    │   └── style.css      # Custom styles
    └── js/
        ├── billing.js     # Billing page JavaScript
        └── admin.js       # Admin dashboard JavaScript
```

## 🎯 Usage Guide

### For Billing Staff
1. Navigate to the home page (billing interface)
2. Click on food items to add them to the order
3. Adjust quantities using +/- buttons
4. Review the bill summary (Subtotal, GST, Discount, Total)
5. Click "Generate Bill" to create the bill
6. Bill number will be displayed upon successful generation

### For Admin
1. Click "Admin Login" from the billing page
2. Login with admin credentials
3. **Food Items Tab**: Add, edit, or delete food items
4. **Settings Tab**: Configure GST and Discount percentages
5. **Reports Tab**: View daily sales reports and total revenue
6. **All Bills Tab**: View all bills with optional date filtering

## 🗄️ Database Schema

The system uses the following tables:
- `admin`: Stores admin login credentials
- `food_items`: Stores menu items with prices
- `settings`: Stores GST and discount percentages
- `bills`: Stores bill headers with totals
- `bill_items`: Stores individual items in each bill

## 🔒 Security Notes

- Passwords are hashed using SHA256
- Admin routes are protected with session authentication
- SQL injection protection through parameterized queries
- Change default admin credentials in production

## 🚧 Future Enhancements

Potential features to add:
- Print bill functionality
- Customer management
- Table management
- Payment methods tracking
- Inventory management
- Multi-user support with roles
- Email/SMS notifications
- Analytics dashboard with charts

## 📝 License

This project is open source and available for educational purposes.

## 👨‍💻 Development

To contribute or modify:
1. Make changes to the code
2. Test thoroughly
3. Update documentation if needed
4. Commit changes with clear messages

## 🐛 Troubleshooting

**Database Connection Error**
- Ensure MySQL server is running
- Verify credentials in `config.py`
- Check if database exists (run `database.py`)

**Module Not Found Error**
- Install dependencies: `pip install -r requirements.txt`
- Ensure you're using Python 3.8+

**Port Already in Use**
- Change port in `app.py`: `app.run(port=5001)`

## 📞 Support

For issues or questions, please check:
- Database connection settings
- Python and MySQL versions
- All dependencies are installed

---

**Built with ❤️ for showcasing full-stack development skills**

