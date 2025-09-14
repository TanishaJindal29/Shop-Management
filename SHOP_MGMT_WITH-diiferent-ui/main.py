import tkinter as tk
from tkinter import messagebox, ttk
import mysql.connector
from database import create_tables
from products import add_product, update_product, delete_product, restore_product, get_all_products, get_all_deleted_products
from customers import add_customer, update_customer, delete_customer, restore_customer, get_all_customers, get_all_deleted_customers, get_sales_by_customer
from utils import validate_date, configure_table_style

def add_product_gui():
    def submit():
        prod_id = prodID.get()
        prod_date = date.get()
        prod_name = prodName.get()
        prod_price = prodPrice.get()
        prod_quantity = quantity.get()
        prod_type = productTypeVar.get()
        prod_unit = unitVar.get()

        if not prod_date or not prod_id or not prod_name or not prod_price or not prod_quantity or not prod_type or not prod_unit:
            messagebox.showinfo("Error", "All fields are required")
            return

        if not validate_date(prod_date):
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

        add_product(prod_id, prod_date, prod_name, prod_price, prod_quantity, prod_type, prod_unit)
        messagebox.showinfo('Success', "Product added successfully")
        wn.destroy()
        view_products()

    wn = tk.Toplevel()
    wn.title("Add Product")
    wn.geometry("800x700")
    wn.configure(bg='#f2f2f2')
    wn.resizable(True, True)

    headingFrame1 = tk.Frame(wn, bg='#512da8', bd=5)
    headingFrame1.place(relx=0.25, rely=0.1, relwidth=0.5, relheight=0.13)
    headingLabel = tk.Label(headingFrame1, text="Add a Product", fg='white', font=('Courier', 15, 'bold'))
    headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

    labelFrame = tk.Frame(wn, bg='#f2f2f2')
    labelFrame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.5)

    tk.Label(labelFrame, text="Date (YYYY-MM-DD): ", fg='black', bg='#f2f2f2', font=('Arial', 12)).place(relx=0.05, rely=0.1, relheight=0.08)
    date = tk.Entry(labelFrame, font=('Arial', 12))
    date.place(relx=0.45, rely=0.1, relwidth=0.5, relheight=0.08)

    tk.Label(labelFrame, text="Product ID: ", fg='black', bg='#f2f2f2', font=('Arial', 12)).place(relx=0.05, rely=0.2, relheight=0.08)
    prodID = tk.Entry(labelFrame, font=('Arial', 12))
    prodID.place(relx=0.45, rely=0.2, relwidth=0.5, relheight=0.08)

    tk.Label(labelFrame, text="Product Name: ", fg='black', bg='#f2f2f2', font=('Arial', 12)).place(relx=0.05, rely=0.3, relheight=0.08)
    prodName = tk.Entry(labelFrame, font=('Arial', 12))
    prodName.place(relx=0.45, rely=0.3, relwidth=0.5, relheight=0.08)

    tk.Label(labelFrame, text="Product Price: ", fg='black', bg='#f2f2f2', font=('Arial', 12)).place(relx=0.05, rely=0.4, relheight=0.08)
    prodPrice = tk.Entry(labelFrame, font=('Arial', 12))
    prodPrice.place(relx=0.45, rely=0.4, relwidth=0.5, relheight=0.08)

    tk.Label(labelFrame, text="Product Type: ", fg='black', bg='#f2f2f2', font=('Arial', 12)).place(relx=0.05, rely=0.5, relheight=0.08)
    productTypeVar = tk.StringVar()
    productTypeOptions = ['Select Product Type', 'liquid', 'solid', 'powder']
    productTypeMenu = ttk.Combobox(labelFrame, textvariable=productTypeVar, values=productTypeOptions, state='readonly', font=('Arial', 12))
    productTypeMenu.place(relx=0.45, rely=0.5, relwidth=0.5, relheight=0.08)
    productTypeMenu.current(0)

    tk.Label(labelFrame, text="Unit: ", fg='black', bg='#f2f2f2', font=('Arial', 12)).place(relx=0.05, rely=0.6, relheight=0.08)
    unitVar = tk.StringVar()
    unitOptions = ['Select Unit', 'ml', 'litre', 'per piece', 'per unit', 'grams', 'kilograms']
    unitMenu = ttk.Combobox(labelFrame, textvariable=unitVar, values=unitOptions, state='readonly', font=('Arial', 12))
    unitMenu.place(relx=0.45, rely=0.6, relwidth=0.5, relheight=0.08)
    unitMenu.current(0)

    tk.Label(labelFrame, text="Quantity: ", fg='black', bg='#f2f2f2', font=('Arial', 12)).place(relx=0.05, rely=0.7, relheight=0.08)
    quantity = tk.Entry(labelFrame, font=('Arial', 12))
    quantity.place(relx=0.45, rely=0.7, relwidth=0.5, relheight=0.08)

    tk.Button(wn, text="Add Product", bg='#512da8', fg='white', command=submit).place(relx=0.28, rely=0.85, relwidth=0.18, relheight=0.08)
    tk.Button(wn, text="Quit", bg='#512da8', fg='white', command=wn.destroy).place(relx=0.53, rely=0.85, relwidth=0.18, relheight=0.08)

    wn.mainloop()

