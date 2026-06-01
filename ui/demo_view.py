from __future__ import annotations
import sys
from pathlib import Path
import tkinter as tk
from PIL import Image, ImageTk

def resource_path(relative_path: str) -> Path:
    if hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS) / relative_path
    return Path(__file__).resolve().parents[1] / relative_path


class DemoInfoWindow:
    def __init__(self, parent: tk.Misc) -> None:
        self.win = tk.Toplevel(parent)
        self.win.title("Framework Overview")
        self.win.geometry("760x520")
        self.win.configure(bg="#DCEEFF")

        self.logo_path = resource_path("assets/LOGO-UNILAK.png")
        self.icon_path = resource_path("assets/LOGO-UNILAK.ico")

        try:
            self.win.iconbitmap(str(self.icon_path))
        except Exception:
            pass

        self.build_ui()

    def build_ui(self) -> None:
        frame = tk.Frame(self.win, bg="white", bd=1, relief="solid")
        frame.pack(fill="both", expand=True, padx=20, pady=20)

        header = tk.Frame(frame, bg="#1E5EFF", height=90)
        header.pack(fill="x")
        header.pack_propagate(False)

        try:
            logo_img = Image.open(self.logo_path)
            logo_img = logo_img.resize((64, 64), Image.Resampling.LANCZOS)
            self.logo_photo = ImageTk.PhotoImage(logo_img)

            tk.Label(header, image=self.logo_photo, bg="#1E5EFF").pack(
                side="left", padx=(20, 14), pady=12
            )
        except Exception:
            tk.Label(
                header,
                text="UNILAK",
                bg="#1E5EFF",
                fg="white",
                font=("Segoe UI", 16, "bold"),
            ).pack(side="left", padx=(20, 14), pady=12)

        title_frame = tk.Frame(header, bg="#1E5EFF")
        title_frame.pack(side="left", fill="both", expand=True)

        tk.Label(
            title_frame,
            text="Framework Overview",
            font=("Segoe UI", 18, "bold"),
            bg="#1E5EFF",
            fg="white",
        ).pack(anchor="w", pady=(18, 0))

        tk.Label(
            title_frame,
            text="Multi-Camera Face Recognition Attendance Framework",
            font=("Segoe UI", 11, "bold"),
            bg="#1E5EFF",
            fg="#DCEEFF",
        ).pack(anchor="w", pady=(3, 0))

        info_card = tk.Frame(frame, bg="#F7FBFF", bd=1, relief="solid")
        info_card.pack(fill="both", expand=True, padx=20, pady=20)

        text = (
            "This implemented framework supports multi-camera face recognition attendance "
            "using LBPH-based recognition and fusion techniques.\n\n"
            "Core framework components:\n"
            "• ROI-based face image acquisition\n"
            "• Haar Cascade face detection\n"
            "• LBPH face recognition model\n"
            "• Feature-level fusion preparation\n"
            "• Decision-level fusion logic\n"
            "• Multi-face classroom attendance processing\n"
            "• Duplicate attendance prevention\n"
            "• CSV and JSON attendance logging\n"
            "• Experimental performance evaluation\n\n"
            "The framework is designed for classroom attendance scenarios and remains "
            "extendable to distributed IP-camera deployment.\n\n\n"
            "Implemented by :\n Nelson Habumugisha (habunel123@outlook.com)"
        )

        tk.Label(
            info_card,
            text=text,
            bg="#F7FBFF",
            fg="#333333",
            justify="left",
            font=("Segoe UI", 10),
            wraplength=660,
        ).pack(anchor="w", padx=18, pady=18)
