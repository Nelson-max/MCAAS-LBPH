from tkinter import*
from tkinter import ttk
from tkinter import font
from tkinter import messagebox
from types import FrameType
from PIL import Image, ImageTk
import mysql.connector
import os
from main import Automated_student_attendance
from dashboard import Dashboard

 

def main():
    win=Tk()
    main.app=Login_window(win)
    win.mainloop()

class Login_window:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1366x768+0+0")        
        self.root.title("A Multi-Camera Automated Attendance System Using LBPH-Based Face Recognition")
        self.root.iconbitmap(default='student_images/logo.ico')

    #   ****************** variable declaration **************
        self.var_txtuser=StringVar()
        self.var_txtpass=StringVar()
        self.var_newtxtpass=StringVar()
        self.var_retyptxtpass=StringVar()
        self.var_email=StringVar()
        self.var_username=StringVar()
        self.var_role=StringVar()

        # background image

        img3 = Image.open(r"student_images\background.png")
        img3 = img3.resize((1366, 768), Image.Resampling.LANCZOS)
        self.photoimg3 = ImageTk.PhotoImage(img3)

        bg_img = Label(self.root, image=self.photoimg3)
        bg_img.place(x=0, y=0, width=1366, height=768)

       
    #  ********************  LOGIN frame ****************
       
        Login_frame=LabelFrame(bd=6,bg="#5EA2CB",relief=RIDGE,text="Login",fg="white",font=("times new roman",20,"bold"))
        Login_frame.place(x=550,y=200,width=400,height=400)           

    # ***************** Label ****************
        username=Label(Login_frame,text="Username:",font=("times new roman",15,"bold"),fg="white",bg="#5EA2CB")
        username.place(x=40,y=70)
        self.txtuser=ttk.Entry(Login_frame,font=("times new roman",15,"normal"))
        self.txtuser.place(x=40,y=100,width=300)
        
        password=Label(Login_frame,text="Password:",font=("times new roman",15,"bold"),fg="white",bg="#5EA2CB")
        password.place(x=40,y=150)
        self.txtpass=ttk.Entry(Login_frame,font=("times new roman",15,"normal"),show='*')
        self.txtpass.place(x=40,y=180,width=300)

        #   Buttons frame
               
        login1_btn=Button(Login_frame,text="Sign in",cursor="hand2",command=self.login,width=12,font=("times new roman",13,"bold"),bg="#1C4564",fg="white")
        login1_btn.place(x=100,y=250)
                
    #    ************* Forget password ************************

        forget_btn=Label(Login_frame,text="Forget your password?",width=11,font=("times new roman",10,"normal"),fg="black",bg="#5EA2CB")
        forget_btn.place(x=10,y=320,width=260)
        forget_btn=Button(Login_frame,text="Reset",command=self.forgot_func,cursor="hand2",borderwidth=0,width=11,font=("times new roman",10,"normal"),fg="black",bg="#5EA2CB")
        forget_btn.place(x=220,y=320,width=50)

# ********************** function declation *************
       
    def login(self):
        if self.txtuser.get()=="" or self.txtpass.get()=="":
            messagebox.showerror("Error","Please fill all required fields!",parent=self.root)       
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                my_cursor=conn.cursor()                
                my_cursor.execute("select * from users where username=%s and password=%s",(
                                                                    self.txtuser.get(),
                                                                    self.txtpass.get()
                                                                        ))
            
                logLec=my_cursor.fetchone()
                
                # ******** Print row ***********
                if logLec==None:
                    messagebox.showerror("Error","invalid username and password!",parent=self.root)
                else:
                    if logLec[1] == 'Admin':
                        open_main=messagebox.askyesno("Welcome Admin","This is Admin access, are you the one?")
                        if open_main>0:
                            self.loginclear()
                            self.new_window=Toplevel(self.root)
                            self.app=Dashboard(self.new_window)
                        else:
                            if not open_main:
                                return
                    else:
                        open_main=messagebox.askyesno("Welcome Lecturer","This is Lecturer access, are you the one?")
                        if open_main>0:
                            self.loginclear()                   
                            self.new_window=Toplevel(self.root)
                            self.app=Automated_student_attendance(self.new_window)
                        else:
                            if not open_main:
                                return
                conn.commit()             
                conn.close()                
                        
            except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root) 
            