def update_product_gui():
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

        if not validate_date(prod_date):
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

        update_product(prod_id, prod_date, prod_name, prod_price, prod_quantity, prod_type, prod_unit)
        messagebox.showinfo('Success', "Product updated successfully")
        wn.destroy()
        view_products()

    wn = tk.Toplevel()
    wn.title("Update Product")
    wn.geometry("800x700")
    wn.configure(bg='#e1bee7')
    wn.resizable(True, True)

    headingFrame1 = tk.Frame(wn, bg='#512da8', bd=5)
    headingFrame1.place(relx=0.25, rely=0.1, relwidth=0.5, relheight=0.13)
    headingLabel = tk.Label(headingFrame1, text="Update Product", fg='white', font=('Courier', 15, 'bold'))
    headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

    labelFrame = tk.Frame(wn, bg='#e1bee7')
    labelFrame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.5)

    tk.Label(labelFrame, text="Date (YYYY-MM-DD): ", fg='black', bg='#e1bee7', font=('Arial', 12)).place(relx=0.05, rely=0.1, relheight=0.08)
    date = tk.Entry(labelFrame, font=('Arial', 12))
    date.place(relx=0.45, rely=0.1, relwidth=0.5, relheight=0.08)
    date.insert(0, tree.item(selected_item)['values'][1])

    tk.Label(labelFrame, text="Product Name: ", fg='black', bg='#e1bee7', font=('Arial', 12)).place(relx=0.05, rely=0.2, relheight=0.08)
    prodName = tk.Entry(labelFrame, font=('Arial', 12))
    prodName.place(relx=0.45, rely=0.2, relwidth=0.5, relheight=0.08)
    prodName.insert(0, tree.item(selected_item)['values'][2])

    tk.Label(labelFrame, text="Product Price: ", fg='black', bg='#e1bee7', font=('Arial', 12)).place(relx=0.05, rely=0.3, relheight=0.08)
    prodPrice = tk.Entry(labelFrame, font=('Arial', 12))
    prodPrice.place(relx=0.45, rely=0.3, relwidth=0.5, relheight=0.08)
    prodPrice.insert(0, tree.item(selected_item)['values'][3])

    tk.Label(labelFrame, text="Quantity: ", fg='black', bg='#e1bee7', font=('Arial', 12)).place(relx=0.05, rely=0.4, relheight=0.08)
    quantity = tk.Entry(labelFrame, font=('Arial', 12))
    quantity.place(relx=0.45, rely=0.4, relwidth=0.5, relheight=0.08)
    quantity.insert(0, tree.item(selected_item)['values'][4])

    tk.Label(labelFrame, text="Product Type: ", fg='black', bg='#e1bee7', font=('Arial', 12)).place(relx=0.05, rely=0.5, relheight=0.08)
    productTypeVar = tk.StringVar()
    productTypeOptions = ['liquid', 'solid', 'powder']
    productTypeMenu = ttk.Combobox(labelFrame, textvariable=productTypeVar, values=productTypeOptions, state='readonly', font=('Arial', 12))
    productTypeMenu.place(relx=0.45, rely=0.5, relwidth=0.5, relheight=0.08)
    productTypeMenu.set(tree.item(selected_item)['values'][5])

    tk.Label(labelFrame, text="Unit: ", fg='black', bg='#e1bee7', font=('Arial', 12)).place(relx=0.05, rely=0.6, relheight=0.08)
    unitVar = tk.StringVar()
    unitOptions = ['ml', 'litre', 'per piece', 'per unit', 'grams', 'kilograms']
    unitMenu = ttk.Combobox(labelFrame, textvariable=unitVar, values=unitOptions, state='readonly', font=('Arial', 12))
    unitMenu.place(relx=0.45, rely=0.6, relwidth=0.5, relheight=0.08)
    unitMenu.set(tree.item(selected_item)['values'][6])

    tk.Button(wn, text="Update Product", bg='#512da8', fg='white', command=submit).place(relx=0.28, rely=0.85, relwidth=0.18, relheight=0.08)
    tk.Button(wn, text="Quit", bg='#512da8', fg='white', command=wn.destroy).place(relx=0.53, rely=0.85, relwidth=0.18, relheight=0.08)

    wn.mainloop()

