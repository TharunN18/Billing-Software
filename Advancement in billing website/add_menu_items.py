"""
Script to add comprehensive menu items to the restaurant billing system
Run this script once to populate the database with menu items
"""

from database import get_db_connection
from config import DB_CONFIG

def add_menu_items():
    """Add all menu items to the database"""
    
    menu_items = [
        # ========== DRINKS ==========
        {"name": "Tea", "price": 15.00, "category": "Drinks", "description": "Hot tea"},
        {"name": "Coffee", "price": 20.00, "category": "Drinks", "description": "Hot coffee"},
        {"name": "Cold Coffee", "price": 50.00, "category": "Drinks", "description": "Iced coffee"},
        {"name": "Milk", "price": 20.00, "category": "Drinks", "description": "Fresh milk"},
        {"name": "Badam Milk", "price": 40.00, "category": "Drinks", "description": "Almond milk"},
        {"name": "Rose Milk", "price": 35.00, "category": "Drinks", "description": "Rose flavored milk"},
        {"name": "Buttermilk", "price": 25.00, "category": "Drinks", "description": "Spiced buttermilk"},
        {"name": "Fresh Lime Soda", "price": 30.00, "category": "Drinks", "description": "Lime soda"},
        {"name": "Orange Juice", "price": 40.00, "category": "Drinks", "description": "Fresh orange juice"},
        {"name": "Apple Juice", "price": 45.00, "category": "Drinks", "description": "Fresh apple juice"},
        {"name": "Mango Juice", "price": 45.00, "category": "Drinks", "description": "Fresh mango juice"},
        {"name": "Watermelon Juice", "price": 40.00, "category": "Drinks", "description": "Fresh watermelon juice"},
        {"name": "Pepsi", "price": 30.00, "category": "Drinks", "description": "Cold drink"},
        {"name": "Coca Cola", "price": 30.00, "category": "Drinks", "description": "Cold drink"},
        {"name": "Sprite", "price": 30.00, "category": "Drinks", "description": "Cold drink"},
        
        # ========== SOUTH INDIAN BREAKFAST ==========
        {"name": "Idly (2 pcs)", "price": 30.00, "category": "South Indian Breakfast", "description": "Steamed rice cakes"},
        {"name": "Idly (4 pcs)", "price": 50.00, "category": "South Indian Breakfast", "description": "Steamed rice cakes"},
        {"name": "Plain Dosa", "price": 40.00, "category": "South Indian Breakfast", "description": "Crispy rice crepe"},
        {"name": "Masala Dosa", "price": 60.00, "category": "South Indian Breakfast", "description": "Dosa with potato masala"},
        {"name": "Onion Dosa", "price": 50.00, "category": "South Indian Breakfast", "description": "Dosa with onions"},
        {"name": "Rava Dosa", "price": 55.00, "category": "South Indian Breakfast", "description": "Semolina dosa"},
        {"name": "Ghee Dosa", "price": 70.00, "category": "South Indian Breakfast", "description": "Dosa with ghee"},
        {"name": "Butter Dosa", "price": 65.00, "category": "South Indian Breakfast", "description": "Dosa with butter"},
        {"name": "Paper Dosa", "price": 80.00, "category": "South Indian Breakfast", "description": "Extra crispy thin dosa"},
        {"name": "Set Dosa (3 pcs)", "price": 50.00, "category": "South Indian Breakfast", "description": "Soft small dosas"},
        {"name": "Uttapam", "price": 55.00, "category": "South Indian Breakfast", "description": "Thick dosa with toppings"},
        {"name": "Onion Uttapam", "price": 60.00, "category": "South Indian Breakfast", "description": "Uttapam with onions"},
        {"name": "Tomato Uttapam", "price": 60.00, "category": "South Indian Breakfast", "description": "Uttapam with tomatoes"},
        {"name": "Mixed Uttapam", "price": 70.00, "category": "South Indian Breakfast", "description": "Uttapam with mixed vegetables"},
        {"name": "Pongal", "price": 45.00, "category": "South Indian Breakfast", "description": "Rice and lentil dish"},
        {"name": "Ven Pongal", "price": 50.00, "category": "South Indian Breakfast", "description": "Spiced pongal"},
        {"name": "Vada (2 pcs)", "price": 35.00, "category": "South Indian Breakfast", "description": "Fried lentil donuts"},
        {"name": "Medu Vada (2 pcs)", "price": 40.00, "category": "South Indian Breakfast", "description": "Soft lentil vada"},
        {"name": "Sambar Vada", "price": 50.00, "category": "South Indian Breakfast", "description": "Vada in sambar"},
        {"name": "Upma", "price": 40.00, "category": "South Indian Breakfast", "description": "Semolina upma"},
        {"name": "Rava Upma", "price": 45.00, "category": "South Indian Breakfast", "description": "Semolina upma"},
        {"name": "Kesari", "price": 40.00, "category": "South Indian Breakfast", "description": "Sweet semolina"},
        {"name": "Poha", "price": 35.00, "category": "South Indian Breakfast", "description": "Flattened rice"},
        {"name": "Rava Poha", "price": 40.00, "category": "South Indian Breakfast", "description": "Semolina poha"},
        
        # ========== LUNCH - VEG MEALS ==========
        {"name": "Veg Meals", "price": 80.00, "category": "Lunch - Veg", "description": "Full vegetarian meal"},
        {"name": "Special Veg Meals", "price": 120.00, "category": "Lunch - Veg", "description": "Special vegetarian meal"},
        {"name": "Mini Meals", "price": 60.00, "category": "Lunch - Veg", "description": "Small vegetarian meal"},
        {"name": "Curd Rice", "price": 50.00, "category": "Lunch - Veg", "description": "Rice with curd"},
        {"name": "Lemon Rice", "price": 55.00, "category": "Lunch - Veg", "description": "Rice with lemon"},
        {"name": "Tomato Rice", "price": 60.00, "category": "Lunch - Veg", "description": "Rice with tomato"},
        {"name": "Tamarind Rice", "price": 60.00, "category": "Lunch - Veg", "description": "Rice with tamarind"},
        {"name": "Coconut Rice", "price": 55.00, "category": "Lunch - Veg", "description": "Rice with coconut"},
        {"name": "Sambar Rice", "price": 50.00, "category": "Lunch - Veg", "description": "Rice with sambar"},
        {"name": "Rasam Rice", "price": 50.00, "category": "Lunch - Veg", "description": "Rice with rasam"},
        
        # ========== FRIED RICE - VEG ==========
        {"name": "Veg Fried Rice", "price": 90.00, "category": "Fried Rice - Veg", "description": "Vegetable fried rice"},
        {"name": "Gobi Fried Rice", "price": 100.00, "category": "Fried Rice - Veg", "description": "Cauliflower fried rice"},
        {"name": "Mushroom Fried Rice", "price": 110.00, "category": "Fried Rice - Veg", "description": "Mushroom fried rice"},
        {"name": "Paneer Fried Rice", "price": 120.00, "category": "Fried Rice - Veg", "description": "Paneer fried rice"},
        {"name": "Jeera Rice", "price": 80.00, "category": "Fried Rice - Veg", "description": "Cumin rice"},
        {"name": "Pulao", "price": 85.00, "category": "Fried Rice - Veg", "description": "Vegetable pulao"},
        {"name": "Veg Biryani", "price": 130.00, "category": "Fried Rice - Veg", "description": "Vegetable biryani"},
        
        # ========== FRIED RICE - NON VEG ==========
        {"name": "Chicken Fried Rice", "price": 140.00, "category": "Fried Rice - Non Veg", "description": "Chicken fried rice"},
        {"name": "Egg Fried Rice", "price": 100.00, "category": "Fried Rice - Non Veg", "description": "Egg fried rice"},
        {"name": "Mutton Fried Rice", "price": 180.00, "category": "Fried Rice - Non Veg", "description": "Mutton fried rice"},
        {"name": "Prawn Fried Rice", "price": 160.00, "category": "Fried Rice - Non Veg", "description": "Prawn fried rice"},
        {"name": "Fish Fried Rice", "price": 150.00, "category": "Fried Rice - Non Veg", "description": "Fish fried rice"},
        {"name": "Chicken Pulao", "price": 150.00, "category": "Fried Rice - Non Veg", "description": "Chicken pulao"},
        {"name": "Mutton Pulao", "price": 190.00, "category": "Fried Rice - Non Veg", "description": "Mutton pulao"},
        
        # ========== BIRYANI ==========
        {"name": "Chicken Biryani", "price": 180.00, "category": "Biryani", "description": "Spiced chicken biryani"},
        {"name": "Mutton Biryani", "price": 220.00, "category": "Biryani", "description": "Spiced mutton biryani"},
        {"name": "Prawn Biryani", "price": 200.00, "category": "Biryani", "description": "Spiced prawn biryani"},
        {"name": "Fish Biryani", "price": 190.00, "category": "Biryani", "description": "Spiced fish biryani"},
        {"name": "Egg Biryani", "price": 140.00, "category": "Biryani", "description": "Spiced egg biryani"},
        {"name": "Chicken Dum Biryani", "price": 200.00, "category": "Biryani", "description": "Dum cooked chicken biryani"},
        {"name": "Mutton Dum Biryani", "price": 240.00, "category": "Biryani", "description": "Dum cooked mutton biryani"},
        {"name": "Special Biryani", "price": 250.00, "category": "Biryani", "description": "Special mixed biryani"},
        
        # ========== NON VEG MAIN COURSE ==========
        {"name": "Chicken Curry", "price": 160.00, "category": "Non Veg Main Course", "description": "Spicy chicken curry"},
        {"name": "Mutton Curry", "price": 200.00, "category": "Non Veg Main Course", "description": "Spicy mutton curry"},
        {"name": "Fish Curry", "price": 150.00, "category": "Non Veg Main Course", "description": "Spicy fish curry"},
        {"name": "Prawn Curry", "price": 180.00, "category": "Non Veg Main Course", "description": "Spicy prawn curry"},
        {"name": "Egg Curry", "price": 100.00, "category": "Non Veg Main Course", "description": "Spicy egg curry"},
        {"name": "Chicken Fry", "price": 170.00, "category": "Non Veg Main Course", "description": "Fried chicken"},
        {"name": "Mutton Fry", "price": 210.00, "category": "Non Veg Main Course", "description": "Fried mutton"},
        {"name": "Fish Fry", "price": 160.00, "category": "Non Veg Main Course", "description": "Fried fish"},
        {"name": "Prawn Fry", "price": 190.00, "category": "Non Veg Main Course", "description": "Fried prawns"},
        
        # ========== STARTERS/APPETIZERS ==========
        {"name": "Chicken 65", "price": 180.00, "category": "Starters", "description": "Spicy fried chicken"},
        {"name": "Chilli Chicken", "price": 170.00, "category": "Starters", "description": "Chilli flavored chicken"},
        {"name": "Pepper Chicken", "price": 175.00, "category": "Starters", "description": "Pepper spiced chicken"},
        {"name": "Gobi 65", "price": 120.00, "category": "Starters", "description": "Spicy fried cauliflower"},
        {"name": "Mushroom 65", "price": 130.00, "category": "Starters", "description": "Spicy fried mushrooms"},
        {"name": "Paneer 65", "price": 140.00, "category": "Starters", "description": "Spicy fried paneer"},
        {"name": "Fish 65", "price": 160.00, "category": "Starters", "description": "Spicy fried fish"},
        {"name": "Prawn 65", "price": 180.00, "category": "Starters", "description": "Spicy fried prawns"},
        {"name": "Chicken Lollipop", "price": 200.00, "category": "Starters", "description": "Chicken wings"},
        {"name": "Chicken Wings", "price": 190.00, "category": "Starters", "description": "Fried chicken wings"},
        {"name": "Chicken Kabab", "price": 200.00, "category": "Starters", "description": "Grilled chicken kabab"},
        {"name": "Mutton Kabab", "price": 240.00, "category": "Starters", "description": "Grilled mutton kabab"},
        
        # ========== DESSERTS ==========
        {"name": "Gulab Jamun (2 pcs)", "price": 50.00, "category": "Desserts", "description": "Sweet milk dumplings"},
        {"name": "Rasgulla (2 pcs)", "price": 45.00, "category": "Desserts", "description": "Sweet cheese balls"},
        {"name": "Kheer", "price": 60.00, "category": "Desserts", "description": "Rice pudding"},
        {"name": "Payasam", "price": 55.00, "category": "Desserts", "description": "Sweet milk dessert"},
        {"name": "Rava Kesari", "price": 50.00, "category": "Desserts", "description": "Semolina sweet"},
        {"name": "Badam Halwa", "price": 80.00, "category": "Desserts", "description": "Almond halwa"},
        {"name": "Carrot Halwa", "price": 70.00, "category": "Desserts", "description": "Carrot halwa"},
        {"name": "Ice Cream", "price": 60.00, "category": "Desserts", "description": "Vanilla ice cream"},
        {"name": "Chocolate Ice Cream", "price": 70.00, "category": "Desserts", "description": "Chocolate ice cream"},
        {"name": "Strawberry Ice Cream", "price": 70.00, "category": "Desserts", "description": "Strawberry ice cream"},
        {"name": "Fruit Salad", "price": 80.00, "category": "Desserts", "description": "Mixed fruit salad"},
        {"name": "Falooda", "price": 90.00, "category": "Desserts", "description": "Vermicelli dessert"},
        
        # ========== SNACKS ==========
        {"name": "Samosa (2 pcs)", "price": 40.00, "category": "Snacks", "description": "Fried pastry with filling"},
        {"name": "Vada Pav", "price": 35.00, "category": "Snacks", "description": "Bread with vada"},
        {"name": "Pav Bhaji", "price": 80.00, "category": "Snacks", "description": "Bread with vegetable curry"},
        {"name": "Bhel Puri", "price": 50.00, "category": "Snacks", "description": "Puffed rice snack"},
        {"name": "Pani Puri (6 pcs)", "price": 40.00, "category": "Snacks", "description": "Crispy puri with filling"},
        {"name": "Dahi Puri (6 pcs)", "price": 50.00, "category": "Snacks", "description": "Puri with curd"},
        {"name": "Sev Puri (6 pcs)", "price": 50.00, "category": "Snacks", "description": "Puri with sev"},
        {"name": "Masala Puri", "price": 45.00, "category": "Snacks", "description": "Spiced puri"},
        {"name": "Aloo Tikki", "price": 40.00, "category": "Snacks", "description": "Potato patties"},
        {"name": "Pakora (6 pcs)", "price": 50.00, "category": "Snacks", "description": "Fried fritters"},
        {"name": "Onion Pakora", "price": 45.00, "category": "Snacks", "description": "Onion fritters"},
        {"name": "Chilli Pakora", "price": 50.00, "category": "Snacks", "description": "Chilli fritters"},
        
        # ========== ROTI/NAAN ==========
        {"name": "Roti", "price": 15.00, "category": "Roti/Naan", "description": "Plain roti"},
        {"name": "Butter Roti", "price": 20.00, "category": "Roti/Naan", "description": "Roti with butter"},
        {"name": "Naan", "price": 30.00, "category": "Roti/Naan", "description": "Tandoori naan"},
        {"name": "Butter Naan", "price": 40.00, "category": "Roti/Naan", "description": "Naan with butter"},
        {"name": "Garlic Naan", "price": 45.00, "category": "Roti/Naan", "description": "Garlic flavored naan"},
        {"name": "Paratha", "price": 35.00, "category": "Roti/Naan", "description": "Layered flatbread"},
        {"name": "Aloo Paratha", "price": 50.00, "category": "Roti/Naan", "description": "Paratha with potato"},
        {"name": "Paneer Paratha", "price": 60.00, "category": "Roti/Naan", "description": "Paratha with paneer"},
        
        # ========== SOUPS ==========
        {"name": "Tomato Soup", "price": 60.00, "category": "Soups", "description": "Hot tomato soup"},
        {"name": "Vegetable Soup", "price": 65.00, "category": "Soups", "description": "Mixed vegetable soup"},
        {"name": "Sweet Corn Soup", "price": 70.00, "category": "Soups", "description": "Corn soup"},
        {"name": "Chicken Soup", "price": 80.00, "category": "Soups", "description": "Chicken soup"},
        {"name": "Mutton Soup", "price": 100.00, "category": "Soups", "description": "Mutton soup"},
        {"name": "Fish Soup", "price": 90.00, "category": "Soups", "description": "Fish soup"},
    ]
    
    try:
        conn = get_db_connection()
        if conn:
            cursor = conn.cursor()
            
            # Check if items already exist
            cursor.execute("SELECT COUNT(*) FROM food_items")
            existing_count = cursor.fetchone()[0]
            
            if existing_count > 0:
                print(f"Warning: {existing_count} items already exist in database.")
                print("Adding new items anyway...")
            
            added_count = 0
            for item in menu_items:
                try:
                    cursor.execute(
                        "INSERT INTO food_items (name, price, category, description) VALUES (%s, %s, %s, %s)",
                        (item['name'], item['price'], item['category'], item['description'])
                    )
                    added_count += 1
                except Exception as e:
                    print(f"Error adding {item['name']}: {e}")
                    continue
            
            conn.commit()
            cursor.close()
            conn.close()
            
            print(f"\nSuccessfully added {added_count} menu items to the database!")
            print(f"Total items: {len(menu_items)}")
            print("\nCategories added:")
            categories = set(item['category'] for item in menu_items)
            for cat in sorted(categories):
                count = sum(1 for item in menu_items if item['category'] == cat)
                print(f"  - {cat}: {count} items")
            
        else:
            print("Error: Could not connect to database. Please check your config.py settings.")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    print("=" * 60)
    print("RESTAURANT MENU ITEMS ADDITION SCRIPT")
    print("=" * 60)
    print("\nThis script will add comprehensive menu items to your database.")
    print("Categories included:")
    print("  - Drinks (15 items)")
    print("  - South Indian Breakfast (24 items)")
    print("  - Lunch - Veg (10 items)")
    print("  - Fried Rice - Veg (7 items)")
    print("  - Fried Rice - Non Veg (7 items)")
    print("  - Biryani (8 items)")
    print("  - Non Veg Main Course (9 items)")
    print("  - Starters (12 items)")
    print("  - Desserts (12 items)")
    print("  - Snacks (12 items)")
    print("  - Roti/Naan (8 items)")
    print("  - Soups (6 items)")
    print("\nTotal: ~130 menu items")
    print("=" * 60)
    print()
    
    add_menu_items()

