#Contact Directory
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk
import json
import os

FILE_NAME = "contacts.json"

#Beggining with the load of all json contact list
def load_contacts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, 'r', encoding='utf-8') as file:
            return json.load(file)
    return []

#Function: save contact
def save_contacts():
    if not contacts_list:
        if os.path.exists(FILE_NAME):
            os.remove(FILE_NAME)
        return

    with open(FILE_NAME, 'w', encoding='utf-8') as file:
        json.dump(contacts_list, file, indent=4, ensure_ascii=False)

#Function: add contact
def add_contact(entry_name, entry_number, listbox, window_to_close):
    name = entry_name.get().strip()
    number = entry_number.get().strip()

    if not name or not number:
        messagebox.showwarning("Warning", "Add all contact informations")

        return

    new_contact =f'{name} | {number}'

    listbox.insert(tk.END, new_contact)
    contacts_list.append(new_contact)

    entry_name.delete(0, tk.END)
    entry_number.delete(0, tk.END)

    save_contacts()

    window_to_close.destroy()

def remove_contact():
    try:
        selected_index = listbox_contacts.curselection()[0]

    except IndexError:
        messagebox.showwarning("Warning", "Select a contact to delete!")
        return

    contacts_list.pop(selected_index)
    listbox_contacts.delete(selected_index)

    save_contacts()

#Tkinter graphic configuration
root = tk.Tk()
root.title('Contacts List')
root.geometry("500x500")
root.config(bg="#d9d9d9")

frame_buttons = tk.Frame(root, bg='#d9d9d9')
frame_buttons.grid(row=1, column=0, pady=5, padx=10, sticky='nw')

label_title = tk.Label(root, text='Contacts', font=('Times New Roman', 16, 'bold'), bg='#d9d9d9', fg='#000000')
label_title.grid(row=0, column=1, pady=5, padx=10)

listbox_contacts =tk.Listbox(root, width=60, height=20)
listbox_contacts.grid(row=1, column=1, pady=5, sticky='e')


#New window on add button
def add_new_window():
        new_window = tk.Toplevel(root)
        new_window.title('New Contact')
        new_window.geometry("300x300")

        #Top label text
        label= ttk.Label(new_window,text='Enter Contact Information:', font=('Times New Roman', 16, 'bold'))
        label.grid(row=0, column=0, columnspan=2, pady=10, padx=10)

        #Name register
        label_name = tk.Label(new_window, text='Name:', font=('Times New Roman', 14, 'bold'), fg='#000000')
        label_name.grid(row=1, column=0, padx=10, sticky='w')

        entry_name = tk.Entry(new_window, font=('Times New Roman', 14), width=20, bg='#ffffff', fg='#000000', insertbackground='#000000', relief='flat')
        entry_name.grid(row=2, column=0, padx=13, pady=5, sticky='w')

        #Number register
        label_number = tk.Label(new_window, text='Number:', font=('Times New Roman', 14, 'bold'), fg='#000000')
        label_number.grid(row=3, column=0, padx=10, sticky='w')

        entry_number = tk.Entry(new_window, font=('Times New Roman', 14), width=20, bg='#ffffff', fg='#000000', insertbackground='#000000', relief='flat')
        entry_number.grid(row=4, column=0, padx=13, pady=5, sticky='w')

        #Save contact (Add) button
        btt_save_contact = tk.Button(new_window,text='Add Contact',command= lambda: add_contact(entry_name, entry_number, listbox_contacts, new_window), font=('Times New Roman', 12, 'bold'), bg='#545454', fg='#d9d9d9', relief='flat', width=10)
        btt_save_contact.grid(row=5, column=0, padx=10, pady=10)

#New tab add contact button
btt_add = tk.Button(frame_buttons, text="Add", command=add_new_window, font=('Times New Roman', 12, 'bold'), bg="#545454", fg='#d9d9d9', relief="flat", width= 10)
btt_add.pack(pady=5)

#Remove contact button
btt_remove = tk.Button(frame_buttons, text='Remove', command=remove_contact, font=('Times New Roman', 12, 'bold'), bg='#545454', fg='#d9d9d9', relief='flat', width=10)
btt_remove.pack(pady=5)


#Load all contacts
contacts_list = load_contacts()
for saved_contact in contacts_list:
    listbox_contacts.insert(tk.END, saved_contact)

root.mainloop()