def delete_product_gui():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showinfo("Error", "No product selected")
        return

    if tree.heading('#1')['text'] != 'Product ID':
        messagebox.showinfo("Error", "Please select a product")
        return

    prod_id = tree.item(selected_item)['values'][0]
    delete_product(prod_id)
    messagebox.showinfo('Success', "Product deleted successfully")
    view_products()

def restore_product_gui():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showinfo("Error", "No product selected")
        return

    if tree.heading('#1')['text'] != 'Product ID':
        messagebox.showinfo("Error", "Please select a product")
        return

    prod_id = tree.item(selected_item)['values'][0]
    try:
        restore_product(prod_id)
        messagebox.showinfo('Success', "Product restored successfully")
    except ValueError as e:
        messagebox.showinfo("Error", str(e))
    view_deleted_products()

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
    products = get_all_products()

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
    products = get_all_deleted_products()

    for i, prod in enumerate(products):
        tag = 'evenrow' if i % 2 == 0 else 'oddrow'
        tree.insert('', 'end', values=prod, tags=(tag, 'boldfont'))

def new_customer_gui():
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

        try:
            add_customer(cust_id, cust_name, dt, prod_id, qty)
            messagebox.showinfo('Success', "Customer and sale added successfully")
            wn.destroy()
            view_customers()
        except mysql.connector.errors.IntegrityError as e:
            messagebox.showinfo("Error", str(e))

    wn = tk.Toplevel()
    wn.title("New Customer")
    wn.geometry("450x450")
    wn.configure(bg='#f2f2f2')
    wn.resizable(True, True)

    tk.Label(wn, text="Enter Customer ID", bg='#f2f2f2', font=('Arial', 12)).place(x=30, y=30)
    custID = tk.Entry(wn, font=('Arial', 12))
    custID.place(x=250, y=30, width=150)

    tk.Label(wn, text="Enter Customer Name", bg='#f2f2f2', font=('Arial', 12)).place(x=30, y=70)
    custName = tk.Entry(wn, font=('Arial', 12))
    custName.place(x=250, y=70, width=150)

    tk.Label(wn, text="Enter Date (YYYY-MM-DD)", bg='#f2f2f2', font=('Arial', 12)).place(x=30, y=110)
    date = tk.Entry(wn, font=('Arial', 12))
    date.place(x=250, y=110, width=150)

    tk.Label(wn, text="Enter Product ID", bg='#f2f2f2', font=('Arial', 12)).place(x=30, y=150)
    prodID = tk.Entry(wn, font=('Arial', 12))
    prodID.place(x=250, y=150, width=150)

    tk.Label(wn, text="Enter Quantity", bg='#f2f2f2', font=('Arial', 12)).place(x=30, y=190)
    quantity = tk.Entry(wn, font=('Arial', 12))
    quantity.place(x=250, y=190, width=150)

    tk.Button(wn, text="Add Customer and Sale", bg='#512da8', fg='white', command=submit).place(x=150, y=230)

    wn.mainloop()

