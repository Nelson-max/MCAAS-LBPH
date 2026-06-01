import string
from time import strftime, time
from tkinter import*
from tkinter import ttk
from tkinter import font
import tkinter
from pprint import *
from datetime import datetime
from PIL import Image, ImageTk
from matplotlib.pyplot import title
from attendance import Attendance
from student import Students
import os
from train import Train
from face_detector import Face_detector
  
 

class Automated_student_attendance:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("A Multi-Camera Automated Attendance System Using LBPH-Based Face Recognition")
        self.root.iconbitmap(default='student_images/logo.ico')
        
       # ***************** Variable declaration ************************* 
        f = ('Times', 14)
        var = StringVar()
        var.set('male')
        
        # firt image
        img=Image.open(r"student_images\building1.jpg")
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
        
        img2=Image.open(r"student_images\building2.png")
        img2=img2.resize((550,130),Image.Resampling.LANCZOS)
        self.photoimg2=ImageTk.PhotoImage(img2)
        
        f_lbl=Label(self.root,image=self.photoimg2)
        f_lbl.place(x=1000,y=0,width=550,height=130)
        
        # background image
        
        img3=Image.open(r"student_images\ten.jpg")
        img3=img3.resize((1530,710),Image.Resampling.LANCZOS)
        self.photoimg3=ImageTk.PhotoImage(img3)
        
        bg_img=Label(self.root,image=self.photoimg3)
        bg_img.place(x=0,y=130,width=1530,height=710)
        
        title_lbl=Label(bg_img,text="A Multi-Camera Automated Attendance System Using LBPH-Based Face Recognition",font=("pumpkin",14,"bold"),bg="#1C4564",fg="white")
        title_lbl.place(x=0,y=0,width=1530,height=45)
        
        # Logout_btn=Button(bg_img,text="Logout",command=self.logout,width=12,font=f,bg="#1C4564",fg="white")
        # Logout_btn.place(x=1300, y=5)
        
        # Time
        
        def time():
            string = strftime('%H:%M:%S %p')
            lbl.config(text = string)
            lbl.after(1000, time) 
            
        lbl = Label(title_lbl, font = ('times new roman',14,'bold'),background='white',foreground='blue')
        lbl.place(x=0,y=0,width=110,height=50)
        time()
              
#  *************** Button frame ********************
        btn_frame=Frame(self.root,bd=12,relief=RIDGE,bg="#5EA2CB")
        btn_frame.place(x=400,y=200,width=700,height=500)
        
        
        # detect face button

        b1_1=Button(btn_frame,text="Face Detector",cursor="hand2",command=self.face_detection,font=("pumpkin",12,"bold"),bg="#1C4564",fg="white")
        b1_1.place(x=10,y=10,width=150,height=40)
        
        # Attendance button

        b1_1=Button(btn_frame,text="Attendance",cursor="hand2",command=self.attendance_data,font=("pumpkin",12,"bold"),bg="#1C4564",fg="white")
        b1_1.place(x=180,y=10,width=150,height=40)

        # Exit button

        b1_1=Button(btn_frame,text="EXIT",cursor="hand2",command=self.iExit,font=("pumpkin",12,"bold"),bg="#1C4564",fg="white")
        b1_1.place(x=530,y=10,width=130,height=40)
        
        
    ############### INSTRUCTIONS #######################################
        briefing=Frame(btn_frame,bd=6,relief=RIDGE,bg="#5EA2CB")
        briefing.place(x=50,y=100,width=600,height=300)
        
        brief=Label(briefing,text="INSTRUCTIONS:",font=(f,13,'underline','bold'),bg="#5EA2CB",fg="white")
        brief.place(x=200,y=0)        
        brief=Label(briefing,text="You are here because you logged in as Lecturer!",font=f,bg="#5EA2CB")
        brief.place(x=100,y=40)       
        brief=Label(briefing,text="1. Use Face detector buton to select a course and open camera for attendance",font=f,bg="#5EA2CB")
        brief.place(x=0,y=80)
        brief=Label(briefing,text="2. Use Attendance button to get attendance report",font=f,bg="#5EA2CB")
        brief.place(x=0,y=100)
        brief=Label(briefing,text="3. Use Exit button to close the system",font=f,bg="#5EA2CB")
        brief.place(x=0,y=120)
        brief=Label(briefing,text="For any support contact Admin or Email:bdidiye1@gmail.com",font=f,bg="#5EA2CB")
        brief.place(x=20,y=260)
        
     #######################Functions Buttons#########################
   
    def iExit(self):
        self.iExit=tkinter.messagebox.askyesno("MCAAS-LBPH","Are you sure you want to exit this system?",parent=self.root)
        if self.iExit >0:
            self.root.destroy()
        return
        
    # root = None
    # def logout(self):        
    #     root.destroy()
    #     root.quit() 
        
        
    
        
    def student_details(self):
        self.new_window=Toplevel(self.root)
        self.app=Students(self.new_window)
        
    def face_detection(self):
        self.new_window=Toplevel(self.root)
        self.app=Face_detector(self.new_window)
        
    def attendance_data(self):
        self.new_window=Toplevel(self.root)
        self.app=Attendance(self.new_window)








if __name__=="__main__":
    root=Tk()
    obj=Automated_student_attendance(root)
    root.mainloop() 