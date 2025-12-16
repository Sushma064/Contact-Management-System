import tkinter as tk
from tkinter import ttk, messagebox

root = tk.Tk()
root.title("Contact Management System")
root.geometry("700x450")

contacts = []   

def clear_entries():
    store_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)


def add_contact():
    store = store_entry.get()
    phone = phone_entry.get()

    if store == "" or phone == "":
        messagebox.showerror("Error", "Store name and phone number are required")
        return

    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror(
            "Invalid Phone Number",
            "Phone number must contain exactly 10 digits"
        )
        return

    contacts.append([store, phone])
    refresh_list()
    clear_entries()
    messagebox.showinfo("Success", "Contact added successfully")


def refresh_list(filtered=None):
    for row in tree.get_children():
        tree.delete(row)

    data = filtered if filtered is not None else contacts
    for c in data:
        tree.insert("", tk.END, values=c)


def search_contact():
    key = search_entry.get().lower()
    result = []

    for c in contacts:
        if key in c[0].lower() or key in c[1]:
            result.append(c)

    refresh_list(result)


def select_contact(event):
    selected = tree.focus()
    if selected == "":
        return

    values = tree.item(selected, 'values')
    clear_entries()
    store_entry.insert(0, values[0])
    phone_entry.insert(0, values[1])


def update_contact():
    selected = tree.focus()
    if selected == "":
        messagebox.showerror("Error", "Select a contact to update")
        return

    phone = phone_entry.get()
    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror(
            "Invalid Phone Number",
            "Phone number must contain exactly 10 digits"
        )
        return

    index = tree.index(selected)
    contacts[index] = [store_entry.get(), phone]
    refresh_list()
    messagebox.showinfo("Updated", "Contact updated successfully")


def delete_contact():
    selected = tree.focus()
    if selected == "":
        messagebox.showerror("Error", "Select a contact to delete")
        return

    index = tree.index(selected)
    del contacts[index]
    refresh_list()
    clear_entries()
    messagebox.showinfo("Deleted", "Contact deleted successfully")

input_frame = ttk.LabelFrame(root, text="Add / Update Contact")
input_frame.pack(fill="x", padx=10, pady=5)

ttk.Label(input_frame, text="Store Name").grid(row=0, column=0, padx=5, pady=5)
store_entry = ttk.Entry(input_frame, width=30)
store_entry.grid(row=0, column=1, padx=5, pady=5)

ttk.Label(input_frame, text="Phone Number").grid(row=0, column=2, padx=5, pady=5)
phone_entry = ttk.Entry(input_frame, width=30)
phone_entry.grid(row=0, column=3, padx=5, pady=5)

ttk.Button(input_frame, text="Add Contact", command=add_contact)\
    .grid(row=1, column=1, pady=10)
ttk.Button(input_frame, text="Update Contact", command=update_contact)\
    .grid(row=1, column=2, pady=10)


search_frame = ttk.Frame(root)
search_frame.pack(fill="x", padx=10, pady=5)

ttk.Label(search_frame, text="Search").pack(side="left", padx=5)
search_entry = ttk.Entry(search_frame, width=30)
search_entry.pack(side="left", padx=5)

ttk.Button(search_frame, text="Search", command=search_contact).pack(side="left")
ttk.Button(search_frame, text="Show All", command=refresh_list)\
    .pack(side="left", padx=5)

list_frame = ttk.Frame(root)
list_frame.pack(fill="both", expand=True, padx=10, pady=5)

columns = ("Store Name", "Phone Number")
tree = ttk.Treeview(list_frame, columns=columns, show="headings")

for col in columns:
    tree.heading(col, text=col)
    tree.column(col, width=250)

tree.pack(fill="both", expand=True)
tree.bind("<ButtonRelease-1>", select_contact)

ttk.Button(root, text="Delete Contact", command=delete_contact).pack(pady=5)

root.mainloop()
