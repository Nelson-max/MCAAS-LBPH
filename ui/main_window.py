from __future__ import annotations
import sys
import tkinter as tk
from pathlib import Path
from PIL import Image, ImageTk
from tkinter import ttk, messagebox

from ui.enrollment_view import EnrollmentWindow
from ui.attendance_view import AttendanceWindow
from ui.demo_view import DemoInfoWindow

def resource_path(relative_path: str) -> Path:
    if hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / relative_path
    return Path(__file__).resolve().parents[1] / relative_path


class MainWindow:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Multi-Camera Face Recognition Attendance Framework")
        self.logo_path = resource_path("assets/LOGO-UNILAK.png")
        self.icon_path = resource_path("assets/LOGO-UNILAK.ico")

        try:
            self.root.iconbitmap(str(self.icon_path))
        except Exception:
            pass        
        self.root.geometry("980x600")
        self.root.minsize(900, 560)
        self.root.configure(bg="#DCEEFF")

        self.build_ui()

    def build_ui(self) -> None:
        header = tk.Frame(self.root, bg="#1E5EFF", height=105)
        header.pack(fill="x")
        header.pack_propagate(False)

        try:
            logo_img = Image.open(self.logo_path)
            logo_img = logo_img.resize((76, 76), Image.Resampling.LANCZOS)
            self.logo_photo = ImageTk.PhotoImage(logo_img)

            logo_label = tk.Label(header, image=self.logo_photo, bg="#1E5EFF")
            logo_label.pack(side="left", padx=(28, 18), pady=12)
        except Exception:
            logo_label = tk.Label(
                header,
                text="UNILAK",
                bg="#1E5EFF",
                fg="white",
                font=("Segoe UI", 18, "bold"),
            )
            logo_label.pack(side="left", padx=(28, 18), pady=12)

        title_frame = tk.Frame(header, bg="#1E5EFF")
        title_frame.pack(side="left", fill="both", expand=True)

        tk.Label(
            title_frame,
            text="Dashboard",
            font=("Segoe UI", 20, "bold"),
            fg="white",
            bg="#1E5EFF",
        ).pack(anchor="w", pady=(18, 0))

        tk.Label(
            title_frame,
            text="LBPH-Based Face Recognition with Multi-View Fusion Techniques",
            font=("Segoe UI", 12, "bold"),
            fg="#DCEEFF",
            bg="#1E5EFF",
        ).pack(anchor="w", pady=(4, 0))

        body = tk.Frame(self.root, bg="#DCEEFF")
        body.pack(fill="both", expand=True, padx=30, pady=30)

        left = tk.Frame(body, bg="white", bd=1, relief="solid")
        left.pack(side="left", fill="both", expand=True, padx=(0, 15))

        right = tk.Frame(body, bg="white", bd=1, relief="solid")
        right.pack(side="right", fill="both", expand=True, padx=(15, 0))

        tk.Label(
            left,
            text="framework Actions",
            font=("Segoe UI", 14, "bold"),
            bg="white",
            fg="#17324d",
        ).pack(anchor="w", padx=20, pady=(20, 10))

        ttk.Button(left, text="Open Enrollment", command=self.open_enrollment,style="Primary.TButton").pack(fill="x", padx=20, pady=8)
        ttk.Button(left, text="Open Attendance Session", command=self.open_attendance,style="Primary.TButton").pack(fill="x", padx=20, pady=8)
        ttk.Button(left, text="Framework Overview", command=self.open_demo_info,style="Neutral.TButton").pack(fill="x", padx=20, pady=8)
        ttk.Button(left, text="Exit", command=self.root.destroy,style="Danger.TButton").pack(fill="x", padx=20, pady=8)

        note_card = tk.Frame(
            right,
            bg="#F7FBFF",
            bd=1,
            relief="solid",
        )
        note_card.pack(fill="both", expand=True, padx=20, pady=20)

        tk.Label(
            note_card,
            text="Implementation Overview",
            font=("Segoe UI", 13, "bold"),
            bg="#F7FBFF",
            fg="#1E5EFF",
        ).pack(anchor="w", padx=16, pady=(14, 6))

        msg = (
            "This interface provides access to the implemented multi-camera "
            "face recognition attendance framework developed for this research.\n\n"

            "Implemented framework capabilities:\n\n"

                "• Multi-camera face image acquisition\n"
                "• ROI(Region of Interest)-based facial region extraction\n"
                "• Haar Cascade face detection\n"
                "• LBPH face recognition processing\n"
                "• Feature-level fusion preparation\n"
                "• Decision-level fusion logic\n"
                "• Multi-face classroom attendance marking\n"
                "• Duplicate attendance prevention\n"
                "• CSV and JSON attendance reporting\n\n"

                "The framework supports real-time enrollment, "
                "attendance processing, recognition evaluation, "
                "and performance analysis under controlled "
                "multi-camera classroom conditions, and experimental performance evaluation."
        )

        tk.Label(
            note_card,
            text=msg,
            font=("Segoe UI", 10),
            bg="#F7FBFF",
            fg="#333333",
            justify="left",
            wraplength=360,
        ).pack(anchor="w", padx=16, pady=(0, 16))

    def open_enrollment(self) -> None:
        self.root.withdraw()
        child = EnrollmentWindow(self.root)
        child.win.protocol("WM_DELETE_WINDOW", lambda: self.close_child_window(child))

    def open_attendance(self) -> None:
        self.root.withdraw()
        child = AttendanceWindow(self.root)
        child.win.protocol("WM_DELETE_WINDOW", lambda: self.close_child_window(child))

    def open_demo_info(self) -> None:
        self.root.withdraw()
        child = DemoInfoWindow(self.root)
        child.win.protocol("WM_DELETE_WINDOW", lambda: self.close_child_window(child))

    def close_child_window(self, child) -> None:
        try:
            if hasattr(child, "on_close"):
                child.on_close()
            else:
                child.win.destroy()
        finally:
            self.root.deiconify()
            self.root.lift()        

    # def open_enrollment(self) -> None:
    #     EnrollmentWindow(self.root)

    # def open_attendance(self) -> None:
    #     AttendanceWindow(self.root)

    # def open_demo_info(self) -> None:
    #     DemoInfoWindow(self.root)