def update_customer_gui():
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

        update_customer(cust_id, cust_name, cust_date)
        messagebox.showinfo('Success', "Customer updated successfully")
        wn.destroy()
        view_customers()

    wn = tk.Toplevel()
    wn.title("Update Customer")
    wn.geometry("800x700")
    wn.configure(bg='#e1bee7')
    wn.resizable(True, True)

    headingFrame1 = tk.Frame(wn, bg='#512da8', bd=5)
    headingFrame1.place(relx=0.25, rely=0.1, relwidth=0.5, relheight=0.13)
    headingLabel = tk.Label(headingFrame1, text="Update Customer", fg='white', font=('Courier', 15, 'bold'))
    headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

    labelFrame = tk.Frame(wn, bg='#e1bee7')
    labelFrame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.5)

    tk.Label(labelFrame, text="Customer Name: ", fg='black', bg='#e1bee7', font=('Arial', 12)).place(relx=0.05, rely=0.2, relheight=0.08)
    custName = tk.Entry(labelFrame, font=('Arial', 12))
    custName.place(relx=0.45, rely=0.2, relwidth=0.5, relheight=0.08)
    custName.insert(0, tree.item(selected_item)['values'][1])

    tk.Label(labelFrame, text="Date (YYYY-MM-DD): ", fg='black', bg='#e1bee7', font=('Arial', 12)).place(relx=0.05, rely=0.3, relheight=0.08)
    date = tk.Entry(labelFrame, font=('Arial', 12))
    date.place(relx=0.45, rely=0.3, relwidth=0.5, relheight=0.08)
    date.insert(0, tree.item(selected_item)['values'][2])

    tk.Button(wn, text="Update Customer", bg='#512da8', fg='white', command=submit).place(relx=0.28, rely=0.85, relwidth=0.18, relheight=0.08)
    tk.Button(wn, text="Quit", bg='#512da8', fg='white', command=wn.destroy).place(relx=0.53, rely=0.85, relwidth=0.18, relheight=0.08)

    wn.mainloop()

def delete_customer_gui():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showinfo("Error", "No customer selected")
        return

    if tree.heading('#1')['text'] != 'Customer ID':
        messagebox.showinfo("Error", "Please select a customer")
        return

    cust_id = tree.item(selected_item)['values'][0]
    delete_customer(cust_id)
    messagebox.showinfo('Success', "Customer deleted successfully")
    view_customers()

def generate_bill_gui():
    def submit():
        cust_id = custID.get()
        if not cust_id:
            messagebox.showinfo("Error", "Customer ID is required")
            return

        sales_data = get_sales_by_customer(cust_id)
        if not sales_data:
            messagebox.showinfo("Error", "No sales found for this customer ID")
            return

        bill_window = tk.Toplevel(wn)
        bill_window.title("Bill")
        bill_window.geometry("800x600")
        bill_window.configure(bg='#f2f2f2')
        bill_window.resizable(True, True)

        headingLabel = tk.Label(bill_window, text="Invoice", fg='black', font=('Courier', 20, 'bold'), bg='#f2f2f2')
        headingLabel.pack(pady=10)

        customer_info = f"Customer ID: {sales_data[0][0]}\nCustomer Name: {sales_data[0][1]}\nDate: {sales_data[0][2]}"
        customerLabel = tk.Label(bill_window, text=customer_info, fg='black', font=('Courier', 12), bg='#f2f2f2')
        customerLabel.pack()

        bill_text = ""
        total_amount = 0
        for sale in sales_data:
            line = f"Product ID: {sale[3]}, Product Name: {sale[4]}, Quantity: {sale[5]}, Price: {sale[6]}, Unit: {sale[7]}\n"
            bill_text += line
            total_amount += sale[5] * float(sale[6])
        
        bill_text += f"\nTotal Amount: {total_amount:.2f}"

        billLabel = tk.Label(bill_window, text=bill_text, fg='black', font=('Courier', 12), bg='#f2f2f2', justify="left")
        billLabel.pack(pady=10)

        scroll = tk.Scrollbar(bill_window, orient="vertical")
        scroll.pack(side='right', fill='y')

        billText = tk.Text(bill_window, yscrollcommand=scroll.set, bg='#f2f2f2')
        billText.pack(expand=True, fill='both')
        billText.insert(tk.END, bill_text)
        billText.config(state=tk.DISABLED)

        scroll.config(command=billText.yview)

        tk.Button(bill_window, text="Close", bg='#512da8', fg='white', command=bill_window.destroy).pack(pady=5)

    def select_customer():
        selected_item = tree.selection()
        if not selected_item:
            messagebox.showinfo("Error", "No customer selected")
            return
        cust_id = tree.item(selected_item)['values'][0]
        custID.delete(0, tk.END)
        custID.insert(0, cust_id)
        submit()

    wn = tk.Toplevel()
    wn.title("Generate Bill")
    wn.geometry("400x200")
    wn.configure(bg='#f2f2f2')
    wn.resizable(True, True)

    tk.Label(wn, text="Enter Customer ID or Select from Table", bg='#f2f2f2', font=('Arial', 12)).place(x=30, y=30)
    custID = tk.Entry(wn, font=('Arial', 12))
    custID.place(x=180, y=30)

    tk.Button(wn, text="Generate Bill", bg='#512da8', fg='white', command=submit).place(x=150, y=70)
    tk.Button(wn, text="Select Customer", bg='#512da8', fg='white', command=select_customer).place(x=150, y=110)

    wn.mainloop()

