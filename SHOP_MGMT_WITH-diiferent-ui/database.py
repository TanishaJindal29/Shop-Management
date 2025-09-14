import mysql.connector
from contextlib import contextmanager

@contextmanager
def get_db_connection():
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    try:
        yield db
    finally:
        db.close()

def create_tables():
    with get_db_connection() as db:
        cursor = db.cursor()
        # Creating products table
        query = """
            CREATE TABLE IF NOT EXISTS products (
                prodID VARCHAR(10) PRIMARY KEY,
                date VARCHAR(10),
                prodName VARCHAR(20),
                prodPrice FLOAT,
                quantity INTEGER,
                prodType VARCHAR(20),
                unit VARCHAR(20)
            )
        """
        cursor.execute(query)

        # Creating customers table
        query = """
            CREATE TABLE IF NOT EXISTS customers (
                custID VARCHAR(10) PRIMARY KEY,
                custName VARCHAR(50),
                date VARCHAR(10)
            )
        """
        cursor.execute(query)

        # Creating sales table
        query = """
            CREATE TABLE IF NOT EXISTS sales (
                saleID INT AUTO_INCREMENT PRIMARY KEY,
                custID VARCHAR(10),
                prodID VARCHAR(10),
                quantity INTEGER,
                FOREIGN KEY (custID) REFERENCES customers(custID),
                FOREIGN KEY (prodID) REFERENCES products(prodID)
            )
        """
        cursor.execute(query)

        # Creating deleted_products table
        query = """
            CREATE TABLE IF NOT EXISTS deleted_products (
                prodID VARCHAR(10),
                date VARCHAR(10),
                prodName VARCHAR(20),
                prodPrice FLOAT,
                quantity INTEGER,
                prodType VARCHAR(20),
                unit VARCHAR(20)
            )
        """
        cursor.execute(query)

        # Creating deleted_customers table
        query = """
            CREATE TABLE IF NOT EXISTS deleted_customers (
                custID VARCHAR(10),
                custName VARCHAR(50),
                date VARCHAR(10)
            )
        """
        cursor.execute(query)
