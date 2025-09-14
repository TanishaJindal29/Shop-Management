import tkinter as tk
from tkinter import messagebox
import datetime
import uuid

# In-memory product database for demonstration
product_db = []

# Function to add product details
def addProd(): 
    global prodName, prodPrice, date, prodID, quantity, unit, wn, productTypeVar, unitLabel
    
    # Creating the window
    wn = tk.Tk() 
    wn.title("Shop Management System")
    wn.configure(bg='mint cream')
    wn.minsize(width=500, height=500)
    wn.geometry("700x600")

    Canvas1 = tk.Canvas(wn)
    Canvas1.config(bg='LightBlue1')
    Canvas1.pack(expand=True, fill=tk.BOTH)
    
    headingFrame1 = tk.Frame(wn, bg='LightBlue1', bd=5)
    headingFrame1.place(relx=0.25, rely=0.1, relwidth=0.5, relheight=0.13)
    headingLabel = tk.Label(headingFrame1, text="Add a Product", fg='grey19', font=('Courier', 15, 'bold'))
    headingLabel.place(relx=0, rely=0, relwidth=1, relheight=1)

    labelFrame = tk.Frame(wn, bg='mint cream')
    labelFrame.place(relx=0.1, rely=0.3, relwidth=0.8, relheight=0.5)
        
    # Getting Date
    label1 = tk.Label(labelFrame, text="Date (YYYY-MM-DD): ", fg='black', bg='mint cream')
    label1.place(relx=0.05, rely=0.1, relheight=0.08)
        
    date = tk.Entry(labelFrame)
    date.place(relx=0.45, rely=0.1, relwidth=0.5, relheight=0.08)
        
    # Product ID
    label2 = tk.Label(labelFrame, text="Product ID: ", fg='black', bg='mint cream')
    label2.place(relx=0.05, rely=0.2, relheight=0.08)
        
    prodID = tk.Entry(labelFrame)
    prodID.place(relx=0.45, rely=0.2, relwidth=0.5, relheight=0.08)
    prodID.insert(0, str(uuid.uuid4()))
    prodID.config(state='readonly')
        
    # Product Name
    label3 = tk.Label(labelFrame, text="Product Name: ", fg='black', bg='mint cream')
    label3.place(relx=0.05, rely=0.3, relheight=0.08)
        
    prodName = tk.Entry(labelFrame)
    prodName.place(relx=0.45, rely=0.3, relwidth=0.5, relheight=0.08)
        
    # Product Price
    label4 = tk.Label(labelFrame, text="Product Price: ", fg='black', bg='mint cream')
    label4.place(relx=0.05, rely=0.4, relheight=0.08)
        
    prodPrice = tk.Entry(labelFrame)
    prodPrice.place(relx=0.45, rely=0.4, relwidth=0.5, relheight=0.08)
    
    # Product Type
    label5 = tk.Label(labelFrame, text="Product Type: ", fg='black', bg='mint cream')
    label5.place(relx=0.05, rely=0.5, relheight=0.08)
    
    productTypeVar = tk.StringVar(value='solid')
    productTypeOptions = ['liquid', 'solid', 'powder']
    productTypeMenu = tk.OptionMenu(labelFrame, productTypeVar, *productTypeOptions, command=updateUnitLabel)
    productTypeMenu.place(relx=0.45, rely=0.5, relwidth=0.5, relheight=0.08)
    
    # Quantity
    label6 = tk.Label(labelFrame, text="Quantity: ", fg='black', bg='mint cream')
    label6.place(relx=0.05, rely=0.6, relheight=0.08)
    
    quantity = tk.Entry(labelFrame)
    quantity.place(relx=0.45, rely=0.6, relwidth=0.5, relheight=0.08)
    
    # Unit
    unitLabel = tk.Label(labelFrame, text="Unit (per piece): ", fg='black', bg='mint cream')
    unitLabel.place(relx=0.05, rely=0.7, relheight=0.08)
    
    unit = tk.Entry(labelFrame)
    unit.place(relx=0.45, rely=0.7, relwidth=0.5, relheight=0.08)
    unit.insert(0, 'per unit')
    unit.config(state='readonly')
    
    # Add Button
    Btn = tk.Button(wn, text="ADD", bg='#d1ccc0', fg='black', command=addProduct)
    Btn.place(relx=0.28, rely=0.85, relwidth=0.18, relheight=0.08)
    
    Quit = tk.Button(wn, text="Quit", bg='#f7f1e3', fg='black', command=wn.destroy)
    Quit.place(relx=0.53, rely=0.85, relwidth=0.18, relheight=0.08)
    
    wn.mainloop()

# Update unit label based on product type
def updateUnitLabel(value):
    if value == 'liquid':
        unitLabel.config(text="Unit (litre): ")
        unit.config(state='normal')
        unit.delete(0, tk.END)
        unit.insert(0, 'litre')
        unit.config(state='readonly')
    elif value == 'solid':
        unitLabel.config(text="Unit (per piece): ")
        unit.config(state='normal')
        unit.delete(0, tk.END)
        unit.insert(0, 'per piece')
        unit.config(state='readonly')
    elif value == 'powder':
        unitLabel.config(text="Unit (grams): ")
        unit.config(state='normal')
        unit.delete(0, tk.END)
        unit.insert(0, 'grams')
        unit.config(state='readonly')

# Function to add product to the in-memory database
def addProduct():
    prod_date = date.get()
    prod_id = prodID.get()
    prod_name = prodName.get()
    prod_price = prodPrice.get()
    prod_quantity = quantity.get()
    prod_unit = unit.get()
    
    # Validate date format
    try:
        datetime.datetime.strptime(prod_date, '%Y-%m-%d')
    except ValueError:
        messagebox.showerror("Error", "Invalid date format. Please enter in YYYY-MM-DD format.")
        return
    
    # Check for duplicate product
    for product in product_db:
        if product['name'] == prod_name:
            messagebox.showerror("Error", "Product already exists.")
            return
    
    # Add product to the database
    product_db.append({
        'id': prod_id,
        'date': prod_date,
        'name': prod_name,
        'price': prod_price,
        'quantity': prod_quantity,
        'unit': prod_unit
    })
    
    # Sort the database by product ID
    product_db.sort(key=lambda x: x['id'])
    
    messagebox.showinfo("Success", "Product added successfully.")
    wn.destroy()

# For testing purposes
addProd()
