import tkinter as tk
from tkinter import filedialog, ttk
import webbrowser

import cv2


GITHUB_URL = "https://github.com/jensipethani123-cmyk"
detector = cv2.QRCodeDetector()


class QRScannerApp:
    def __init__(self, root):
        self.root = root
        self.camera = None
        self.camera_running = False

        root.title("QR Scanner")
        root.geometry("650x520")
        root.minsize(560, 460)
        root.configure(bg="#f5f7fb")
        root.protocol("WM_DELETE_WINDOW", self.close)

        style = ttk.Style(root)
        style.theme_use("clam")
        style.configure("Title.TLabel", background="#f5f7fb", foreground="#172033", font=("Segoe UI", 25, "bold"))
        style.configure("Subtitle.TLabel", background="#f5f7fb", foreground="#667085", font=("Segoe UI", 11))
        style.configure("Card.TFrame", background="#ffffff")
        style.configure("CardTitle.TLabel", background="#ffffff", foreground="#172033", font=("Segoe UI", 12, "bold"))
        style.configure("Result.TLabel", background="#eef6ff", foreground="#174ea6", font=("Segoe UI", 11), padding=14)
        style.configure("Status.TLabel", background="#f5f7fb", foreground="#667085", font=("Segoe UI", 10))
        style.configure("Blue.TButton", background="#2563eb", foreground="#ffffff", font=("Segoe UI", 10, "bold"), padding=(16, 10))
        style.map("Blue.TButton", background=[("active", "#1d4ed8")])
        style.configure("Green.TButton", background="#0f766e", foreground="#ffffff", font=("Segoe UI", 10, "bold"), padding=(16, 10))
        style.map("Green.TButton", background=[("active", "#115e59")])
        style.configure("Link.TButton", background="#172033", foreground="#ffffff", font=("Segoe UI", 10, "bold"), padding=(18, 10))
        style.map("Link.TButton", background=[("active", "#344054")])

        ttk.Label(root, text="QR Scanner", style="Title.TLabel").pack(pady=(28, 4))
        ttk.Label(root, text="Scan a QR code and open your GitHub profile", style="Subtitle.TLabel").pack()

        button_frame = ttk.Frame(root)
        button_frame.pack(pady=28)
        ttk.Button(
            button_frame, 
            text="Upload QR Image",
            command=self.upload_image,
            style="Blue.TButton",
        ).grid(row=0, column=0, padx=8)
        ttk.Button(
            button_frame,
            text="Camera Scanner",
            command=self.start_camera,
            style="Green.TButton",
        ).grid(row=0, column=1, padx=8)

        result_card = ttk.Frame(root, style="Card.TFrame", padding=18)
        result_card.pack(fill="x", padx=34, pady=(0, 14))
        ttk.Label(result_card, text="SCAN RESULT", style="CardTitle.TLabel").pack(anchor="w")
        self.result = ttk.Label(result_card, text="No scan yet", style="Result.TLabel", wraplength=540, justify="left")
        self.result.pack(fill="x", pady=(10, 14))
        self.open_link_button = ttk.Button(result_card, text="Open Link", command=self.open_github, style="Link.TButton")
        self.open_link_button.pack(anchor="e")
        self.open_link_button.state(["disabled"])

        self.status = ttk.Label(root, text="Ready to scan", style="Status.TLabel")
        self.status.pack(pady=(2, 8))
        ttk.Button(root, text="Scan Again", command=self.reset).pack(pady=4)

    def upload_image(self):
        file_path = filedialog.askopenfilename(
            title="Choose QR Code Image",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.webp"),
                ("All files", "*.*"),
            ],
        )
        if not file_path:
            return

        image = cv2.imread(file_path)
        if image is None:
            self.status.config(text="Could not open this image.", foreground="#b42318")
            return

        data, bbox, _ = detector.detectAndDecode(image)
        if data:
            self.show_result(data)
            if bbox is not None:
                self.draw_box(image, bbox)
            cv2.imshow("QR Scan Result", image)
            cv2.waitKey(1)
        else:
            self.status.config(text="No QR code found in this image.", foreground="#b54708")

    def start_camera(self):
        if self.camera_running:
            return
        self.camera = cv2.VideoCapture(0)
        if not self.camera.isOpened():
            self.camera.release()
            self.camera = None
            self.status.config(text="Camera could not be opened.", foreground="#b42318")
            return

        self.camera_running = True
        self.status.config(text="Camera is running. Show a QR code to scan.", foreground="#667085")
        self.read_camera()

    def read_camera(self):
        if not self.camera_running or self.camera is None:
            return

        success, frame = self.camera.read()
        if not success:
            self.stop_camera()
            self.status.config(text="Could not read from camera.", foreground="#b42318")
            return

        data, bbox, _ = detector.detectAndDecode(frame)
        if data:
            if bbox is not None:
                self.draw_box(frame, bbox)
            cv2.imshow("Camera QR Scanner", frame)
            self.stop_camera()
            self.show_result(data)
            return

        cv2.imshow("Camera QR Scanner", frame)
        if cv2.waitKey(1) & 0xFF == 27:
            self.stop_camera()
            return
        self.root.after(15, self.read_camera)

    def show_result(self, data):
        self.result.config(text=f"Scanned Result:\n{data}")
        self.open_link_button.state(["!disabled"])
        self.status.config(text="Scan successful. Click Open Link to continue.", foreground="#027a48")
        print(f"Scanned Result: {data}")

    def open_github(self):
        webbrowser.open_new_tab(GITHUB_URL)

    @staticmethod
    def draw_box(image, bbox):
        points = bbox[0].astype(int)
        for index in range(len(points)):
            start = tuple(points[index])
            end = tuple(points[(index + 1) % len(points)])
            cv2.line(image, start, end, (0, 255, 0), 3)

    def reset(self):
        self.stop_camera()
        cv2.destroyAllWindows()
        self.result.config(text="No scan yet")
        self.open_link_button.state(["disabled"])
        self.status.config(text="Ready to scan", foreground="#667085")

    def stop_camera(self):
        self.camera_running = False
        if self.camera is not None:
            self.camera.release()
            self.camera = None

    def close(self):
        self.stop_camera()
        cv2.destroyAllWindows()
        self.root.destroy()


if __name__ == "__main__":
    application = tk.Tk()
    QRScannerApp(application)
    application.mainloop()