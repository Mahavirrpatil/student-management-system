import customtkinter as ctk
from tkinter import ttk, filedialog, messagebox
import mysql.connector
from PIL import Image, ImageTk
import pandas as pd
import matplotlib.pyplot as plt
import os, shutil

ctk.set_appearance_mode("dark")

# ---------------- DATABASE ----------------

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="student_db"
)

cursor = db.cursor()

# ---------------- PHOTO STORAGE ----------------

PHOTO_DIR = "photos"

if not os.path.exists(PHOTO_DIR):
    os.makedirs(PHOTO_DIR)

photo_path = ""

# ---------------- LOGIN ----------------

def login():

    if user_entry.get() == "admin" and pass_entry.get() == "1234":
        login_window.destroy()
        start_dashboard()
    else:
        messagebox.showerror("Login Failed","Wrong credentials")

login_window = ctk.CTk()
login_window.geometry("400x300")
login_window.title("Admin Login")

ctk.CTkLabel(login_window,text="Admin Login",font=("Arial",24)).pack(pady=30)

user_entry = ctk.CTkEntry(login_window,placeholder_text="Username")
user_entry.pack(pady=10)

pass_entry = ctk.CTkEntry(login_window,placeholder_text="Password",show="*")
pass_entry.pack(pady=10)

ctk.CTkButton(login_window,text="Login",command=login).pack(pady=20)

# ---------------- DASHBOARD ----------------

def start_dashboard():

    global roll_var,name_var,course_var,phone_var,email_var
    global table,photo_label,search_var

    app = ctk.CTk()
    app.geometry("1300x750")
    app.title("Student Management System")

    sidebar = ctk.CTkFrame(app,width=200)
    sidebar.pack(side="left",fill="y")

    ctk.CTkLabel(sidebar,text="Dashboard",font=("Arial",20)).pack(pady=20)

    ctk.CTkButton(sidebar,text="Analytics",command=show_chart).pack(pady=10)
    ctk.CTkButton(sidebar,text="Export Excel",command=export_excel).pack(pady=10)

    main = ctk.CTkFrame(app)
    main.pack(fill="both",expand=True,padx=10,pady=10)

    # SEARCH
    search_var = ctk.StringVar()

    search_frame = ctk.CTkFrame(main)
    search_frame.pack(fill="x",pady=10)

    ctk.CTkEntry(search_frame,textvariable=search_var,width=200).pack(side="left",padx=10)
    ctk.CTkButton(search_frame,text="Search",command=search_student).pack(side="left")

    # FORM
    form = ctk.CTkFrame(main,width=250)
    form.pack(side="left",fill="y",padx=10,pady=10)

    roll_var = ctk.StringVar()
    name_var = ctk.StringVar()
    course_var = ctk.StringVar()
    phone_var = ctk.StringVar()
    email_var = ctk.StringVar()

    for label,var in [
        ("Roll",roll_var),
        ("Name",name_var),
        ("Course",course_var),
        ("Phone",phone_var),
        ("Email",email_var)
    ]:

        ctk.CTkLabel(form,text=label).pack()
        ctk.CTkEntry(form,textvariable=var).pack(pady=5)

    ctk.CTkButton(form,text="Upload Photo",command=upload_photo).pack(pady=10)

    photo_label = ctk.CTkLabel(form,text="Photo Preview")
    photo_label.pack(pady=10)

    ctk.CTkButton(form,text="Add Student",command=add_student).pack(pady=5)
    ctk.CTkButton(form,text="Update",command=update_student).pack(pady=5)
    ctk.CTkButton(form,text="Delete",command=delete_student).pack(pady=5)
    ctk.CTkButton(form,text="Clear Form",command=clear_form).pack(pady=5)

    # TABLE
    table_frame = ctk.CTkFrame(main)
    table_frame.pack(side="right",fill="both",expand=True)

    table = ttk.Treeview(
        table_frame,
        columns=("roll","name","course","phone","email"),
        show="headings"
    )

    for col in ("roll","name","course","phone","email"):
        table.heading(col,text=col.capitalize())

    table.pack(fill="both",expand=True)

    table.bind("<ButtonRelease-1>",load_selected)

    fetch_students()

    app.mainloop()

