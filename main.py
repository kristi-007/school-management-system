import tkinter as tk
from PIL import Image,ImageTk
import sqlite3
from tkinter import messagebox
from tkcalendar import DateEntry
from tkinter import ttk
import random
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from tkinter import PhotoImage


def login_user(username, password, role,login_window):
    conn = sqlite3.connect('school_management.db')
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM users WHERE username = ? AND password = ? AND role = ?
    ''', (username, password, role))
    user = cursor.fetchone()
    conn.close()

    if user:
        messagebox.showinfo("Login Successful", f"Welcome, {role}!")
        login_window.destroy() 
        open_new_window(role,username) 
    else:
        messagebox.showerror("Login Failed", "Invalid username or password.")

def go_back_to_root(current_window):
    current_window.destroy()
    root.deiconify()  # Show the main root window again



def open_new_window(role,username):
    new_window = tk.Toplevel(root)
    new_window.geometry("800x500")
    new_window.title(f"{role.capitalize()} Dashboard")
    

    usernName=username

    #ADMIN DASHBOARD
    if role == 'admin':
        
        bg_image = Image.open("Imazhet/aa_back.jpg")
        bg_image = bg_image.resize((800, 600))
        bg_image_tk = ImageTk.PhotoImage(bg_image)
        root.bg_image_tk = bg_image_tk
        bg_label = tk.Label(new_window, image=bg_image_tk)
        bg_label.place(relwidth=1, relheight=1)


        label = tk.Label(new_window, text=f"Welcome to the Admin Dashboard", font=('Arial', 30), bg="#0190CA", fg="white").place(x=90,y=20)
        
        settings = Image.open(r"Imazhet\settings.png")
        settings = ImageTk.PhotoImage(settings)
        new_window.settings_image = settings
        label1 = tk.Label(new_window, image=settings, bg='#045DCE',fg="black").place(x=570,y=130)
        
        add_aa = Image.open(r"Imazhet\acc_add.png")
        add_aa = ImageTk.PhotoImage(add_aa)
        new_window.add_aa_image = add_aa
        label1 = tk.Label(new_window, image=add_aa, bg='white',fg="black").place(x=100,y=170)
        button_frame = tk.Frame(new_window, bg='#45b6fe', width=800, height=200)
        btn_add = tk.Button(new_window, text="ADD ACCOUNT", compound="top",bg='white',fg="black",font=('Arial', 15),command=lambda: show_reg_form(new_window,'add',usernName))
        btn_add.place(x=160, y=175)

        add_a = Image.open(r"Imazhet\acc_remove.png")
        #add_a = add_a.resize((50, 50))
        add_a = ImageTk.PhotoImage(add_a)
        new_window.add_a_image = add_a
        label1 = tk.Label(new_window, image=add_a, bg='white',fg="black").place(x=100,y=100)
        btn_r = tk.Button(new_window, text="REMOVE ACCOUNT", compound="top",bg='white',fg="black",font=('Arial', 15),command=lambda: show_reg_form(new_window,'remove',usernName))
        btn_r.place(x=160, y=105)

        add_aaa = Image.open(r"Imazhet\acc_view.png")
        add_aaa = ImageTk.PhotoImage(add_aaa)
        new_window.add_aaa_image = add_aaa
        label1 = tk.Label(new_window, image=add_aaa, bg='white',fg="black").place(x=100,y=240)
        btn_r = tk.Button(new_window, text="VIEW ACCOUNTS", compound="top",bg='white',font=('Arial', 15),fg="black",command=lambda: show_reg_form(new_window,'view',usernName))
        btn_r.place(x=160, y=245)
        
        
        logout_button = tk.Button(new_window, text="Logout", font=('Arial', 12, 'bold'),bg='#E74C3C', fg='white',command=lambda: go_back_to_root(new_window))
        logout_button.place(x=400, y=400)
        
    if role == 'professor':

        bg_image = Image.open("Imazhet/pp_back.jpg")
        bg_image = bg_image.resize((800, 600))
        bg_image_tk = ImageTk.PhotoImage(bg_image)
        root.bg_image_tk = bg_image_tk
        bg_label = tk.Label(new_window, image=bg_image_tk)
        bg_label.place(relwidth=1, relheight=1)

        label = tk.Label(new_window, text=f"Welcome to the Professor Dashboard", font=('Arial', 30), bg="#F1C40F", fg="white").place(x=90,y=20)
        button_frame = tk.Frame(new_window, bg='#45b6fe', width=800, height=200)

        add_aa = Image.open(r"Imazhet\course.png")
        add_aa = ImageTk.PhotoImage(add_aa)
        new_window.add_aa_image = add_aa
        label1 = tk.Label(new_window, image=add_aa, bg='white',fg="black").place(x=100,y=100)
        button_frame = tk.Frame(new_window, bg='#45b6fe', width=800, height=200)
        btn_add = tk.Button(new_window, text="CREATE COURSE", compound="top",bg='white',font=('Arial', 15),fg="black",command=lambda: prof(new_window,'add_c',usernName))
        btn_add.place(x=160, y=105)

        add_a = Image.open(r"Imazhet\enroll.png")
        #add_a = add_a.resize((50, 50))
        add_a = ImageTk.PhotoImage(add_a)
        new_window.add_a_image = add_a
        label1 = tk.Label(new_window, image=add_a, bg='white',fg="black").place(x=400,y=100)
        button_frame = tk.Frame(new_window, bg='#45b6fe', width=800, height=200)
        btn_add = tk.Button(new_window, text="ENROLL STUDENT", compound="top",bg='white',font=('Arial', 15),fg="black",command=lambda: prof(new_window,'enroll',usernName))
        btn_add.place(x=460, y=105)


        grade = Image.open(r"Imazhet\grade.png")
        #add_a = add_a.resize((50, 50))
        grade = ImageTk.PhotoImage(grade)
        new_window.grade_image = grade
        label1 = tk.Label(new_window, image=grade, bg='white',fg="black").place(x=100,y=170)
        btn_add = tk.Button(new_window, text="ADD GRADE", compound="top",bg='white',font=('Arial', 15),fg="black",command=lambda: prof(new_window,'grade',usernName))
        btn_add.place(x=160, y=175)

        abs = Image.open(r"Imazhet\abs.png")
        #add_a = add_a.resize((50, 50))
        abs = ImageTk.PhotoImage(abs)
        new_window.abs_image = abs
        label1 = tk.Label(new_window, image=abs, bg='white',fg="black").place(x=400,y=170)
        button_frame = tk.Frame(new_window, bg='#45b6fe', width=800, height=200)
        btn_add = tk.Button(new_window, text="ABSTENCES", compound="top",bg='white',font=('Arial', 15),fg="black",command=lambda: prof(new_window,'abs',usernName))
        btn_add.place(x=460, y=175)

        c = Image.open(r"Imazhet\c.png")
        #add_a = add_a.resize((50, 50))
        c = ImageTk.PhotoImage(c)
        new_window.c_image = c
        label1 = tk.Label(new_window, image=c, bg='white',fg="black").place(x=250,y=240)
        button_frame = tk.Frame(new_window, bg='#45b6fe', width=800, height=200)
        btn_add = tk.Button(new_window, text="Generate Cerftificate", compound="top",bg='white',font=('Arial', 15),fg="black",command=lambda: prof(new_window,'certificate',usernName))
        btn_add.place(x=320, y=245)
        
        logout_button = tk.Button(new_window, text="Logout", font=('Arial', 12, 'bold'),bg='#E74C3C', fg='white',command=lambda: go_back_to_root(new_window))
        logout_button.place(x=400, y=400)

    if role == 'student':

        bg_image = Image.open("Imazhet/ss_back.jpg")
        bg_image = bg_image.resize((800, 600))
        bg_image_tk = ImageTk.PhotoImage(bg_image)
        root.bg_image_tk = bg_image_tk
        bg_label = tk.Label(new_window, image=bg_image_tk)
        bg_label.place(relwidth=1, relheight=1)


        
        label = tk.Label(new_window, text=f"Welcome to the Student Dashboard", font=('Arial', 30), bg="#191970", fg="white").place(x=90,y=20)
        button_frame = tk.Frame(new_window, bg='#45b6fe', width=800, height=200)

        profile = Image.open(r"Imazhet\profile.png")
        #add_a = add_a.resize((50, 50))
        profile = ImageTk.PhotoImage(profile)
        new_window.profile_image = profile
        label1 = tk.Label(new_window, image=profile, bg='white',fg="black",font=('Arial', 15)).place(x=100,y=100)
        btn_add = tk.Button(new_window, text="View Your Profile", compound="top",bg='white',fg="black",font=('Arial', 15),command=lambda: stu(new_window,'profile',usernName))
        btn_add.place(x=160, y=105)


        ps = Image.open(r"Imazhet\pass.png")
        #add_a = add_a.resize((50, 50))
        ps = ImageTk.PhotoImage(ps)
        new_window.ps_image = ps
        label1 = tk.Label(new_window, image=ps, bg='white',fg="black",font=('Arial', 15)).place(x=400,y=100)
        button_frame = tk.Frame(new_window, bg='#45b6fe', width=800, height=200)
        btn_add = tk.Button(new_window, text="Change Password", compound="top",bg='white',fg="black",font=('Arial', 15),command=lambda: stu(new_window,'password',usernName))
        btn_add.place(x=460, y=105)


        a = Image.open(r"Imazhet\abst.png")
        #add_a = add_a.resize((50, 50))
        a = ImageTk.PhotoImage(a)
        new_window.a_image = a
        label1 = tk.Label(new_window, image=a, bg='white',fg="black",font=('Arial', 15)).place(x=100,y=170)
        button_frame = tk.Frame(new_window, bg='#45b6fe', width=800, height=200)
        btn_add = tk.Button(new_window, text="View Abstences", compound="top",bg='white',fg="black",font=('Arial', 15),command=lambda: stu(new_window,'view_a',usernName))
        btn_add.place(x=160, y=175)


        g = Image.open(r"Imazhet\g.png")
        #add_a = add_a.resize((50, 50))
        g = ImageTk.PhotoImage(g)
        new_window.g_image = g
        label1 = tk.Label(new_window, image=g, bg='white',fg="black",font=('Arial', 15)).place(x=400,y=170)
        button_frame = tk.Frame(new_window, bg='#45b6fe', width=800, height=200)
        btn_add = tk.Button(new_window, text="View Grades", compound="top",bg='white',fg="black",font=('Arial', 15),command=lambda: stu(new_window,'view_g',usernName))
        btn_add.place(x=460, y=175)
        
        logout_button = tk.Button(new_window, text="Logout", font=('Arial', 12, 'bold'),bg='#E74C3C', fg='white',command=lambda: go_back_to_root(new_window))
        logout_button.place(x=400, y=400)




def register_user(username_entry, password_entry, role_combobox):
    
    username = username_entry.get().strip()
    password = password_entry.get().strip()
    role = role_combobox.get().strip()

    if not (username and password and role):
        messagebox.showerror("Error", "All fields are required!")
        return

    try:
        conn = sqlite3.connect("school_management.db")
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", 
                       (username, password, role))
        conn.commit()
        conn.close()
        messagebox.showinfo("Success", f"User '{username}' added successfully!")
        
        # Clear fields
        username_entry.delete(0, tk.END)
        password_entry.delete(0, tk.END)
        role_combobox.current(0)

    except sqlite3.IntegrityError:
        messagebox.showerror("Error", "Username already exists!")


def remove_user(username_entry, role_combobox):
    username = username_entry.get().strip()
    role = role_combobox.get().strip()

    if not (username and role):
        messagebox.showerror("Error", "Both username and role are required!")
        return

    try:
        conn = sqlite3.connect("school_management.db")
        cursor = conn.cursor()

        # Check if user exists
        cursor.execute("SELECT * FROM users WHERE username = ? AND role = ?", (username, role))
        user = cursor.fetchone()

        if user:
            # Confirm deletion
            confirm = messagebox.askyesno("Confirm", f"Are you sure you want to remove '{username}' ({role})?")
            if confirm:
                cursor.execute("DELETE FROM users WHERE username = ? AND role = ?", (username, role))
                conn.commit()
                messagebox.showinfo("Success", f"User '{username}' ({role}) removed successfully!")
        else:
            messagebox.showerror("Error", "User not found!")

        conn.close()
        
        # Clear input fields after operation
        username_entry.delete(0, tk.END)
        role_combobox.current(0)

    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"An error occurred: {str(e)}")



def show_reg_form(admin_window,button,username):
    # Hide existing elements
    for widget in admin_window.winfo_children():
        widget.place_forget()


    def go_back():
        for win in root.winfo_children():
            if isinstance(win, tk.Toplevel):  # Close all other windows
                win.destroy()
        open_new_window("admin",'')

    btn_back = tk.Button(admin_window, text="Back",font=('Arial', 14), bg="gray", fg="white", command=go_back)
    btn_back.place(x=600, y=400)



    if button == 'add':

        admin_window.configure(bg="#16213E")

        tk.Label(admin_window, text="Create New Account", font=('Arial', 20), bg='#16213E', fg="white").place(x=50, y=30)
        tk.Label(admin_window, text="Enter Details:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=65)


        student_A = Image.open(r"Imazhet\add_p.png")
        student_A = student_A.resize((200, 200))
        student_A = ImageTk.PhotoImage(student_A)
        admin_window.student_A_image = student_A
        label1 = tk.Label(admin_window, image=student_A, bg='#16213E').place(x=50,y=130)


        tk.Label(admin_window, text="Username:",font=('Arial', 14), bg='#16213E', fg="white").place(x=400, y=100)
        entry_username = tk.Entry(admin_window)
        entry_username.place(x=500, y=105)

        tk.Label(admin_window, text="Password:",font=('Arial', 14), bg='#16213E', fg="white").place(x=400, y=150)
        entry_password = tk.Entry(admin_window, show="*")
        entry_password.place(x=500, y=155)

        tk.Label(admin_window, text="Full Name:",font=('Arial', 14), bg='#16213E', fg="white").place(x=400, y=200)
        entry_name = tk.Entry(admin_window)
        entry_name.place(x=500, y=205)

        tk.Label(admin_window, text="Birthdate (DD/MM/YYYY):",font=('Arial', 14), bg='#16213E', fg="white").place(x=400, y=250)
        entry_birthdate = DateEntry(admin_window, width=12, background='darkblue', foreground='white', borderwidth=2, date_pattern='dd/MM/yyyy')
        entry_birthdate.place(x=650, y=255)

        tk.Label(admin_window, text="Role:",font=('Arial', 14), bg='#16213E', fg="white").place(x=400, y=300)
        role_options = ["admin", "student", "professor"]
        entry_role = ttk.Combobox(admin_window, values=role_options, state="readonly")
        entry_role.place(x=500, y=305)
        entry_role.current(0)


        btn_register = tk.Button(admin_window, text="Register User", bg="green",font=('Arial', 14), fg="white",command=lambda: register_user(entry_username,entry_password,entry_role))
        btn_register.place(x=450, y=400)

    if button == 'remove':

        admin_window.configure(bg="#16213E")

        tk.Label(admin_window, text="Remove Existing Account", font=('Arial', 20), bg='#16213E', fg="white").place(x=50, y=30)
        tk.Label(admin_window, text="Enter Details:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=65)

        student_A = Image.open(r"Imazhet\remove_p.png")
        student_A = student_A.resize((200, 200))
        student_A = ImageTk.PhotoImage(student_A)
        admin_window.student_A_image = student_A
        label1 = tk.Label(admin_window, image=student_A, bg='#16213E').place(x=50,y=130)

        tk.Label(admin_window, text="Username:",font=('Arial', 14), bg='#16213E', fg="white").place(x=400, y=100)
        entry_username = tk.Entry(admin_window)
        entry_username.place(x=500, y=105)

        tk.Label(admin_window, text="Role:",font=('Arial', 14), bg='#16213E', fg="white").place(x=400, y=150)
        role_options = ["admin", "student", "professor"]
        entry_role = ttk.Combobox(admin_window, values=role_options, state="readonly")
        entry_role.place(x=500, y=155)
        entry_role.current(0)


        btn_register = tk.Button(admin_window, text="Remove", bg="red", font=('Arial', 14),fg="white",command=lambda: remove_user(entry_username,entry_role))
        btn_register.place(x=450, y=400)

    if button == 'view':

        admin_window.configure(bg="#16213E")
        try:
            conn = sqlite3.connect("school_management.db")
            cursor = conn.cursor()

            # Fetch all users from the database
            cursor.execute("SELECT username, password, role FROM users")
            users = cursor.fetchall()
            conn.close()

            # Create a new window to display users
            user_window = tk.Toplevel(root)
            user_window.title("All Users")
            user_window.geometry("500x400")
            user_window.configure(bg="#16213E")

            # Title Label
            tk.Label(user_window, text="Registered Users", font=('Arial', 16), bg="#16213E", fg="white").pack(pady=10)

            # Create Treeview (table) to display users
            columns = ("Username", "Password", "Role")
            tree = ttk.Treeview(user_window, columns=columns, show="headings")
            tree.heading("Username", text="Username")
            tree.heading("Password", text="Password")
            tree.heading("Role", text="Role")

            # Insert users into the table
            for user in users:
                tree.insert("", tk.END, values=user)

            tree.pack(pady=10, padx=10, fill="both", expand=True)

            # Scrollbar for the table
            scrollbar = ttk.Scrollbar(user_window, orient="vertical", command=tree.yview)
            tree.configure(yscroll=scrollbar.set)
            scrollbar.pack(side="right", fill="y")

        except sqlite3.Error as e:
            messagebox.showerror("Database Error", f"An error occurred: {str(e)}")


def prof(prof_window,button,username):
    prof_window.configure(bg="#16213E")

    # Hide existing elements
    for widget in prof_window.winfo_children():
        widget.place_forget()

    def get_courses():
        conn = sqlite3.connect("school_management.db")
        cursor = conn.cursor()
        cursor.execute("SELECT course_id, course_name FROM courses")
        courses = cursor.fetchall()
        conn.close()
        return courses

    def get_students():
        conn = sqlite3.connect("school_management.db")
        cursor = conn.cursor()
        cursor.execute("SELECT username FROM users WHERE role='student'")
        students = cursor.fetchall()
        conn.close()
        return students

    def go_back():
        for win in root.winfo_children():
            if isinstance(win, tk.Toplevel):  # Close all other windows
                win.destroy()
        open_new_window("professor",'')

    btn_back = tk.Button(prof_window, text="Back", font=('Arial', 14),bg="gray", fg="white", command=go_back)
    btn_back.place(x=300, y=400)



    if button == 'add_c':

        student_A = Image.open(r"Imazhet\course2.png")
        student_A = ImageTk.PhotoImage(student_A)
        prof_window.student_A_image = student_A
        label1 = tk.Label(prof_window, image=student_A, bg='#16213E').place(x=550,y=200)
        
        tk.Label(prof_window, text="Create Course", font=('Arial', 20), bg='#16213E', fg="white").place(x=50, y=30)
        tk.Label(prof_window, text="Enter Details:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=65)

        tk.Label(prof_window, text="Course Name:", bg='#16213E',font=('Arial', 12),fg="white").place(x=60, y=120)
        course_name_entry = tk.Entry(prof_window)
        course_name_entry.place(x=200, y=125)
        
        tk.Label(prof_window, text="Course Description:", font=('Arial', 12),bg='#16213E',fg="white").place(x=60, y=170)
        course_desc_entry = tk.Entry(prof_window)
        course_desc_entry.place(x=200, y=175)
        
        tk.Label(prof_window, text="Select Professor:", font=('Arial', 12), bg='#16213E', fg="white").place(x=60, y=225)


        professor_names = fetch_professors()

        # Create the Combobox with professor names
        professor_combobox = ttk.Combobox(prof_window, values=professor_names, state="readonly")
        professor_combobox.place(x=200, y=230)
        
        # Set default value
        if professor_names:
            professor_combobox.set(professor_names[0])

        tk.Button(prof_window, text="Create",font=('Arial', 14), command=lambda: create_course(professor_combobox, course_name_entry, course_desc_entry)).place(x=200, y=400)


    if button == 'enroll':

        student_A = Image.open(r"Imazhet\enroll2.png")
        student_A = ImageTk.PhotoImage(student_A)
        prof_window.student_A_image = student_A
        label1 = tk.Label(prof_window, image=student_A, bg='#16213E').place(x=550,y=200)

        tk.Label(prof_window, text="Enroll Students", font=('Arial', 20), bg='#16213E', fg="white").place(x=50, y=30)
        tk.Label(prof_window, text="Enter Details:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=65)

        tk.Label(prof_window, text="Select Course:",font=('Arial', 12), bg='#16213E', fg="white").place(x=60,y=120)
        courses = get_courses()
        course_var = tk.StringVar()
        course_dropdown = ttk.Combobox(prof_window, textvariable=course_var, values=[f"{c[1]} (ID: {c[0]})" for c in courses])
        course_dropdown.place(x=200,y=125)
        
        tk.Label(prof_window, text="Select Student:",font=('Arial', 12), bg='#16213E', fg="white").place(x=60,y=170)
        students = get_students()
        student_var = tk.StringVar()
        student_dropdown = ttk.Combobox(prof_window, textvariable=student_var, values=[s[0] for s in students])
        student_dropdown.place(x=200,y=175)

        def add_student_to_course(course_id, student_username):
            conn = sqlite3.connect("school_management.db")
            cursor = conn.cursor()
            try:
                cursor.execute("INSERT INTO enrollments (student_username, course_id) VALUES (?, ?)", (student_username, course_id))
                conn.commit()
                messagebox.showinfo("Success", "Student added to course successfully!")
            except sqlite3.IntegrityError:
                messagebox.showerror("Error", "This student is already enrolled in this course.")
            finally:
                conn.close()


        def enroll():
            selected_course = course_var.get()
            selected_student = student_var.get()
            if not selected_course or not selected_student:
                messagebox.showerror("Error", "Please select both a course and a student.")
                return
            course_id = int(selected_course.split("ID: ")[1].replace(")", ""))
            add_student_to_course(course_id, selected_student)
    
        enroll_button = tk.Button(prof_window, font=('Arial', 15),text="Enroll", command=enroll)
        enroll_button.place(x=200,y=400)



    if button == 'grade':

        student_A = Image.open(r"Imazhet\grade2.png")
        student_A = ImageTk.PhotoImage(student_A)
        prof_window.student_A_image = student_A
        label1 = tk.Label(prof_window, image=student_A, bg='#16213E').place(x=550,y=200)

        tk.Label(prof_window, text="Add Grades", font=('Arial', 20), bg='#16213E', fg="white").place(x=50, y=30)
        tk.Label(prof_window, text="Enter Details:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=65)

        def fetch_courses():
            conn = sqlite3.connect("school_management.db")
            cursor = conn.cursor()
            cursor.execute("""
                SELECT DISTINCT c.course_id, c.course_name 
                FROM courses c 
                JOIN enrollments e ON c.course_id = e.course_id
            """)
            courses = cursor.fetchall()
            conn.close()
            return courses

        def fetch_students(course_id):
            """Fetch students enrolled in the selected course."""
            conn = sqlite3.connect("school_management.db")
            cursor = conn.cursor()
            cursor.execute("""
                SELECT student_username 
                FROM enrollments 
                WHERE course_id = ?
            """, (course_id,))
            students = cursor.fetchall()
            conn.close()
            return students

        def submit_grade():
            course_id = course_var.get().split(" ")[-1].strip("()")  # Extract course_id from the course name string
            student_username = student_var.get()
            grade = grade_entry.get().strip()

            if not student_username or not course_id or not grade:
                messagebox.showwarning("Warning", "All fields are required!")
                return

            try:
                conn = sqlite3.connect("school_management.db")
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO grades (student_username, course_id, grade) 
                    VALUES (?, ?, ?)
                """, (student_username, course_id, grade))
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Grade added successfully!")
                grade_entry.delete(0, tk.END)
            except sqlite3.Error as e:
                messagebox.showerror("Database Error", f"Error: {e}")

        def on_course_selected(event):
            course_id = course_var.get().split(" ")[-1].strip("()")  # Extract course_id from the course name string
            students = fetch_students(course_id)
            student_dropdown['values'] = [s[0] for s in students]  # Update student dropdown with enrolled students



        tk.Label(prof_window, text="Select Course:",font=('Arial', 12), bg='#16213E', fg="white").place(x=60, y=120)
        courses = fetch_courses()
        course_var = tk.StringVar()
        course_dropdown = ttk.Combobox(prof_window, textvariable=course_var, values=[f"{c[1]} (ID: {c[0]})" for c in courses])
        course_dropdown.place(x=200, y=120)
        course_dropdown.bind("<<ComboboxSelected>>", on_course_selected)  # Bind event to update student dropdown

        tk.Label(prof_window, text="Select Student:",font=('Arial', 12), bg='#16213E', fg="white").place(x=60, y=170)
        student_var = tk.StringVar()
        student_dropdown = ttk.Combobox(prof_window, textvariable=student_var)
        student_dropdown.place(x=200, y=175)

        tk.Label(prof_window, text="Enter Grade:",font=('Arial', 12), bg='#16213E', fg="white").place(x=60, y=220)
        grade_entry = ttk.Entry(prof_window)
        grade_entry.place(x=200, y=225)

        submit_btn = tk.Button(prof_window, text="Submit Grade" ,font=('Arial', 14),command=submit_grade)
        submit_btn.place(x=110, y=400)

    if button == 'abs':

        student_A = Image.open(r"Imazhet\abs2.png")
        student_A = ImageTk.PhotoImage(student_A)
        prof_window.student_A_image = student_A
        label1 = tk.Label(prof_window, image=student_A, bg='#16213E').place(x=550,y=200)

        tk.Label(prof_window, text="Add Abstences", font=('Arial', 20), bg='#16213E', fg="white").place(x=50, y=30)
        tk.Label(prof_window, text="Enter Details:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=65)

        def fetch_courses():
            conn = sqlite3.connect("school_management.db")
            cursor = conn.cursor()
            cursor.execute("""
                SELECT DISTINCT c.course_id, c.course_name 
                FROM courses c 
                JOIN enrollments e ON c.course_id = e.course_id
            """)
            courses = cursor.fetchall()
            conn.close()
            return courses

        def fetch_students(course_id):
            """Fetch students enrolled in the selected course."""
            conn = sqlite3.connect("school_management.db")
            cursor = conn.cursor()
            cursor.execute("""
                SELECT student_username 
                FROM enrollments 
                WHERE course_id = ?
            """, (course_id,))
            students = cursor.fetchall()
            conn.close()
            return students

        def submit_absence():
            course_id = course_var.get().split(" ")[-1].strip("()")  # Extract course_id from course name
            student_username = student_var.get()
            reason = reason_entry.get().strip()
            date = date_entry.get().strip()

            if not student_username or not course_id or not date:
                messagebox.showwarning("Warning", "Course, Student, and Date are required!")
                return

            try:
                conn = sqlite3.connect("school_management.db")
                cursor = conn.cursor()
                cursor.execute("""
                    INSERT INTO attendance (student_username, course_id, date, reason) 
                    VALUES (?, ?, ?, ?)
                """, (student_username, course_id, date, reason))
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Absence recorded successfully!")
                reason_entry.delete(0, tk.END)
                date_entry.delete(0, tk.END)
            except sqlite3.Error as e:
                messagebox.showerror("Database Error", f"Error: {e}")


        def on_course_selected(event):
            course_id = course_var.get().split(" ")[-1].strip("()")  # Extract course_id from course name
            students = fetch_students(course_id)
            student_dropdown['values'] = [s[0] for s in students]  # Update student dropdown with enrolled students


        tk.Label(prof_window, text="Select Course:",font=('Arial', 12), bg='#16213E', fg="white").place(x=60, y=120)
        courses = fetch_courses()
        course_var = tk.StringVar()
        course_dropdown = ttk.Combobox(prof_window, textvariable=course_var, values=[f"{c[1]} (ID: {c[0]})" for c in courses])
        course_dropdown.place(x=200, y=120)
        course_dropdown.bind("<<ComboboxSelected>>", on_course_selected)  # Bind event to update student dropdown

        tk.Label(prof_window, text="Select Student:",font=('Arial', 12), bg='#16213E', fg="white").place(x=60, y=170)
        student_var = tk.StringVar()
        student_dropdown = ttk.Combobox(prof_window, textvariable=student_var)
        student_dropdown.place(x=200, y=175)

        tk.Label(prof_window, text="Date of Absence (YYYY-MM-DD):",font=('Arial', 12), bg='#16213E', fg="white").place(x=60, y=220)
        date_entry = ttk.Entry(prof_window)
        date_entry.place(x=300, y=225)

        tk.Label(prof_window, text="Reason (Optional):",font=('Arial', 12), bg='#16213E', fg="white").place(x=60, y=270)
        reason_entry = ttk.Entry(prof_window)
        reason_entry.place(x=200, y=275)

        submit_btn = tk.Button(prof_window, text="Record Absence",font=('Arial', 14), command=submit_absence)
        submit_btn.place(x=100, y=400)


def fetch_professors():
    conn = sqlite3.connect('school_management.db')
    cursor = conn.cursor()
    cursor.execute("SELECT username FROM users WHERE role = 'professor'")
    professors = cursor.fetchall()
    conn.close()
    return [prof[0] for prof in professors]



def create_course(professor_combobox, course_name_entry, course_desc_entry):
    course_name = course_name_entry.get().strip()
    course_desc = course_desc_entry.get().strip()
    professor_name = professor_combobox.get().strip()


    if not course_name:
        messagebox.showerror("Error", "Course name is required!")
        return
    
    try:
        conn = sqlite3.connect("school_management.db")
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO courses (course_name, description, professor_username)
            VALUES (?, ?, ?)
        """, (course_name, course_desc, professor_name))
        conn.commit()
        conn.close()
        
        messagebox.showinfo("Success", f"Course '{course_name}' created successfully!")
        
        course_name_entry.delete(0, tk.END)
        course_desc_entry.delete(0, tk.END)
    
    except sqlite3.Error as e:
        messagebox.showerror("Database Error", f"An error occurred: {str(e)}")


def stu(stu_window,button,username):
    stu_window.configure(bg="#16213E")

    for widget in stu_window.winfo_children():
        widget.place_forget()


    def go_back():
        stu_window.destroy()
        open_new_window("student", username)


    btn_back = tk.Button(stu_window, text="Back", bg="gray", fg="white", command=go_back)
    btn_back.place(x=600, y=450)



    if button == 'profile':

        student_A = Image.open(r"Imazhet\details.png")
        student_A = ImageTk.PhotoImage(student_A)
        stu_window.student_A_image = student_A
        label1 = tk.Label(stu_window, image=student_A, bg='#16213E').place(x=550,y=200)

        def save_student_details(username, entry_vars):
            conn = sqlite3.connect('school_management.db')
            cursor = conn.cursor()

            # Get user ID
            cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
            user = cursor.fetchone()

            if user:
                user_id = user[0]
                
                # Extract values from entry fields
                full_name = entry_vars["Full Name:"].get()
                birthday = entry_vars["Birthday:"].get()
                number = entry_vars["Number:"].get()
                email = entry_vars["Email:"].get()
                address = entry_vars["Address:"].get()
                city = entry_vars["City:"].get()
                fathers_name = entry_vars["Father's Name:"].get()
                hobbies = entry_vars["Hobbies:"].get()

                # Insert or update student details
                cursor.execute('''
                    INSERT INTO students (user_id, full_name, birthday, number, email, address, city, fathers_name, hobbies)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ON CONFLICT(user_id) DO UPDATE SET 
                        full_name = excluded.full_name,
                        birthday = excluded.birthday,
                        number = excluded.number,
                        email = excluded.email,
                        address = excluded.address,
                        city = excluded.city,
                        fathers_name = excluded.fathers_name,
                        hobbies = excluded.hobbies
                ''', (user_id, full_name, birthday, number, email, address, city, fathers_name, hobbies))

                conn.commit()
                messagebox.showinfo("Success", "Student details saved successfully!")  # Show message in window


            else:
                messagebox.showerror("Error", "User not found!")

            conn.close()

        tk.Label(stu_window, text="View Your Profile", font=('Arial', 20), bg='#16213E', fg="white").place(x=50, y=30)
        tk.Label(stu_window, text="Enter Details:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=65)

        conn = sqlite3.connect('school_management.db')
        cursor = conn.cursor()

        # Fetch user details (username and password)
        cursor.execute("SELECT username, password, id FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()

        if user:
            user_id = user[2]  # Get user ID

            tk.Label(stu_window, text="Username:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=100)
            tk.Label(stu_window, text=user[0], font=('Arial', 12), bg='#16213E', fg="white").place(x=200, y=100)

            tk.Label(stu_window, text="Password:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=130)
            tk.Label(stu_window, text=user[1], font=('Arial', 12), bg='#16213E', fg="white").place(x=200, y=130)

            # Fetch student details
            cursor.execute("SELECT full_name, birthday, number, email, address, city, fathers_name, hobbies FROM students WHERE user_id = ?", (user_id,))
            student = cursor.fetchone()

            # Labels for each field
            labels = ["Full Name:", "Birthday:", "Number:", "Email:", "Address:", "City:", "Father's Name:", "Hobbies:"]
            entry_vars = {}  # Dictionary to store entry fields

            # If student details exist, use them; otherwise, leave empty
            student_data = student if student else [""] * 8

            # Create entry fields (initially disabled)
            for i, text in enumerate(labels):
                tk.Label(stu_window, text=text, font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=170 + i * 30)
                entry_vars[text] = tk.Entry(stu_window)
                entry_vars[text].insert(0, student_data[i])  # Pre-fill with existing data
                entry_vars[text].place(x=200, y=170 + i * 30)
                entry_vars[text].config(state="disabled")  # Disable editing initially

            # Enable Editing
            def enable_edit():
                for entry in entry_vars.values():
                    entry.config(state="normal")  # Enable editing

            # Buttons
            tk.Button(stu_window, text="Edit Details", command=enable_edit).place(x=200, y=170 + len(labels) * 30)
            tk.Button(stu_window, text="Save Changes", 
                    command=lambda: save_student_details(username, entry_vars)).place(x=300, y=170 + len(labels) * 30)

        else:
            messagebox.showerror("Error", "User not found!")

        conn.close()

    if button == 'password':

        student_A = Image.open(r"Imazhet\password.png")
        student_A = ImageTk.PhotoImage(student_A)
        stu_window.student_A_image = student_A
        label1 = tk.Label(stu_window, image=student_A, bg='#16213E').place(x=550,y=200)


        # Labels for Password Change Section
        tk.Label(stu_window, text="Change Your Password", font=('Arial', 20), bg='#16213E', fg="white").place(x=50, y=30)
        
        # Password fields for change
        tk.Label(stu_window, text="Old Password:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=100)
        old_password_entry = tk.Entry(stu_window, show="*")
        old_password_entry.place(x=200, y=100)

        tk.Label(stu_window, text="New Password:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=130)
        new_password_entry = tk.Entry(stu_window, show="*")
        new_password_entry.place(x=200, y=130)

        tk.Label(stu_window, text="Confirm New Password:", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=160)
        confirm_password_entry = tk.Entry(stu_window, show="*")
        confirm_password_entry.place(x=250, y=160)

        # Function to handle password change
        def change_password():
            # Get values from the entry fields
            old_password = old_password_entry.get()
            new_password = new_password_entry.get()
            confirm_password = confirm_password_entry.get()

            # Validate password fields
            if new_password != confirm_password:
                messagebox.showerror("Error", "New password and confirm password do not match.")
                return

            # Connect to the database
            conn = sqlite3.connect('school_management.db')
            cursor = conn.cursor()

            # Query to get the password of the current user
            cursor.execute("SELECT password FROM users WHERE username = ?", (username,))
            user = cursor.fetchone()

            if user:
                current_password = user[0]

                # Check if the old password entered matches the current password in the database
                if old_password != current_password:
                    messagebox.showerror("Error", "Old password is incorrect.")
                else:
                    # Update the password in the database
                    cursor.execute("UPDATE users SET password = ? WHERE username = ?", (new_password, username))
                    conn.commit()

                    messagebox.showinfo("Success", "Password changed successfully!")
                    # Optionally, clear the fields or close the window
                    old_password_entry.delete(0, tk.END)
                    new_password_entry.delete(0, tk.END)
                    confirm_password_entry.delete(0, tk.END)

            else:
                messagebox.showerror("Error", "User not found!")

            conn.close()

        # Button to save changes
        tk.Button(stu_window, text="Save Changes", command=change_password).place(x=200, y=200)

    if button == 'view_a':


        student_A = Image.open(r"Imazhet\time.png")
        student_A = ImageTk.PhotoImage(student_A)
        stu_window.student_A_image = student_A
        label1 = tk.Label(stu_window, image=student_A, bg='#16213E').place(x=550,y=200)

        conn = sqlite3.connect("school_management.db")
        cursor = conn.cursor()

        # Fetch the courses the student is enrolled in
        cursor.execute('''
            SELECT c.course_name, c.course_id
            FROM courses c
            JOIN enrollments e ON e.course_id = c.course_id
            WHERE e.student_username = ?
        ''', (username,))
        courses = cursor.fetchall()

        if not courses:
            messagebox.showinfo("No Courses", "You are not enrolled in any courses.")
            conn.close()
            return

        # Display the courses
        y_pos = 50
        for course in courses:
            course_name = course[0]
            course_id = course[1]
            tk.Label(stu_window, text=f"Course: {course_name}", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=y_pos)

            # Fetch the attendance details for this course
            cursor.execute('''
                SELECT a.date, a.reason
                FROM attendance a
                WHERE a.student_username = ? AND a.course_id = ?
            ''', (username, course_id))
            attendance = cursor.fetchall()

            if not attendance:
                tk.Label(stu_window, text="No attendance records for this course.", font=('Arial', 10), bg='#16213E', fg="white").place(x=50, y=y_pos + 25)
            else:
                for attendance_record in attendance:
                    date = attendance_record[0]
                    reason = attendance_record[1] if attendance_record[1] else "No reason provided"
                    tk.Label(stu_window, text=f"Date: {date} - Reason: {reason}", font=('Arial', 10), bg='#16213E', fg="white").place(x=50, y=y_pos + 25)
                    y_pos += 25

            y_pos += 50  # Add spacing between courses

        conn.close()
        
    if button == "view_g":

        student_A = Image.open(r"Imazhet\sg.png")
        student_A = ImageTk.PhotoImage(student_A)
        stu_window.student_A_image = student_A
        label1 = tk.Label(stu_window, image=student_A, bg='#16213E').place(x=550,y=200)

        conn = sqlite3.connect("school_management.db")
        cursor = conn.cursor()

        # Fetch the courses the student is enrolled in
        cursor.execute('''
            SELECT c.course_name, c.course_id
            FROM courses c
            JOIN enrollments e ON e.course_id = c.course_id
            WHERE e.student_username = ?
        ''', (username,))
        courses = cursor.fetchall()

        if not courses:
            messagebox.showinfo("No Courses", "You are not enrolled in any courses.")
            conn.close()
            return

        # Display the courses
        y_pos = 50
        for course in courses:
            course_name = course[0]
            course_id = course[1]
            tk.Label(stu_window, text=f"Course: {course_name}", font=('Arial', 12), bg='#16213E', fg="white").place(x=50, y=y_pos)

            # Fetch the grade for this course
            cursor.execute('''
                SELECT g.grade
                FROM grades g
                WHERE g.student_username = ? AND g.course_id = ?
            ''', (username, course_id))
            grade = cursor.fetchone()

            if not grade:
                tk.Label(stu_window, text="No grade recorded for this course.", font=('Arial', 10), bg='#16213E', fg="white").place(x=50, y=y_pos + 25)
            else:
                tk.Label(stu_window, text=f"Grade: {grade[0]}", font=('Arial', 10), bg='#16213E', fg="white").place(x=50, y=y_pos + 25)

            y_pos += 50  # Add spacing between courses

        conn.close()

    

          




def show_login_page(role):

    root.withdraw()
    login_window = tk.Toplevel(root) 
    login_window.geometry("800x500")
    login_window.title(f"{role.capitalize()} Login")
 
    # Load and display the image
    if role == 'student':

        bg_image = Image.open("Imazhet/s_back.jpg")
        bg_image = bg_image.resize((800, 600))
        bg_image_tk = ImageTk.PhotoImage(bg_image)
        root.bg_image_tk = bg_image_tk
        bg_label = tk.Label(login_window, image=bg_image_tk)
        bg_label.place(relwidth=1, relheight=1)

        label = tk.Label(login_window,text= f"LOGIN MENU {role.capitalize()}",font = ('Arial',30),bg="#0190CA",fg="white")
        label.place(x=30,y=30)
    elif role == 'professor':

        bg_image = Image.open("Imazhet/p_back.jpg")
        bg_image = bg_image.resize((800, 600))
        bg_image_tk = ImageTk.PhotoImage(bg_image)
        root.bg_image_tk = bg_image_tk
        bg_label = tk.Label(login_window, image=bg_image_tk)
        bg_label.place(relwidth=1, relheight=1)

        label = tk.Label(login_window,text= f"LOGIN MENU {role.capitalize()}",font = ('Arial',30),bg="#FFFFFF",fg="black")
        label.place(x=30,y=30)
    else:
        bg_image = Image.open("Imazhet/a_back.jpg")
        bg_image = bg_image.resize((800, 600))
        bg_image_tk = ImageTk.PhotoImage(bg_image)
        root.bg_image_tk = bg_image_tk
        bg_label = tk.Label(login_window, image=bg_image_tk)
        bg_label.place(relwidth=1, relheight=1)

        label = tk.Label(login_window,text= f"LOGIN MENU {role.capitalize()}",font = ('Arial',30),bg="#FFFFFF",fg="black")
        label.place(x=30,y=30)


        student_b = Image.open(r"Imazhet\a_b.png")
        student_b = student_b.resize((200, 200))
        student_b = ImageTk.PhotoImage(student_b)
        login_window.student_b_image = student_b  # Keep a reference to the image
        label1 = tk.Label(login_window, image=student_b, bg='#0190CA').place(x=30,y=150)


    # Username input field
    if role == 'student':

        tk.Label(login_window, text="Username:", bg='#FFFFFF',font = ('Arial',16), fg="black").place(x=520, y=150)
        entry_username = tk.Entry(login_window)
        entry_username.place(x=630, y=155)

        tk.Label(login_window, text="Password:", bg='#FFFFFF',font = ('Arial',16), fg="black").place(x=520, y=200)
        entry_password = tk.Entry(login_window, show="*")
        entry_password.place(x=630, y=205)

    if role == 'professor':

        tk.Label(login_window, text="Username:", bg='#FFFFFF',font = ('Arial',16), fg="black").place(x=520, y=150)
        entry_username = tk.Entry(login_window)
        entry_username.place(x=630, y=155)

        tk.Label(login_window, text="Password:", bg='#FFFFFF',font = ('Arial',16), fg="black").place(x=520, y=200)
        entry_password = tk.Entry(login_window, show="*")
        entry_password.place(x=630, y=205)

    if role == 'admin':

        tk.Label(login_window, text="Username:", bg='#0190CA',font = ('Arial',16), fg="white").place(x=520, y=150)
        entry_username = tk.Entry(login_window)
        entry_username.place(x=630, y=155)

        tk.Label(login_window, text="Password:", bg='#0190CA',font = ('Arial',16), fg="white").place(x=520, y=200)
        entry_password = tk.Entry(login_window, show="*")
        entry_password.place(x=630, y=205)

    # Function to handle login button click
    def handle_login():
        username = entry_username.get()
        password = entry_password.get()
        login_user(username, password, role,login_window)

    # Login button
    login_button = tk.Button(login_window, text="Login",font = ('Arial',18),bg='#FFFFFF', command=handle_login)
    login_button.place(x=670, y=250)
    
    

    def close_login_window():
        login_window.destroy()
        root.deiconify()

    login_window.protocol("WM_DELETE_WINDOW", close_login_window)
    
    back_button = tk.Button(login_window, text="Back", font=('Arial', 18), bg='#CCCCCC', command=close_login_window)
    back_button.place(x=670, y=300)


root = tk.Tk()
root.geometry("800x500")
root.title("School Management System")


bg_image = Image.open("Imazhet/back.jpg")
bg_image = bg_image.resize((800, 600))
bg_image_tk = ImageTk.PhotoImage(bg_image)
root.bg_image_tk = bg_image_tk
bg_label = tk.Label(root, image=bg_image_tk)
bg_label.place(relwidth=1, relheight=1)

label = tk.Label(root,text="SHCOOL MANAGEMENT SYSTEM",bg="#FFFFFF",font = ('Arial',30),fg="black")
label.pack(padx = 20,pady = 130)

img = Image.open("Imazhet\school.png")
tk_img = ImageTk.PhotoImage(img)
label = tk.Label(root, image=tk_img,bg="#FFFFFF")
label.place(x=340, y=20) 



student_img = tk.PhotoImage(file="Imazhet/student.png")  # Replace with your image path
personnel_img = tk.PhotoImage(file="Imazhet/profesor.png")  # Change if different
admin_img = tk.PhotoImage(file="Imazhet/admin.png")  # Change if different




button_frame = tk.Frame(root, bg='#45b6fe', width=800, height=200)
btn_student = tk.Button(root, image=student_img, text="STUDENT", compound="top",bg='#FFAF42',fg="black",command=lambda: show_login_page("student"))
btn_student.place(x=250, y=300)

btn_prof = tk.Button(root, image=personnel_img, text="PROFESOR", compound="top",bg='#FFAF42',fg="black",command=lambda: show_login_page("professor"))
btn_prof.place(x=360, y=300)


btn_admin = tk.Button(root, image=admin_img, text="ADMIN", compound="top",bg='#FFAF42',fg="black",command=lambda: show_login_page("admin"))
btn_admin.place(x=470, y=300)


 
root.mainloop()