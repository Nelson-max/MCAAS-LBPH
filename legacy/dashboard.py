from cProfile import label
from time import strftime, time
from tkinter import*
from tkinter import ttk
from turtle import width
from tkcalendar import Calendar, DateEntry
from tkinter import font
import tkinter as tk
from datetime import datetime
from tkinter import messagebox
from tokenize import String
import mysql.connector
from PIL import Image, ImageTk
from matplotlib.pyplot import show, text, title
from attendance import Attendance
from tkinter import filedialog
from sqlalchemy import false
import csv 
import os
import cv2
from train import Train
from face_detector import Face_detector

 



        
        
        
mydata=[]
class Dashboard(tk.Tk):
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("A Multi-Camera Automated Attendance System Using LBPH-Based Face Recognition")
        self.root.iconbitmap(default='student_images/logo.ico')

                
        # ************************* Variable declaration users ***************
        f = ('Times', 14)
        var = StringVar()
        var.set('male')
        
       #************Variables User details***************** 
        
        self.var_uid=StringVar()
        self.var_role=StringVar()
        self.var_ufname=StringVar()
        self.var_ulname=StringVar()        
        self.var_uemail=StringVar()
        self.var_username=StringVar()
        self.var_pass=StringVar()
        self.var_confirmpass=StringVar()
        self.var_uphone=StringVar()       
        self.var_ugender=StringVar() 
        self.var_searchuser=StringVar()
        
        #************Variables all student details*****************
        
        self.var_sno=StringVar()
        self.var_ID=StringVar()
        self.var_stdFname=StringVar()
        self.var_stdLname=StringVar()
        self.var_stdDepart=StringVar()               
        self.var_stdClass=StringVar()        
        self.var_stdYear=StringVar()        
        self.var_stdGender=StringVar()        
        self.var_stdEmail=StringVar()
        self.var_stdPhone=StringVar()
        self.var_stdAddress=StringVar()
        self.var_searchstud=StringVar()
 
        
    #************Variables 3 department details*****************
        self.var_departid=StringVar()
        self.var_departname=StringVar()
        self.var_faculty=StringVar()
        self.var_searchdepart=StringVar()
        
    #************Variables 4 COURSE details*****************
    
        self.var_courseid=StringVar()
        self.var_coursename=StringVar()
        self.var_credit=StringVar()
        self.var_hours=StringVar()
        self.var_searchcourse=StringVar()

        
    #************Variables ATTENDANCES details*****************
        self.var_attendid=StringVar()
        self.var_attsregno=StringVar()
        self.var_attfname=StringVar()
        self.var_attcoursname=StringVar()
        self.var_attdepname=StringVar()
        self.var_attdate=StringVar()                                     
        self.var_attstatus=StringVar()
        self.var_searcht=StringVar()
        self.var_Yearclass=StringVar()
        self.var_searchatt=StringVar()
        self.var_depatt=StringVar()
        self.var_coursatt=StringVar()
                
        
     #************Variables 5 CLASSES *****************    
          
        self.var_claslecname=StringVar()  
        self.var_clasclassid=StringVar()     
        self.var_clasacadmy=StringVar()      
        self.var_clascours=StringVar()        
        self.var_classtartdate=StringVar()        
        self.var_clasenddate=StringVar()
        self.var_clasdeptname=StringVar()
        self.var_clasleve=StringVar()        
        self.var_classemest=StringVar()
        self.var_clasyear=StringVar()
        self.var_classearchstm=StringVar()
        self.var_classearchall=StringVar()
        self.var_classearchdep=StringVar()
        self.var_classearchcours=StringVar()
  
        
        
        
        
        
        

        # firt image
        img = Image.open(r"student_images\building1.jpg")
        img = img.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=500, height=130)

        # second image

        img1 = Image.open(r"student_images\three.png")
        img1 = img1.resize((500, 130), Image.Resampling.LANCZOS)
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=500, y=0, width=500, height=130)

        # third image

        img2 = Image.open(r"student_images\building2.png")
        img2 = img2.resize((550, 130), Image.Resampling.LANCZOS)
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=1000, y=0, width=550, height=130)

        # background image

        img3 = Image.open(r"student_images\ten.jpg")
        img3 = img3.resize((1530, 710), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=130, width=1530, height=710)

        title_lbl = Label(bg_img, text="A Multi-Camera Automated Attendance System Using LBPH-Based Face Recognition (MCAAS-LBPH)", font=("pumpkin", 14, "bold"), bg="#1C4564", fg="white")
        title_lbl.place(x=0, y=0, width=1530, height=45)
        
        Logout_btn=Button(bg_img,text="Logout",command=self.logout,width=12,font=f,bg="#1C4564",fg="white")
        Logout_btn.place(x=1300, y=5)


    #  ******************** Main Frame ****************
       
        main_frame=LabelFrame(self.root,bd=6,bg="#F5FFFA",font=("times new roman",12,"bold"))
        main_frame.place(x=10,y=180,width=1500,height=600)           
     
     # *****************Left label frame******************
 # step1: Here we have initialized tab as Notebook reference object.
 
        tab_parent = ttk.Notebook(main_frame)

# step2: Here we registered  Frames tab1, tab2 .... as a tab.

        tab1 = ttk.Frame(tab_parent)
        tab2 = ttk.Frame(tab_parent)
        tab3 = ttk.Frame(tab_parent)
        tab4 = ttk.Frame(tab_parent)        
        tab5 = ttk.Frame(tab_parent)
        tab6 = ttk.Frame(tab_parent)
              
        
