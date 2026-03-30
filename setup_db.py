import pymysql
import sys

try:
    # Connect to MySQL (assuming root with no password on localhost)
    connection = pymysql.connect(
        host='127.0.0.1',
        user='root',
        password='',
        charset='utf8mb4',
        cursorclass=pymysql.cursors.DictCursor
    )
    
    with connection.cursor() as cursor:
        # Create database if not exists
        cursor.execute("CREATE DATABASE IF NOT EXISTS app")
        cursor.execute("USE app")
        
        # Create logandreg table if not exists with the matching structure
        create_table_query = """
        CREATE TABLE IF NOT EXISTS logandreg (
            id INT AUTO_INCREMENT PRIMARY KEY,
            fullname VARCHAR(255) NOT NULL,
            email VARCHAR(255) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL
        )
        """
        cursor.execute(create_table_query)
        
        # Create user_profiles table if not exists
        create_profile_table_query = """
        CREATE TABLE IF NOT EXISTS user_profiles (
            id INT AUTO_INCREMENT PRIMARY KEY,
            user_id INT NOT NULL,
            fullname VARCHAR(255) NOT NULL,
            email VARCHAR(255) NOT NULL,
            phone_number VARCHAR(20),
            date_of_birth VARCHAR(50),
            UNIQUE KEY user_id_idx (user_id),
            FOREIGN KEY (user_id) REFERENCES logandreg(id) ON DELETE CASCADE
        )
        """
        cursor.execute(create_profile_table_query)
        
        print("Success: Database 'app' and required tables are ready.")
        
    connection.commit()
    connection.close()

except Exception as e:
    print(f"Error: {e}")
    sys.exit(1)
