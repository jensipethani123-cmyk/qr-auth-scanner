import tkinter as tk
from tkinter import filedialog, messagebox
import cv2

detector = cv2.QRCodeDetector()


def upload_and_scan():
    root = tk.Tk()
    root.withdraw()

    # File filter fix karyo chhe jethi *.jpg, *.png badhi images batave
    file_path = filedialog.askopenfilename(
        title="QR Code Image Choose Karo",
        filetypes=[
            ("All Images", "*.jpg *.jpeg *.png *.bmp *.webp"),
            ("JPEG Files", "*.jpg *.jpeg"),
            ("PNG Files", "*.png"),
            ("All Files", "*.*"),
        ],
    )

    if not file_path:
        return

    img = cv2.imread(file_path)

    if img is None:
        messagebox.showerror("Error", "Image open nahi thai sakati!")
        return

    data, bbox, _ = detector.detectAndDecode(img)

    if data:
        print("\n====================================")
        print(f"SUCCESS! Scanned Result: {data}")
        print("====================================\n")

        # Green Box
        n_lines = len(bbox[0])
        for i in range(n_lines):
            point1 = tuple(map(int, bbox[0][i]))
            point2 = tuple(map(int, bbox[0][(i + 1) % n_lines]))
            cv2.line(img, point1, point2, color=(0, 255, 0), thickness=3)

        messagebox.showinfo("Scan Success", f"QR Code Scanned:\n\n{data}")

        cv2.imshow("Uploaded QR Code Result", img)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        messagebox.showwarning("Result", "Photo ma koi QR Code read nahi thayo.")


upload_and_scan()