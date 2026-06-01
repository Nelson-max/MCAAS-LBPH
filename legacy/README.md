# **Student Attendance Management System using Automated Face Recognition**

Hi there! , I'm Nelson Habumugisha, this is my final year college project, as heading says the aim is to detect ,recognize and mark attendance by face recognition but the project has a lot more objctives:

1. **Detection**
2. **Recognition**
3. **Updating record in database**
4. **Managing students data and faculty data through database by the help of GUI**
5. **Notifying students and lecturers about attendance status via email**

## - **Detection**

# **Detection is done by the help of OpenCV and Haar cascades**

_Face detection using Haar cascades is a machine learning based approach where a cascade function is trained with a set of input data. OpenCV already contains many pre-trained classifiers for face, eyes, smiles, etc.. Today we will be using the face classifier. You can experiment with other classifiers as well._

## - **Recognition**

# **Recognition is done by LBPH recogniser**

_Local Binary Pattern (LBP) is a simple yet very efficient texture operator which labels the pixels of an image by thresholding the neighborhood of each pixel and considers the result as a binary number._

_LBPH is one of the easiest face recognition algorithms._
_It can represent local features in the images._
_It is possible to get great results (mainly in a controlled environment)._
_It is robust against monotonic gray scale transformations._
_It is provided by the OpenCV library (Open Source Computer Vision Library)._

## - **Manage record in Excel files by GUI**


## - **Notifying students and teachers about attendance statistics via email**

_After recognition code automatically calculates statistics like attendance percentage keeping in all constraints_
_like working days holidays ._

## - **Python libraries used**

- **OpenCV-python**
- **Pandas**
- **Numpy**
- **csv**
- **Pilow**
- **smtplib**
- **calender**
- **datetime**
- **openpyxl**
- **tkinter**
- **xlrd**
