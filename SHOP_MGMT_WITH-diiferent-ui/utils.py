import datetime
from tkinter import ttk
import tkinter as tk

def validate_date(date_text):
    try:
        datetime.datetime.strptime(date_text, '%Y-%m-%d')
        return True
    except ValueError:
        return False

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
