from tkinter import*
from tkinter import ttk
from tkinter import messagebox
from PIL import Image, ImageTk
import cv2
import pandas as pd
import pdfkit
import os
import csv
import mysql.connector
from tkinter import filedialog
import pdfminer

from sqlalchemy import false 
  
mydata=[]
class Attendance:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("A Multi-Camera Automated Attendance System Using LBPH-Based Face Recognition")
        self.root.iconbitmap(default='student_images/logo.ico')
        
        #********************* Variables **********************
        self.var_attend_id=StringVar() 
        self.var_attend_name=StringVar()
        self.var_attend_regNo=StringVar()
        self.var_attend_depart=StringVar()
        self.var_attend_time=StringVar()
        self.var_attend_date=StringVar()
        self.var_attend_attendance=StringVar()
        
        # firt image
        img=Image.open(r"student_images\unilak.png")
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
        
        img2=Image.open(r"student_images\unilak.png")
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
        
        title_lbl=Label(bg_img,text="ATTENDANCE MANAGEMENT SYSTEM",font=("times new roman",20,"bold"),bg="#1C4564",fg="white")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        main_frame=Frame(bg_img,bd=2,bg="white")
        main_frame.place(x=20,y=50,width=1480,height=600)
        
        
 
         # Left label frame
        
        Left_frame=LabelFrame(main_frame,bd=6,bg="white",relief=RIDGE,text="Student Attendance Report",font=("pumpkin",12,"bold"))
        Left_frame.place(x=10,y=10,width=730,height=580)
        
        img_left=Image.open(r"student_images\AI_1.png")
        img_left=img_left.resize((720,100),Image.Resampling.LANCZOS)
        self.photoimg_left=ImageTk.PhotoImage(img_left)
        
        f_lbl=Label(Left_frame,image=self.photoimg_left)
        f_lbl.place(x=5,y=0,width=720,height=130)
        
        left_inside_frame=Frame(Left_frame,bd=2,relief=RIDGE,bg="white")
        left_inside_frame.place(x=0,y=135,width=720,height=417)
        
        #********************** Label Entry *********************************************
        #   Attendance ID
        
        AttendanceID_label=Label(left_inside_frame,text="Student id:",font=("times new roman",13,"bold"),bg="white")
        AttendanceID_label.grid(row=0,column=0,padx=10,sticky=W)    
        
        AttendanceID_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_attend_id,font=("times new roman",13,"bold"))
        AttendanceID_entry.grid(row=0,column=1,padx=10,sticky=W)
        
        #   Student Registration number
        
        regNo_label=Label(left_inside_frame,text="Student name:",font=("times new roman",13,"bold"),bg="white")
        regNo_label.grid(row=0,column=2,padx=5,pady=5,sticky=W)    
        
        regNo_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_attend_regNo,font=("times new roman",13,"bold"))
        regNo_entry.grid(row=0,column=3,padx=10,pady=5,sticky=W)
        
        #  Department
        
        department_label=Label(left_inside_frame,text="Course:",font=("times new roman",13,"bold"),bg="white")
        department_label.grid(row=1,column=2,padx=10,pady=5,sticky=W)    
        
        department_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_attend_depart,font=("times new roman",13,"bold"))
        department_entry.grid(row=1,column=3,padx=10,pady=5,sticky=W)
        
        # #  Date
        
        # date_label=Label(left_inside_frame,text="Date:",font=("times new roman",13,"bold"),bg="white")
        # date_label.grid(row=2,column=2,padx=10,pady=5,sticky=W)    
        
        # date_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_attend_date,font=("times new roman",13,"bold"))
        # date_entry.grid(row=2,column=3,padx=10,pady=5,sticky=W)
        
        #   Student Name
        
        studentName_label=Label(left_inside_frame,text="Student_Name:",font=("times new roman",13,"bold"),bg="white")
        studentName_label.grid(row=1,column=0,padx=10,pady=5,sticky=W)    
        
        studentName_entry=ttk.Entry(left_inside_frame,width=20,textvariable=self.var_attend_name,font=("times new roman",13,"bold"))
        studentName_entry.grid(row=1,column=1,padx=10,pady=5,sticky=W)
        

        
        #   Attendance Status
        
        # attendance_label=Label(left_inside_frame,text="Attendance Status:",font=("times new roman",13,"bold"),bg="white")
        # attendance_label.grid(row=4,column=0,padx=10,pady=5,sticky=W)    
        
        # self.attend_status=ttk.Combobox(left_inside_frame,textvariable=self.var_attend_attendance,font=("times new roman",12,"normal"),state="read only",width=18)
        # self.attend_status["values"]=("status","Present","Absent")
        # self.attend_status.grid(row=4,column=1,padx=10,pady=5,sticky=W)
        # self.attend_status.current(0)
        
         #   Buttons frame
        
        btn_frame=Frame(left_inside_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=0,y=300,width=710,height=38)
        
        import_btn=Button(btn_frame,text="Import csv",command=self.importCsv,width=16,font=("times new roman",13,"bold"),bg="#1C4564",fg="white")
        import_btn.grid(row=0,column=0)
        
        export_btn=Button(btn_frame,text="Print",command=self.exportCsv,width=16,font=("times new roman",13,"bold"),bg="#1C4564",fg="white")
        export_btn.grid(row=0,column=1,padx=10)
        
        update_btn=Button(btn_frame,text="Update",width=16,font=("times new roman",13,"bold"),bg="#1C4564",fg="white")
        update_btn.grid(row=0,column=3,)
        
        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=16,font=("times new roman",13,"bold"),bg="#1C4564",fg="white")
        reset_btn.grid(row=0,column=4,padx=10) 
 
        # Right label frame
        
        right_frame=LabelFrame(main_frame,bd=6,bg="white",relief=RIDGE,text="Attendance Details",font=("times new roman",12,"bold"))
        right_frame.place(x=750,y=10,width=720,height=580)

        img_right=Image.open(r"student_images\artificial5.png")
        img_right=img_right.resize((720,100),Image.Resampling.LANCZOS)
        self.photoimg_right=ImageTk.PhotoImage(img_right)
        
        f_lbl=Label(right_frame,image=self.photoimg_right)
        f_lbl.place(x=5,y=0,width=720,height=130) 
        
        #**************************** Table **************************
        table_frame=Frame(right_frame,bd=2,bg="white",relief=RIDGE) 
        table_frame.place(x=5,y=120,width=700,height=430) 
         
        #************ Scroll bar table *********************
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)
        
        self.attend_table=ttk.Treeview(table_frame,column=("student_id", "fname", "course_name","date", "status"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)
        
        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_x.config(command=self.attend_table.xview)
        scroll_y.config(command=self.attend_table.yview)
        
        
        self.attend_table.heading("student_id",text="Student id")
        self.attend_table.heading("fname",text="Student name")                
        self.attend_table.heading("course_name",text="Course")
        # self.attend_table.heading("depart_name",text="Department")
        self.attend_table.heading("date",text="Date")
        self.attend_table.heading("status",text="Status")
        
        
        self.attend_table["show"]="headings"

        self.attend_table.column("student_id",width=100)
        self.attend_table.column("fname",width=100)
        self.attend_table.column("course_name",width=100)
        # self.attend_table.column("depart_name",width=100)
        self.attend_table.column("date",width=100)
        self.attend_table.column("status",width=100)
        
        
        self.attend_table.pack(fill=BOTH,expand=1) 
        
        self.attend_table.bind("<ButtonRelease>",self.get_cursor)
        
        
    #****************** Fetch data ****************************
    
    def fetchData(self,rows):
        self.attend_table.delete(*self.attend_table.get_children())
        for i in rows:
            self.attend_table.insert("",END,values=i)
            
    #****************Import CSV file **************
    
    def importCsv(self):
        global mydata
        mydata.clear()
        fln=filedialog.askopenfilename(initialdir=os.getcwd(),title="Open CSV",filetypes=(("CSV file","*.csv"),("AllFile","*.*")),parent=self.root)
        with open(fln) as myfile:
            csvread=csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
                self.fetchData(mydata)
                
    # ************* Export CSV file **********************************************
    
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
           
           
           
           
                
    def get_cursor(self,event=""):
        cursor_row=self.attend_table.focus()
        content=self.attend_table.item(cursor_row)
        rows=content['values']
        
        self.var_attend_id.set(rows[0])
        self.var_attend_name.set(rows[1])
        self.var_attend_regNo.set(rows[2])
        self.var_attend_depart.set(rows[3])
        self.var_attend_time.set(rows[4])
        self.var_attend_date.set(rows[5])
        self.var_attend_attendance.set(rows[6])     
        
    def reset_data(self):
        self.var_attend_id.set("")
        self.var_attend_name.set("")
        self.var_attend_regNo.set("")
        self.var_attend_depart.set("")
        self.var_attend_time.set("")
        self.var_attend_date.set("")
        self.var_attend_attendance.set("") 
               
        











if __name__=="__main__":
    root=Tk()
    obj=Attendance(root)
    root.mainloop() 