# step3: We added tab1, tab2  ....as a tab.

        tab_parent.add(tab1, text="Users")
        tab_parent.add(tab2, text="Students")
        tab_parent.add(tab3, text="Departments")
        tab_parent.add(tab4, text="Courses")        
        tab_parent.add(tab5, text="Classes")
        tab_parent.add(tab6, text="Attendances Report")
             
        
        
        left_frame=LabelFrame(tab1,bd=6,bg="#5EA2CB",fg="white",relief=RIDGE,text="User Registration",font=("pumpkin",12,"bold"))
        left_frame.place(x=0,y=10,width=730,height=550)   
        
        role_frame=Frame(left_frame,bd=0,bg="#5EA2CB",relief=RIDGE)
        role_frame.place(x=200,y=20,width=300,height=350)
        
        register_frame=Frame(left_frame,bd=0,bg="#5EA2CB",relief=RIDGE)
        register_frame.place(x=10,y=100,width=700,height=350) 
        
        Label(role_frame, text="Role:", bg='#5EA2CB', font=f).grid(row=0, column=0, sticky=W, pady=5)        
        Label(register_frame, text="First Name:", bg='#5EA2CB', font=f).grid(row=0, column=0, sticky=W, pady=5)        
        Label(register_frame, text="Last Name:", bg='#5EA2CB', font=f).grid(row=0, column=3, sticky=W, pady=5)        
        Label(register_frame, text="Email:", bg='#5EA2CB', font=f).grid(row=1, column=0, sticky=W, pady=5)        
        Label(register_frame, text="Username:", bg='#5EA2CB', font=f).grid(row=1, column=3, sticky=W, pady=5)
        Label(register_frame, text="Enter Password:", bg='#5EA2CB', font=f).grid(row=2, column=0, sticky=W, pady=5)
        Label(register_frame, text="Re-Enter Password:", bg='#5EA2CB', font=f).grid(row=2, column=3, sticky=W, pady=5)
        Label(register_frame, text="Phone:", bg='#5EA2CB', font=f).grid(row=5, column=0, sticky=W, pady=5)
        Label(register_frame, text="Select Gender:", bg='#5EA2CB', font=f).grid(row=5, column=3, sticky=W, pady=5)


        first_name = Entry(register_frame, font=f,textvariable=self.var_ufname)       
        last_name = Entry(register_frame, font=f,textvariable=self.var_ulname)        
        username = Entry(register_frame, font=f,textvariable=self.var_username)        
        register_email = Entry(register_frame, font=f, textvariable=self.var_uemail)        
        register_mobile = Entry(register_frame, font=f,textvariable=self.var_uphone)
        register_pwd = Entry(register_frame, font=f, show='*',textvariable=self.var_pass)
        pwd_again = Entry(register_frame, font=f, show='*',textvariable=self.var_confirmpass)
        
        role_combo=ttk.Combobox(role_frame,textvariable=self.var_role,font=f,state="read only",width=18)
        role_combo["values"]=("Lecturer","Admin") 
        role_combo.current(0)
        role_combo.grid(row=0, column=2, pady=10, padx=10,sticky=W)
        
        gender_combo=ttk.Combobox(register_frame,textvariable=self.var_ugender,font=f,state="read only",width=18)
        gender_combo["values"]=("Male","Female")
        gender_combo.current(0)
        gender_combo.grid(row=5, column=4, pady=10, padx=10,sticky=W)

        first_name.grid(row=0, column=1, pady=5, padx=10)
        last_name.grid(row=0, column=4, pady=5, padx=10)
        username.grid(row=1, column=4, pady=5, padx=10)
        register_email.grid(row=1, column=1, pady=5, padx=10)
        register_pwd.grid(row=2, column=1, pady=5, padx=10)
        pwd_again.grid(row=2, column=4, pady=5, padx=10)
        register_mobile.grid(row=5, column=1, pady=5, padx=10)
        

         #   Buttons frame for USER registration form #################################
        
        btn_frame=Frame(register_frame,bd=0,relief=RIDGE,bg="#5EA2CB")
        btn_frame.place(x=140,y=300,width=600,height=40)
        
        save_btn=Button(btn_frame,text="Save",command=self.register_user,width=12,font=f,bg="#1C4564",fg="white")
        save_btn.grid(row=0,column=0)
        
        update_btn=Button(btn_frame,text="Update",command=self.update_user,width=12,font=f,bg="#1C4564",fg="white")
        update_btn.grid(row=0,column=1,padx=10)
        
        delete_btn=Button(btn_frame,text="Delete",command=self.delete_user,width=12,font=f,bg="#1C4564",fg="white")
        delete_btn.grid(row=0,column=3,)
        
        reset_btn=Button(btn_frame,text="Reset",command=self.reset_user,width=12,font=f,bg="#1C4564",fg="white")
        reset_btn.grid(row=0,column=4,padx=10)

        #*************** Down label frame******************
        
        down_frame=Frame(tab1,bd=0,bg="#5EA2CB",relief=RIDGE)
        down_frame.place(x=730,y=10,width=770,height=550) 
        
        ################# SEARCH SYSTEM  ##################################################
        
        search_frame=LabelFrame(down_frame,bd=2,bg="#5EA2CB",fg="white",relief=RIDGE,text="Search menu",font=("pumpkin",12,"bold")) 
        search_frame.place(x=10,y=0,width=750,height=70)        

        searchuser=ttk.Entry(search_frame,textvariable=self.var_searchuser,width=60,font=("pumpkin",12,"normal"))
        searchuser.grid(row=0,column=2,padx=10,sticky=W)
        searchuser.insert(0,"first name")
        
        search_btn=Button(search_frame,text="Search",command=self.search_user,width=15,font=f,bg="#1C4564",fg="white")
        search_btn.grid(row=0,column=3,padx=10)
      
        ################# Table Treeview ##################################################
        
        table_frame=Frame(down_frame,bd=2,bg="white",relief=RIDGE) 
        table_frame.place(x=10,y=70,width=750,height=480) 
        
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
        
        self.user_table=ttk.Treeview(table_frame,column=("role","fname","lname","email","username","phone","gender"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.user_table.xview)
        scroll_y.config(command=self.user_table.yview)

        self.user_table.heading("role",text="Role")
        self.user_table.heading("fname",text="First_name")
        self.user_table.heading("lname",text="Last_name")
        self.user_table.heading("email",text="Email")
        self.user_table.heading("username",text="Username")
        # self.user_table.heading("pass",text="Password")               
        self.user_table.heading("phone",text="Phone")
        self.user_table.heading("gender",text="Gender")  
        
        self.user_table["show"]="headings"

        self.user_table.column("role",width=100)
        self.user_table.column("fname",width=100)
        self.user_table.column("lname",width=100)
        self.user_table.column("email",width=100)
        self.user_table.column("username",width=100)
        # self.user_table.column("pass",width=100)               
        self.user_table.column("phone",width=100)
        self.user_table.column("gender",width=100)        
                     
        self.user_table.pack(fill=BOTH,expand=1)  
        self.user_table.bind("<ButtonRelease>",self.get_cursoruser)
        self.fetch_user()  
        
        
        

#   ***********=== WIDGETS FOR TAB 2 STUDENT DETAILS **************************************************
# ***************************************************************************************
        stud_frame=LabelFrame(tab2,bd=6,bg="#5EA2CB",relief=RIDGE,text="Student Registration in Campus",font=f,fg="white")
        stud_frame.place(x=10,y=0,width=730,height=580) 
        
        img_left=Image.open(r"student_images\new_logo1.png")
        img_left=img_left.resize((720,100),Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)
        
        f_lbl=Label(stud_frame,image=self.photoimg_left)
        f_lbl.place(x=0,y=0,width=720,height=100)

#******************LABELS AND FRAME**************************************************************
        class_student_frame=Frame(stud_frame,bd=2,bg="white",relief=RIDGE)
        class_student_frame.place(x=0,y=105,width=720,height=430)
        
        Label(class_student_frame,text="Student_ID:",font=f,bg="white").grid(row=0,column=0,padx=10,sticky=W)        
        Label(class_student_frame,text="First_name:",font=f,bg="white").grid(row=1,column=0,padx=10,sticky=W)        
        Label(class_student_frame,text="Last_name:",font=f,bg="white").grid(row=1,column=2,padx=10,sticky=W)         
        Label(class_student_frame,text="Department:",font=f,bg="white").grid(row=2,column=0,padx=10,sticky=W)        
        Label(class_student_frame,text="Levels:",font=f,bg="white").grid(row=2,column=2,padx=10,sticky=W)        
        Label(class_student_frame,text="Academic_year:",font=f,bg="white").grid(row=3,column=0,padx=10,sticky=W)        
        Label(class_student_frame,text="Gender:",font=f,bg="white").grid(row=3,column=2,padx=10,pady=10,sticky=W)         
        Label(class_student_frame,text="Email:",font=f,bg="white").grid(row=4,column=0,padx=10,pady=10,sticky=W)        
        Label(class_student_frame,text="Phone_NO:",font=f,bg="white").grid(row=4,column=2,padx=10,pady=10,sticky=W)         
        Label(class_student_frame,text="Address:",font=f,bg="white").grid(row=5,column=0,padx=10,pady=10,sticky=W)

        student_id=ttk.Entry(class_student_frame,textvariable=self.var_ID,width=20,font=f)
        fname=ttk.Entry(class_student_frame,textvariable=self.var_stdFname,width=20,font=f)
        lname=ttk.Entry(class_student_frame,textvariable=self.var_stdLname,width=20,font=f)
        email=ttk.Entry(class_student_frame,textvariable=self.var_stdEmail,width=20,font=f)        
        phone=ttk.Entry(class_student_frame,textvariable=self.var_stdPhone,width=20,font=f)        
        address=ttk.Entry(class_student_frame,textvariable=self.var_stdAddress,width=20,font=f)
        
        dep_combo=ttk.Combobox(class_student_frame,textvariable=self.var_stdDepart,font=f,state="read only",width=18)
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("SELECT `depart_name` FROM `departments`")
            row=my_cursor.fetchall()
            dep_combo["values"]=(row)
            dep_combo.current(0)
            dep_combo.grid(row=2,column=1,padx=10,pady=10,sticky=W)
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 

        level_combo=ttk.Combobox(class_student_frame,textvariable=self.var_stdClass,font=f,state="read only",width=18)      
        level_combo["values"]=("Level 1","Level 2","Level 3")
        level_combo.current(0)
        level_combo.grid(row=2,column=3,padx=10,pady=10,sticky=W)
        
        year_combo=ttk.Combobox(class_student_frame,textvariable=self.var_stdYear,font=f,state=DISABLED,width=18)        
        year_combo["values"]=("year")
        year_combo.current(0)
        year_combo.grid(row=3,column=1,padx=10,pady=10,sticky=W)
    
        gender_combo=ttk.Combobox(class_student_frame,textvariable=self.var_stdGender,font=f,state="read only",width=18)
        gender_combo["values"]=("Male","Female","Other")
        gender_combo.current(0)
        gender_combo.grid(row=3,column=3,padx=10,pady=10,sticky=W)
        
        
        student_id.grid(row=0,column=1,padx=10,sticky=W)
        fname.grid(row=1,column=1,padx=10,pady=10,sticky=W)
        lname.grid(row=1,column=3,padx=10,pady=10,sticky=W)
        email.grid(row=4,column=1,padx=10,pady=10,sticky=W)
        phone.grid(row=4,column=3,padx=10,pady=10,sticky=W)
        address.grid(row=5,column=1,padx=10,pady=10,sticky=W)

        
    

        #   Radio Button
        self.var_radio1=StringVar()
        radiobtn1=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="Take sample photo",value="YES")
        radiobtn1.grid(row=5,column=2,padx=10,pady=10,sticky=W)        
       
        radiobtn2=ttk.Radiobutton(class_student_frame,variable=self.var_radio1,text="No sample photo",value="NO")
        radiobtn2.grid(row=5,column=3,padx=10,pady=10,sticky=W)
         
         #   Buttons frame
        
        btn_frame=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=340,width=710,height=70)
        
        Button(btn_frame,text="Save",command=self.add_stud,width=16,font=f,bg="#1C4564",fg="white").grid(row=0,column=0)
        Button(btn_frame,text="Update",command=self.update_stud,width=16,font=f,bg="#1C4564",fg="white").grid(row=0,column=1,padx=10)      
        Button(btn_frame,text="Delete",command=self.delete_stud,width=16,font=f,bg="#1C4564",fg="white").grid(row=0,column=3)
        Button(btn_frame,text="Reset",command=self.reset_stud,width=16,font=f,bg="#1C4564",fg="white").grid(row=0,column=4,padx=10)
        
        btn_frame1=Frame(class_student_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame1.place(x=0,y=380,width=710,height=35)
        
        takephoto_btn=Button(btn_frame1,command=self.generate_datasetstud,text="Take sample photo",width=34,font=f,bg="#1C4564",fg="white")
        takephoto_btn.grid(row=0,column=0)
      
        Button(btn_frame1,text="Photos",command=self.open_img,width=16,font=f,bg="#1C4564",fg="white").grid(row=0,column=1,padx=10)
        Button(btn_frame1,text="TrainFaces",command=self.train_data,width=16,font=f,bg="#1C4564",fg="white").grid(row=0,column=4)    
        
        
        # Right label frame
        
        studright_frame=LabelFrame(tab2,bd=6,bg="#5EA2CB",relief=RIDGE,text="Student Details",font=f)
        studright_frame.place(x=740,y=0,width=740,height=580)

        img_right=Image.open(r"student_images\artificial5.png")
        img_right=img_right.resize((730,100),Image.Resampling.LANCZOS)
        self.photoimg_right=ImageTk.PhotoImage(img_right)
        
        f_lbl=Label(studright_frame,image=self.photoimg_right)
        f_lbl.place(x=0,y=0,width=730,height=100)  
        
        ################# SEARCH SYSTEM  ##################################

        search_frame=LabelFrame(studright_frame,bd=2,bg="#5EA2CB",fg="white",relief=RIDGE,text="Search menu",font=("pumpkin",12,"bold")) 
        search_frame.place(x=0,y=100,width=720,height=70)        

        searchstud=ttk.Entry(search_frame,textvariable=self.var_searchstud,width=55,font=("pumpkin",12,"normal"))
        searchstud.grid(row=0,column=2,padx=10,sticky=W)
        searchstud.insert(0,"student_id")
        
        
        search_btn=Button(search_frame,text="Search",command=self.search_stud,width=15,font=f,bg="#1C4564",fg="white")
        search_btn.grid(row=0,column=3,padx=10) 
        
     ################# Table  ##################################
     
        table_frame=Frame(studright_frame,bd=2,bg="white",relief=RIDGE) 
        table_frame.place(x=0,y=170,width=730,height=360) 
        
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
        
        self.student_table=ttk.Treeview(table_frame,column=("student_id","Fname","Lname","Depart","Class","Year","Gender","Email","Phone","Address","Photo"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.student_table.xview)
        scroll_y.config(command=self.student_table.yview)
        
        self.student_table.heading("student_id",text="Student_ID")
        self.student_table.heading("Fname",text="First_Name")
        self.student_table.heading("Lname",text="Last_Name")
        self.student_table.heading("Depart",text="Department")        
        self.student_table.heading("Class",text="Levels")        
        self.student_table.heading("Year",text="Academic_year")        
        self.student_table.heading("Gender",text="Gender")        
        self.student_table.heading("Email",text="Email")
        self.student_table.heading("Phone",text="Phone")
        self.student_table.heading("Address",text="Address")       
        self.student_table.heading("Photo",text="PhotoStatus")
        
        self.student_table["show"]="headings"
        
        self.student_table.column("student_id",width=100)
        self.student_table.column("Fname",width=100)
        self.student_table.column("Lname",width=100)
        self.student_table.column("Depart",width=100)        
        self.student_table.column("Class",width=100)        
        self.student_table.column("Year",width=100)        
        self.student_table.column("Gender",width=100)        
        self.student_table.column("Email",width=100)
        self.student_table.column("Phone",width=100)
        self.student_table.column("Address",width=100)        
        self.student_table.column("Photo",width=100)        
                
        self.student_table.pack(fill=BOTH,expand=1)  
        self.student_table.bind("<ButtonRelease>",self.get_cursorstud)
        self.fetch_stud()  
        




        # === WIDGETS FOR TAB 3  DEPARTMENT******************************************
        # *******************************************************************
        
        left_frame=LabelFrame(tab3,bd=6,bg="white")
        left_frame.place(x=300,y=10,width=900,height=410)   
        
        depart_frame=LabelFrame(left_frame,bd=0,bg="#5EA2CB",relief=RIDGE,text="Department Registration",font=("pumpkin",12,"bold"),fg="white")
        depart_frame.place(x=0,y=0,width=890,height=400) 
        
        Label(depart_frame, text="Depart_id:", bg='#5EA2CB', font=f).grid(row=0, column=0, sticky=W, pady=15)        
        Label(depart_frame, text="Depart_name:", bg='#5EA2CB', font=f).grid(row=1, column=0, sticky=W, pady=15)        
        Label(depart_frame, text="Faculty:", bg='#5EA2CB', font=f).grid(row=2, column=0, sticky=W, pady=15)        
        
        depart_id = Entry(depart_frame, font=f,textvariable=self.var_departid)       
        depart_name = Entry(depart_frame, font=f,textvariable=self.var_departname)
        faculty = Entry(depart_frame, font=f,textvariable=self.var_faculty)
        depart_id.grid(row=0, column=1, pady=15, padx=10)
        depart_name.grid(row=1, column=1, pady=15, padx=10)
        faculty.grid(row=2, column=1, pady=15, padx=10)
        
        
        # ################# SEARCH SYSTEM  ##################################

        search_frame=LabelFrame(depart_frame,bd=2,bg="#5EA2CB",fg="white",relief=RIDGE) 
        search_frame.place(x=330,y=0,width=550,height=70)        

        searchdepart=ttk.Entry(search_frame,textvariable=self.var_searchdepart,width=38,font=("pumpkin",13,"normal"))
        searchdepart.grid(row=0,column=2,padx=10,sticky=W)
        
        search_btn=Button(search_frame,text="Search",command=self.search_depart,width=15,font=f,bg="#1C4564",fg="white")
        search_btn.grid(row=0,column=3,padx=10) 
        
        # ################# Table Treeview ##################################
        
        table_frame=Frame(depart_frame,bd=2,bg="white",relief=RIDGE) 
        table_frame.place(x=330,y=40,width=550,height=200) 
        
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
       
        self.depart_table=ttk.Treeview(table_frame,column=("departid","departname","faculty"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.depart_table.xview)
        scroll_y.config(command=self.depart_table.yview)

        self.depart_table.heading("departid",text="Depart_id")
        self.depart_table.heading("departname",text="Depart_name")
        self.depart_table.heading("faculty",text="Faculty")
                
        self.depart_table["show"]="headings"

        self.depart_table.column("departid",width=100)
        self.depart_table.column("departname",width=100)
        self.depart_table.column("faculty",width=100)

        self.depart_table.pack(fill=BOTH,expand=1)  
        self.depart_table.bind("<ButtonRelease>",self.get_cursordepart)
        self.fetch_depart()  
        
         #   Buttons frame for Department registration form #################################
        
        btn_frame=Frame(depart_frame,bd=0,relief=RIDGE,bg="#5EA2CB")
        btn_frame.place(x=330,y=300,width=600,height=40)
        
        save_btn=Button(btn_frame,text="Save",command=self.register_depart,width=10,font=f,bg="#1C4564",fg="white")
        save_btn.grid(row=0,column=0)
        
        update_btn=Button(btn_frame,text="Update",command=self.update_depart,width=12,font=f,bg="#1C4564",fg="white")
        update_btn.grid(row=0,column=1,padx=10)
        
        delete_btn=Button(btn_frame,text="Delete",command=self.delete_depart,width=12,font=f,bg="#1C4564",fg="white")
        delete_btn.grid(row=0,column=3,)
        
        reset_btn=Button(btn_frame,text="Reset",command=self.reset_depart,width=12,font=f,bg="#1C4564",fg="white")
        reset_btn.grid(row=0,column=4,padx=10)
        
        
        
        
        
        
        
        # === WIDGETS FOR TAB 4  COURSE ******************************************
        # *******************************************************************
        
        left_frame=LabelFrame(tab4,bd=6,bg="white")
        left_frame.place(x=300,y=10,width=900,height=410)   
        
        course_frame=LabelFrame(left_frame,bd=2,bg="#5EA2CB",relief=RIDGE,text="Course Registration",font=("pumpkin",12,"bold"),fg="white")
        course_frame.place(x=0,y=0,width=890,height=400) 
        
        Label(course_frame, text="Course_id:", bg='#5EA2CB', font=f).grid(row=0, column=0, sticky=W, pady=15)        
        Label(course_frame, text="Course_name:", bg='#5EA2CB', font=f).grid(row=1, column=0, sticky=W, pady=15) 
        Label(course_frame, text="Credits:", bg='#5EA2CB', font=f).grid(row=2, column=0, sticky=W, pady=15) 
        Label(course_frame, text="Hours:", bg='#5EA2CB', font=f).grid(row=3, column=0, sticky=W, pady=15) 
                     
        
        course_id = Entry(course_frame, font=f,textvariable=self.var_courseid)       
        course_name = Entry(course_frame, font=f,textvariable=self.var_coursename)
        credit = Entry(course_frame, font=f,textvariable=self.var_credit)
        hours = Entry(course_frame, font=f,textvariable=self.var_hours)
        
        course_id.grid(row=0, column=1, pady=15, padx=10)
        course_name.grid(row=1, column=1, pady=15, padx=10)
        credit.grid(row=2, column=1, pady=15, padx=10)
        hours.grid(row=3, column=1, pady=15, padx=10)
        
        
        # ################# SEARCH SYSTEM  ##################################

        search_frame=LabelFrame(course_frame,bd=2,bg="#5EA2CB",fg="white",relief=RIDGE) 
        search_frame.place(x=330,y=0,width=550,height=70)        

        searchcourse=ttk.Entry(search_frame,textvariable=self.var_searchcourse,width=38,font=("pumpkin",13,"normal"))
        searchcourse.grid(row=0,column=2,padx=10,sticky=W)
        
        search_btn=Button(search_frame,text="Search",command=self.search_course,width=15,font=f,bg="#1C4564",fg="white")
        search_btn.grid(row=0,column=3,padx=10) 
        
        # ################# Table Treeview ##################################
        
        table_frame=Frame(course_frame,bd=2,bg="white",relief=RIDGE) 
        table_frame.place(x=330,y=40,width=550,height=200) 
        
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
       
        self.course_table=ttk.Treeview(table_frame,column=("courseid","coursename","credit","hours"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.course_table.xview)
        scroll_y.config(command=self.course_table.yview)

        self.course_table.heading("courseid",text="Course_id")
        self.course_table.heading("coursename",text="Course_name")
        self.course_table.heading("credit",text="Credits")
        self.course_table.heading("hours",text="Hours")
                
        self.course_table["show"]="headings"

        self.course_table.column("courseid",width=100)
        self.course_table.column("coursename",width=100)
        self.course_table.column("credit",width=100)
        self.course_table.column("hours",width=100)

        self.course_table.pack(fill=BOTH,expand=1)  
        self.course_table.bind("<ButtonRelease>",self.get_cursorcourse)
        self.fetch_course()  
        
         #   Buttons frame for Department registration form #################################
        
        btn_frame=Frame(course_frame,bd=0,relief=RIDGE,bg="#5EA2CB")
        btn_frame.place(x=330,y=300,width=600,height=40)
        
        save_btn=Button(btn_frame,text="Save",command=self.register_course,width=10,font=f,bg="#1C4564",fg="white")
        save_btn.grid(row=0,column=0)
        
        update_btn=Button(btn_frame,text="Update",command=self.update_course,width=12,font=f,bg="#1C4564",fg="white")
        update_btn.grid(row=0,column=1,padx=10)
        
        delete_btn=Button(btn_frame,text="Delete",command=self.delete_course,width=12,font=f,bg="#1C4564",fg="white")
        delete_btn.grid(row=0,column=3,)
        
        reset_btn=Button(btn_frame,text="Reset",command=self.reset_course,width=12,font=f,bg="#1C4564",fg="white")
        reset_btn.grid(row=0,column=4,padx=10)




  
        
        
    
     #     ***********=== WIDGETS FOR TAB 5 CLASSES **************************************************
    #   *********************************************************************************************
    #   ********************************************************************************************
    
        stm_frame=LabelFrame(tab5,bd=6,bg="#5EA2CB",relief=RIDGE,text="Class scheduling",fg="white",font=("times new roman",14,"bold"))
        stm_frame.place(x=0,y=0,width=730,height=580) 
     
        Label(stm_frame, text="Lecturer name:", bg='#5EA2CB', font=f).grid(row=0, column=0, sticky=W, pady=10)        
        Label(stm_frame, text="Course name:", bg='#5EA2CB', font=f).grid(row=0, column=3, sticky=W, pady=10)        
        Label(stm_frame, text="Start date:", bg='#5EA2CB', font=f).grid(row=1, column=0, sticky=W, pady=10)        
        Label(stm_frame, text="End date:", bg='#5EA2CB', font=f).grid(row=1, column=3, sticky=W, pady=10)
        Label(stm_frame, text="Department:", bg='#5EA2CB', font=f).grid(row=2, column=0, sticky=W, pady=10)
        Label(stm_frame, text="Level:", bg='#5EA2CB', font=f).grid(row=2, column=3, sticky=W, pady=10)
        Label(stm_frame, text="Semester:", bg='#5EA2CB', font=f).grid(row=3, column=0, sticky=W, pady=10)
        Label(stm_frame, text="Academic year:", bg='#5EA2CB', font=f).grid(row=3, column=3, sticky=W, pady=10)
        
                          
        startdate= Entry(stm_frame, font=f, textvariable=self.var_classtartdate) 
        startdate.insert(0,"yyyy-mm-dd")       
        enddate = Entry(stm_frame, font=f,textvariable=self.var_clasenddate)
        enddate.insert(0,"yyyy-mm-dd") 
        # DateEntry(my_w,selectmode='day'
       
       
        startdate.grid(row=1, column=1, pady=10,padx=20)
        enddate.grid(row=1, column=4, pady=10,padx=20)
       
        
        l_name=ttk.Combobox(stm_frame,textvariable=self.var_claslecname,font=f,state="read only",width=18) 
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("select first_name from users where Role='Lecturer'")
            row=my_cursor.fetchall()
            l_name["values"]=(row)
            l_name.current(0)
            l_name.grid(row=0, column=1, pady=10, padx=20,sticky=W)
            
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root)
        
        cours=ttk.Combobox(stm_frame,textvariable=self.var_clascours,font=f,state="read only",width=18) 
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("select course_name from courses")
            row=my_cursor.fetchall()
            cours["values"]=(row)
            cours.current(0)
            cours.grid(row=0, column=4, pady=10, padx=20,sticky=W)
            
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
                
        depart=ttk.Combobox(stm_frame,textvariable=self.var_clasdeptname,font=f,state="read only",width=18) 
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("SELECT depart_name FROM departments")
            row=my_cursor.fetchall()
            depart["values"]=(row)
            depart.current(0)
            depart.grid(row=2, column=1, pady=10, padx=20,sticky=W)
            
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
                
        leve=ttk.Combobox(stm_frame,textvariable=self.var_clasleve,font=f,state="read only",width=18) 
        leve["values"]=("select","Level 1","Level 2","Level 3")
        leve.current(0)
        leve.grid(row=2, column=4, pady=10, padx=20,sticky=W)
        
        semest=ttk.Combobox(stm_frame,textvariable=self.var_classemest,font=f,state="read only",width=18) 
        semest["values"]=("select","Semester 1","Semester 2","Semester 3")
        semest.current(0)
        semest.grid(row=3, column=1, pady=10, padx=20,sticky=W)
        
        
        acadmyclas_combo=ttk.Combobox(stm_frame,textvariable=self.var_Yearclass,font=f,state=DISABLED,width=18)        
        acadmyclas_combo["values"]=("year")
        acadmyclas_combo.current(0)
        acadmyclas_combo.grid(row=3, column=4, pady=10, padx=20,sticky=W)
      
            
       #   Buttons frame for Attendance Report form #################################
        
        btn_frame=Frame(stm_frame,bd=0,relief=RIDGE,bg="#5EA2CB")
        btn_frame.place(x=100,y=400,width=600,height=40)
        
        save_btn=Button(btn_frame,text="Save",command=self.register_clas,width=10,font=f,bg="#1C4564",fg="white")
        save_btn.grid(row=0,column=0,padx=10)
        
        delete_btn=Button(btn_frame,text="Update",command=self.update_clas,width=12,font=f,bg="#1C4564",fg="white")
        delete_btn.grid(row=0,column=1,padx=10)   
           
        update_btn=Button(btn_frame,text="Delete",command=self.delete_clas,width=12,font=f,bg="#1C4564",fg="white")
        update_btn.grid(row=0,column=2,padx=10)
        
        delete_btn=Button(btn_frame,text="Reset",command=self.reset_clas,width=12,font=f,bg="#1C4564",fg="white")
        delete_btn.grid(row=0,column=3)
        
        
        
        
       
     #******************* Right Frame Attendance Report *****************************************************
     #******************* ###################################*****************************************************
     
        rightstm_frame=Frame(tab5,bd=6,bg="#5EA2CB",relief=RIDGE)
        rightstm_frame.place(x=720,y=0,width=770,height=580)
     
      ################# SEARCH SYSTEM Attendance Report ####################################################

        searchall_frame=LabelFrame(rightstm_frame,bd=2,bg="#5EA2CB",fg="white",relief=RIDGE,text="Search: Course, Department, Level",font=("pumpkin",12,"bold")) 
        searchall_frame.place(x=0,y=10,width=750,height=70)        

        classearchall=ttk.Combobox(searchall_frame,textvariable=self.var_classearchall,font=f,state="read only",width=15) 
        classearchall["values"]=("select","Level 1","Level 2","Level 3")
        classearchall.current(0)
        classearchall.grid(row=0,column=4,padx=10,sticky=W)
            
        classearchcours=ttk.Combobox(searchall_frame,textvariable=self.var_classearchcours,font=f,state="read only",width=15) 
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("select course_name from courses")
            row=my_cursor.fetchall()
            classearchcours["values"]=(row)
            classearchcours.current(0)
            classearchcours.grid(row=0,column=2,padx=10,sticky=W)
            
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
                
        classearchdep=ttk.Combobox(searchall_frame,textvariable=self.var_classearchdep,font=f,state="read only",width=15) 
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("SELECT depart_name FROM departments")
            row=my_cursor.fetchall()
            classearchdep["values"]=(row)
            classearchdep.current(0)
            classearchdep.grid(row=0,column=3,padx=10,sticky=W)
            
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
                
        classearchall_btn=Button(searchall_frame,text="Search",command=self.search_clas,width=15,font=f,bg="#1C4564",fg="white")
        classearchall_btn.grid(row=0,column=5,padx=10) 
        
    
    
     # ################# Table Treeview FOR CLASSES ##################################
        
        table_frame=Frame(rightstm_frame,bd=2,bg="white",relief=RIDGE) 
        table_frame.place(x=0,y=80,width=750,height=360) 
        
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
       
        self.clas_table=ttk.Treeview(table_frame,column=("lecname","cours","depart","startdate","enddate","leve","semest","acadmy"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.clas_table.xview)
        scroll_y.config(command=self.clas_table.yview)

        self.clas_table.heading("lecname",text="Lecturer name")
        self.clas_table.heading("cours",text="Course")                
        self.clas_table.heading("depart",text="Department")
        self.clas_table.heading("startdate",text="Start date")
        self.clas_table.heading("enddate",text="End date")
        self.clas_table.heading("leve",text="Levels")
        self.clas_table.heading("semest",text="Semester")
        self.clas_table.heading("acadmy",text="Academic year")
        
        self.clas_table["show"]="headings"

        self.clas_table.column("lecname",width=100)
        self.clas_table.column("cours",width=100)
        self.clas_table.column("depart",width=100)
        self.clas_table.column("startdate",width=100)
        self.clas_table.column("enddate",width=100)
        self.clas_table.column("leve",width=100)
        self.clas_table.column("semest",width=100)
        self.clas_table.column("acadmy",width=100)

        self.clas_table.pack(fill=BOTH,expand=1)  
        self.clas_table.bind("<ButtonRelease>",self.get_cursorclas)
        self.fetch_clas()      
  
   
   

    #   ***************** WIDGETS FOR TAB 6  ATTENDANCE ******************************************
    #   ***************************************************************************************
        
        time_frame=LabelFrame(tab6,bd=6,bg="#5EA2CB",relief=RIDGE,text="Attendance Report",fg="white",font=("times new roman",14,"bold"))
        time_frame.place(x=0,y=0,width=730,height=580)    
        

        Label(time_frame, text="Student ID:", bg='#5EA2CB', font=f).grid(row=0, column=0, sticky=W, pady=10)        
        Label(time_frame, text="Student name:", bg='#5EA2CB', font=f).grid(row=0, column=3, sticky=W, pady=10)               
        Label(time_frame, text="Course:", bg='#5EA2CB', font=f).grid(row=1, column=0, sticky=W, pady=10) 
        Label(time_frame, text="Department:", bg='#5EA2CB', font=f).grid(row=1, column=3, sticky=W, pady=10)               
        Label(time_frame, text="Date:", bg='#5EA2CB', font=f).grid(row=2, column=0, sticky=W, pady=10) 
        Label(time_frame, text="Status:", bg='#5EA2CB', font=f).grid(row=2, column=3, sticky=W, pady=10)               
                
        
        attsregno = Entry(time_frame, font=f,textvariable=self.var_attsregno)       
        attfname = Entry(time_frame, font=f,textvariable=self.var_attfname)
        attcoursname = Entry(time_frame, font=f,textvariable=self.var_attcoursname)
        attdepname = Entry(time_frame, font=f,textvariable=self.var_attdepname)
        attdate = Entry(time_frame, font=f,textvariable=self.var_attdate)
        attstatus = Entry(time_frame, font=f,textvariable=self.var_attstatus)
        
        
        attsregno.grid(row=0, column=1, pady=10, padx=20)        
        attfname.grid(row=0, column=4, pady=10, padx=20)
        attcoursname.grid(row=1, column=1, pady=10, padx=20)
        attdepname.grid(row=1, column=4, pady=10, padx=20)
        attdate.grid(row=2, column=1, pady=10, padx=20)
        attstatus.grid(row=2, column=4, pady=10, padx=20)
        
        
    #******************* Right Frame Attendance Report *****************************************************
     #******************* ###################################*****************************************************
     
        rightstm_frame=Frame(tab6,bd=6,bg="#5EA2CB",relief=RIDGE)
        rightstm_frame.place(x=720,y=0,width=770,height=580)
     
        

        #   Buttons frame for Attendance Report form #################################
        
        btn_frame=Frame(time_frame,bd=0,relief=RIDGE,bg="#5EA2CB")
        btn_frame.place(x=100,y=400,width=600,height=40)
     
        
        save_btn=Button(btn_frame,text="Import",command=self.importCsv,width=10,font=f,bg="#1C4564",fg="white")
        save_btn.grid(row=0,column=0)
        
        update_btn=Button(btn_frame,text="Update",command=self.update_t,width=12,font=f,bg="#1C4564",fg="white")
        update_btn.grid(row=0,column=1,padx=10)
        
        delete_btn=Button(btn_frame,text="Delete",command=self.delete_t,width=12,font=f,bg="#1C4564",fg="white")
        delete_btn.grid(row=0,column=3,)
        
        reset_btn=Button(btn_frame,text="Reset",command=self.reset_t,width=12,font=f,bg="#1C4564",fg="white")
        reset_btn.grid(row=0,column=4,padx=10)  
        
        #   Buttons frame for ATTENDANCE REPORT form #################################
        
        btn_frame=Frame(rightstm_frame,bd=0,relief=RIDGE,bg="#5EA2CB")
        btn_frame.place(x=100,y=450,width=600,height=40)
        
        delete_btn=Button(btn_frame,text="Print",command=self.exportCsv,width=12,font=f,bg="#1C4564",fg="white")
        delete_btn.grid(row=0,column=1,padx=10)   
        
      
        tab_parent.pack(expand=1, fill='both')
      
     ################# SEARCH SYSTEM Attendance Report ####################################################

        searching_frame=LabelFrame(rightstm_frame,bd=2,bg="#5EA2CB",fg="white",relief=RIDGE,text="Search: Course, Department, Date",font=("pumpkin",12,"bold")) 
        searching_frame.place(x=0,y=10,width=750,height=70)        


        searchatt=ttk.Combobox(searching_frame,textvariable=self.var_searchatt,font=f,state="read only",width=15) 
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("select date from attendances")
            row=my_cursor.fetchall()
            searchatt["values"]=(row)
            searchatt.current(0)
            searchatt.grid(row=0,column=4,padx=10,sticky=W)
            
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
        
            
        coursatt=ttk.Combobox(searching_frame,textvariable=self.var_coursatt,font=f,state="read only",width=15) 
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("select course_name from attendances")
            row=my_cursor.fetchall()
            coursatt["values"]=(row)
            coursatt.current(0)
            coursatt.grid(row=0,column=2,padx=10,sticky=W)
            
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
                
        depatt=ttk.Combobox(searching_frame,textvariable=self.var_depatt,font=f,state="read only",width=15) 
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("SELECT depart_name FROM attendances")
            row=my_cursor.fetchall()
            depatt["values"]=(row)
            depatt.current(0)
            depatt.grid(row=0,column=3,padx=10,sticky=W)
            
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
                
        attend_btn=Button(searching_frame,text="Search",command=self.search_t,width=15,font=f,bg="#1C4564",fg="white")
        attend_btn.grid(row=0,column=5,padx=10) 
        
       # ################# Table Treeview  TAB 6 ################################## 
        
        table_frame=Frame(rightstm_frame,bd=2,bg="white",relief=RIDGE) 
        table_frame.place(x=0,y=80,width=750,height=360) 
        
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
        
        self.attend_table=ttk.Treeview(table_frame,column=("student_id", "fname", "course_name", "depart_name", "date", "status"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.attend_table.xview)
        scroll_y.config(command=self.attend_table.yview)
        
        
        self.attend_table.heading("student_id",text="Student id")
        self.attend_table.heading("fname",text="Student name")                
        self.attend_table.heading("course_name",text="Course")
        self.attend_table.heading("depart_name",text="Department")
        self.attend_table.heading("date",text="Date")
        self.attend_table.heading("status",text="Status")
        
        
        self.attend_table["show"]="headings"

        self.attend_table.column("student_id",width=100)
        self.attend_table.column("fname",width=100)
        self.attend_table.column("course_name",width=100)
        self.attend_table.column("depart_name",width=100)
        self.attend_table.column("date",width=100)
        self.attend_table.column("status",width=100)
        

        self.attend_table.pack(fill=BOTH,expand=1)  
        
        self.attend_table.bind("<ButtonRelease>",self.get_cursort)
        self.fetch_t()  
        
        
        
      
  
  
  
  
  
    # ************************** Functions of TAB 1 *******************************
    # ****************************************************************************   
    # ****************** Function declaration for registration *************
    
    def register_user(self):
        if self.var_ufname.get()=="" or self.var_uemail.get()=="" or self.var_ulname.get()=="" or self.var_pass.get()=="" or self.var_confirmpass.get()=="" or self.var_username.get()=="":
            messagebox.showerror("Error","All field are required!")
        elif self.var_pass.get()!= self.var_confirmpass.get():
            messagebox.showerror("Error","Password and confirmation must match")
        else:     
            try:        
                conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                my_cursor=conn.cursor()
                query=("select * from users where email=%s")
                value=(self.var_uemail.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                if row !=None:
                    messagebox.showerror("Error","User already exist, please try another email",parent=self.root)
                else:
                    my_cursor.execute("insert into users (role,first_name,last_name,email,username,password,phone,gender) values(%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                                                                    self.var_role.get(),
                                                                                                                                                    self.var_ufname.get(),
                                                                                                                                                    self.var_ulname.get(),      
                                                                                                                                                    self.var_uemail.get(),
                                                                                                                                                    self.var_username.get(),
                                                                                                                                                    self.var_pass.get(),                                                                                                                                                    
                                                                                                                                                    self.var_uphone.get(),      
                                                                                                                                                    self.var_ugender.get()                
                                                                                                                                                ))
                conn.commit()
                self.fetch_user()
                conn.close()
                messagebox.showinfo("Success","User successful registered!",parent=self.root)
            except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root)       
            

         #******************Fetch Data from database********************
    def fetch_user(self):  
        conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
        my_cursor=conn.cursor()
        my_cursor.execute("select role,first_name,last_name,email,username,phone,gender from users") 
        data=my_cursor.fetchall()
        
        if len(data)!=0:
            self.user_table.delete(*self.user_table.get_children())
            for i in data:
                self.user_table.insert("",END,values=i)
            conn.commit()
        conn.close()
   
      # **************** Get cursor ****************
    def get_cursoruser(self,event=""):
        cursor_focus=self.user_table.focus()
        content=self.user_table.item(cursor_focus)
        data=content["values"]

        self.var_role.set(data[0]),
        self.var_ufname.set(data[1]),         
        self.var_ulname.set(data[2]),
        self.var_uemail.set(data[3]),
        self.var_username.set(data[4]),
        # self.var_pass.set(data[5]),              
        self.var_uphone.set(data[5]),       
        self.var_ugender.set(data[6])
        

       # ****************Update Function **********************************************************************
    
    def update_user(self):
      if self.var_ufname.get()=="" or self.var_uemail.get()=="" or self.var_ulname.get()=="" or self.var_username.get()=="": 
        messagebox.showerror("Error","Please fill all required fields",parent=self.root)
      else:
          try:
              Update=messagebox.askyesno("Update","Do you want to update this user details?",parent=self.root)
              if Update>0:
                 conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                 my_cursor=conn.cursor()
                 my_cursor.execute("UPDATE users SET role=%s,last_name=%s,email=%s,username=%s,phone=%s,gender=%s WHERE first_name=%s",(
                                                                                                        self.var_role.get(),
                                                                                                        self.var_ulname.get(),                                                                                                                                                
                                                                                                        self.var_uemail.get(),
                                                                                                        self.var_username.get(),                                                                                                                                                                                                                                                        
                                                                                                        self.var_uphone.get(),      
                                                                                                        self.var_ugender.get(),
                                                                                                        self.var_ufname.get()                                                                                                       
                                                                                                            )) 
              else:
                  if not Update:
                      return
              messagebox.showinfo("Success","User details successfully updated!",parent=self.root)
              conn.commit()
              self.fetch_user()
              conn.close()
              
          except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
          # ****************Delete Function ************************************************* 
    def delete_user(self):
        if self.var_uemail.get()=="" and self.var_username()=="":
           messagebox.showerror("Error","User_email and Username is required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("User delete option","Do you want to delete this User?",parent=self.root)
                if delete>0:
                   conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                   my_cursor=conn.cursor()
                   sql="delete from users where user_id=%s"
                   val=(self.var_uid.get(),)                 
                   my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_data()
                conn.close()
                messagebox.showinfo("Delete","User details Successfully deleted",parent=self.root)
            except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
         
    # ********************** Search user ********************

    def search_user(self):        
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()    
            sql="select role,first_name,last_name,email,username,phone,gender from users where first_name=%s"       
            val=(self.var_searchuser.get(),)
            my_cursor.execute(sql,val)
            
            data=my_cursor.fetchone()
            
            self.var_role.set(data[0]),         
            self.var_ufname.set(data[1]),                 
            self.var_ulname.set(data[2]),
            self.var_uemail.set(data[3]),
            self.var_username.set(data[4]),
            # self.var_pass.set(data[4]),                   
            self.var_uphone.set(data[5]),       
            self.var_ugender.set(data[6]) 
            
            
            conn.commit()
            conn.close()     
            messagebox.showinfo("Data entered info","User successful found")       
            
        except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
            
            
            
        # ****************Reset Function ***************  
    def reset_user(self):
        self.var_uid.set(""),
        self.var_role.set("Lecturer"),
        self.var_ufname.set(""),
        self.var_ulname.set(""),      
        self.var_uemail.set(""),
        self.var_username.set(""),
        self.var_pass.set(""),  
        self.var_confirmpass.set(""),      
        self.var_uphone.set(""),      
        self.var_ugender.set("Male")
 
 
 
# ******************* Functions of TAB 2 ************************************************************************************
# ***************************************************************************************************************************   
    #*****************Function Decralation***********************************************************************************
    def add_stud(self):
      if self.var_stdLname.get()=="" or self.var_stdFname.get()=="" or self.var_ID.get()=="": 
        messagebox.showerror("Error","Please fill all required fields",parent=self.root)
      else:       
          try:        
              conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
              my_cursor=conn.cursor()
              now=datetime.now()
              year=now.strftime("%Y")
              my_cursor.execute("insert into students(student_id,fname,lname,depart_name,levels,academic_year,gender,email,phone,address,photo_status) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",(                                                                                                                                                               
                                                                                self.var_ID.get(),
                                                                                self.var_stdFname.get(),
                                                                                self.var_stdLname.get(),
                                                                                self.var_stdDepart.get(),                                                                                                              
                                                                                self.var_stdClass.get(),
                                                                                year,                                                                                
                                                                                self.var_stdGender.get(),                                                                                
                                                                                self.var_stdEmail.get(),
                                                                                self.var_stdPhone.get(),
                                                                                self.var_stdAddress.get(),                                                                                                              
                                                                                self.var_radio1.get()                
                                                                                                ))
              conn.commit()
              self.fetch_stud()
              conn.close()
              messagebox.showinfo("Success","Student details has been added sucessfully",parent=self.root)
          except Exception as ex:
            messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root)
            
         #******************Fetch Data from database********************
    def fetch_stud(self):  
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()
            my_cursor.execute("SELECT students.student_id,students.fname,students.lname,departments.depart_name,students.levels,students.academic_year,students.gender,students.email,students.phone,students.address,students.photo_status FROM students INNER JOIN departments ON departments.depart_name = students.depart_name") 
            data=my_cursor.fetchall()
            
            if len(data)!=0:
                self.student_table.delete(*self.student_table.get_children())
                for i in data:
                    self.student_table.insert("",END,values=i)
                conn.commit()
            conn.close()
        except Exception as ex:
            # messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root)
            print(ex)
            pass    
   
      # **************** Get cursor ****************
    def get_cursorstud(self,event=""):
        cursor_focus=self.student_table.focus()
        content=self.student_table.item(cursor_focus)
        data=content["values"]
        
        self.var_ID.set(data[0]),
        self.var_stdFname.set(data[1]),
        self.var_stdLname.set(data[2]),
        self.var_stdDepart.set(data[3]),      
        self.var_stdClass.set(data[4]),
        self.var_stdYear.set(data[5]),        
        self.var_stdGender.set(data[6]),        
        self.var_stdEmail.set(data[7]),
        self.var_stdPhone.set(data[8]),
        self.var_stdAddress.set(data[9]),        
        self.var_radio1.set(data[10]) 
    
       # ****************Update Function ***************
    
    def update_stud(self):
      if self.var_stdFname.get()=="" or self.var_ID.get()=="" or self.var_stdLname.get()=="": 
        messagebox.showerror("Error","Please fill all required fields",parent=self.root)
      else:
          try:
              Update=messagebox.askyesno("Update","Do you want to update this student details?",parent=self.root)
              if Update>0:
                 conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                 my_cursor=conn.cursor()
                 my_cursor.execute("update students set fname=%s,lname=%s,depart_name=%s,levels=%s,academic_year=%s,gender=%s,email=%s,phone=%s,address=%s,photo_status=%s where student_id=%s",(
                                                                                                                                                                    self.var_stdFname.get(),
                                                                                                                                                                    self.var_stdLname.get(),
                                                                                                                                                                    self.var_stdDepart.get(),                                                                                                                                                                   
                                                                                                                                                                    self.var_stdClass.get(), 
                                                                                                                                                                    self.var_stdYear.get(),                                                                                                                                                                                                                                                                                                                                       
                                                                                                                                                                    self.var_stdGender.get(),                                                                                                                                                                    
                                                                                                                                                                    self.var_stdEmail.get(),
                                                                                                                                                                    self.var_stdPhone.get(),
                                                                                                                                                                    self.var_stdAddress.get(),                                                                                                                                                                    
                                                                                                                                                                    self.var_radio1.get(),
                                                                                                                                                                    self.var_ID.get()               
                                                                                                                                                                                    )) 
              else:
                  if not Update:
                      return
              messagebox.showinfo("Success","Student details successfully updated!",parent=self.root)
              conn.commit()
              self.fetch_stud()
              conn.close()
              
          except Exception as ex:
            messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
          # ****************Delete Function *************** 
    def delete_stud(self):
        if self.var_ID.get()=="" and self.var_stdFname.get()=="":
           messagebox.showerror("Error","Student_ID and First name is required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Student delete option","Do you want to delete this student?",parent=self.root)
                if delete>0:
                   conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                   my_cursor=conn.cursor()
                   sql="delete from students where student_id=%s"
                   val=(self.var_ID.get(),)                 
                   my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_stud()
                conn.close()
                messagebox.showinfo("Delete","student details Successfully deleted",parent=self.root)
            except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
    #**************************************** Search user ********************

    def search_stud(self):        
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()    
            sql="SELECT student_id,fname,lname,depart_name,levels,academic_year,gender,email,phone,address,photo_status FROM students WHERE student_id=%s"       
            val=(self.var_searchstud.get(),)
            my_cursor.execute(sql,val)
            
            data=my_cursor.fetchone()
                      
            self.var_ID.set(data[0]),
            self.var_stdFname.set(data[1]),
            self.var_stdLname.set(data[2]),
            self.var_stdDepart.set(data[3]),      
            self.var_stdClass.set(data[4]),
            self.var_stdYear.set(data[5]),        
            self.var_stdGender.set(data[6]),        
            self.var_stdEmail.set(data[7]),
            self.var_stdPhone.set(data[8]),
            self.var_stdAddress.set(data[9]),        
            self.var_radio1.set(data[10]) 
            
            
            conn.commit()
            conn.close()     
            messagebox.showinfo("Data entered info","Student found")       
            
        except Exception as ex:
            #   messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
            #   print(ex)
              pass
              messagebox.showwarning("Data entered info","Student not registered, please check student id") 
               
              
          
        # ****************Reset Function ***************  
    def reset_stud(self):
        self.var_ID.set(""),
        self.var_stdFname.set(""),
        self.var_stdLname.set(""),
        self.var_stdDepart.set("Select Department"),      
        self.var_stdClass.set("Select level"),
        self.var_stdYear.set("Current"),
        self.var_stdGender.set("Male"),
        self.var_stdEmail.set(""),
        self.var_stdPhone.set(""),
        self.var_stdAddress.set(""),        
        self.var_radio1.set("")        
                 
     #*********************** Take sample photo or Generate set**********
    def generate_datasetstud(self):
        if self.var_ID.get()=="" or self.var_stdFname.get()=="" or self.var_stdLname.get()=="": 
           messagebox.showerror("Error","Please fill all required fields",parent=self.root)
        else:       
            try:        
              conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
              my_cursor=conn.cursor() 
              my_cursor.execute("SELECT students.student_id, students.fname, students.lname, students.levels, departments.depart_name,students.academic_year,students.gender,students.email,students.phone,students.address,students.photo_status FROM students INNER JOIN departments ON departments.depart_name=students.depart_name") 
              myresult=my_cursor.fetchall()
              sno=0
              for x in myresult:                  
                  sno+=1
              my_cursor.execute("update students set student_id=%s,fname=%s,lname=%s,depart_name=%s,levels=%s,academic_year=%s,gender=%s,email=%s,phone=%s,address=%s,photo_status=%s where student_id=%s",(
                                                                                                                                                                    self.var_stdFname.get(),
                                                                                                                                                                    self.var_stdLname.get(),
                                                                                                                                                                    self.var_stdDepart.get(),                                                                                                                                                                    
                                                                                                                                                                    self.var_stdClass.get(), 
                                                                                                                                                                    self.var_stdYear.get(),                                                                                                                                                                                                                                                                                                                                      
                                                                                                                                                                    self.var_stdGender.get(),                                                                                                                                                                    
                                                                                                                                                                    self.var_stdEmail.get(),
                                                                                                                                                                    self.var_stdPhone.get(),
                                                                                                                                                                    self.var_stdAddress.get(),                                                                                                                                                                    
                                                                                                                                                                    self.var_radio1.get(),                                                                                                                                                                    
                                                                                                                                                                    self.var_ID.get(), 
                                                                                                                                                                    self.var_sno.get()==sno+1  
                                                                                                                                                                            ))              
              conn.commit()
              self.fetch_stud()
              self.reset_stud()
              conn.close()  
              
              
              # ***************Load predifined data on frontalface from opencv*****************
              
              face_classifier=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")              
              def face_cropped(img):
                  gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
                  faces=face_classifier.detectMultiScale(gray,1.3,5)
                      #scaling factor=1.3
                      #Minimum Neigbor=5
                  
                  for (x,y,w,h) in faces:
                      face_cropped=img[y:y+h,x:x+w]
                      return face_cropped  
                                           
              cap=cv2.VideoCapture(0)
              img_id=0
              while True:
                  ret,my_frame=cap.read()
                  if face_cropped(my_frame) is not None:
                     img_id+=1
                     face=cv2.resize(face_cropped(my_frame),(450,450))
                     face=cv2.cvtColor(face,cv2.COLOR_BGR2GRAY)
                     file_name_path="data/user."+str(sno)+"."+str(img_id)+".jpg"
                     cv2.imwrite(file_name_path,face)
                     cv2.putText(face,str(img_id),(50,50),cv2.FONT_HERSHEY_COMPLEX,2,(0,255,0),2)
                     cv2.imshow("Cropped Face",face)
                
                  if cv2.waitKey(1)==13 or int(img_id)==50:
                      break
              cap.release()
              cv2.destroyAllWindows()
              messagebox.showinfo("Result","Generating dataset completed")    
  
            except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
    def open_img(self):
        os.startfile("data") 
        
    def train_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Train(self.new_window)     
            
              
    # ************************** Functions of TAB 3 DEPARTMENT *******************************
    # ****************************************************************************            
     # ****************** Function declaration for registration *************
    def register_depart(self):
        if self.var_departid.get()=="" or self.var_departname.get()=="":
            messagebox.showerror("Error","All field are required!")
        else:
              
            try:        
                conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                my_cursor=conn.cursor()
                query=("select * from departments where depart_id=%s")
                value=(self.var_departid.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                if row !=None:
                    messagebox.showerror("Error","Department already exist, please try another department_id",parent=self.root)
                else:
                    my_cursor.execute("insert into departments (depart_id,depart_name,faculty) values(%s,%s,%s)",(
                                                                                                    self.var_departid.get(),
                                                                                                    self.var_departname.get(),                 
                                                                                                    self.var_faculty.get()                 
                                                                                                ))
                conn.commit()
                self.fetch_depart()
                conn.close()
                messagebox.showinfo("Success","Department successful registered!",parent=self.root)
            except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root)       
            

         #******************Fetch Data from database********************
    def fetch_depart(self):  
        conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from departments") 
        data=my_cursor.fetchall()
        
        if len(data)!=0:
            self.depart_table.delete(*self.depart_table.get_children())
            for i in data:
                self.depart_table.insert("",END,values=i)
            conn.commit()
        conn.close()
   
      # **************** Get cursor ****************
    def get_cursordepart(self,event=""):
        cursor_focus=self.depart_table.focus()
        content=self.depart_table.item(cursor_focus)
        data=content["values"]

        self.var_departid.set(data[0]),         
        self.var_departname.set(data[1]),
        self.var_faculty.set(data[2])
        
        

       # ****************Update Function ***************
    
    def update_depart(self):
      if self.var_departid.get()=="" or self.var_departname.get()=="": 
        messagebox.showerror("Error","Please fill all required fields",parent=self.root)
      else:
          try:
              Update=messagebox.askyesno("Update Department","Do you want to update this department details?",parent=self.root)
              if Update>0:
                 conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                 my_cursor=conn.cursor()
                 my_cursor.execute("update departments set depart_name=%s,faculty=%s where depart_id=%s",(
                                                                                            self.var_departname.get(),                                                                                                                                            
                                                                                            self.var_faculty.get(),                                                                                                                                            
                                                                                            self.var_departid.get()                                                                                                                                                                     
                                                                                                )) 
              else:
                  if not Update:
                      return
              messagebox.showinfo("Success","Department details successfully updated!",parent=self.root)
              conn.commit()
              self.fetch_depart()
              conn.close()
              
          except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
     # ****************Delete Function *************** ********************
     
    def delete_depart(self):
        if self.var_departid.get()=="" and self.var_departname()=="":
           messagebox.showerror("Error","Departid and Departname is required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Department delete option","Do you want to delete this Department?",parent=self.root)
                if delete>0:
                   conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                   my_cursor=conn.cursor()
                   sql="delete from departments where depart_id=%s"
                   val=(self.var_departid.get(),)                 
                   my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_depart()
                conn.close()
                messagebox.showinfo("Delete","Department details Successfully deleted",parent=self.root)
            except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
      
    # ********************** Search items ********************
    def search_depart(self):        
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()    
            sql="select * from departments where depart_name=%s"       
            val=(self.var_searchdepart.get(),)
            my_cursor.execute(sql,val)
            
            data=my_cursor.fetchone()
                      
            self.var_departid.set(data[0]),         
            self.var_departname.set(data[1]),
            self.var_faculty.set(data[2])

            conn.commit()
            conn.close()     
            messagebox.showinfo("Data entered info","Department found")       
            
        except Exception as ex:
            #   messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
             pass
             messagebox.showwarning("Data entered info","Department not found, please verify department name") 
  
        # ****************Reset Function ***************  
    def reset_depart(self):
        self.var_departid.set(""),
        self.var_departname.set("")
        self.var_faculty.set("")
                            
                             
    
    # ************************** Functions of TAB 4 COURSE *******************************
    # ****************************************************************************            
     # ****************** Function declaration for registration *************
    def register_course(self):
        if self.var_courseid.get()=="" or self.var_coursename.get()=="":
            messagebox.showerror("Error","All field are required!")
        else:
              
            try:        
                conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                my_cursor=conn.cursor()
                query=("select * from courses where course_id=%s")
                value=(self.var_courseid.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                if row !=None:
                    messagebox.showerror("Error","course already exist, please try another course_id",parent=self.root)
                else:
                    my_cursor.execute("insert into courses (course_id,course_name,credits,hours) values(%s,%s,%s,%s)",(
                                                                                                    self.var_courseid.get(),
                                                                                                    self.var_coursename.get(),
                                                                                                    self.var_credit.get(),                  
                                                                                                    self.var_hours.get()                  
                                                                                                ))
                conn.commit()
                self.fetch_course()
                conn.close()
                messagebox.showinfo("Success","course successful registered!",parent=self.root)
            except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root)       
            

         #******************Fetch Data from database********************
    def fetch_course(self):  
        conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
        my_cursor=conn.cursor()
        my_cursor.execute("select * from courses") 
        data=my_cursor.fetchall()
        
        if len(data)!=0:
            self.course_table.delete(*self.course_table.get_children())
            for i in data:
                self.course_table.insert("",END,values=i)
            conn.commit()
        conn.close()
   
      # **************** Get cursor ****************
    def get_cursorcourse(self,event=""):
        cursor_focus=self.course_table.focus()
        content=self.course_table.item(cursor_focus)
        data=content["values"]

        self.var_courseid.set(data[0]),         
        self.var_coursename.set(data[1]),
        self.var_credit.set(data[2]),
        self.var_hours.set(data[3])

       # ****************Update Function ***************
    
    def update_course(self):
      if self.var_courseid.get()=="" or self.var_coursename.get()=="": 
        messagebox.showerror("Error","Please fill all required fields",parent=self.root)
      else:
          try:
              Update=messagebox.askyesno("Update","Do you want to update this course details?",parent=self.root)
              if Update>0:
                 conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                 my_cursor=conn.cursor()
                 my_cursor.execute("update courses set course_name=%s,credits=%s,hours=%s where course_id=%s",(
                                                                                            self.var_coursename.get(),                                                                                                                                            
                                                                                            self.var_credit.get(),
                                                                                            self.var_hours.get(),
                                                                                            self.var_courseid.get()                                                                                                                                                    
                                                                                                )) 
              else:
                  if not Update:
                      return
              messagebox.showinfo("Success","Course details successfully updated!",parent=self.root)
              conn.commit()
              self.fetch_course()
              conn.close()
              
          except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
     # ****************Delete Function *************** ********************
     
    def delete_course(self):
        if self.var_courseid.get()=="" and self.var_coursename()=="":
           messagebox.showerror("Error","courseid and coursename is required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("course delete option","Do you want to delete this Course?",parent=self.root)
                if delete>0:
                   conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                   my_cursor=conn.cursor()
                   sql="delete from courses where course_id=%s"
                   val=(self.var_courseid.get(),)                 
                   my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_course()
                conn.close()
                messagebox.showinfo("Delete","Course details Successfully deleted",parent=self.root)
            except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
     
      
    # ********************** Search items *******************************************************

    def search_course(self):        
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()    
            sql="select * from courses where course_name=%s"       
            val=(self.var_searchcourse.get(),)
            my_cursor.execute(sql,val)
            
            data=my_cursor.fetchone()
                      
            self.var_courseid.set(data[0]),         
            self.var_coursename.set(data[1]),
            self.var_credit.set(data[2]),
            self.var_hours.set(data[3])

            conn.commit()
            conn.close()     
            messagebox.showinfo("Data entered info","Course found")       
            
        except Exception as ex:
            #   messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              pass
              messagebox.showwarning("Data entered info","Course not found,please check if the course is registered")  
  
        # ****************Reset Function ***************  
    def reset_course(self):
        self.var_courseid.set(""),
        self.var_coursename.set(""),
        self.var_credit.set(""),
        self.var_hours.set("")
        
        
      
    # ************************** Functions of TAB 5 CLASSES *************************************
    # *******************************************************************************************            
    #  ****************** Function declaration for registration *********************************
    
    def register_clas(self):
        if self.var_claslecname.get()=="" or self.var_clascours.get()=="":
            messagebox.showerror("Error","All field are required!")
        else:    
            try:        
                conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                my_cursor=conn.cursor()
                query=("select * from classes where class_id=%s")
                value=(self.var_clasclassid.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                now=datetime.now()
                clasyear=now.strftime("%Y")
                if row !=None:
                    messagebox.showerror("Error","same information already exist",parent=self.root)
                else:
                    my_cursor.execute("insert into classes (lecturer_name,course_name,depart_name,start_date,end_date,level,semester,academic_year) values(%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                    self.var_claslecname.get(),                                                                                                                     
                                                                                                    self.var_clascours.get(),
                                                                                                    self.var_clasdeptname.get(),                 
                                                                                                    self.var_classtartdate.get(),                 
                                                                                                    self.var_clasenddate.get(),
                                                                                                    self.var_clasleve.get(),                 
                                                                                                    self.var_classemest.get(),                 
                                                                                                    clasyear                 
                                                                                                ))
                conn.commit()
                self.fetch_clas()
                conn.close()
                messagebox.showinfo("Success","Information successful recorded!",parent=self.root)
            except Exception as ex:
                print(str(ex))
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
                      
            
   # ****************Update Function *************************************************************************************************
    
    def update_clas(self):
      if self.var_claslecname.get()=="" or self.var_clascours.get()=="": 
        messagebox.showerror("Error","Please fill all required fields",parent=self.root)
      else:
          try:
              Update=messagebox.askyesno("Update","Do you want to update this class details?",parent=self.root)
              if Update>0:
                conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                my_cursor=conn.cursor()
                my_cursor.execute("UPDATE classes SET lecturer_name=%s,start_date=%s,end_date=%s,level=%s,semester=%s,academic_year=%s WHERE course_name=%s && depart_name=%s ",(
                                                                                                                                    self.var_claslecname.get(),                                                                                                                     
                                                                                                                                    self.var_classtartdate.get(),                 
                                                                                                                                    self.var_clasenddate.get(),
                                                                                                                                    self.var_clasleve.get(),                 
                                                                                                                                    self.var_classemest.get(),                 
                                                                                                                                    self.var_clasyear.get(),  
                                                                                                                                    self.var_clascours.get(),
                                                                                                                                    self.var_clasdeptname.get()                 
                                                                                                                                    # self.var_clasclassid.get()                                                                                                                                                                                        
                                                                                                                                            )) 
              else:
                  if not Update:
                      return
              messagebox.showinfo("Success","Class details successfully updated!",parent=self.root)
              conn.commit()
              self.fetch_clas()
              conn.close()              
          except Exception as ex:
            messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
    #******************Fetch Data from database*****************************************************************
    def fetch_clas(self):  
        conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
        my_cursor=conn.cursor()
        my_cursor.execute("SELECT lecturer_name,course_name,depart_name,start_date,end_date,Level,semester,academic_year FROM classes") 
        data=my_cursor.fetchall()
        
        if len(data)!=0:
            self.clas_table.delete(*self.clas_table.get_children())
            for i in data:
                self.clas_table.insert("",END,values=i)
            conn.commit()
        conn.close()
   
      # **************** Get cursor ****************
    def get_cursorclas(self,event=""):
        cursor_focus=self.clas_table.focus()
        content=self.clas_table.item(cursor_focus)
        data=content["values"]

        self.var_claslecname.set(data[0]),         
        self.var_clascours.set(data[1]),
        self.var_clasdeptname.set(data[2]),
        self.var_classtartdate.set(data[3]),
        self.var_clasenddate.set(data[4]),
        self.var_clasleve.set(data[5]),
        self.var_classemest.set(data[6]),
        self.var_clasyear.set(data[7])
        
        
     # ****************Delete Function *************** ********************
     
    def delete_clas(self):
        if self.var_claslecname.get()=="" and self.var_clascours()=="":
           messagebox.showerror("Error","Lecturer name and Course is required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("User delete option","Do you want to delete this Module?",parent=self.root)
                if delete>0:
                   conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                   my_cursor=conn.cursor()
                   sql="delete from classes where lecturer_name=%s"
                   val=(self.var_claslecname.get(),)                 
                   my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_clas()
                conn.close()
                messagebox.showinfo("Delete","module details Successfully deleted",parent=self.root)
            except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
      
   #**************************************** Search CLASSES ******************************************************

    def search_clas(self):        
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()    
            sql="SELECT lecturer_name,course_name,depart_name,start_date,end_date,level,semester,academic_year FROM classes WHERE course_name=%s && depart_name=%s && level=%s "       
            val=(self.var_classearchstm.get(),)
            my_cursor.execute(sql,val)
            
            data=my_cursor.fetchone()
                      
            self.var_claslecname.set(data[0]),         
            self.var_clascours.set(data[1]),
            self.var_clasdeptname.set(data[2]),
            self.var_classtartdate.set(data[3]),
            self.var_clasenddate.set(data[4]),
            self.var_clasleve.set(data[5]),
            self.var_classemest.set(data[6]),
            self.var_clasyear.set(data[7]) 
            
            
            conn.commit()
            conn.close()     
            messagebox.showinfo("Data entered info","Record found")       
            
        except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
              
    # ****************Reset Function **************************************************************  
    
    def reset_clas(self):
        self.var_claslecname.set(""),
        self.var_clascours.set(""),      
        self.var_clasdeptname.set(""),    
        self.var_classtartdate.set(""),      
        self.var_clasenddate.set(""),  
        self.var_clasleve.set(""),      
        self.var_classemest.set(""),      
        self.var_clasyear.set("")     
        
        
   
    #  ************************** Functions of TAB 6 ATTENDANCES *******************************
    # ****************************************************************************            
    #  ****************** Function declaration for registration *************
    def register_t(self):
        if self.var_attsregno.get()=="" or self.var_attfname.get()=="":
            messagebox.showerror("Error","All field are required!")
        else: 
            try:        
                conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                my_cursor=conn.cursor()
                query=("SELECT student_id,fname,course_name,depart_name,date,status FROM attendances where attendance_id=%s")
                value=(self.var_attendid.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                if row !=None:
                    messagebox.showerror("Error","Attendance already taken, please try another datime",parent=self.root)
                else:
                    my_cursor.execute("insert into attendances (student_id,fname,course_name,depart_name,date,status) values(%s,%s,%s,%s,%s,%s)",(
                                                                                                self.var_attsregno.get(),
                                                                                                self.var_attfname.get(),
                                                                                                self.var_attcoursname.get(),
                                                                                                self.var_attdepname.get(),
                                                                                                self.var_attdate.get(),                                     
                                                                                                self.var_attstatus.get()               
                                                                                                ))
                conn.commit()
                self.fetch_t()
                conn.close()
                messagebox.showinfo("Success","Attendance successful registered!",parent=self.root)
            except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root)       
            

         #******************Fetch Data from database********************
    def fetch_t(self):  
        conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
        my_cursor=conn.cursor()
        my_cursor.execute("SELECT student_id,fname,course_name,depart_name,date,status FROM attendances") 
        data=my_cursor.fetchall()
        
        if len(data)!=0:
            self.attend_table.delete(*self.attend_table.get_children())
            for i in data:
                self.attend_table.insert("",END,values=i)
            conn.commit()
        conn.close()
   
      # **************** Get cursor ****************
    def get_cursort(self,event=""):
        cursor_focus=self.attend_table.focus()
        content=self.attend_table.item(cursor_focus)
        data=content["values"]

        self.var_attsregno.set(data[0]),
        self.var_attfname.set(data[1]),
        self.var_attcoursname.set(data[2]),
        self.var_attdepname.set(data[3]),
        self.var_attdate.set(data[4]),                                     
        self.var_attstatus.set(data[5]) 
        

       # ****************Update Function ***************
    
    def update_t(self):
      if self.var_attsregno.get()=="" or self.var_attfname.get()=="" : 
        messagebox.showerror("Error","Please fill all required fields",parent=self.root)
      else:
          try:
              Update=messagebox.askyesno("Update","Do you want to update this attendance?",parent=self.root)
              if Update>0:
                 conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                 my_cursor=conn.cursor()
                 my_cursor.execute("update attendances set `student_id`=%s, `fname`=%s, `course_name`=%s, `depart_name`=%s, `date`=%s, `status`=%s where attendance_id=%s",(
                                                                                                    self.var_attsregno.get(),
                                                                                                    self.var_attfname.get(),
                                                                                                    self.var_attcoursname.get(),
                                                                                                    self.var_attdepname.get(),
                                                                                                    self.var_attdate.get(),                                     
                                                                                                    self.var_attstatus.get(),
                                                                                                    self.var_attendid.get()
                                                                                                                                                                     
                                                                                                )) 
              else:
                  if not Update:
                      return
              messagebox.showinfo("Success","Attendance successfully updated!",parent=self.root)
              conn.commit()
              self.fetch_t()
              conn.close()
              
          except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
     # ****************Delete Function *************** ********************
     
    def delete_t(self):
        if self.var_attsregno.get()=="" and self.var_attfname()=="":
           messagebox.showerror("Error","Student Regno and module are required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("Attendance delete option","Do you want to delete this attendance?",parent=self.root)
                if delete>0:
                   conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                   my_cursor=conn.cursor()
                   sql="delete from attendances where attendance_id=%s"
                   val=(self.var_attendid.get(),)                 
                   my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_t()
                conn.close()
                messagebox.showinfo("Delete","Attendance Successfully deleted",parent=self.root)
            except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
      
    # ********************** Search items ******************************************************

    def search_t(self):        
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()    
            sql="SELECT `student_id`, `fname`, `course_name`, `depart_name`, `date`, `status` FROM `attendances` where attendance_id=%s"       
            val=(self.var_searcht.get(),)
            my_cursor.execute(sql,val)
            
            data=my_cursor.fetchone()
                      
            self.var_attsregno.set(data[0]),
            self.var_attfname.set(data[1]),
            self.var_attcoursname.set(data[2]),
            self.var_attdepname.set(data[3]),
            self.var_attdate.set(data[4]),                                     
            self.var_attstatus.set(data[5])

            conn.commit()
            conn.close()     
            messagebox.showinfo("Data entered info","Record found")       
            
        except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
           #****************** Fetch data ****************************
    
    def fetchData(self,rows):
        self.attend_table.delete(*self.attend_table.get_children())
        for i in rows:
            self.attend_table.insert("",END,values=i)   
  
    #****************Import CSV file *****************************************************
    
    def importCsv(self):
        global mydata
        mydata.clear()
        fln=filedialog.askopenfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV file","*.csv"),("AllFile","*.*")),parent=self.root)
        with open(fln) as myfile:
            csvread=csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
                self.fetchData(mydata)
        
    # ************* Export CSV file *********************************************************
    
    def exportCsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No Data","No data found to Export",parent=self.root)
                return false
            fln=filedialog.asksaveasfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV file","*csv"),("Allfile","*.*")),parent=self.root)
            with open(fln,mode="w",newline="") as myfile:
                exp_write=csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your data exported to"+os.path.basename(fln)+"successfully")
        except Exception as ex:
            messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root)
            
            
            
        
         # ****************Reset Function ************************************************* 
    def reset_t(self):
       
        self.var_attsregno.set(""),
        self.var_attfname.set(""),
        self.var_attcoursname.set(""),
        self.var_attdepname.set(""),
        self.var_attdate.set(""),                                     
        self.var_attstatus.set("")
          
    
    
       
          
    def logout(self):
            # return os.system("shutdown -l")
            # self.root.destroyAllWindows()
        root.destroy()
        root.quit()         
              
               
          
          
          
        
    
    
          
        
        
        
        
        
        
        
        
        
        
        
       

if __name__ == "__main__":
    root=Tk()
    obj=Dashboard(root)
    root.mainloop()