# ---------------- FUNCTIONS ----------------

def upload_photo():

    global photo_path, preview_img

    file = filedialog.askopenfilename(
        filetypes=[("Image Files","*.png *.jpg *.jpeg")]
    )

    if file:

        filename = os.path.basename(file)
        new_path = os.path.join(PHOTO_DIR, filename)

        shutil.copy(file, new_path)

        photo_path = new_path

        img = Image.open(new_path)
        img = img.resize((100,100))

        preview_img = ImageTk.PhotoImage(img)

        photo_label.configure(image=preview_img, text="")
        photo_label.image = preview_img

def add_student():

    global photo_path

    query = "INSERT INTO students VALUES (%s,%s,%s,%s,%s,%s)"

    values = (
        roll_var.get(),
        name_var.get(),
        course_var.get(),
        phone_var.get(),
        email_var.get(),
        photo_path
    )

    try:

        cursor.execute(query,values)
        db.commit()

        fetch_students()

        clear_form()   # clears fields + image

    except:
        messagebox.showerror("Error","Student already exists")

def fetch_students():

    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    table.delete(*table.get_children())

    for r in rows:
        table.insert("", "end", values=r[:5])

def search_student():

    keyword = search_var.get()

    query = "SELECT * FROM students WHERE name LIKE %s"
    cursor.execute(query,('%'+keyword+'%',))

    rows = cursor.fetchall()

    table.delete(*table.get_children())

    for r in rows:
        table.insert("", "end", values=r[:5])

def delete_student():

    selected = table.focus()

    if not selected:
        return

    values = table.item(selected,"values")

    cursor.execute("DELETE FROM students WHERE roll_no=%s",(values[0],))
    db.commit()

    fetch_students()

def update_student():

    query = """
    UPDATE students
    SET name=%s,course=%s,phone=%s,email=%s
    WHERE roll_no=%s
    """

    values = (
        name_var.get(),
        course_var.get(),
        phone_var.get(),
        email_var.get(),
        roll_var.get()
    )

    cursor.execute(query,values)
    db.commit()

    fetch_students()

def clear_form():

    global photo_path

    roll_var.set("")
    name_var.set("")
    course_var.set("")
    phone_var.set("")
    email_var.set("")

    photo_path = ""

    photo_label.configure(image=None,text="Photo Preview")
    photo_label.image = None

def load_selected(event):

    selected = table.focus()
    values = table.item(selected,"values")

    if values:

        roll_var.set(values[0])
        name_var.set(values[1])
        course_var.set(values[2])
        phone_var.set(values[3])
        email_var.set(values[4])

        try:

            cursor.execute(
                "SELECT photo FROM students WHERE roll_no=%s",
                (values[0],)
            )

            photo = cursor.fetchone()[0]

            if photo:

                img = Image.open(photo)
                img = img.resize((100,100))

                preview = ImageTk.PhotoImage(img)

                photo_label.configure(image=preview,text="")
                photo_label.image = preview

        except:
            photo_label.configure(text="No Image",image=None)

def export_excel():

    try:

        cursor.execute("SELECT * FROM students")
        rows = cursor.fetchall()

        if len(rows) == 0:
            messagebox.showwarning("No Data","No records to export")
            return

        df = pd.DataFrame(rows, columns=[
            "Roll","Name","Course","Phone","Email","Photo"
        ])

        file_path = "students.xlsx"

        df.to_excel(file_path, index=False)

        messagebox.showinfo("Success", f"Excel exported: {file_path}")

    except Exception as e:
        messagebox.showerror("Error", str(e))

def show_chart():

    cursor.execute("SELECT course, COUNT(*) FROM students GROUP BY course")

    data = cursor.fetchall()

    courses = [x[0] for x in data]
    counts = [x[1] for x in data]

    plt.bar(courses,counts)
    plt.title("Students per Course")
    plt.show()

login_window.mainloop()