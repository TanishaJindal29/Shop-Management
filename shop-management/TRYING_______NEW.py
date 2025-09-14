import tkinter as tk
from tkinter import messagebox, ttk, simpledialog
import mysql.connector
import datetime

# Database connection and table creation
db = mysql.connector.connect(user="root", passwd="root", host="localhost")
my_cursor = db.cursor()
my_cursor.execute("CREATE DATABASE IF NOT EXISTS Shop")

db = mysql.connector.connect(user="root", passwd="root", host="localhost", database='Shop')
my_cursor = db.cursor()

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
my_cursor.execute(query)

# Creating customers table
query = """
    CREATE TABLE IF NOT EXISTS customers (
        custID VARCHAR(10) PRIMARY KEY,
        custName VARCHAR(50),
        date VARCHAR(10)
    )
"""
my_cursor.execute(query)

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
my_cursor.execute(query)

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
my_cursor.execute(query)

# Creating deleted_customers table
query = """
    CREATE TABLE IF NOT EXISTS deleted_customers (
        custID VARCHAR(10),
        custName VARCHAR(50),
        date VARCHAR(10)
    )
"""
my_cursor.execute(query)

def configure_table_style(tree):
    tree.tag_configure('evenrow', background='lightblue')
    tree.tag_configure('oddrow', background='lightgray')
    tree.tag_configure('boldfont', font=('Helvetica', 10, 'bold'))

    for col in tree['columns']:
        tree.heading(col, text=col, anchor='center', command=lambda _col=col: sort_column(tree, _col, False))
        tree.column(col, anchor='center', minwidth=0, width=100, stretch=tk.YES)

    style = ttk.Style()
    style.configure("Treeview.Heading", font=('Helvetica', 12, 'bold'))

def sort_column(tree, col, reverse):
    data = [(tree.set(child, col), child) for child in tree.get_children('')]
    data.sort(reverse=reverse)

    for ix, item in enumerate(data):
        tree.move(item[1], '', ix)

    tree.heading(col, command=lambda: sort_column(tree, col, not reverse))