#    *********************** Reset password windows***************     
    def forgot_func(self):
        if self.txtuser.get()=="":
            messagebox.showerror("Verification","Please enter your email to reset your password")
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                my_cursor=conn.cursor()
                query="select * from users where email=%s"
                value=(self.txtuser.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                # print(row)
                if row == None:
                    messagebox.showerror("Error!", "Email Id doesn't exists",parent=self.root)
                else:        
                                    #=========================SECOND WINDOW===============================
                                    #------------Toplevel:create a window top of another window-----------
                                    #------------focus_force:Helps to to focus on the current window------
                                    #-----Grab:Helps to grab the current window until user ungrab it------                         
                    conn.close() 
                    self.root2=Toplevel()
                    self.root2.title("Reset password")
                    self.root2.geometry("400x450+610+170")
                    self.root2.configure(bg="#5EA2CB")
                    self.root2.iconbitmap(default='student_images/logo.ico')
                    self.root2.focus_force()
                    self.root2.grab_set()
                    
                    
                    resetpassword=Label(self.root2,text="Reset Password",font=("times new roman",18,"bold"),fg="white",bg="#5EA2CB")
                    resetpassword.place(x=100,y=10)
                    
                    newpassword=Label(self.root2,text="New Password:",font=("times new roman",15,"bold"),fg="white",bg="#5EA2CB")
                    newpassword.place(x=40,y=60)
                    self.newtxtpass=ttk.Entry(self.root2,font=("times new roman",15,"normal"),show='*')
                    self.newtxtpass.place(x=40,y=100,width=300)
                    
                    retypepassword=Label(self.root2,text="Retype Password:",font=("times new roman",15,"bold"),fg="white",bg="#5EA2CB")
                    retypepassword.place(x=40,y=150)
                    self.retyptxtpass=ttk.Entry(self.root2,font=("times new roman",15,"normal"),show='*')
                    self.retyptxtpass.place(x=40,y=180,width=300)
                    
                    submit_btn=Button(self.root2,text="Reset",command=self.reset_btn,cursor="hand2",width=12,font=("times new roman",13,"bold"),bg="#1C4564",fg="white")
                    submit_btn.place(x=100,y=250)
                    
                    
            except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root2) 
                
        
    #    *********************** Reset password function********************************************************        
    def reset_btn(self):
        if self.newtxtpass.get()=="" or self.retyptxtpass.get()=="":
            messagebox.showerror("Error!", "Please fill the all entry field correctly",parent=self.root2)        
        else:
            try:
                conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                my_cursor=conn.cursor()
                
                my_cursor.execute("update users set password=%s,RetypePassword=%s where Email=%s",(
                                                                self.retyptxtpass.get(),
                                                                self.retyptxtpass.get(),
                                                                self.txtuser.get()
                                                                ))
                conn.commit()                   
                
                messagebox.showinfo("Successful", "Password has changed successfully")
                conn.close()
                self.loginclear()
                self.root2.destroy()
                    
                   
            except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root2)             
    
                  
#  *********************** Function to clear data***********************************
 
    def loginclear(self):
        self.txtuser.delete(0,END)
        self.txtpass.delete(0,END)
    
    # ************************ functions from other class***************
   
    def parent_window(self):
        self.new_window=Toplevel(self.root)
        self.app=Automated_student_attendance(self.new_window)
    
    def admin_window(self):
        self.new_window=Toplevel(self.root) 
        self.app=Dashboard(self.new_window)
 


if __name__ == "__main__":
    main()
    
