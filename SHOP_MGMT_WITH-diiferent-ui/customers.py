# customers.py

import mysql.connector

def add_customer(cust_id, cust_name, date, prod_id, quantity):
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("INSERT INTO customers (custID, custName, date) VALUES (%s, %s, %s)", (cust_id, cust_name, date))
    cursor.execute("INSERT INTO sales (custID, prodID, quantity) VALUES (%s, %s, %s)", (cust_id, prod_id, quantity))
    db.commit()
    db.close()

def update_customer(cust_id, cust_name, date):
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("UPDATE customers SET custName = %s, date = %s WHERE custID = %s", (cust_name, date, cust_id))
    db.commit()
    db.close()

def delete_customer(cust_id):
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("INSERT INTO deleted_customers SELECT * FROM customers WHERE custID = %s", (cust_id,))
    cursor.execute("DELETE FROM sales WHERE custID = %s", (cust_id,))
    cursor.execute("DELETE FROM customers WHERE custID = %s", (cust_id,))
    db.commit()
    db.close()

def restore_customer(cust_id, with_purchases):
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM deleted_customers WHERE custID = %s", (cust_id,))
    customer = cursor.fetchone()
    if not customer:
        db.close()
        raise ValueError("Customer with this ID does not exist in deleted customers")
    
    cursor.execute("INSERT INTO customers (custID, custName, date) VALUES (%s, %s, %s)", (customer[0], customer[1], customer[2]))
    cursor.execute("DELETE FROM deleted_customers WHERE custID = %s", (cust_id,))
    
    if with_purchases:
        cursor.execute("INSERT INTO sales (custID, prodID, quantity) SELECT custID, prodID, quantity FROM deleted_sales WHERE custID = %s", (cust_id,))
        cursor.execute("DELETE FROM deleted_sales WHERE custID = %s", (cust_id,))
    
    db.commit()
    db.close()

def get_all_customers():
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM customers")
    customers = cursor.fetchall()
    db.close()
    return customers

def get_all_deleted_customers():
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM deleted_customers")
    customers = cursor.fetchall()
    db.close()
    return customers

def get_sales_by_customer(cust_id):
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("""
        SELECT customers.custID, customers.custName, customers.date, products.prodID, products.prodName, sales.quantity, products.prodPrice, products.unit
        FROM sales
        JOIN customers ON sales.custID = customers.custID
        JOIN products ON sales.prodID = products.prodID
        WHERE customers.custID = %s
    """, (cust_id,))
    sales = cursor.fetchall()
    db.close()
    return sales
