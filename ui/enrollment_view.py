from __future__ import annotations
import sys
import tkinter as tk
from tkinter import ttk, messagebox

import cv2
from pathlib import Path
from PIL import Image, ImageTk

from core.dataset_manager import DatasetManager
from config.settings import DATA_ROOT, CAMERA_VIEW_NAMES
from core.detect import FaceDetectionModule

def resource_path(relative_path: str) -> Path:
    if hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / relative_path
    return Path(__file__).resolve().parents[1] / relative_path


class EnrollmentWindow:
    def __init__(self, parent: tk.Misc) -> None:
        self.win = tk.Toplevel(parent)
        self.win.title("Enrollment")
        self.logo_path = resource_path("assets/LOGO-UNILAK.png")
        self.icon_path = resource_path("assets/LOGO-UNILAK.ico")

        try:
            self.win.iconbitmap(str(self.icon_path))
        except Exception:
            pass        
        self.win.geometry("1180x760")
        self.win.minsize(1100, 720)
        self.win.configure(bg="#CFE8FF")

        self.dataset_manager = DatasetManager(
            root_dir=DATA_ROOT,
            camera_views={view: view for view in CAMERA_VIEW_NAMES},
        )
        self.detector = FaceDetectionModule()

        self.student_id_var = tk.StringVar()
        self.split_var = tk.StringVar(value="train")
        self.camera_index_var = tk.StringVar(value="Front Camera")
        self.camera_view_var = tk.StringVar(value=CAMERA_VIEW_NAMES[0])
        self.status_var = tk.StringVar(value="Ready")

        self.video_label = None
        self.current_frame = None
        self.current_detected_boxes = []

        self.cap = None
        self.camera_running = False

        self.build_ui()
        self.win.protocol("WM_DELETE_WINDOW", self.on_close)

    def build_ui(self) -> None:
        frame = tk.Frame(self.win, bg="white", bd=1, relief="solid")
        frame.pack(fill="both", expand=True, padx=20, pady=20)

        header = tk.Frame(frame, bg="#1E5EFF", height=95)
        header.pack(fill="x", padx=0, pady=0)
        header.pack_propagate(False)

        try:
            logo_img = Image.open(self.logo_path)
            logo_img = logo_img.resize((70, 70), Image.Resampling.LANCZOS)
            self.logo_photo = ImageTk.PhotoImage(logo_img)

            logo_label = tk.Label(header, image=self.logo_photo, bg="#1E5EFF")
            logo_label.pack(side="left", padx=(20, 15), pady=10)
        except Exception:
            logo_label = tk.Label(header, text="UNILAK", bg="#1E5EFF", fg="white", font=("Segoe UI", 18, "bold"))
            logo_label.pack(side="left", padx=(20, 15), pady=10)

        title_frame = tk.Frame(header, bg="#1E5EFF")
        title_frame.pack(side="left", fill="both", expand=True)

        tk.Label(
            title_frame,
            text="Multi-Camera Face Recognition Attendance Framework",
            font=("Segoe UI", 18, "bold"),
            bg="#1E5EFF",
            fg="white",
        ).pack(anchor="w", pady=(16, 0))

        tk.Label(
            title_frame,
            text="Student Enrollment with Live Camera Preview",
            font=("Segoe UI", 12, "bold"),
            bg="#1E5EFF",
            fg="#EAF4FF",
        ).pack(anchor="w", pady=(3, 0))

        # Main content area
        content_frame = tk.Frame(frame, bg="white")
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)

        # Configure grid so left and right resize well
        content_frame.columnconfigure(0, weight=3)
        content_frame.columnconfigure(1, weight=4)
        content_frame.rowconfigure(0, weight=1)

        # LEFT PANEL
        left_panel = tk.Frame(content_frame, bg="white")
        left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 20))

        form = tk.Frame(left_panel, bg="white")
        form.pack(fill="x", pady=10)

        tk.Label(form, text="Student ID", bg="white", font=("Segoe UI", 11)).grid(row=0, column=0, sticky="w", pady=8)
        ttk.Entry(form, textvariable=self.student_id_var, width=35).grid(row=0, column=1, sticky="w", pady=8, padx=10)

        tk.Label(form, text="Split", bg="white", font=("Segoe UI", 11)).grid(row=1, column=0, sticky="w", pady=8)
        ttk.Combobox(form, textvariable=self.split_var, values=["train", "test"], state="readonly", width=32,).grid(row=1, column=1, sticky="w", pady=8, padx=10)

        tk.Label(form, text="Camera View", bg="white", font=("Segoe UI", 11)).grid(row=2, column=0, sticky="w", pady=8)
        tk.Label(
            left_panel,
            text="Camera Source",
            bg="white",
            font=("Segoe UI", 11),
        ).pack(anchor="w", padx=0, pady=(10, 2))

        camera_selector = ttk.Combobox(
            left_panel,
            textvariable=self.camera_index_var,
            state="readonly",            
            values=["Front Camera","Left Camera","Right Camera",]
        )

        camera_selector.pack(fill="x", padx=10, pady=(0, 10))
        ttk.Combobox(
            form,
            textvariable=self.camera_view_var,
            values=CAMERA_VIEW_NAMES,
            state="readonly",
            width=32,
        ).grid(row=2, column=1, sticky="w", pady=8, padx=10)

        button_frame = tk.Frame(left_panel, bg="white")
        button_frame.pack(fill="x", pady=10)

        ttk.Button(button_frame, text="Create Student Folders", command=self.create_student_structure,style="Primary.TButton").pack(anchor="w", pady=5, fill="x")
        ttk.Button(button_frame, text="Open Camera", command=self.open_camera,style="Primary.TButton").pack(anchor="w", pady=5, fill="x")
        ttk.Button(button_frame, text="Capture Image", command=self.capture_image,style="Success.TButton").pack(anchor="w", pady=5, fill="x")
        ttk.Button(button_frame, text="Close Camera", command=self.close_camera,style="Danger.TButton").pack(anchor="w", pady=5, fill="x")

        info_card = tk.Frame(
            left_panel,
            bg="#F7FBFF",
            bd=1,
            relief="solid",
        )
        info_card.pack(fill="x", padx=10, pady=(10, 12))
        info_card.pack_propagate(True)

        tk.Label(
            info_card,
            text="Enrollment Capture Guide",
            bg="#F7FBFF",
            fg="#1E5EFF",
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", padx=12, pady=(10, 4))

        info = (
            "• Create folders for the selected student and split\n"
            "• Open the camera before capturing images\n"
            "• Use green face box as quality confirmation\n"
            "• Capture face ROI images for each camera view\n\n"
            "Frontal View = face forward\n"
            "Left View = slight left turn\n"
            "Right View = slight right turn"            
        )

        tk.Label(
            info_card,
            text=info,
            bg="#F7FBFF",
            fg="#333333",
            justify="left",
            font=("Segoe UI", 10),
            wraplength=420,
        ).pack(anchor="w", padx=12, pady=(0, 12))

        self.status_label = tk.Label(
            left_panel,
            textvariable=self.status_var,
            bg="white",
            fg="#006400",
            font=("Segoe UI", 11, "bold"),
            wraplength=360,
            justify="left",
        )
        self.status_label.pack(anchor="w", padx=(10, 0), pady=(0, 10), fill="x")

        # RIGHT PANEL
        right_panel = tk.Frame(content_frame, bg="white")
        right_panel.grid(row=0, column=1, sticky="nsew")

        tk.Label(
            right_panel,
            text="Live Camera Preview",
            bg="white",
            fg="#17324d",
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="center", pady=(10, 10))

        preview_holder = tk.Frame(right_panel, bg="white")
        preview_holder.pack(fill="both", expand=True)

        preview_container = tk.Frame(
            right_panel,
            bg="black",
            width=760,
            height=430,
            relief="solid",
            bd=1
        )
        preview_container.pack(padx=10, pady=10)
        preview_container.pack_propagate(False)

        self.video_label = tk.Label(
            preview_container,
            bg="black",
            fg="white",
            text="Camera preview will appear here",
            font=("Segoe UI", 12, "bold"),
            justify="center"
        )
        self.video_label.pack(fill="both", expand=True)

    def create_student_structure(self) -> None:
        student_id = self.student_id_var.get().strip()
        split = self.split_var.get().strip()

        if not student_id:
            messagebox.showwarning("Missing student ID", "Please enter a student ID first.")
            return

        try:
            self.dataset_manager.ensure_student_structure(student_id=student_id, split=split)
            self.status_var.set(f"Created folders for {student_id} in '{split}' split.")
        except Exception as exc:
            messagebox.showerror("Enrollment Error", str(exc))

    def open_camera(self) -> None:
        if self.camera_running:
            self.status_var.set("Camera is already open.")
            return

        # Use DirectShow backend on Windows for better webcam stability
        camera_mapping = {
            "Front Camera": 0,
            "Left Camera": 1,
            "Right Camera": 2,
        }

        camera_index = camera_mapping[
            self.camera_index_var.get()
        ]
        self.cap = cv2.VideoCapture(
            camera_index,
            cv2.CAP_DSHOW
        )

        if not self.cap.isOpened():
            messagebox.showerror("Camera Error", "Could not open the webcam.")
            self.cap = None
            return

        self.camera_running = True
        self.status_var.set("Camera opened. Position the student, then click Capture Image.")
        self.update_video()

    def adjust_face_box(self, x, y, w, h, frame_width, frame_height):
        # Make the box square using the larger side
        size = max(w, h)

        # Add a little padding
        size = int(size * 1.10)
        size = int(size * 0.95)

        # Center the square around the detected face
        cx = x + w // 2
        cy = y + h // 2

        # Shift slightly upward so the face fits better visually
        cy = cy - int(0.05 * size)

        new_x = cx - size // 2
        new_y = cy - size // 2

        # Keep inside frame boundaries
        new_x = max(0, new_x)
        new_y = max(0, new_y)

        if new_x + size > frame_width:
            size = frame_width - new_x
        if new_y + size > frame_height:
            size = frame_height - new_y

        return new_x, new_y, size, size  
    
    def is_face_capture_ready(self, x, y, w, h, frame):
        """Check whether the detected face is good enough for capture."""
        frame_h, frame_w = frame.shape[:2]

        # 1. Face must be large enough
        min_face_size = 120
        if w < min_face_size or h < min_face_size:
            return False, "Face too small"

        # 2. Face should not be too close to the frame borders
        margin = 20
        if x < margin or y < margin or (x + w) > (frame_w - margin) or (y + h) > (frame_h - margin):
            return False, "Move inside frame"

        # 3. Face should be reasonably clear (not too blurry)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        face_roi = gray[y:y+h, x:x+w]
        if face_roi.size == 0:
            return False, "Invalid face area"

        blur_score = cv2.Laplacian(face_roi, cv2.CV_64F).var()
        if blur_score < 80:
            return False, "Face not clear"

        return True, "Face ready"             

    def update_video(self) -> None:
        if not self.camera_running or self.cap is None or not self.cap.isOpened():
            return

        ret, frame = self.cap.read()
        if ret and frame is not None:
            self.current_frame = frame.copy()

            try:
                detection_result = self.detector.detect_and_package(
                    frame=frame,
                    camera_view=self.camera_view_var.get()
                )
                self.current_detected_boxes = detection_result.get("boxes", [])
            except Exception:
                self.current_detected_boxes = []

            # preview = self.draw_guide_frame(frame)
            preview = frame.copy()        

            frame_height, frame_width = preview.shape[:2]

            for (x, y, w, h) in self.current_detected_boxes:
                bx, by, bw, bh = self.adjust_face_box(x, y, w, h, frame_width, frame_height)

                is_ready, msg = self.is_face_capture_ready(bx, by, bw, bh, frame)

                color = (0, 255, 0) if is_ready else (0, 0, 255)

                cv2.rectangle(preview, (bx, by), (bx + bw, by + bh), color, 2)

                cv2.putText(
                    preview,
                    msg,
                    (bx, max(by - 10, 20)),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.6,
                    color,
                    2,
                    cv2.LINE_AA,
                )            

            preview_rgb = cv2.cvtColor(preview, cv2.COLOR_BGR2RGB)
            image = Image.fromarray(preview_rgb)
            image = image.resize((760, 430))
            imgtk = ImageTk.PhotoImage(image=image)

            self.video_label.imgtk = imgtk
            self.video_label.configure(image=imgtk)

        self.win.after(30, self.update_video)

    def capture_image(self) -> None:
        student_id = self.student_id_var.get().strip()
        split = self.split_var.get().strip()
        camera_view = self.camera_view_var.get().strip()

        if not student_id:
            messagebox.showwarning("Missing student ID", "Please enter a student ID first.")
            return

        if not self.camera_running or self.cap is None or not self.cap.isOpened():
            messagebox.showwarning("Camera Not Open", "Please open the camera first.")
            return

        # Capture a fresh frame exactly when the button is pressed
        ret, frame = self.cap.read()
        if not ret or frame is None:
            messagebox.showwarning("Capture Error", "Could not capture a fresh frame from the webcam.")
            return

        # Detect face
        try:
            detection_result = self.detector.detect_and_package(
                frame=frame,
                camera_view=camera_view
            )
            boxes = detection_result.get("boxes", [])
        except Exception:
            boxes = []

        if not boxes:
            messagebox.showwarning("No Face Detected", "No face detected. Please align face and try again.")
            return

        # Choose largest face
        x, y, w, h = max(boxes, key=lambda b: b[2] * b[3])

        # Adjust box
        frame_height, frame_width = frame.shape[:2]
        x, y, w, h = self.adjust_face_box(x, y, w, h, frame_width, frame_height)

        # Quality check
        is_ready, msg = self.is_face_capture_ready(x, y, w, h, frame)
        if not is_ready:
            messagebox.showwarning("Face Not Ready", msg)
            return

        # Crop ROI
        face_roi = frame[y:y+h, x:x+w]

        # Resize
        face_roi = cv2.resize(face_roi, (200, 200))

        try:
            self.dataset_manager.ensure_student_structure(student_id=student_id, split=split)
            save_path = self.dataset_manager.save_image(
                image=face_roi,
                split=split,
                student_id=student_id,
                camera_view=camera_view,
                timestamp=True,
            )
            self.status_var.set(f"Captured face ROI saved: {save_path.name}")
        except Exception as exc:
            messagebox.showerror("Capture Error", str(exc))
    
    def close_camera(self) -> None:
        if self.cap is not None and self.cap.isOpened():
            self.cap.release()
        self.cap = None
        self.camera_running = False
        self.current_frame = None
        self.current_detected_boxes = []

        self.video_label.configure(
            image="",
            text="Camera preview will appear here",
            bg="black",
            fg="white"
        )
        self.video_label.imgtk = None

        self.status_var.set("Camera closed.")        

    def on_close(self) -> None:
        self.close_camera()
        self.win.destroy()