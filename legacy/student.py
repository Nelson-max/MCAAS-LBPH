from ast import For, If, Try
from faulthandler import disable
from tkinter import*
from tkinter import ttk
from tkinter import font
from tkinter import messagebox
from turtle import update
from typing_extensions import Self
from PIL import Image, ImageTk
import cv2
from matplotlib import image
from matplotlib.pyplot import close, gray, text, title
from tkinter import messagebox
import mysql.connector
from numpy import delete
 
 




class Students():
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("A Multi-Camera Automated Attendance System Using LBPH-Based Face Recognition")
        self.root.iconbitmap(default='student_images/logo.ico')
        
        
        
         # ************************* Variable declaration users ***************
        f = ('Times', 14)
        var = StringVar()
        var.set('male')
        
        
        #************Variables 7 CLASSES *****************    
          
        self.var_lecname=StringVar()      
        self.var_acadmy=StringVar()      
        self.var_cours=StringVar()        
        self.var_startdate=StringVar()        
        self.var_enddate=StringVar()
        self.var_deptname=StringVar()
        self.var_leve=StringVar()        
        self.var_semest=StringVar()
        self.var_searchstm=StringVar()
        self.var_searchall=StringVar()
        self.var_searchdep=StringVar()
        self.var_searchcours=StringVar()
        
        #*************************************************  
        
        # firt image
        img=Image.open(r"student_images\artificial4.png")
        img=img.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg=ImageTk.PhotoImage(img)
        
        f_lbl=Label(self.root,image=self.photoimg)
        f_lbl.place(x=0,y=0,width=500,height=130)
        
        # second image
        
        img1=Image.open(r"student_images\three.png")
        img1=img1.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg1=ImageTk.PhotoImage(img1)
        
        f_lbl=Label(self.root,image=self.photoimg1)
        f_lbl.place(x=500,y=0,width=500,height=130)
        
        # third image
        
        img2=Image.open(r"student_images\artificial3.png")
        img2=img2.resize((500,130),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        
        f_lbl=Label(self.root,image=self.photoimg2)
        f_lbl.place(x=1000,y=0,width=550,height=130)
        
        # background image
        
        img3=Image.open(r"student_images\bg.jpg")
        img3=img3.resize((1530,710),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)
        
        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=130,width=1530,height=710)
        
        title_lbl=Label(bg_img,text="STUDENT MANAGEMENT SYSTEM",font=("pumpkin",20,"bold"),bg="#1C4564",fg="white")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        main_frame=Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=20,y=50,width=1490,height=600)
         
        # Left label frame
        
        # Left_frame=LabelFrame(main_frame,bd=6,bg="white",relief=RIDGE,text="Student registered in class",font=("pumpkin",12,"bold"))
        # Left_frame.place(x=10,y=10,width=1440,height=580)
        
      
        
        
        
        
        
    #     ***********=== WIDGETS FOR TAB 9 REPORT **************************************************
    #   ***************************************************************************************
    #   ***************************************************************************************
    
        std_frame=LabelFrame(main_frame,bd=6,bg="#5EA2CB",relief=RIDGE,text="Scheduled Class",fg="white",font=("times new roman",14,"bold"))
        std_frame.place(x=0,y=0,width=730,height=580) 
        
        stm_frame=Frame(std_frame,bd=0,bg="#5EA2CB",relief=RIDGE)
        stm_frame.place(x=0,y=140,width=730,height=400)
     
        Label(stm_frame, text="Lecturer name:", bg='#5EA2CB', font=f).grid(row=0, column=0, sticky=W, pady=10)        
        Label(stm_frame, text="Course name:", bg='#5EA2CB', font=f).grid(row=0, column=3, sticky=W, pady=10)        
        Label(stm_frame, text="Start date:", bg='#5EA2CB', font=f).grid(row=1, column=0, sticky=W, pady=10)        
        Label(stm_frame, text="End date:", bg='#5EA2CB', font=f).grid(row=1, column=3, sticky=W, pady=10)
        Label(stm_frame, text="Department:", bg='#5EA2CB', font=f).grid(row=2, column=0, sticky=W, pady=10)
        Label(stm_frame, text="Level:", bg='#5EA2CB', font=f).grid(row=2, column=3, sticky=W, pady=10)
        Label(stm_frame, text="Semester:", bg='#5EA2CB', font=f).grid(row=3, column=0, sticky=W, pady=10)
        Label(stm_frame, text="Academic year:", bg='#5EA2CB', font=f).grid(row=3, column=3, sticky=W, pady=10)
        
        l_name = Entry(stm_frame, font=f,textvariable=self.var_lecname,state=DISABLED)        
        cours = Entry(stm_frame, font=f,textvariable=self.var_cours,state=DISABLED)                     
        startdate= Entry(stm_frame, font=f, textvariable=self.var_startdate,state=DISABLED)        
        enddate = Entry(stm_frame, font=f,textvariable=self.var_enddate,state=DISABLED)
        depart = Entry(stm_frame, font=f,textvariable=self.var_deptname,state=DISABLED)
        leve= Entry(stm_frame, font=f, textvariable=self.var_leve,state=DISABLED)        
        semest = Entry(stm_frame, font=f,textvariable=self.var_semest,state=DISABLED)
        acadmy = Entry(stm_frame, font=f,textvariable=self.var_acadmy,state=DISABLED)

        l_name.grid(row=0, column=1, pady=10, padx=20)
        cours.grid(row=0, column=4, pady=10, padx=20)        
        startdate.grid(row=1, column=1, pady=10, padx=20)
        enddate.grid(row=1, column=4, pady=10, padx=20)
        depart.grid(row=2, column=1, pady=10, padx=20)
        leve.grid(row=2, column=4, pady=10, padx=20)        
        semest.grid(row=3, column=1, pady=10, padx=20)
        acadmy.grid(row=3, column=4, pady=10, padx=20)
        
       
            
       #   Buttons frame for Attendance Report form #################################
        
        btn_frame=Frame(stm_frame,bd=0,relief=RIDGE,bg="#5EA2CB")
        btn_frame.place(x=100,y=300,width=600,height=40)
        
        delete_btn=Button(btn_frame,text="Update",command=self.update_class,width=12,font=f,bg="#1C4564",fg="white")
        delete_btn.grid(row=0,column=1,padx=10)        
    
        save_btn=Button(btn_frame,text="Save",command=self.register_stm,width=10,font=f,bg="#1C4564",fg="white")
        save_btn.grid(row=0,column=0,padx=10)
        
        update_btn=Button(btn_frame,text="Delete",command=self.delete_stm,width=12,font=f,bg="#1C4564",fg="white")
        update_btn.grid(row=0,column=2,padx=10)
        
        delete_btn=Button(btn_frame,text="Reset",command=self.reset_stm,width=12,font=f,bg="#1C4564",fg="white")
        delete_btn.grid(row=0,column=3)
        
        #***************************** LOGO **********************************
        
        img_left=Image.open(r"student_images\new_logo1.png")
        img_left=img_left.resize((710,100),Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)
        
        f_lbl=Label(std_frame,image=self.photoimg_left)
        f_lbl.place(x=0,y=0,width=710,height=130)
       
     #******************* Right Frame Attendance Report *****************************************************
     #******************* ###################################*****************************************************
     
        rightstm_frame=Frame(main_frame,bd=6,bg="#5EA2CB",relief=RIDGE)
        rightstm_frame.place(x=720,y=0,width=770,height=580)
     
      ################# SEARCH SYSTEM Attendance Report ####################################################

        searchall_frame=LabelFrame(rightstm_frame,bd=2,bg="#5EA2CB",fg="white",relief=RIDGE,text="Search: Course, Department, Level",font=("pumpkin",12,"bold")) 
        searchall_frame.place(x=0,y=10,width=750,height=70)        

        searchall=ttk.Combobox(searchall_frame,textvariable=self.var_searchall,font=f,state="read only",width=15) 
        searchall["values"]=("select","Level 1","Level 2","Level 3")
        searchall.current(0)
        searchall.grid(row=0,column=4,padx=10,sticky=W)
            
        searchcours=ttk.Combobox(searchall_frame,textvariable=self.var_searchcours,font=f,state="read only",width=15) 
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("select Course_name from courses")
            row=my_cursor.fetchall()
            searchcours["values"]=(row)
            searchcours.current(0)
            searchcours.grid(row=0,column=2,padx=10,sticky=W)
            
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
                
        searchdep=ttk.Combobox(searchall_frame,textvariable=self.var_searchdep,font=f,state="read only",width=15) 
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("select Depart_name from departments")
            row=my_cursor.fetchall()
            searchdep["values"]=(row)
            searchdep.current(0)
            searchdep.grid(row=0,column=3,padx=10,sticky=W)
            
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
                
        searchall_btn=Button(searchall_frame,text="Search",command=self.search_class,width=15,font=f,bg="#1C4564",fg="white")
        searchall_btn.grid(row=0,column=5,padx=10) 
        
    
    
     # ################# Table Treeview FOR CLASSES ##################################
        
        table_frame=Frame(rightstm_frame,bd=2,bg="white",relief=RIDGE) 
        table_frame.place(x=0,y=80,width=750,height=480) 
        
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
       
        self.stm_table=ttk.Treeview(table_frame,column=("lecname","cours","startdate","enddate","depart","leve","semest","acadmy"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.stm_table.xview)
        scroll_y.config(command=self.stm_table.yview)

        self.stm_table.heading("lecname",text="Lecturer name")
        self.stm_table.heading("cours",text="Course")                
        self.stm_table.heading("startdate",text="Start date")
        self.stm_table.heading("enddate",text="End date")
        self.stm_table.heading("depart",text="Department")
        self.stm_table.heading("leve",text="Levels")
        self.stm_table.heading("semest",text="Semester")
        self.stm_table.heading("acadmy",text="Academic year")
        
        self.stm_table["show"]="headings"

        self.stm_table.column("lecname",width=100)
        self.stm_table.column("cours",width=100)
        self.stm_table.column("startdate",width=100)
        self.stm_table.column("enddate",width=100)
        self.stm_table.column("depart",width=100)
        self.stm_table.column("leve",width=100)
        self.stm_table.column("semest",width=100)
        self.stm_table.column("acadmy",width=100)

        self.stm_table.pack(fill=BOTH,expand=1)  
        self.stm_table.bind("<ButtonRelease>",self.get_cursorstm)
        self.fetch_stm()      
  
   
     
     # ************************** Functions of TAB 7 CLASSES *************************************
    # *******************************************************************************************            
    #  ****************** Function declaration for registration *********************************
    
    def register_stm(self):
        if self.var_fname.get()=="" or self.var_ID.get()=="":
            messagebox.showerror("Error","All field are required!")
        else:    
            try:        
                conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                my_cursor=conn.cursor()
                query=("SELECT users.First_name, courses.Course_name, classes.StartDate, classes.EndDate, departments.Depart_name, classes.Level, classes.Semester, classes.AcademicYear FROM `classes` INNER JOIN departments ON departments.Depart_name=classes.Depart_name INNER JOIN courses ON courses.Course_name=classes.Course_name INNER JOIN users ON users.First_name=classes.Lecturer_name")               
                my_cursor.execute(query)
                row=my_cursor.fetchone()
                if row !=None:
                    messagebox.showerror("Error","Student already exist in this module",parent=self.root)
                else:
                    my_cursor.execute("insert into classes (First_name,Course_name,StartDate,EndDate,Depart_name,Level,Semester,AcademicYear) values(%s,%s,%s,%s,%s,%s,%s,%s)",(
                                                                                                    self.var_lecname.get(),                                                                                                                     
                                                                                                    self.var_cours.get(),
                                                                                                    self.var_startdate.get(),                 
                                                                                                    self.var_enddate.get(),
                                                                                                    self.var_deptname.get(),                 
                                                                                                    self.var_leve.get(),                 
                                                                                                    self.var_semest.get(),                 
                                                                                                    self.var_acadmy.get()                 
                                                                                                ))
                conn.commit()
                self.fetch_stm()
                conn.close()
                messagebox.showinfo("Success","Student successful registered in module!",parent=self.root)
            except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
                      
            
   # ****************Update Function *************************************************************************************************
    
    def update_class(self):
      if self.var_fname.get()=="" or self.var_cours.get()=="": 
        messagebox.showerror("Error","Please fill all required fields",parent=self.root)
      else:
          try:
              Update=messagebox.askyesno("Update","Do you want to update this class details?",parent=self.root)
              if Update>0:
                 conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                 my_cursor=conn.cursor()
                 my_cursor.execute("update classes set First_name=%s,Course_name=%s,StartDate=%s,EndDate=%s,Depart_name=%s,Level=%s,Semester=%s,AcademicYear=%s where Class_id=%s",(
                                                                                                                                                self.var_fname.get(),                                                                                                                     
                                                                                                                                                self.var_cours.get(),
                                                                                                                                                self.var_startdate.get(),                 
                                                                                                                                                self.var_enddate.get(),
                                                                                                                                                self.var_departname.get(),                 
                                                                                                                                                self.var_leve.get(),                 
                                                                                                                                                self.var_semest.get(),                 
                                                                                                                                                self.var_acadmy.get(),
                                                                                                                                                self.var_classid.get()
                                                                                                                                                                                    
                                                                                                                                                )) 
              else:
                  if not Update:
                      return
              messagebox.showinfo("Success","Class details successfully updated!",parent=self.root)
              conn.commit()
              self.fetch_user()
              conn.close()
              
          except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
    #******************Fetch Data from database*****************************************************************
    def fetch_stm(self):  
        conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
        my_cursor=conn.cursor()
        my_cursor.execute("SELECT users.First_name, courses.Course_name, classes.start_date, classes.end_date, departments.Depart_name, classes.Level, classes.Semester, classes.academic_year FROM `classes` INNER JOIN departments ON departments.Depart_name=classes.Depart_name INNER JOIN courses ON courses.Course_name=classes.Course_name INNER JOIN users ON users.First_name=classes.Lecturer_name") 
        data=my_cursor.fetchall()
        
        if len(data)!=0:
            self.stm_table.delete(*self.stm_table.get_children())
            for i in data:
                self.stm_table.insert("",END,values=i)
            conn.commit()
        conn.close()
   
      # **************** Get cursor ****************
    def get_cursorstm(self,event=""):
        cursor_focus=self.stm_table.focus()
        content=self.stm_table.item(cursor_focus)
        data=content["values"]

        self.var_lecname.set(data[0]),         
        self.var_cours.set(data[1]),
        self.var_startdate.set(data[2]),
        self.var_enddate.set(data[3]),
        self.var_deptname.set(data[4]),
        self.var_leve.set(data[5]),
        self.var_semest.set(data[6]),
        self.var_acadmy.set(data[7])
        
        
     # ****************Delete Function *************** ********************
     
    def delete_stm(self):
        if self.var_fname.get()=="" and self.var_cours()=="":
           messagebox.showerror("Error","Lecturer name and Course is required",parent=self.root)
        else:
            try:
                delete=messagebox.askyesno("User delete option","Do you want to delete this Module?",parent=self.root)
                if delete>0:
                   conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                   my_cursor=conn.cursor()
                   sql="delete from classes where Level=%s and Course_name=%s"
                   val=(self.var_ID.get(),self.var_cours.get())                 
                   my_cursor.execute(sql,val)
                else:
                    if not delete:
                        return
                conn.commit()
                self.fetch_stm()
                conn.close()
                messagebox.showinfo("Delete","module details Successfully deleted",parent=self.root)
            except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
      
   #**************************************** Search CLASSES ******************************************************

    def search_class(self):         
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()    
            sql="select First_name,Course_name,StartDate,EndDate,Depart_name,Level,Semester,AcademicYear from classes where First_name=%s and Course_name=%s and Level=%s and Depart_name=%s"       
            val=(self.var_searchdata.get(),)
            my_cursor.execute(sql,val)
            
            data=my_cursor.fetchone()
                      
            self.var_lecname.set(data[0]),         
            self.var_cours.set(data[1]),
            self.var_startdate.set(data[2]),
            self.var_enddate.set(data[3]),
            self.var_deptname.set(data[4]),
            self.var_leve.set(data[5]),
            self.var_semest.set(data[6]),
            self.var_acadmy.set(data[7]) 
            
            
            conn.commit()
            conn.close()     
            messagebox.showinfo("Data entered info","Record found")       
            
        except Exception as ex:
              messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
              
              
    # ****************Reset Function **************************************************************  
    
    def reset_stm(self):
        self.var_lecname.set(""),
        self.var_cours.set(""),      
        self.var_startdate.set(""),      
        self.var_enddate.set(""),  
        self.var_deptname.set(""),    
        self.var_leve.set(""),      
        self.var_semest.set(""),      
        self.var_acadmy.set("")      
               
               
                
               
               
               
               
               
          
          
          
if __name__=="__main__":
    root=Tk()
    obj=Students(root)
    root.mainloop() 