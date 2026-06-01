from __future__ import annotations
import sys
import json
import time
import tkinter as tk
from pathlib import Path
from tkinter import ttk

import cv2
from PIL import Image, ImageTk

from config.settings import CAMERA_SOURCE_MAP, SAVED_MODELS_DIR
from core.attendance_logic import AttendanceLogicModule
from core.detect import FaceDetectionModule
from core.fusion import FusionModule
from core.recognize import LBPHRecognizerService, RecognitionConfig, RecognitionError, get_default_recognizer

def resource_path(relative_path: str) -> Path:
    if hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / relative_path
    return Path(__file__).resolve().parents[1] / relative_path
 

class AttendanceWindow:
    """Live multi-camera attendance window.

    This window is optimized for the final defense demo:
    - opens three physical cameras simultaneously;
    - detects the largest face in each stream;
    - uses view-specific LBPH models when available;
    - confirms a student after two stable predictions from the same camera;
    - sends only stable predictions to fusion/attendance logic;
    - saves accepted attendance once and ignores duplicates.
    """

    CAMERA_TITLES = [
        ("camera1_frontal", "Front Camera"),
        ("camera2_left", "Left Camera"),
        ("camera3_right", "Right Camera"),
    ]

    def __init__(self, parent: tk.Misc) -> None:
        self.win = tk.Toplevel(parent)
        self.win.title("Attendance Session")
        self.logo_path = resource_path("assets/LOGO-UNILAK.png")
        self.icon_path = resource_path("assets/LOGO-UNILAK.ico")

        try:
            self.win.iconbitmap(str(self.icon_path))
        except Exception:
            pass

        self.win.geometry("1180x760")
        self.win.minsize(1100, 720)
        self.win.configure(bg="#DCEEFF")

        self.detector = FaceDetectionModule()
        self.fusion = FusionModule()
        # Allow one stable camera to mark attendance. Multi-camera agreement still
        # appears in logs when two or three cameras recognize the same student.
        self.fusion.config.minimum_agreement = 1
        self.attendance_logic = AttendanceLogicModule()

        self.recognition_threshold = 57.0
        self.recognizers = self.load_recognizers()
        self.recognition_enabled = bool(self.recognizers)

        self.last_recognition_time = 0.0
        self.recognition_interval_seconds = 0.7
        self.required_stable_predictions = 2
        self.last_attendance_process_time = 0.0
        self.attendance_process_interval_seconds = 2.0

        self.latest_face_labels = {
            "camera1_frontal": "Face detected",
            "camera2_left": "Face detected",
            "camera3_right": "Face detected",
        }
        self.latest_predictions = {
            "camera1_frontal": None,
            "camera2_left": None,
            "camera3_right": None,
        }
        self.recognition_history = {
            "camera1_frontal": [],
            "camera2_left": [],
            "camera3_right": [],
        }

        self.caps = {}
        self.camera_running = False
        self.status_var = tk.StringVar(value="Ready")
        self.output_text = None
        self.video_labels = {}

        self.build_ui()
        self.win.protocol("WM_DELETE_WINDOW", self.on_close)

    # ------------------------------------------------------------------
    # Model loading
    # ------------------------------------------------------------------
    def load_recognizers(self) -> dict:
        """Load one LBPH recognizer per camera view when possible.

        View-specific models reduce the identity switching observed when the
        pooled all-views model is used for a single live camera stream.
        If a view-specific model is missing, the method falls back to the newest
        available model so the UI can still run.
        """
        recognizers = {}
        print("Loading recognition models...")

        for cam_key, _ in self.CAMERA_TITLES:
            model_path = (
                SAVED_MODELS_DIR
                / f"lbph_baseline_singleview_r1_n8_gx8_gy8_{cam_key}.xml"
            )
            metadata_path = model_path.with_suffix(".json")

            try:
                if model_path.exists() and metadata_path.exists():
                    service = LBPHRecognizerService(
                        RecognitionConfig(
                            model_path=model_path,
                            metadata_path=metadata_path,
                            threshold=self.recognition_threshold,
                        )
                    )
                    recognizers[cam_key] = service
                    print(f"Loaded {cam_key} model: {model_path}")
                else:
                    fallback = get_default_recognizer()
                    fallback.config.threshold = self.recognition_threshold
                    recognizers[cam_key] = fallback
                    print(
                        f"View-specific model missing for {cam_key}; "
                        f"fallback model used: {fallback.config.model_path}"
                    )
            except RecognitionError as exc:
                print(f"Recognition disabled for {cam_key}: {exc}")

        print(f"Recognition threshold: {self.recognition_threshold}")
        return recognizers

    # ------------------------------------------------------------------
    # UI
    # ------------------------------------------------------------------
    def build_ui(self) -> None:
        frame = tk.Frame(self.win, bg="white", bd=1, relief="solid")
        frame.pack(fill="both", expand=True, padx=20, pady=20)

        header = tk.Frame(frame, bg="#1E5EFF", height=95)
        header.pack(fill="x")
        header.pack_propagate(False)

        try:
            logo_img = Image.open(self.logo_path).resize((70, 70), Image.Resampling.LANCZOS)
            self.logo_photo = ImageTk.PhotoImage(logo_img)
            tk.Label(header, image=self.logo_photo, bg="#1E5EFF").pack(
                side="left", padx=(20, 15), pady=10
            )
        except Exception:
            tk.Label(
                header,
                text="UNILAK",
                bg="#1E5EFF",
                fg="white",
                font=("Segoe UI", 18, "bold"),
            ).pack(side="left", padx=(20, 15), pady=10)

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
            text="Attendance Session with Live Recognition Preview",
            font=("Segoe UI", 12, "bold"),
            bg="#1E5EFF",
            fg="#DCEEFF",
        ).pack(anchor="w", pady=(3, 0))

        content_frame = tk.Frame(frame, bg="white")
        content_frame.pack(fill="both", expand=True, padx=20, pady=10)
        content_frame.columnconfigure(0, weight=3)
        content_frame.columnconfigure(1, weight=4)
        content_frame.rowconfigure(0, weight=1)

        left_panel = tk.Frame(content_frame, bg="white")
        left_panel.grid(row=0, column=0, sticky="nsew", padx=(0, 20))

        button_frame = tk.Frame(left_panel, bg="white")
        button_frame.pack(fill="x", pady=(10, 15))
        ttk.Button(
            button_frame,
            text="Start Attendance",
            command=self.start_attendance,
            style="Success.TButton",
        ).pack(anchor="w", pady=5, fill="x")
        ttk.Button(
            button_frame,
            text="Stop Camera",
            command=self.stop_camera,
            style="Danger.TButton",
        ).pack(anchor="w", pady=5, fill="x")
        ttk.Button(
            button_frame,
            text="Reset Session",
            command=self.reset_session,
            style="Neutral.TButton",
        ).pack(anchor="w", pady=5, fill="x")

        info_card = tk.Frame(left_panel, bg="#F7FBFF", bd=1, relief="solid")
        info_card.pack(fill="x", padx=10, pady=(10, 12))

        tk.Label(
            info_card,
            text="Attendance Session Overview",
            bg="#F7FBFF",
            fg="#1E5EFF",
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", padx=12, pady=(10, 4))

        info = (
            "• Three physical cameras stream simultaneously\n"
            "• Green rectangle = stable recognized student\n"
            "• Red rectangle = unknown, verifying, or poor quality\n"
            "• Two stable predictions are required before logging\n"
            "• Duplicate attendance is ignored automatically"
        )
        tk.Label(
            info_card,
            text=info,
            bg="#F7FBFF",
            fg="#333333",
            justify="left",
            font=("Segoe UI", 10),
            wraplength=360,
        ).pack(anchor="w", padx=12, pady=(0, 12))

        tk.Label(
            left_panel,
            text="Framework Status",
            bg="white",
            fg="#1E5EFF",
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", padx=10, pady=(8, 4))

        self.status_frame = tk.Frame(left_panel, bg="#EAF8EF", bd=1, relief="solid")
        self.status_frame.pack(fill="x", padx=10, pady=(0, 10))
        self.status_label = tk.Label(
            self.status_frame,
            textvariable=self.status_var,
            bg="#EAF8EF",
            fg="#176C3B",
            font=("Segoe UI", 11, "bold"),
            wraplength=360,
            justify="left",
        )
        self.status_label.pack(anchor="w", padx=12, pady=10)

        tk.Label(
            left_panel,
            text="Recognition and Attendance Results",
            bg="white",
            fg="#1E5EFF",
            font=("Segoe UI", 11, "bold"),
        ).pack(anchor="w", padx=10, pady=(10, 4))

        output_frame = tk.Frame(left_panel, bg="#F7FBFF", bd=1, relief="solid")
        output_frame.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.output_text = tk.Text(
            output_frame,
            height=15,
            width=55,
            font=("Consolas", 9),
            bg="#F7FBFF",
            fg="#1F2933",
            insertbackground="#1E5EFF",
            relief="flat",
            wrap="word",
        )
        self.output_text.pack(fill="both", expand=True, padx=8, pady=8)

        right_panel = tk.Frame(content_frame, bg="white")
        right_panel.grid(row=0, column=1, sticky="nsew")
        tk.Label(
            right_panel,
            text="Live Attendance Preview",
            bg="white",
            fg="#17324d",
            font=("Segoe UI", 12, "bold"),
        ).pack(anchor="center", pady=(10, 10))

        preview_container = tk.Frame(right_panel, bg="#dbeafe", relief="solid", bd=1)
        preview_container.pack(fill="both", expand=True, padx=10, pady=10)

        for cam_key, cam_title in self.CAMERA_TITLES:
            cam_frame = tk.Frame(preview_container, bg="white", relief="solid", bd=1)
            cam_frame.pack(side="left", expand=True, fill="both", padx=8, pady=8)
            tk.Label(
                cam_frame,
                text=cam_title,
                bg="white",
                fg="#0ea5e9",
                font=("Segoe UI", 11, "bold"),
            ).pack(pady=(8, 5))
            video_label = tk.Label(
                cam_frame,
                bg="black",
                fg="white",
                text="Waiting for camera...",
                font=("Segoe UI", 10),
                width=30,
                height=15,
            )
            video_label.pack(padx=8, pady=(0, 8), fill="both", expand=True)
            self.video_labels[cam_key] = video_label

    def update_status_panel(self, message: str, status_type: str = "info") -> None:
        colors = {
            "success": ("#EAF8EF", "#176C3B"),
            "warning": ("#FFF7E6", "#9A6700"),
            "error": ("#FDECEC", "#B42318"),
            "info": ("#EAF4FF", "#1E5EFF"),
        }
        bg, fg = colors.get(status_type, colors["info"])
        self.status_var.set(message)
        self.status_frame.configure(bg=bg)
        self.status_label.configure(bg=bg, fg=fg)

    # ------------------------------------------------------------------
    # Face quality and camera handling
    # ------------------------------------------------------------------
    def is_face_capture_ready(self, x, y, w, h, frame):
        frame_h, frame_w = frame.shape[:2]

        min_face_size = 60
        if w < min_face_size or h < min_face_size:
            return False, "Face too small"

        margin = 8
        if x < margin or y < margin or (x + w) > (frame_w - margin) or (y + h) > (frame_h - margin):
            return False, "Move inside frame"

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        face_roi = gray[y:y + h, x:x + w]
        if face_roi.size == 0:
            return False, "Invalid face area"

        blur_score = cv2.Laplacian(face_roi, cv2.CV_64F).var()
        if blur_score < 35:
            return False, "Face not clear"

        return True, "Ready"

    def start_attendance(self):
        if self.camera_running:
            return

        self.latest_predictions = {key: None for key, _ in self.CAMERA_TITLES}
        self.latest_face_labels = {key: "Face detected" for key, _ in self.CAMERA_TITLES}
        self.recognition_history = {key: [] for key, _ in self.CAMERA_TITLES}

        self.caps = {}
        for cam_key, _ in self.CAMERA_TITLES:
            camera_index = CAMERA_SOURCE_MAP.get(cam_key, {"camera1_frontal": 0, "camera2_left": 1, "camera3_right": 2}[cam_key])
            cap = cv2.VideoCapture(camera_index, cv2.CAP_DSHOW)
            cap.set(cv2.CAP_PROP_FRAME_WIDTH, 320)
            cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 240)
            cap.set(cv2.CAP_PROP_FPS, 15)
            self.caps[cam_key] = cap

        self.camera_running = True
        self.update_status_panel("Multi-camera attendance session started successfully.", "success")
        self.update_frames()

    def stop_camera(self):
        self.camera_running = False
        for cap in self.caps.values():
            try:
                cap.release()
            except Exception:
                pass
        self.caps.clear()

        for label in self.video_labels.values():
            label.configure(image="", text="Waiting for camera...")
        self.update_status_panel("Attendance session stopped.", "info")

    # ------------------------------------------------------------------
    # Live preview, recognition, and attendance logging
    # ------------------------------------------------------------------
    def update_frames(self):
        if not self.camera_running:
            return

        current_time = time.time()
        do_recognition = (
            current_time - self.last_recognition_time >= self.recognition_interval_seconds
        )

        for cam_key, cap in self.caps.items():
            ret, frame = cap.read()
            if not ret or frame is None:
                continue

            frame = cv2.resize(frame, (320, 240))

            try:
                faces = self.detector.detect_faces(frame)
                if faces:
                    faces = sorted(faces, key=lambda box: box[2] * box[3], reverse=True)[:1]

                if not faces:
                    self.latest_predictions[cam_key] = None
                    self.recognition_history[cam_key] = []
                    self.latest_face_labels[cam_key] = "No face"

                for (x, y, w, h) in faces:
                    label_text = self.latest_face_labels.get(cam_key, "Face detected")
                    box_color = (0, 255, 0)

                    is_ready, quality_message = self.is_face_capture_ready(x, y, w, h, frame)
                    if not is_ready:
                        label_text = quality_message
                        box_color = (0, 0, 255)
                        self.latest_predictions[cam_key] = None
                        self.recognition_history[cam_key] = []
                        self.latest_face_labels[cam_key] = label_text
                    elif do_recognition and self.recognition_enabled:
                        label_text, box_color = self.recognize_stable_face(cam_key, frame, x, y, w, h)
                    else:
                        if label_text in {"Unknown", "Verifying...", "Recognition error", "No face"}:
                            box_color = (0, 0, 255)
                        else:
                            box_color = (0, 255, 0)

                    cv2.rectangle(frame, (x, y), (x + w, y + h), box_color, 2)
                    cv2.putText(
                        frame,
                        label_text,
                        (x, max(y - 10, 20)),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.5,
                        box_color,
                        1,
                        cv2.LINE_AA,
                    )

            except Exception as exc:
                print(f"Detection/display error on {cam_key}: {exc}")

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            image = Image.fromarray(rgb)
            imgtk = ImageTk.PhotoImage(image=image)
            label = self.video_labels.get(cam_key)
            if label is not None:
                label.imgtk = imgtk
                label.configure(image=imgtk, text="")

        if do_recognition:
            self.last_recognition_time = current_time
            if current_time - self.last_attendance_process_time >= self.attendance_process_interval_seconds:
                self.process_multi_camera_attendance()
                self.last_attendance_process_time = current_time

        self.win.after(30, self.update_frames)

    def recognize_stable_face(self, cam_key: str, frame, x: int, y: int, w: int, h: int):
        recognizer = self.recognizers.get(cam_key)
        if recognizer is None:
            self.latest_predictions[cam_key] = None
            self.latest_face_labels[cam_key] = "Recognition unavailable"
            return "Recognition unavailable", (0, 0, 255)

        try:
            face_roi = frame[y:y + h, x:x + w]
            if face_roi.size == 0:
                self.latest_predictions[cam_key] = None
                self.recognition_history[cam_key] = []
                self.latest_face_labels[cam_key] = "Invalid face area"
                return "Invalid face area", (0, 0, 255)

            face_roi_gray = cv2.cvtColor(face_roi, cv2.COLOR_BGR2GRAY)
            prediction = recognizer.predict_face(face_roi_gray)
            student_id = prediction.get("student_id", "unknown")
            # confidence = float(prediction.get("confidence", 0.0))
            accepted = bool(prediction.get("accepted", False))

            # Raw recognition debug disabled for final defense demo
            # print(
            #     f"{cam_key}: {student_id}, "
            #     f"confidence={confidence:.1f}, "
            #     f"accepted={accepted}"
            # )

            if not accepted or student_id == "unknown":
                self.latest_predictions[cam_key] = None
                self.recognition_history[cam_key] = []
                self.latest_face_labels[cam_key] = "Unknown"
                return "Unknown", (0, 0, 255)

            history = self.recognition_history.get(cam_key, [])
            history.append(student_id)
            history = history[-self.required_stable_predictions:]
            self.recognition_history[cam_key] = history

            if len(history) == self.required_stable_predictions and len(set(history)) == 1:
                recognition_result = {
                    "camera_view": cam_key,
                    "num_predictions": 1,
                    "predictions": [prediction],
                    "best_prediction": prediction,
                    "success": True,
                }
                self.latest_predictions[cam_key] = recognition_result
                self.latest_face_labels[cam_key] = student_id
                return student_id, (0, 255, 0)

            self.latest_predictions[cam_key] = None
            self.latest_face_labels[cam_key] = "Verifying..."
            return "Verifying...", (0, 0, 255)

        except Exception as exc:
            self.latest_predictions[cam_key] = None
            self.recognition_history[cam_key] = []
            self.latest_face_labels[cam_key] = "Recognition error"
            print(f"Recognition error on {cam_key}: {exc}")
            return "Recognition error", (0, 0, 255)

    def process_multi_camera_attendance(self) -> None:
        recognition_results = {
            cam_key: result
            for cam_key, result in self.latest_predictions.items()
            if result is not None
        }

        if not recognition_results:
            return

        try:
            fusion_result = self.fusion.decision_level_fusion(recognition_results)
            final_record = self.attendance_logic.process_fusion_result(
                fusion_result,
                write_csv=True,
                write_json=True,
            )

            payload = {
                "recognition_results": recognition_results,
                "fusion_result": fusion_result,
                "attendance_record": final_record,
            }
            self.output_text.delete("1.0", tk.END)
            self.output_text.insert(tk.END, json.dumps(payload, indent=2, default=str))

            decision = final_record.get("decision")
            student_id = final_record.get("student_id")
            if decision == "accepted":
                self.update_status_panel(f"Attendance marked: {student_id}", "success")
            elif decision == "duplicate":
                self.update_status_panel(f"Duplicate ignored: {student_id}", "warning")
            else:
                self.update_status_panel("Face recognized, but attendance was not accepted.", "warning")

        except Exception as exc:
            self.update_status_panel(f"Attendance processing error: {exc}", "error")

    def reset_session(self) -> None:
        # Recreate attendance logic to clear in-memory duplicate tracking
        self.attendance_logic = AttendanceLogicModule()

        self.latest_face_labels = {
            "camera1_frontal": "Face detected",
            "camera2_left": "Face detected",
            "camera3_right": "Face detected",
        }

        self.latest_predictions = {
            "camera1_frontal": None,
            "camera2_left": None,
            "camera3_right": None,
        }

        self.recognition_history = {
            "camera1_frontal": [],
            "camera2_left": [],
            "camera3_right": [],
        }

        self.last_recognition_time = 0
        self.last_attendance_process_time = 0
        self.processing_locked = False

        if self.output_text is not None:
            self.output_text.delete("1.0", tk.END)

        self.update_status_panel(
            "Session reset successfully. Duplicate marks and recognition memory cleared.",
            "success",
        )

    def on_close(self) -> None:
        self.stop_camera()
        self.win.destroy()