def launch_app() -> None:
    root = tk.Tk()
    style = ttk.Style()
    try:
        style.theme_use("clam")
# ---------------- MODERN BUTTON STYLES ----------------

        style.configure(
            "Primary.TButton",
            font=("Segoe UI", 11, "bold"),
            foreground="white",
            background="#2F80ED",
            borderwidth=0,
            padding=10,
        )

        style.map(
            "Primary.TButton",
            background=[
                ("active", "#1C6DD0"),
                ("pressed", "#1454A3"),
            ]
        )

        style.configure(
            "Success.TButton",
            font=("Segoe UI", 11, "bold"),
            foreground="white",
            background="#27AE60",
            borderwidth=0,
            padding=10,
        )

        style.map(
            "Success.TButton",
            background=[
                ("active", "#1E8E4E"),
                ("pressed", "#176C3B"),
            ]
        )

        style.configure(
            "Danger.TButton",
            font=("Segoe UI", 11, "bold"),
            foreground="white",
            background="#EB5757",
            borderwidth=0,
            padding=10,
        )

        style.map(
            "Danger.TButton",
            background=[
                ("active", "#D64545"),
                ("pressed", "#B33636"),
            ]
        )

        style.configure(
            "Neutral.TButton",
            font=("Segoe UI", 11, "bold"),
            foreground="white",
            background="#4F4F4F",
            borderwidth=0,
            padding=10,
        )

        style.map(
            "Neutral.TButton",
            background=[
                ("active", "#3D3D3D"),
                ("pressed", "#2A2A2A"),
            ]
        )        
    except Exception:
        pass
    MainWindow(root)
    root.mainloop()