def view_customers():
    tree["columns"] = ('custID', 'custName', 'date', 'purchases')
    tree.heading('custID', text='Customer ID', anchor='center')
    tree.heading('custName', text='Customer Name', anchor='center')
    tree.heading('date', text='Date', anchor='center')
    tree.heading('purchases', text='Purchases', anchor='center')

    tree.column('#0', width=0, stretch='no')
    tree.column('custID', anchor='center', width=100)
    tree.column('custName', anchor='center', width=200)
    tree.column('date', anchor='center', width=100)
    tree.column('purchases', anchor='center', width=300)

    tree.delete(*tree.get_children())
    customers = get_all_customers()

    for i, cust in enumerate(customers):
        purchases = ', '.join([f"{sale[4]} ({sale[5]})" for sale in get_sales_by_customer(cust[0])])
        cust_data = (cust[0], cust[1], cust[2], purchases)
        tag = 'evenrow' if i % 2 == 0 else 'oddrow'
        tree.insert('', 'end', values=cust_data, tags=(tag, 'boldfont'))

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
    customers = get_all_deleted_customers()

    for i, cust in enumerate(customers):
        tag = 'evenrow' if i % 2 == 0 else 'oddrow'
        tree.insert('', 'end', values=cust, tags=(tag, 'boldfont'))

def restore_customer_gui():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showinfo("Error", "No customer selected")
        return

    if tree.heading('#1')['text'] != 'Customer ID':
        messagebox.showinfo("Error", "Please select a customer")
        return

    cust_id = tree.item(selected_item)['values'][0]
    try:
        restore_customer(cust_id, False)
        messagebox.showinfo('Success', "Customer restored successfully")
    except ValueError as e:
        messagebox.showinfo("Error", str(e))
    view_deleted_customers()

# Main GUI window
root = tk.Tk()
root.title("Shop Management System")
root.geometry('1010x530')  # Set initial size
root.configure(bg='#f2f2f2')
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
left_frame = tk.Frame(root, bg='#b39ddb')
left_frame.place(relwidth=0.2, relheight=1)

top_frame = tk.Frame(root, bg='#b39ddb')
top_frame.place(relx=0.2, relwidth=0.8, relheight=0.15)

bottom_frame = tk.Frame(root)
bottom_frame.place(relx=0.2, rely=0.15, relheight=0.85, relwidth=0.8)

# Left Frame Buttons
buttons_left = [
    ("Add a Product", add_product_gui),
    ("View Products", view_products),
    ("Update Product", update_product_gui),
    ("Delete a Product", delete_product_gui),
    ("View Deleted Products", view_deleted_products),
    ("View Customers", view_customers),
    ("New Customer", new_customer_gui),
    ("Generate Bill", generate_bill_gui),
    ("Update Customer", update_customer_gui),
    ("Delete Customer", delete_customer_gui),
    ("View Deleted Customers", view_deleted_customers)
]

for i, (text, command) in enumerate(buttons_left):
    btn = tk.Button(left_frame, text=text, font=('Gill Sans MT', 12, 'bold'), bg='#d1c4e9', fg='black', command=command)
    btn.pack(pady=15, padx=10, fill='x')

# Top Frame Buttons
buttons_top = [
    ("Restore Product", restore_product_gui),
    ("Restore Customer", restore_customer_gui)
]

for i, (text, command) in enumerate(buttons_top):
    btn = tk.Button(top_frame, text=text, font=('Gill Sans MT', 12, 'bold'), bg='#d1c4e9', fg='black', command=command)
    btn.pack(pady=10, padx=10, side='left', expand=True)

# Style for the Treeview headers
style = ttk.Style()
style.configure("Treeview.Heading", font=('Arial', 12, 'bold'))

# Right Bottom Frame
columns = ('custID', 'custName', 'date')
tree = ttk.Treeview(bottom_frame, selectmode='browse', columns=columns)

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

tree.tag_configure('evenrow', background='#e6e6fa')
tree.tag_configure('oddrow', background='#f5f5f5')

tree.place(y=30, x=0, relheight=0.9, relwidth=1)

# Initialize the database and create tables
create_tables()

root.mainloop()