def add_product():
    global prodName, prodPrice, date, prodID, quantity, wn, productTypeVar, unitVar

    def submit():
        prod_date = date.get()
        prod_id = prodID.get()
        prod_name = prodName.get()
        prod_price = prodPrice.get()
        prod_quantity = quantity.get()
        prod_type = productTypeVar.get()
        prod_unit = unitVar.get()

        if not prod_date or not prod_id or not prod_name or not prod_price or not prod_quantity or not prod_type or not prod_unit:
            messagebox.showinfo("Error", "All fields are required")
            return

        try:
            datetime.datetime.strptime(prod_date, '%Y-%m-%d')
        except ValueError:
            messagebox.showinfo("Error", "Invalid date format. Use YYYY-MM-DD")
            return

        try:
            prod_price = float(prod_price)
        except ValueError:
            messagebox.showinfo("Error", "Invalid price format")
            return

        try:
            prod_quantity = int(prod_quantity)
        except ValueError:
            messagebox.showinfo("Error", "Invalid quantity format")
            return

        db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
        cursor = db.cursor()
        cursor.execute("SELECT * FROM products WHERE prodID = %s", (prod_id,))
        if cursor.fetchone():
            messagebox.showinfo("Error", "Product with this ID already exists")
            return

        cursor.execute("INSERT INTO products (prodID, date, prodName, prodPrice, quantity, prodType, unit) VALUES (%s, %s, %s, %s, %s, %s, %s)",
                       (prod_id, prod_date, prod_name, prod_price, prod_quantity, prod_type, prod_unit))
        db.commit()
        db.close()
        messagebox.showinfo('Success', "Product added successfully")
        wn.destroy()
        view_products()

    wn = tk.Toplevel()
    wn.title("Add Product")
    wn.geometry("800x700")
    wn.configure(bg='mint cream')
    wn.resizable(True, True)

    headingFrame1 = tk.Frame(wn, bg='LightBlue1', bd=5)
    headingFrame1.place(relx=0.25, rely=0.1, relwidth=0.5, relheight=0.13)
    headingLabel = tk.Label(headingFrame1, text="Add a Product", fg='grey19', font=('Courier', 15, 'bold'))
    headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

    labelFrame = tk.Frame(wn, bg='mint cream')
    labelFrame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.5)

    tk.Label(labelFrame, text="Date (YYYY-MM-DD): ", fg='black', bg='mint cream').place(relx=0.05, rely=0.1, relheight=0.08)
    date = tk.Entry(labelFrame)
    date.place(relx=0.45, rely=0.1, relwidth=0.5, relheight=0.08)

    tk.Label(labelFrame, text="Product ID: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.2, relheight=0.08)
    prodID = tk.Entry(labelFrame)
    prodID.place(relx=0.45, rely=0.2, relwidth=0.5, relheight=0.08)

    tk.Label(labelFrame, text="Product Name: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.3, relheight=0.08)
    prodName = tk.Entry(labelFrame)
    prodName.place(relx=0.45, rely=0.3, relwidth=0.5, relheight=0.08)

    tk.Label(labelFrame, text="Product Price: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.4, relheight=0.08)
    prodPrice = tk.Entry(labelFrame)
    prodPrice.place(relx=0.45, rely=0.4, relwidth=0.5, relheight=0.08)

    tk.Label(labelFrame, text="Product Type: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.5, relheight=0.08)
    productTypeVar = tk.StringVar()
    productTypeOptions = ['Select Product Type', 'liquid', 'solid', 'powder']
    productTypeMenu = ttk.Combobox(labelFrame, textvariable=productTypeVar, values=productTypeOptions, state='readonly')
    productTypeMenu.place(relx=0.45, rely=0.5, relwidth=0.5, relheight=0.08)
    productTypeMenu.current(0)

    tk.Label(labelFrame, text="Unit: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.6, relheight=0.08)
    unitVar = tk.StringVar()
    unitOptions = ['Select Unit', 'ml', 'litre', 'per piece', 'per unit', 'grams', 'kilograms']
    unitMenu = ttk.Combobox(labelFrame, textvariable=unitVar, values=unitOptions, state='readonly')
    unitMenu.place(relx=0.45, rely=0.6, relwidth=0.5, relheight=0.08)
    unitMenu.current(0)

    tk.Label(labelFrame, text="Quantity: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.7, relheight=0.08)
    quantity = tk.Entry(labelFrame)
    quantity.place(relx=0.45, rely=0.7, relwidth=0.5, relheight=0.08)

    tk.Button(wn, text="Add Product", bg='#d1ccc0', fg='black', command=submit).place(relx=0.28, rely=0.85, relwidth=0.18, relheight=0.08)
    tk.Button(wn, text="Quit", bg='#f7f1e3', fg='black', command=wn.destroy).place(relx=0.53, rely=0.85, relwidth=0.18, relheight=0.08)

    wn.mainloop()

def update_product():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showinfo("Error", "No product selected")
        return

    prod_id = tree.item(selected_item)['values'][0]

    def submit():
        prod_date = date.get()
        prod_name = prodName.get()
        prod_price = prodPrice.get()
        prod_quantity = quantity.get()
        prod_type = productTypeVar.get()
        prod_unit = unitVar.get()

        if not prod_date or not prod_name or not prod_price or not prod_quantity or not prod_type or not prod_unit:
            messagebox.showinfo("Error", "All fields are required")
            return

        try:
            datetime.datetime.strptime(prod_date, '%Y-%m-%d')
        except ValueError:
            messagebox.showinfo("Error", "Invalid date format. Use YYYY-MM-DD")
            return

        try:
            prod_price = float(prod_price)
        except ValueError:
            messagebox.showinfo("Error", "Invalid price format")
            return

        try:
            prod_quantity = int(prod_quantity)
        except ValueError:
            messagebox.showinfo("Error", "Invalid quantity format")
            return

        db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
        cursor = db.cursor()
        cursor.execute("UPDATE products SET date = %s, prodName = %s, prodPrice = %s, quantity = %s, prodType = %s, unit = %s WHERE prodID = %s",
                       (prod_date, prod_name, prod_price, prod_quantity, prod_type, prod_unit, prod_id))
        db.commit()
        db.close()
        messagebox.showinfo('Success', "Product updated successfully")
        wn.destroy()
        view_products()

    wn = tk.Toplevel()
    wn.title("Update Product")
    wn.geometry("800x700")
    wn.configure(bg='mint cream')
    wn.resizable(True, True)

    headingFrame1 = tk.Frame(wn, bg='LightBlue1', bd=5)
    headingFrame1.place(relx=0.25, rely=0.1, relwidth=0.5, relheight=0.13)
    headingLabel = tk.Label(headingFrame1, text="Update Product", fg='grey19', font=('Courier', 15, 'bold'))
    headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

    labelFrame = tk.Frame(wn, bg='mint cream')
    labelFrame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.5)

    tk.Label(labelFrame, text="Date (YYYY-MM-DD): ", fg='black', bg='mint cream').place(relx=0.05, rely=0.1, relheight=0.08)
    date = tk.Entry(labelFrame)
    date.place(relx=0.45, rely=0.1, relwidth=0.5, relheight=0.08)
    date.insert(0, tree.item(selected_item)['values'][1])

    tk.Label(labelFrame, text="Product Name: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.2, relheight=0.08)
    prodName = tk.Entry(labelFrame)
    prodName.place(relx=0.45, rely=0.2, relwidth=0.5, relheight=0.08)
    prodName.insert(0, tree.item(selected_item)['values'][2])

    tk.Label(labelFrame, text="Product Price: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.3, relheight=0.08)
    prodPrice = tk.Entry(labelFrame)
    prodPrice.place(relx=0.45, rely=0.3, relwidth=0.5, relheight=0.08)
    prodPrice.insert(0, tree.item(selected_item)['values'][3])

    tk.Label(labelFrame, text="Quantity: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.4, relheight=0.08)
    quantity = tk.Entry(labelFrame)
    quantity.place(relx=0.45, rely=0.4, relwidth=0.5, relheight=0.08)
    quantity.insert(0, tree.item(selected_item)['values'][4])

    tk.Label(labelFrame, text="Product Type: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.5, relheight=0.08)
    productTypeVar = tk.StringVar()
    productTypeOptions = ['liquid', 'solid', 'powder']
    productTypeMenu = ttk.Combobox(labelFrame, textvariable=productTypeVar, values=productTypeOptions, state='readonly')
    productTypeMenu.place(relx=0.45, rely=0.5, relwidth=0.5, relheight=0.08)
    productTypeMenu.set(tree.item(selected_item)['values'][5])

    tk.Label(labelFrame, text="Unit: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.6, relheight=0.08)
    unitVar = tk.StringVar()
    unitOptions = ['ml', 'litre', 'per piece', 'per unit', 'grams', 'kilograms']
    unitMenu = ttk.Combobox(labelFrame, textvariable=unitVar, values=unitOptions, state='readonly')
    unitMenu.place(relx=0.45, rely=0.6, relwidth=0.5, relheight=0.08)
    unitMenu.set(tree.item(selected_item)['values'][6])

    tk.Button(wn, text="Update Product", bg='#d1ccc0', fg='black', command=submit).place(relx=0.28, rely=0.85, relwidth=0.18, relheight=0.08)
    tk.Button(wn, text="Quit", bg='#f7f1e3', fg='black', command=wn.destroy).place(relx=0.53, rely=0.85, relwidth=0.18, relheight=0.08)

    wn.mainloop()

def restore_product():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showinfo("Error", "No product selected")
        return

    prod_id = tree.item(selected_item)['values'][0]

    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM deleted_products WHERE prodID = %s", (prod_id,))
    if not cursor.fetchone():
        messagebox.showinfo("Error", "Product with this ID does not exist in deleted products")
        return

    cursor.execute("INSERT INTO products SELECT * FROM deleted_products WHERE prodID = %s", (prod_id,))
    cursor.execute("DELETE FROM deleted_products WHERE prodID = %s", (prod_id,))
    db.commit()
    db.close()
    messagebox.showinfo('Success', "Product restored successfully")
    view_deleted_products()

def delete_product():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showinfo("Error", "No product selected")
        return

    prod_id = tree.item(selected_item)['values'][0]

    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM products WHERE prodID = %s", (prod_id,))
    if not cursor.fetchone():
        messagebox.showinfo("Error", "Product with this ID does not exist")
        return

    cursor.execute("INSERT INTO deleted_products SELECT * FROM products WHERE prodID = %s", (prod_id,))
    cursor.execute("DELETE FROM sales WHERE prodID = %s", (prod_id,))
    cursor.execute("DELETE FROM products WHERE prodID = %s", (prod_id,))
    db.commit()
    db.close()
    messagebox.showinfo('Success', "Product deleted successfully")
    view_products()

def update_customer():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showinfo("Error", "No customer selected")
        return

    cust_id = tree.item(selected_item)['values'][0]

    def submit():
        cust_name = custName.get()
        cust_date = date.get()

        if not cust_name or not cust_date:
            messagebox.showinfo("Error", "All fields are required")
            return

        if not validate_date(cust_date):
            messagebox.showinfo("Error", "Invalid date format. Use YYYY-MM-DD")
            return

        db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
        cursor = db.cursor()
        cursor.execute("UPDATE customers SET custName = %s, date = %s WHERE custID = %s",
                       (cust_name, cust_date, cust_id))
        db.commit()
        db.close()
        messagebox.showinfo('Success', "Customer updated successfully")
        wn.destroy()
        view_customers()

    wn = tk.Toplevel()
    wn.title("Update Customer")
    wn.geometry("800x700")
    wn.configure(bg='mint cream')
    wn.resizable(True, True)

    headingFrame1 = tk.Frame(wn, bg='LightBlue1', bd=5)
    headingFrame1.place(relx=0.25, rely=0.1, relwidth=0.5, relheight=0.13)
    headingLabel = tk.Label(headingFrame1, text="Update Customer", fg='grey19', font=('Courier', 15, 'bold'))
    headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

    labelFrame = tk.Frame(wn, bg='mint cream')
    labelFrame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.5)

    tk.Label(labelFrame, text="Customer Name: ", fg='black', bg='mint cream').place(relx=0.05, rely=0.2, relheight=0.08)
    custName = tk.Entry(labelFrame)
    custName.place(relx=0.45, rely=0.2, relwidth=0.5, relheight=0.08)
    custName.insert(0, tree.item(selected_item)['values'][1])

    tk.Label(labelFrame, text="Date (YYYY-MM-DD): ", fg='black', bg='mint cream').place(relx=0.05, rely=0.3, relheight=0.08)
    date = tk.Entry(labelFrame)
    date.place(relx=0.45, rely=0.3, relwidth=0.5, relheight=0.08)
    date.insert(0, tree.item(selected_item)['values'][2])

    tk.Button(wn, text="Update Customer", bg='#d1ccc0', fg='black', command=submit).place(relx=0.28, rely=0.85, relwidth=0.18, relheight=0.08)
    tk.Button(wn, text="Quit", bg='#f7f1e3', fg='black', command=wn.destroy).place(relx=0.53, rely=0.85, relwidth=0.18, relheight=0.08)

    wn.mainloop()

def view_products():
    tree["columns"] = ('prodID', 'date', 'prodName', 'prodPrice', 'quantity', 'prodType', 'unit')
    tree.heading('prodID', text='Product ID', anchor='center')
    tree.heading('date', text='Date', anchor='center')
    tree.heading('prodName', text='Product Name', anchor='center')
    tree.heading('prodPrice', text='Product Price', anchor='center')
    tree.heading('quantity', text='Quantity', anchor='center')
    tree.heading('prodType', text='Product Type', anchor='center')
    tree.heading('unit', text='Unit', anchor='center')

    tree.column('#0', width=0, stretch='no')
    tree.column('prodID', anchor='center', width=100)
    tree.column('date', anchor='center', width=100)
    tree.column('prodName', anchor='center', width=150)
    tree.column('prodPrice', anchor='center', width=100)
    tree.column('quantity', anchor='center', width=100)
    tree.column('prodType', anchor='center', width=100)
    tree.column('unit', anchor='center', width=100)

    tree.delete(*tree.get_children())
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    db.close()

    for i, prod in enumerate(products):
        tag = 'evenrow' if i % 2 == 0 else 'oddrow'
        tree.insert('', 'end', values=prod, tags=(tag, 'boldfont'))

def view_deleted_products():
    tree["columns"] = ('prodID', 'date', 'prodName', 'prodPrice', 'quantity', 'prodType', 'unit')
    tree.heading('prodID', text='Product ID', anchor='center')
    tree.heading('date', text='Date', anchor='center')
    tree.heading('prodName', text='Product Name', anchor='center')
    tree.heading('prodPrice', text='Product Price', anchor='center')
    tree.heading('quantity', text='Quantity', anchor='center')
    tree.heading('prodType', text='Product Type', anchor='center')
    tree.heading('unit', text='Unit', anchor='center')

    tree.column('#0', width=0, stretch='no')
    tree.column('prodID', anchor='center', width=100)
    tree.column('date', anchor='center', width=100)
    tree.column('prodName', anchor='center', width=150)
    tree.column('prodPrice', anchor='center', width=100)
    tree.column('quantity', anchor='center', width=100)
    tree.column('prodType', anchor='center', width=100)
    tree.column('unit', anchor='center', width=100)

    tree.delete(*tree.get_children())
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM deleted_products")
    products = cursor.fetchall()
    db.close()

    for i, prod in enumerate(products):
        tag = 'evenrow' if i % 2 == 0 else 'oddrow'
        tree.insert('', 'end', values=prod, tags=(tag, 'boldfont'))

def new_customer():
    def submit():
        cust_id = custID.get()
        cust_name = custName.get()
        dt = date.get()
        prod_id = prodID.get()
        qty = quantity.get()

        if not cust_id or not cust_name or not dt or not prod_id or not qty:
            messagebox.showinfo("Error", "All fields are required")
            return

        if not validate_date(dt):
            messagebox.showinfo("Error", "Invalid date format. Use YYYY-MM-DD")
            return

        try:
            qty = int(qty)
        except ValueError:
            messagebox.showinfo("Error", "Invalid quantity format")
            return

        db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
        cursor = db.cursor()

        cursor.execute("SELECT quantity, date FROM products WHERE prodID = %s", (prod_id,))
        product = cursor.fetchone()
        if not product:
            messagebox.showinfo("Error", "Product with this ID does not exist")
            return
        if product[0] < qty:
            messagebox.showinfo("Error", "Insufficient quantity in inventory")
            return
        if datetime.datetime.strptime(dt, '%Y-%m-%d') < datetime.datetime.strptime(product[1], '%Y-%m-%d'):
            messagebox.showinfo("Error", "Sale date cannot be before the product was added to inventory")
            return

        cursor.execute("SELECT * FROM customers WHERE custID = %s", (cust_id,))
        if not cursor.fetchone():
            cursor.execute("INSERT INTO customers (custID, custName, date) VALUES (%s, %s, %s)", (cust_id, cust_name, dt))

        cursor.execute("INSERT INTO sales (custID, prodID, quantity) VALUES (%s, %s, %s)", (cust_id, prod_id, qty))
        cursor.execute("UPDATE products SET quantity = quantity - %s WHERE prodID = %s", (qty, prod_id))
        db.commit()
        db.close()
        messagebox.showinfo('Success', "Customer and sale added successfully")
        wn.destroy()
        view_customers()

    wn = tk.Toplevel()
    wn.title("New Customer")
    wn.geometry("400x450")
    wn.configure(bg='mint cream')
    wn.resizable(True, True)

    tk.Label(wn, text="Enter Customer ID", bg='mint cream').place(x=30, y=30)
    custID = tk.Entry(wn)
    custID.place(x=180, y=30)

    tk.Label(wn, text="Enter Customer Name", bg='mint cream').place(x=30, y=70)
    custName = tk.Entry(wn)
    custName.place(x=180, y=70)

    tk.Label(wn, text="Enter Date (YYYY-MM-DD)", bg='mint cream').place(x=30, y=110)
    date = tk.Entry(wn)
    date.place(x=180, y=110)

    tk.Label(wn, text="Enter Product ID", bg='mint cream').place(x=30, y=150)
    prodID = tk.Entry(wn)
    prodID.place(x=180, y=150)

    tk.Label(wn, text="Enter Quantity", bg='mint cream').place(x=30, y=190)
    quantity = tk.Entry(wn)
    quantity.place(x=180, y=190)

    tk.Button(wn, text="Add Customer and Sale", bg='LightBlue1', fg='black', command=submit).place(x=150, y=230)

    wn.mainloop()

def generate_bill():
    def submit():
        cust_id = custID.get()
        if not cust_id:
            messagebox.showinfo("Error", "Customer ID is required")
            return

        db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
        cursor = db.cursor()
        cursor.execute("""
            SELECT customers.custID, customers.custName, customers.date, products.prodID, products.prodName, sales.quantity, products.prodPrice, products.unit
            FROM sales
            JOIN customers ON sales.custID = customers.custID
            JOIN products ON sales.prodID = products.prodID
            WHERE customers.custID = %s
        """, (cust_id,))
        sales_data = cursor.fetchall()
        db.close()

        if not sales_data:
            messagebox.showinfo("Error", "No sales found for this customer ID")
            return

        bill_window = tk.Toplevel(wn)
        bill_window.title("Bill")
        bill_window.geometry("800x600")
        bill_window.configure(bg='mint cream')
        bill_window.resizable(True, True)

        headingLabel = tk.Label(bill_window, text="Invoice", fg='grey19', font=('Courier', 20, 'bold'), bg='mint cream')
        headingLabel.pack(pady=10)

        customer_info = f"Customer ID: {sales_data[0][0]}\nCustomer Name: {sales_data[0][1]}\nDate: {sales_data[0][2]}"
        customerLabel = tk.Label(bill_window, text=customer_info, fg='black', font=('Courier', 12), bg='mint cream')
        customerLabel.pack()

        bill_text = ""
        total_amount = 0
        for sale in sales_data:
            line = f"Product ID: {sale[3]}, Product Name: {sale[4]}, Quantity: {sale[5]}, Price: {sale[6]}, Unit: {sale[7]}\n"
            bill_text += line
            total_amount += sale[5] * float(sale[6])
        
        bill_text += f"\nTotal Amount: {total_amount:.2f}"

        billLabel = tk.Label(bill_window, text=bill_text, fg='black', font=('Courier', 12), bg='mint cream', justify="left")
        billLabel.pack(pady=10)

        scroll = tk.Scrollbar(bill_window, orient="vertical")
        scroll.pack(side='right', fill='y')

        billText = tk.Text(bill_window, yscrollcommand=scroll.set, bg='mint cream')
        billText.pack(expand=True, fill='both')
        billText.insert(tk.END, bill_text)
        billText.config(state=tk.DISABLED)

        scroll.config(command=billText.yview)

        tk.Button(bill_window, text="Close", bg='#f7f1e3', fg='black', command=bill_window.destroy).pack(pady=5)

    def view_customers_and_generate():
        def select_customer():
            selected_item = customer_list.selection()
            if not selected_item:
                messagebox.showinfo("Error", "No customer selected")
                return

            cust_id = customer_list.item(selected_item)['values'][0]
            custID.delete(0, tk.END)
            custID.insert(0, cust_id)
            customer_window.destroy()

        customer_window = tk.Toplevel()
        customer_window.title("View Customers")
        customer_window.geometry("800x600")
        customer_window.configure(bg='mint cream')

        columns = ('custID', 'custName', 'date')
        customer_list = ttk.Treeview(customer_window, columns=columns, show='headings')
        for col in columns:
            customer_list.heading(col, text=col, anchor='center')
            customer_list.column(col, anchor='center', width=100, stretch=tk.YES)
        customer_list.pack(fill='both', expand=True)
        configure_table_style(customer_list)

        scroll = tk.Scrollbar(customer_window, orient="vertical", command=customer_list.yview)
        customer_list.configure(yscrollcommand=scroll.set)
        scroll.pack(side='right', fill='y')

        db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
        cursor = db.cursor()
        cursor.execute("SELECT * FROM customers")
        customers = cursor.fetchall()
        db.close()

        for i, cust in enumerate(customers):
            tag = 'evenrow' if i % 2 == 0 else 'oddrow'
            customer_list.insert('', 'end', values=cust, tags=(tag, 'boldfont'))

        tk.Button(customer_window, text="Select Customer", bg='LightBlue1', fg='black', command=select_customer).pack(pady=10)

    wn = tk.Toplevel()
    wn.title("Generate Bill")
    wn.geometry("400x200")
    wn.configure(bg='mint cream')
    wn.resizable(True, True)

    tk.Label(wn, text="Enter Customer ID", bg='mint cream').place(x=30, y=30)
    custID = tk.Entry(wn)
    custID.place(x=180, y=30)

    tk.Button(wn, text="Generate Bill", bg='LightBlue1', fg='black', command=submit).place(x=150, y=70)
    tk.Button(wn, text="View Customers", bg='LightBlue1', fg='black', command=view_customers_and_generate).place(x=150, y=110)

    wn.mainloop()

def view_customers():
    tree["columns"] = ('custID', 'custName', 'date')
    tree.heading('custID', text='Customer ID', anchor='center')
    tree.heading('custName', text='Customer Name', anchor='center')
    tree.heading('date', text='Date', anchor='center')

    tree.column('#0', width=0, stretch='no')
    tree.column('custID', anchor='center', width=100)
    tree.column('custName', anchor='center', width=200)
    tree.column('date', anchor='center', width=100)

    tree.delete(*tree.get_children())
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM customers")
    customers = cursor.fetchall()
    db.close()

    for i, cust in enumerate(customers):
        tag = 'evenrow' if i % 2 == 0 else 'oddrow'
        tree.insert('', 'end', values=cust, tags=(tag, 'boldfont'))

def delete_customer():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showinfo("Error", "No customer selected")
        return

    cust_id = tree.item(selected_item)['values'][0]

    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM customers WHERE custID = %s", (cust_id,))
    if not cursor.fetchone():
        messagebox.showinfo("Error", "Customer with this ID does not exist")
        return

    cursor.execute("INSERT INTO deleted_customers SELECT * FROM customers WHERE custID = %s", (cust_id,))
    cursor.execute("DELETE FROM sales WHERE custID = %s", (cust_id,))
    cursor.execute("DELETE FROM customers WHERE custID = %s", (cust_id,))
    db.commit()
    db.close()
    messagebox.showinfo('Success', "Customer deleted successfully")
    view_customers()

def view_deleted_customers():
    tree["columns"] = ('custID', 'custName', 'date')
    tree.heading('custID', text='Customer ID', anchor='center')
    tree.heading('custName', text='Customer Name', anchor='center')
    tree.heading('date', text='Date', anchor='center')

    tree.column('#0', width=0, stretch='no')
    tree.column('custID', anchor='center', width=100)
    tree.column('custName', anchor='center', width=200)
    tree.column('date', anchor='center', width=100)

    tree.delete(*tree.get_children())
    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM deleted_customers")
    customers = cursor.fetchall()
    db.close()

    for i, cust in enumerate(customers):
        tag = 'evenrow' if i % 2 == 0 else 'oddrow'
        tree.insert('', 'end', values=cust, tags=(tag, 'boldfont'))

def validate_date(date_text):
    try:
        datetime.datetime.strptime(date_text, '%Y-%m-%d')
        return True
    except ValueError:
        return False

# Main GUI window
root = tk.Tk()
root.title("Shop Management System")
root.geometry('1010x530')  # Set initial size
root.configure(bg='mint cream')
root.resizable(True, True)

# StringVars
prodID = tk.StringVar()
prodName = tk.StringVar()
prodPrice = tk.StringVar()
quantity = tk.StringVar()
productTypeVar = tk.StringVar()
unitVar = tk.StringVar()

custID = tk.StringVar()
custName = tk.StringVar()
date = tk.StringVar()

# Frames
left_frame = tk.Frame(root, bg='LightSkyBlue')
left_frame.place(relwidth=0.3, relheight=1)

RT_frame = tk.Frame(root, bg='DeepSkyBlue')
RT_frame.place(relx=0.3, relheight=0.2, relwidth=0.7)

RB_frame = tk.Frame(root)
RB_frame.place(relx=0.3, rely=0.2, relheight=0.8, relwidth=0.7)

# Left Frame
buttons = [
    ("Add a Product", add_product),
    ("View Products", view_products),
    ("Update Product", update_product),
    ("Delete a Product", delete_product),
    ("View Deleted Products", view_deleted_products),
    ("Restore Product", restore_product),
    ("New Customer", new_customer),
    ("View Customers", view_customers),
    ("Generate Bill", generate_bill),
    ("Update Customer", update_customer),
    ("Delete Customer", delete_customer),
    ("View Deleted Customers", view_deleted_customers)
]

for i, (text, command) in enumerate(buttons):
    btn = tk.Button(left_frame, text=text, font=('Gill Sans MT', 13), bg='SteelBlue', fg='white', command=command)
    btn.pack(pady=10, padx=10, fill='x')

# Right Bottom Frame
columns = ('custID', 'custName', 'date')
tree = ttk.Treeview(RB_frame, selectmode='browse', columns=columns)

scroll_x = tk.Scrollbar(tree, orient='horizontal', command=tree.xview)
scroll_y = tk.Scrollbar(tree, orient='vertical', command=tree.yview)
scroll_x.pack(side='bottom', fill='x')
scroll_y.pack(side='right', fill='y')
tree.configure(xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

tree.heading('custID', text='Customer ID', anchor='center')
tree.heading('custName', text='Customer Name', anchor='center')
tree.heading('date', text='Date', anchor='center')

tree.column('#0', width=0, stretch='no')
tree.column('custID', anchor='center', width=100)
tree.column('custName', anchor='center', width=200)
tree.column('date', anchor='center', width=100)

tree.tag_configure('evenrow', background='#FFCDD2')
tree.tag_configure('oddrow', background='#C8E6C9')

tree.place(y=30, x=0, relheight=0.9, relwidth=1)

root.mainloop()
