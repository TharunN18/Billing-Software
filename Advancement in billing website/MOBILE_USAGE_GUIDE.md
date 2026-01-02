# 📱 Mobile Usage Guide - Restaurant Billing System

## 🚀 How to Access on Mobile

### Method 1: Using Your Computer's IP Address (Same WiFi)

1. **Find your computer's IP address:**
   - When Flask app runs, it shows: `Running on http://192.168.1.13:5000`
   - Note this IP address (yours will be different)

2. **On your mobile phone:**
   - Make sure your phone is on the **same WiFi network** as your computer
   - Open mobile browser (Chrome, Safari, etc.)
   - Type: `http://192.168.1.13:5000` (use YOUR IP address)
   - Press Enter

3. **You're in!** The system will automatically adapt to mobile screen

### Method 2: Using Localhost (Same Device)

If you're running Flask on your phone directly (not common):
- Use: `http://localhost:5000` or `http://127.0.0.1:5000`

---

## 📲 Mobile Features & How to Use

### 🧾 **Billing Page (Main Screen)**

#### **Selecting Items:**
1. **Scroll** through food items (they're displayed as cards with images)
2. **Tap** on any food item card to add it to your order
3. Items are organized by categories (Drinks, Breakfast, Lunch, etc.)
4. Use the **search bar** at top to quickly find items

#### **Managing Your Order:**
- **Increase Quantity:** Tap the **+** button
- **Decrease Quantity:** Tap the **-** button  
- **Remove Item:** Tap the **🗑️ trash icon**
- **View Total:** Scroll down to see bill summary

#### **Generating Bill:**
1. After selecting items, scroll to bottom
2. Review the bill summary:
   - Subtotal
   - GST amount
   - Discount (if any)
   - **Total Amount** (highlighted)
3. Tap **"Generate Bill"** button
4. You'll see a success message with bill number
5. Tap **"Print Bill"** or **"Download PDF"**

---

### 👨‍💼 **Admin Panel (Mobile)**

#### **Login:**
1. Tap **"Admin Login"** button (top right)
2. Enter:
   - Username: `admin`
   - Password: `admin123`
3. Tap **"Login"**

#### **Managing Food Items:**
1. Go to **"Food Items"** tab
2. **Add Item:**
   - Tap **"Add Item"** button
   - Fill in details (name, price, category, description)
   - **Upload Image:** Tap "Choose File" to add item photo
   - Tap **"Save Item"**
3. **Edit Item:**
   - Tap **"Edit"** button next to any item
   - Make changes
   - Tap **"Save Item"**
4. **Delete Item:**
   - Tap **"Delete"** button
   - Confirm deletion

#### **Settings:**
1. Go to **"Settings"** tab
2. Adjust **GST Percentage** (default: 18%)
3. Adjust **Discount Percentage** (default: 0%)
4. Tap **"Save Settings"**

#### **View Reports:**
1. Go to **"Reports"** tab
2. **Daily Sales:**
   - Select a date
   - Tap **"Generate Report"**
   - View sales summary and bills
3. **Total Revenue:**
   - Automatically shows overall statistics

#### **View All Bills:**
1. Go to **"All Bills"** tab
2. Optionally filter by date
3. Tap **"View Details"** to see full bill
4. Tap **"Print/Download Bill"** to get PDF

---

## 💡 Mobile Tips & Tricks

### ✅ **Best Practices:**

1. **Landscape Mode:**
   - Rotate phone to landscape for better table viewing
   - Especially useful for viewing bills and reports

2. **Search Feature:**
   - Use search bar to quickly find items
   - Works with item names and categories

3. **Touch Gestures:**
   - **Tap** to select items
   - **Scroll** to navigate
   - **Swipe** on tables to see more columns

4. **Printing from Mobile:**
   - Use **"Print Bill"** to open print dialog
   - Use **"Download PDF"** to save bill as PDF
   - PDF can be shared via WhatsApp, Email, etc.

5. **Offline Capability:**
   - Once items are loaded, works offline
   - Need internet only for:
     - Initial page load
     - Generating bills (saves to database)
     - Admin operations

---

## 🎯 Quick Mobile Workflow

### **For Billing Staff:**

1. **Open app** on mobile browser
2. **Select items** by tapping
3. **Adjust quantities** with +/- buttons
4. **Generate bill** when ready
5. **Print/Download** bill for customer

### **For Admin:**

1. **Login** to admin panel
2. **Add/Edit items** as needed
3. **Check reports** for daily sales
4. **View bills** and download if needed

---

## 🔧 Troubleshooting Mobile Issues

### **Can't Access on Mobile:**

1. **Check WiFi:**
   - Phone and computer must be on same WiFi
   - Try disconnecting and reconnecting

2. **Check IP Address:**
   - Make sure you're using the correct IP from Flask output
   - IP might change if you restart router

3. **Check Firewall:**
   - Windows Firewall might block connection
   - Allow Python/Flask through firewall

4. **Try Different Browser:**
   - Chrome, Safari, Firefox all work
   - Clear browser cache if issues persist

### **Slow Loading:**

- Check WiFi speed
- Close other apps on phone
- Refresh the page

### **Can't See Images:**

- Make sure images are uploaded properly
- Check internet connection
- Images are stored locally, should work fine

---

## 📱 Mobile Screenshots Guide

The system automatically adapts:
- **Large screens (tablets):** Shows 3-4 items per row
- **Medium screens (phones):** Shows 2 items per row  
- **Small screens:** Shows 1 item per row

All buttons and controls are **touch-optimized** with proper spacing.

---

## 🎉 You're All Set!

The system is fully mobile-responsive and works great on:
- ✅ Android phones
- ✅ iPhones  
- ✅ Tablets
- ✅ Any device with a web browser

**Just open the IP address in your mobile browser and start using!**

---

**Need Help?** Check the main README.md or SETUP.md files for more information.

