import os
import cv2
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

# OpenCV QR Code Detector
detector = cv2.QRCodeDetector()


def upload_and_scan():
    # File filter fix karyo chhe jethi folder ma test.jpg batava lage
    file_path = filedialog.askopenfilename(
        title="QR Code Image Choose Karo",
        filetypes=[
            ("Image Files", "*.jpg *.jpeg *.png *.bmp *.webp"),
            ("All Files", "*.*"),
        ],
    )

    if not file_path:
        return

    # Image read karo
    img = cv2.imread(file_path)

    if img is None:
        messagebox.showerror("Error", "Image load nahi thai!")
        return

    # Image ne GUI window ma batavva mate resize karo
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    pil_img = Image.fromarray(img_rgb)
    pil_img.thumbnail((250, 250))
    img_tk = ImageTk.PhotoImage(pil_img)

    img_label.config(image=img_tk)
    img_label.image = img_tk

    # QR Code decode karo
    data, bbox, _ = detector.detectAndDecode(img)

    if data:
        result_label.config(
            text=f"Scanned Result:\n{data}", fg="green"
        )
    else:
        result_label.config(
            text="Photo ma koi QR Code read nahi thayo.", fg="red"
        )


# Tkinter Window GUI Setup
root = tk.Tk()
root.title("QR Code File Scanner")
root.geometry("380x480")
root.config(bg="#f4f6f9")

# Image Display Label
img_label = tk.Label(root, bg="#f4f6f9")
img_label.pack(pady=10)

# Upload Button
upload_btn = tk.Button(
    root,
    text="📁 Upload Image from Folder",
    font=("Helvetica", 11, "bold"),
    bg="#0d6efd",
    fg="white",
    padx=15,
    pady=8,
    cursor="hand2",
    command=upload_and_scan,
)
upload_btn.pack(pady=15)

# Scanned Result Box
result_label = tk.Label(
    root, text="", font=("Helvetica", 11, "bold"), bg="#f4f6f9", wraplength=320
)
result_label.pack(pady=10)

root.mainloop()