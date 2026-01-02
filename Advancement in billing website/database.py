import mysql.connector
from mysql.connector import Error
from config import DB_CONFIG

def get_db_connection():
    """Create and return database connection"""
    try:
        connection = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password'],
            database=DB_CONFIG['database']
        )
        return connection
    except Error as e:
        print(f"Error connecting to MySQL: {e}")
        return None

def init_database():
    """Initialize database tables"""
    try:
        # First, create database if it doesn't exist
        connection = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = connection.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
        cursor.close()
        connection.close()
        
        # Now create tables
        connection = get_db_connection()
        if connection:
            cursor = connection.cursor()
            
            # Admin table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS admin (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    username VARCHAR(50) UNIQUE NOT NULL,
                    password VARCHAR(255) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            
            # Food items table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS food_items (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(100) NOT NULL,
                    price DECIMAL(10, 2) NOT NULL,
                    category VARCHAR(50),
                    description TEXT,
                    image_path VARCHAR(255),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                )
            """)
            
            # Add image_path column if table exists without it
            try:
                cursor.execute("ALTER TABLE food_items ADD COLUMN image_path VARCHAR(255)")
            except:
                pass  # Column already exists
            
            # Settings table (GST, Discount)
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS settings (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    setting_key VARCHAR(50) UNIQUE NOT NULL,
                    setting_value VARCHAR(255) NOT NULL,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
                )
            """)
            
            # Bills table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS bills (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    bill_number VARCHAR(50) UNIQUE NOT NULL,
                    total_amount DECIMAL(10, 2) NOT NULL,
                    gst_amount DECIMAL(10, 2) NOT NULL,
                    discount_amount DECIMAL(10, 2) NOT NULL,
                    final_amount DECIMAL(10, 2) NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    INDEX idx_created_at (created_at)
                )
            """)
            
            # Bill items table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS bill_items (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    bill_id INT NOT NULL,
                    food_item_id INT NOT NULL,
                    food_item_name VARCHAR(100) NOT NULL,
                    quantity INT NOT NULL,
                    unit_price DECIMAL(10, 2) NOT NULL,
                    total_price DECIMAL(10, 2) NOT NULL,
                    FOREIGN KEY (bill_id) REFERENCES bills(id) ON DELETE CASCADE,
                    FOREIGN KEY (food_item_id) REFERENCES food_items(id)
                )
            """)
            
            # Insert default admin if not exists
            from config import DEFAULT_ADMIN_USERNAME, DEFAULT_ADMIN_PASSWORD
            import hashlib
            
            cursor.execute("SELECT COUNT(*) FROM admin")
            if cursor.fetchone()[0] == 0:
                hashed_password = hashlib.sha256(DEFAULT_ADMIN_PASSWORD.encode()).hexdigest()
                cursor.execute(
                    "INSERT INTO admin (username, password) VALUES (%s, %s)",
                    (DEFAULT_ADMIN_USERNAME, hashed_password)
                )
            
            # Insert default settings if not exists
            from config import DEFAULT_GST, DEFAULT_DISCOUNT
            cursor.execute("SELECT COUNT(*) FROM settings")
            if cursor.fetchone()[0] == 0:
                cursor.execute(
                    "INSERT INTO settings (setting_key, setting_value) VALUES (%s, %s)",
                    ('gst_percentage', str(DEFAULT_GST))
                )
                cursor.execute(
                    "INSERT INTO settings (setting_key, setting_value) VALUES (%s, %s)",
                    ('discount_percentage', str(DEFAULT_DISCOUNT))
                )
            
            connection.commit()
            cursor.close()
            connection.close()
            print("Database initialized successfully!")
            return True
    except Error as e:
        print(f"Error initializing database: {e}")
        return False

if __name__ == "__main__":
    init_database()

