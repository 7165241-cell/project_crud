import mysql.connector


def get_connection():
    connection = mysql.connector.connect(
    host="::1",
    port=3306,
    user="root",
    password="crud",
    database="kodkod",
    )
    return connection

def products():
    new_products = ("""CREATE TABLE IF NOT EXISTS products(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    description VARCHAR(255) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    quantity INT NOT NULL,
    category VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)
    return new_products
def add_peoducts():
    connection = get_connection()
    try:
        cursor=connection.cursor()
        cursor.execute(products())
        print("good")
    finally:
        connection.close()
        print("Connection closed.")



