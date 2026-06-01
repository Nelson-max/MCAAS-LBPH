from select import select
from tkinter import*
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import mysql.connector
from time import strftime
from time import sleep
from datetime import datetime
import cv2
import os
import numpy as np 
import pandas as pd
import csv, smtplib, ssl

from sklearn.utils import resample 

class Face_detector: 
    
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("A Multi-Camera Automated Attendance System Using LBPH-Based Face Recognition")
        self.root.iconbitmap(default='student_images/logo.ico')
        
        title_lbl=Label(self.root,text="FACE RECOGNITION",font=("pumpkin",20,"bold"),bg="#1C4564",fg="white")
        title_lbl.place(x=0,y=0,width=1530,height=45) 
        
        ################# VARIABLE DECLARATION ***********************
        self.var_courseid=StringVar()
        

        # background image
        
        img_top=Image.open(r"student_images\detector.png")
        img_top=img_top.resize((1530,790),Image.Resampling.LANCZOS)
        self.photoimg_top=ImageTk.PhotoImage(img_top)
        
        f_lbl=Label(self.root,image=self.photoimg_top)
        f_lbl.place(x=0,y=45,width=1530,height=790)
        
        # background image
        
        img_top1=Image.open(r"student_images\button.png")
        img_top1=img_top1.resize((300,300),Image.Resampling.LANCZOS)
        self.photoimg_top1=ImageTk.PhotoImage(img_top1)
        
        f_lbl=Label(self.root,image=self.photoimg_top1)
        f_lbl.place(x=500,y=200,width=300,height=300)
        
         # Button        
        b1_1=Button(self.root,text="Open Camera",command=self.face_recog,cursor="hand2",font=("pumpkin",20,"bold"),fg="blue")
        b1_1.place(x=550,y=330,width=200,height=50)
        
        # Caurse on detection
      
        fr_combo=ttk.Combobox(self.root,textvariable=self.var_courseid,font=("pumpkin",12,"normal"),state="read only",width=20)
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor()            
            my_cursor.execute("select course_name from classes")
            row=my_cursor.fetchall()
            fr_combo["values"]=(row)
            fr_combo.current(0)
            fr_combo.place(x=500,y=150,width=300,height=40) 
            
            conn.commit()
            conn.close()
        except Exception as ex:
                messagebox.showerror("Error",f"Due to :{str(ex)}",parent=self.root)
 
 
 
        # *************Attendance ***********************************************
  
    def mark_attendance(self,i,n,c):     
        try:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
            my_cursor=conn.cursor() 
                
            with open("present.csv","r+",newline="\n") as f:
                d=("SELECT depart_name FROM classes WHERE class_id=%s")
                myDataList=f.readlines()
                name_List=[]
                for line in myDataList: 
                    entry=line.split((","))
                    name_List.append(entry[0])
                if((i not in name_List) and (n not in name_List) and (c not in name_List) and (d not in name_List)):
                    now=datetime.now()
                    d1=now.strftime("%d/%m/%Y,%H:%M:%S")
                    # dtString=now.strftime("%H:%M:%S")
                    st="present" 
                    f.writelines(f"\n{i},{n},{c},{d},{d1},{st}") 
                    
                    q=("SELECT student_id,fname,course_name,depart_name,date,status FROM attendances where attendance_id=attendance_id")
                    v=(i,d1)
                    my_cursor.execute(q,v)
                    r=my_cursor.fetchone()
                    if r !=None:
                        messagebox.showinfo("Success","Attendance successful registered!",parent=self.root)                        
                    else:
                        my_cursor.execute("insert into attendances(student_id,fname,course_name,depart_name,date,status) values(%s,%s,%s,%s,%s,%s)",(i,n,c,d,d1,st))

                    conn.commit()
            conn.close()
        except Exception as ex:
            messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
        
        
    # *********************** SENDING EMAIL ******************************************************************
    # ########################################################################################################
        
    def send_mail_student(sender,reciever,mail_body,mail_subject):  
        server = smtplib.SMTP('smtp.gmail.com',587)
        server.ehlo() #The client sends this command to the SMTP server to identify itself and initiate the SMTP conversation.
        server.starttls() #encrypts are connection
        server.ehlo()

        server.login('b072821717@gmail.com','123') # put your email and pass 
                                                #turn on -> https://myaccount.google.com/lesssecureapps

        subject = mail_subject
        body = mail_body

        msg = f"Subject: {subject}\n\n{body}" #new f-string way to format in python like we use ``  and ${} in js
        
        server.sendmail(
            sender, #from
            reciever, #to
            msg
        )
        print('mail sent!')
        server.quit()

    def send_mail(line):
        print(line)
        print(line)
        sender = 'b072821717@gmail.com' # put your email
        reciever = line[3] #Please change the data file as the mails present in file are of real people!!!!!
        mail_body = 'Your Attendance has been marked, {c},{d1},{st} '
        mail_subject = 'Attendance notification'
        # send_mail_student(sender,reciever,mail_body,mail_subject)


        def getdata_details():
            details,roll = getdata()
            #print('Mail sended to',l)
            with open('./contact.csv','r') as f:
                data = csv.reader(f)
                next(data)
                lines = list(data)
                for line in lines:
                    for i in line:
                        if i in roll:
                            print(i)
                            for detail in details:
                                if i in detail:
                                    print(line)
                                    # send_mail(line) to be replace print(line)
                    #print(line)
                    
        def getdata():
            l=[]
            roll=[]
            with open('./present.csv','r') as f:
                data = csv.reader(f)
                next(data)
                lines = list(data)
                for line in lines:
                    if line[-1]=='1':
                        l.append(line)
                        roll.append(line[1])
                        #print(line[1])
            
            
            return l,roll
        
        getdata_details()
            
        
                            
                    
                    
               
        # *************Face Recognition **************************************************************
              
    def face_recog(self):
        def draw_boundary(img,classifier,scaleFactor,minNeighbors,color,text,clf):
            gray_image=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
            features=classifier.detectMultiScale(gray_image,scaleFactor,minNeighbors)
                
            coord=[]
                
            for (x,y,w,h) in features:
                try:    
                    cv2.rectangle(img,(x,y),(x+w,y+h),(0,255,0),3)
                    sno,predict=clf.predict(gray_image[y:y+h,x:x+w])
                    print(sno)
                    confidence=int((100*(1-predict/300)))
                    
                    conn=mysql.connector.connect(host="localhost",user="root",password="",database="automated_attendance")
                    my_cursor=conn.cursor()                    
                        
                    my_cursor.execute("select student_id from students where sno="+str(sno))                
                    i=my_cursor.fetchone() 
                    print(i)                                      
                    i="+".join(i) 

                    my_cursor.execute("select Fname from students where sno="+str(sno))
                    n=my_cursor.fetchone() 
                    print(n)              
                    n="+".join(n)

                    my_cursor.execute("select course_name from classes where class_id="+str(sno))
                    c=my_cursor.fetchone() 
                    print(c)               
                    c="+".join(c)                    
                    
                    
    
                    if confidence>77:
                        cv2.putText(img,f"Studentid:{i}",(x,y-75),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),1)
                        cv2.putText(img,f"Fname:{n}",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),1)
                        cv2.putText(img,f"Course:{c}",(x,y-30),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),1)                   
                                          
                        self.mark_attendance(i,n,c)
                    else:
                        cv2.rectangle(img,(x,y),(x+w,y+h),(0,0,255),3)  
                        cv2.putText(img,"unknown face",(x,y-55),cv2.FONT_HERSHEY_COMPLEX,0.8,(255,255,255),1)
                        
                    coord=[x,y,w,h]
                
                    return coord
                except Exception as ex:
                    #  messagebox.showerror("Error",f"Due To:{str(ex)}",parent=self.root)
                    print(str(ex))
                    pass
              
        def recognize(img,clf,faceCascade):
            coord=draw_boundary(img,faceCascade,1.1,10,(255,255,255),"Face",clf)
            return img
         
        faceCascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.read("classifier.xml")       
               
        video_cap=cv2.VideoCapture(0)
                
        while True:
            ret,img=video_cap.read()
            img=recognize(img,clf,faceCascade)
            cv2.imshow("Welcome to Face Recognition",img)
                    
            # if cv2.waitKey(1)==13:
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        video_cap.release()
        cv2.destroyAllWindows() 
        
 





if __name__=="__main__":
    root=Tk()
    obj=Face_detector(root)
    root.mainloop() 