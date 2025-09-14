# products.py

import mysql.connector

def add_product(prod_id, prod_date, prod_name, prod_price, prod_quantity, prod_type, prod_unit):
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("INSERT INTO products (prodID, date, prodName, prodPrice, quantity, prodType, unit) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                   (prod_id, prod_date, prod_name, prod_price, prod_quantity, prod_type, prod_unit))
    db.commit()
    db.close()

def update_product(prod_id, prod_date, prod_name, prod_price, prod_quantity, prod_type, prod_unit):
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("UPDATE products SET date = %s, prodName = %s, prodPrice = %s, quantity = %s, prodType = %s, unit = %s WHERE prodID = %s",
                   (prod_date, prod_name, prod_price, prod_quantity, prod_type, prod_unit, prod_id))
    db.commit()
    db.close()

def delete_product(prod_id):
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("INSERT INTO deleted_products SELECT * FROM products WHERE prodID = %s", (prod_id,))
    cursor.execute("DELETE FROM sales WHERE prodID = %s", (prod_id,))
    cursor.execute("DELETE FROM products WHERE prodID = %s", (prod_id,))
    db.commit()
    db.close()

def restore_product(prod_id):
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM deleted_products WHERE prodID = %s", (prod_id,))
    product = cursor.fetchone()
    if not product:
        db.close()
        raise ValueError("Product with this ID does not exist in deleted products")
    
    cursor.execute("INSERT INTO products (prodID, date, prodName, prodPrice, quantity, prodType, unit) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                   (product[0], product[1], product[2], product[3], product[4], product[5], product[6]))
    cursor.execute("DELETE FROM deleted_products WHERE prodID = %s", (prod_id,))
    db.commit()
    db.close()

def get_all_products():
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    db.close()
    return products

def get_all_deleted_products():
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM deleted_products")
    products = cursor.fetchall()
    db.close()
    return products
