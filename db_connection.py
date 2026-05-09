import mysql.connector 
from mysql.connector import Error

def get_connection():
    try:
        connection = mysql.connector.connect(
            host='localhost',
            database='helpdesk_db',
            user='root',
            password='1235678'   # Add your MySQL password if set
        )

        if connection.is_connected():
            print("✅ Connected to MySQL Database")

        return connection

    except Error as e:
        print(f"❌ Error connecting to MySQL: {e}")
        return None


# Test Connection
conn = get_connection()

if conn:
    conn.close()
    print("🔒 Connection Closed")