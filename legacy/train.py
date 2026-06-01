from ast import For, If, Try
from importlib.resources import path
import os
from tkinter import*
from tkinter import ttk
from tkinter import font
from tkinter import messagebox
from turtle import update
from typing_extensions import Self
from PIL import Image, ImageTk
import cv2
from isort import file
from matplotlib import image
from matplotlib.pyplot import clf, close, gray, text, title
from tkinter import messagebox
import mysql.connector
import numpy as np
 
class Train:
    def __init__(self,root):
        self.root=root
        self.root.geometry("1530x790+0+0")
        self.root.title("A Multi-Camera Automated Attendance System Using LBPH-Based Face Recognition")
        self.root.iconbitmap(default='student_images/logo.ico')
        
        
        img_bottom=Image.open(r"student_images\bg2.png")
        img_bottom=img_bottom.resize((1530,790),Image.Resampling.LANCZOS)
        self.photoimg_bottom=ImageTk.PhotoImage(img_bottom)
        
        f_lbl=Label(self.root,image=self.photoimg_bottom)
        f_lbl.place(x=0,y=0,width=1530,height=790)
        
        
        img_top1=Image.open(r"student_images\train.png")
        img_top1=img_top1.resize((300,300),Image.Resampling.LANCZOS)
        self.photoimg_top1=ImageTk.PhotoImage(img_top1)
        
        f_lbl=Label(self.root,image=self.photoimg_top1)
        f_lbl.place(x=700,y=100,width=300,height=300)
        
        # Button
        
        b1_1=Button(self.root,text="TRAIN DATA",command=self.train_classifier,cursor="hand2",font=("pumpkin",30,"bold"),bg="#354F9C",fg="white")
        b1_1.place(x=730,y=220,width=250,height=60)
        
    def train_classifier(self):
        data_dir=("data")
        path=[os.path.join(data_dir,file) for file in os.listdir(data_dir)]
        
        faces=[] 
        ids=[]
        
        for image in path:
            img=Image.open(image).convert('L') #Gray scale image
            imageNp=np.array(img,'uint8')
            id=int(os.path.split(image)[1].split('.')[1])
            
            faces.append(imageNp)
            ids.append(id)
            cv2.imshow("Training",imageNp)
            cv2.waitKey(1)==13
        ids=np.array(ids)
        
        #****************** Train the classifier and save *****************
        
        clf=cv2.face.LBPHFaceRecognizer_create()
        clf.train(faces,ids)
        clf.write("classifier.xml")
        cv2.destroyAllWindows()
        messagebox.showinfo("Result","Training datasets completed!")
        
       
 
        
if __name__=="__main__":
    root=Tk()
    obj=Train(root)
    root.mainloop() 