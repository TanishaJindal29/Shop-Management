import tkinter as tk
from tkinter import messagebox, font, ttk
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
        prodPrice VARCHAR(50),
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
        prodPrice VARCHAR(50),
        quantity INTEGER,
        prodType VARCHAR(20),
        unit VARCHAR(20)
    )
"""
my_cursor.execute(query)

def add_product():
    def submit():
        prod_date = date.get()
        prod_id = prodID.get()
        prod_name = prodName.get()
        prod_price = prodPrice.get()
        prod_quantity = quantity.get()
        prod_type = productTypeVar.get()
        prod_unit = unitVar.get()

        if not prod_date or not prod_id or not prod_name or not prod_price or not prod_quantity or prod_type == 'Select Product Type' or prod_unit == 'Select Unit':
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

    wn = tk.Toplevel(main_menu)
    wn.title("Add Product")
    wn.geometry("800x700")
    wn.configure(bg='mint cream')
    wn.resizable(True, True)  # Allow the window to be resizable
    wn.grab_set()  # Make the window modal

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

def delete_product():
    def delete_by_id():
        def submit():
            prod_id = prodID.get()
            if not prod_id:
                messagebox.showinfo("Error", "Product ID is required")
                return

            db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
            cursor = db.cursor()
            cursor.execute("SELECT * FROM products WHERE prodID = %s", (prod_id,))
            if not cursor.fetchone():
                messagebox.showinfo("Error", "Product with this ID does not exist")
                return

            cursor.execute("DELETE FROM products WHERE prodID = %s", (prod_id,))
            cursor.execute("DELETE FROM sales WHERE prodID = %s", (prod_id,))
            cursor.execute("INSERT INTO deleted_products SELECT * FROM products WHERE prodID = %s", (prod_id,))
            db.commit()
            db.close()
            messagebox.showinfo('Success', "Product deleted successfully")
            wn.destroy()

        def show_products():
            db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
            cursor = db.cursor()
            cursor.execute("SELECT * FROM products")
            products = cursor.fetchall()
            db.close()
            product_list.delete(*product_list.get_children())
            for prod in products:
                product_list.insert('', 'end', values=prod)

        wn = tk.Toplevel(main_menu)
        wn.title("Delete Product by ID")
        wn.geometry("700x500")
        wn.configure(bg='mint cream')
        wn.grab_set()  # Make the window modal

        tk.Label(wn, text="Enter Product ID", bg='mint cream').place(x=30, y=30)
        prodID = tk.Entry(wn)
        prodID.place(x=180, y=30)

        tk.Button(wn, text="Delete Product", command=submit, bg='LightBlue1', fg='black').place(x=150, y=70)
        tk.Button(wn, text="Show Products", command=show_products, bg='LightBlue1', fg='black').place(x=300, y=70)

        columns = ('prodID', 'date', 'prodName', 'prodPrice', 'quantity', 'prodType', 'unit')
        product_list = ttk.Treeview(wn, columns=columns, show='headings')
        for col in columns:
            product_list.heading(col, text=col)
            product_list.column(col, anchor='center')
        product_list.place(x=30, y=110, width=640, height=300)

        scroll = tk.Scrollbar(wn, orient="vertical", command=product_list.yview)
        product_list.configure(yscrollcommand=scroll.set)
        scroll.place(x=670, y=110, height=300)

        product_list.tag_configure('oddrow', font=('Arial', 12, 'bold'))
        product_list.tag_configure('evenrow', font=('Arial', 12, 'bold'))
        product_list.tag_configure('oddrow', background='lightblue')
        product_list.tag_configure('evenrow', background='lightgray')

        wn.mainloop()

    def delete_by_selection():
        def submit():
            selected_item = product_list.selection()
            if not selected_item:
                messagebox.showinfo("Error", "No product selected")
                return

            prod_id = product_list.item(selected_item)['values'][0]

            db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
            cursor = db.cursor()
            cursor.execute("DELETE FROM products WHERE prodID = %s", (prod_id,))
            cursor.execute("DELETE FROM sales WHERE prodID = %s", (prod_id,))
            cursor.execute("INSERT INTO deleted_products SELECT * FROM products WHERE prodID = %s", (prod_id,))
            db.commit()
            db.close()
            messagebox.showinfo('Success', "Product deleted successfully")
            wn.destroy()

        def show_products():
            db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
            cursor = db.cursor()
            cursor.execute("SELECT * FROM products")
            products = cursor.fetchall()
            db.close()
            product_list.delete(*product_list.get_children())
            for prod in products:
                product_list.insert('', 'end', values=prod)

        wn = tk.Toplevel(main_menu)
        wn.title("Delete Product by Selection")
        wn.geometry("700x500")
        wn.configure(bg='mint cream')
        wn.grab_set()  # Make the window modal

        tk.Button(wn, text="Show Products", command=show_products, bg='LightBlue1', fg='black').place(x=300, y=30)

        columns = ('prodID', 'date', 'prodName', 'prodPrice', 'quantity', 'prodType', 'unit')
        product_list = ttk.Treeview(wn, columns=columns, show='headings')
        for col in columns:
            product_list.heading(col, text=col)
            product_list.column(col, anchor='center')
        product_list.place(x=30, y=70, width=640, height=300)

        scroll = tk.Scrollbar(wn, orient="vertical", command=product_list.yview)
        product_list.configure(yscrollcommand=scroll.set)
        scroll.place(x=670, y=70, height=300)

        product_list.tag_configure('oddrow', font=('Arial', 12, 'bold'))
        product_list.tag_configure('evenrow', font=('Arial', 12, 'bold'))
        product_list.tag_configure('oddrow', background='lightblue')
        product_list.tag_configure('evenrow', background='lightgray')

        tk.Button(wn, text="Delete Selected Product", command=submit, bg='LightBlue1', fg='black').place(x=300, y=400)

        wn.mainloop()

    wn = tk.Toplevel(main_menu)
    wn.title("Delete Product")
    wn.geometry("700x500")
    wn.configure(bg='mint cream')
    wn.grab_set()  # Make the window modal

    tk.Button(wn, text="Delete by Product ID", command=delete_by_id, bg='LightBlue1', fg='black').place(x=200, y=100, width=300, height=50)
    tk.Button(wn, text="Delete by Selecting Product", command=delete_by_selection, bg='LightBlue1', fg='black').place(x=200, y=200, width=300, height=50)

    wn.mainloop()

def view_products():
    wn = tk.Toplevel(main_menu)
    wn.title("View Products")
    wn.geometry("700x500")
    wn.configure(bg='mint cream')
    wn.grab_set()  # Make the window modal

    columns = ('prodID', 'date', 'prodName', 'prodPrice', 'quantity', 'prodType', 'unit')
    product_list = ttk.Treeview(wn, columns=columns, show='headings')
    for col in columns:
        product_list.heading(col, text=col)
        product_list.column(col, anchor='center')
    product_list.pack(fill db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    db.close()

    for prod in products:
        product_list.insert('', 'end', values=prod)

    # Apply alternating row colors and bold font
    for i, item in enumerate(product_list.get_children()):
        if i % 2 == 0:
            product_list.item(item, tags=('evenrow',))
        else:
            product_list.item(item, tags=('oddrow',))
    product_list.tag_configure('evenrow', background='lightblue', font=('Arial', 12, 'bold'))
    product_list.tag_configure('oddrow', background='lightgray', font=('Arial', 12, 'bold'))

    wn.mainloop()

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

    wn = tk.Toplevel(main_menu)
    wn.title("New Customer")
    wn.geometry("400x450")
    wn.configure(bg='mint cream')
    wn.resizable(True, True)
    wn.grab_set()  # Make the window modal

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
    def generate_by_id():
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

            bill_window = tk.Toplevel(main_menu)
            bill_window.title("Bill")
            bill_window.geometry("800x600")
            bill_window.configure(bg='mint cream')
            bill_window.resizable(True, True)
            bill_window.grab_set()  # Make the window modal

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

            billText = tk.Text(bill_window, yscrollcommand=scroll.set, bg='mint cream', font=('Courier', 12))
            billText.pack(expand=True, fill='both')
            billText.insert(tk.END, bill_text)
            billText.config(state=tk.DISABLED)

            scroll.config(command=billText.yview)

            tk.Button(bill_window, text="Close", bg='#f7f1e3', fg='black', command=bill_window.destroy).pack(pady=5)

            tk.Button(bill_window, text="View Customers", bg='LightBlue1', fg='black', command=view_customers).pack(pady=5)

        wn = tk.Toplevel(main_menu)
        wn.title("Generate Bill by Customer ID")
        wn.geometry("400x200")
        wn.configure(bg='mint cream')
        wn.resizable(True, True)
        wn.grab_set()  # Make the window modal

        tk.Label(wn, text="Enter Customer ID", bg='mint cream').place(x=30, y=30)
        custID = tk.Entry(wn)
        custID.place(x=180, y=30)

        tk.Button(wn, text="Generate Bill", bg='LightBlue1', fg='black', command=submit).place(x=150, y=70)
        tk.Button(wn, text="View Customers", bg='LightBlue1', fg='black', command=view_customers).place(x=150, y=110)

        wn.mainloop()

    def generate_by_selection():
        def submit():
            selected_item = customer_list.selection()
            if not selected_item:
                messagebox.showinfo("Error", "No customer selected")
                return

            cust_id = customer_list.item(selected_item)['values'][0]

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

            bill_window = tk.Toplevel(main_menu)
            bill_window.title("Bill")
            bill_window.geometry("800x600")
            bill_window.configure(bg='mint cream')
            bill_window.resizable(True, True)
            bill_window.grab_set()  # Make the window modal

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

            billText = tk.Text(bill_window, yscrollcommand=scroll.set, bg='mint cream', font=('Courier', 12))
            billText.pack(expand=True, fill='both')
            billText.insert(tk.END, bill_text)
            billText.config(state=tk.DISABLED)

            scroll.config(command=billText.yview)

            tk.Button(bill_window, text="Close", bg='#f7f1e3', fg='black', command=bill_window.destroy).pack(pady=5)

        def show_customers():
            db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
            cursor = db.cursor()
            cursor.execute("""
                SELECT customers.custID, customers.custName, customers.date, products.prodID, products.prodName, sales.quantity, products.prodPrice, products.unit
                FROM sales
                JOIN customers ON sales.custID = customers.custID
                JOIN products ON sales.prodID = products.prodID
            """)
            customer_data = cursor.fetchall()
            db.close()
            customer_list.delete(*customer_list.get_children())
            for cust in customer_data:
                customer_list.insert('', 'end', values=cust)

        wn = tk.Toplevel(main_menu)
        wn.title("Generate Bill by Selection")
        wn.geometry("800x600")
        wn.configure(bg='mint cream')
        wn.grab_set()  # Make the window modal

        tk.Button(wn, text="Show Customers", command=show_customers, bg='LightBlue1', fg='black').place(x=300, y=30)

        columns = ('custID', 'custName', 'date', 'prodID', 'prodName', 'quantity', 'prodPrice', 'unit')
        customer_list = ttk.Treeview(wn, columns=columns, show='headings')
        for col in columns:
            customer_list.heading(col, text=col)
            customer_list.column(col, anchor='center')
        customer_list.place(x=30, y=70, width=740, height=300)

        scroll = tk.Scrollbar(wn, orient="vertical", command=customer_list.yview)
        customer_list.configure(yscrollcommand=scroll.set)
        scroll.place(x=770, y=70, height=300)

        customer_list.tag_configure('oddrow', font=('Arial', 12, 'bold'))
        customer_list.tag_configure('evenrow', font=('Arial', 12, 'bold'))
        customer_list.tag_configure('oddrow', background='lightblue')
        customer_list.tag_configure('evenrow', background='lightgray')

        tk.Button(wn, text="Generate Bill for Selected Customer", command=submit, bg='LightBlue1', fg='black').place(x=300, y=400)

        wn.mainloop()

    wn = tk.Toplevel(main_menu)
    wn.title("Generate Bill")
    wn.geometry("700x500")
    wn.configure(bg='mint cream')
    wn.grab_set()  # Make the window modal

    tk.Button(wn, text="Generate by Customer ID", command=generate_by_id, bg='LightBlue1', fg='black').place(x=200, y=100, width=300, height=50)
    tk.Button(wn, text="Generate by Selecting Customer", command=generate_by_selection, bg='LightBlue1', fg='black').place(x=200, y=200, width=300, height=50)

    wn.mainloop()

def view_customers():
    wn = tk.Toplevel(main_menu)
    wn.title("View Customers")
    wn.geometry("800x600")
    wn.configure(bg='mint cream')
    wn.resizable(True, True)
    wn.grab_set()  # Make the window modal

    frame = tk.Frame(wn)
    frame.pack(fill='both', expand=True)

    canvas = tk.Canvas(frame)
    canvas.pack(side='left', fill='both', expand=True)

    scrollbar = tk.Scrollbar(frame, orient='vertical', command=canvas.yview)
    scrollbar.pack(side='right', fill='y')
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.bind('<Configure>', lambda e: canvas.configure(scrollregion=canvas.bbox('all')))

    inner_frame = tk.Frame(canvas, bg='mint cream')
    canvas.create_window((0, 0), window=inner_frame, anchor='nw')

    columns = ('custID', 'custName', 'date', 'prodID', 'prodName', 'quantity', 'prodPrice', 'unit')
    customer_list = ttk.Treeview(inner_frame, columns=columns, show='headings')
    for col in columns:
        customer_list.heading(col, text=col)
        customer_list.column(col, anchor='center')
    customer_list.pack(fill='both', expand=True)

    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("""
        SELECT customers.custID, customers.custName, customers.date, products.prodID, products.prodName, sales.quantity, products.prodPrice, products.unit
        FROM sales
        JOIN customers ON sales.custID = customers.custID
        JOIN products ON sales.prodID = products.prodID
    """)
    customer_data = cursor.fetchall()
    db.close()

    for cust in customer_data:
        customer_list.insert('', 'end', values=cust)

    # Apply alternating row colors and bold font
    for i, item in enumerate(customer_list.get_children()):
        if i % 2 == 0:
            customer_list.item(item, tags=('evenrow',))
        else:
            customer_list.item(item, tags=('oddrow',))
    customer_list.tag_configure('evenrow', background='lightblue', font=('Arial', 12, 'bold'))
    customer_list.tag_configure('oddrow', background='lightgray', font=('Arial', 12, 'bold'))

    wn.mainloop()

def view_deleted_products():
    wn = tk.Toplevel(main_menu)
    wn.title("View Deleted Products")
    wn.geometry("700x500")
    wn.configure(bg='mint cream')
    wn.grab_set()  # Make the window modal

    columns = ('prodID', 'date', 'prodName', 'prodPrice', 'quantity', 'prodType', 'unit')
    product_list = ttk.Treeview(wn, columns=columns, show='headings')
    for col in columns:
        product_list.heading(col, text=col)
        product_list.column(col, anchor='center')
    product_list.pack(fill='both', expand=True)

    scroll = tk.Scrollbar(wn, orient="vertical", command=product_list.yview)
    product_list.configure(yscrollcommand=scroll.set)
    scroll.pack(side='right', fill='y')

    db = mysql.connector.connect(user="root", passwd="root", host="localhost", database="Shop")
    cursor = db.cursor()
    cursor.execute("SELECT * FROM deleted_products")
    products = cursor.fetchall()
    db.close()

    for prod in products:
        product_list.insert('', 'end', values=prod)

    # Apply alternating row colors and bold font
    for i, item in enumerate(product_list.get_children()):
        if i % 2 == 0:
            product_list.item(item, tags=('evenrow',))
        else:
            product_list.item(item, tags=('oddrow',))
    product_list.tag_configure('evenrow', background='lightblue', font=('Arial', 12, 'bold'))
    product_list.tag_configure('oddrow', background='lightgray', font=('Arial', 12, 'bold'))

    wn.mainloop()

def validate_date(date_text):
    try:
        datetime.datetime.strptime(date_text, '%Y-%m-%d')
        return True
    except ValueError:
        return False

main_menu = tk.Tk()
main_menu.title("Shop Management System")
main_menu.configure(bg='mint cream')
main_menu.minsize(width=500, height=500)
main_menu.geometry("700x800")
main_menu.resizable(True, True)

headingFrame1 = tk.Frame(main_menu, bg="LightBlue1", bd=5)
headingFrame1.place(relx=0.2, rely=0.1, relwidth=0.6, relheight=0.16)
headingLabel = tk.Label(headingFrame1, text="Welcome to Shop Management System", fg='grey19', font=('Courier', 15, 'bold'))
headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

menu_options = [
    ("Add a Product", add_product),
    ("View Products", view_products),
    ("Delete a Product", delete_product),
    ("View Deleted Products", view_deleted_products),
    ("New Customer", new_customer),
    ("View Customers", view_customers),
    ("Generate Bill", generate_bill)
]

menu = tk.StringVar()
menu.set("Select an Option")

dropdown = tk.OptionMenu(main_menu, menu, *[option[0] for option in menu_options], command=lambda selected: (menu.set("Select an Option"), menu_options[[option[0] for option in menu_options].index(selected)][1]()))
dropdown.config(width=20, font=('Helvetica', 14, 'bold'), bg='LightBlue1', fg='black')
dropdown['menu'].config(font=('Helvetica', 14))
dropdown.place(relx=0.35, rely=0.35)

main_menu.mainloop()

    
