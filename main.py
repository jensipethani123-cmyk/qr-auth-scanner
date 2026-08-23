import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import cv2
from PIL import Image, ImageTk
import webbrowser
import threading
import os

# OpenCV QR Code Detector
detector = cv2.QRCodeDetector()

class QRScannerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("QR Scanner & Login System")
        self.root.geometry("800x700")
        self.root.minsize(700, 600)
        self.root.configure(bg="#f5f7fb")
        
        # State variables
        self.current_user = None
        self.users_db = {}  # Simple in-memory user database
        self.camera = None
        self.camera_running = False
        self.scanning = False
        
        # Load or create users database
        self.load_users()
        
        # Configure styles
        self.setup_styles()
        
        # Show login screen first
        self.show_login_screen()
    
    def setup_styles(self):
        """Configure ttk styles for the application"""
        style = ttk.Style()
        style.theme_use("clam")
        
        # Colors
        bg_color = "#f5f7fb"
        primary_color = "#2563eb"
        success_color = "#0f766e"
        error_color = "#b42318"
        text_dark = "#172033"
        text_light = "#667085"
        
        # Title styles
        style.configure("Title.TLabel", background=bg_color, foreground=text_dark, 
                       font=("Segoe UI", 24, "bold"))
        style.configure("Subtitle.TLabel", background=bg_color, foreground=text_light,
                       font=("Segoe UI", 11))
        style.configure("Label.TLabel", background=bg_color, foreground=text_dark,
                       font=("Segoe UI", 10))
        
        # Button styles
        style.configure("Blue.TButton", background=primary_color, foreground="#ffffff",
                       font=("Segoe UI", 10, "bold"), padding=(12, 8))
        style.map("Blue.TButton", background=[("active", "#1d4ed8")])
        
        style.configure("Green.TButton", background=success_color, foreground="#ffffff",
                       font=("Segoe UI", 10, "bold"), padding=(12, 8))
        style.map("Green.TButton", background=[("active", "#115e59")])
        
        style.configure("Red.TButton", background=error_color, foreground="#ffffff",
                       font=("Segoe UI", 10, "bold"), padding=(12, 8))
        style.map("Red.TButton", background=[("active", "#a02817")])
        
        # Entry styles
        style.configure("TEntry", padding=8, font=("Segoe UI", 10))
        
        # Card frame
        style.configure("Card.TFrame", background="#ffffff", relief="flat")
        style.configure("CardTitle.TLabel", background="#ffffff", foreground=text_dark,
                       font=("Segoe UI", 12, "bold"))
        
        # Status
        style.configure("Status.TLabel", background=bg_color, foreground=text_light,
                       font=("Segoe UI", 10))
    
    def load_users(self):
        """Load users from file or create default"""
        try:
            if os.path.exists("users.txt"):
                with open("users.txt", "r") as f:
                    for line in f:
                        if ":" in line:
                            username, password = line.strip().split(":")
                            self.users_db[username] = password
        except:
            pass
    
    def save_users(self):
        """Save users to file"""
        try:
            with open("users.txt", "w") as f:
                for username, password in self.users_db.items():
                    f.write(f"{username}:{password}\n")
        except:
            messagebox.showerror("Error", "Could not save user data")
    
    def clear_window(self):
        """Clear all widgets from window"""
        for widget in self.root.winfo_children():
            widget.destroy()
    
    def show_login_screen(self):
        """Display login/register screen"""
        self.clear_window()
        
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill="both", expand=True, padx=20, pady=20)
        
        # Header
        ttk.Label(main_frame, text="🔐 QR Scanner System", style="Title.TLabel").pack(pady=(0, 8))
        ttk.Label(main_frame, text="Sign in or create a new account", style="Subtitle.TLabel").pack(pady=(0, 30))
        
        # Card
        card = ttk.Frame(main_frame, style="Card.TFrame", padding=30)
        card.pack(fill="both", expand=True, padx=10)
        
        # Username
        ttk.Label(card, text="Username", style="Label.TLabel").pack(anchor="w", pady=(0, 5))
        username_entry = ttk.Entry(card, width=30)
        username_entry.pack(fill="x", pady=(0, 15))
        
        # Password
        ttk.Label(card, text="Password", style="Label.TLabel").pack(anchor="w", pady=(0, 5))
        password_entry = ttk.Entry(card, width=30, show="•")
        password_entry.pack(fill="x", pady=(0, 25))
        
        # Buttons frame
        btn_frame = ttk.Frame(card)
        btn_frame.pack(fill="x", pady=10)
        
        def login():
            username = username_entry.get().strip()
            password = password_entry.get()
            
            if not username or not password:
                messagebox.showwarning("Input Error", "Please enter username and password")
                return
            
            if username in self.users_db and self.users_db[username] == password:
                self.current_user = username
                messagebox.showinfo("Success", f"Welcome {username}!")
                self.show_scanner_screen()
            else:
                messagebox.showerror("Login Failed", "Invalid username or password")
        
        def register():
            username = username_entry.get().strip()
            password = password_entry.get()
            
            if not username or not password:
                messagebox.showwarning("Input Error", "Please enter username and password")
                return
            
            if username in self.users_db:
                messagebox.showerror("Error", "Username already exists!")
                return
            
            self.users_db[username] = password
            self.save_users()
            messagebox.showinfo("Success", f"Account created for {username}!")
            username_entry.delete(0, tk.END)
            password_entry.delete(0, tk.END)
        
        ttk.Button(btn_frame, text="Login", command=login, style="Blue.TButton").pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Register", command=register, style="Green.TButton").pack(side="left", padx=5)
    
    def show_scanner_screen(self):
        """Display QR scanner interface"""
        self.clear_window()
        
        # Header
        header_frame = ttk.Frame(self.root)
        header_frame.pack(fill="x", padx=20, pady=(20, 10))
        
        title_frame = ttk.Frame(header_frame)
        title_frame.pack(fill="x")
        
        ttk.Label(title_frame, text="📱 QR Code Scanner", style="Title.TLabel").pack(side="left")
        logout_btn = ttk.Button(title_frame, text="Logout", command=self.logout, style="Red.TButton")
        logout_btn.pack(side="right")
        
        ttk.Label(header_frame, text=f"Logged in as: {self.current_user}", style="Subtitle.TLabel").pack(pady=(5, 0))
        
        # Main content
        content = ttk.Frame(self.root)
        content.pack(fill="both", expand=True, padx=20, pady=(0, 20))
        
        # Buttons frame
        button_frame = ttk.Frame(content)
        button_frame.pack(fill="x", pady=(0, 20))
        
        ttk.Button(button_frame, text="📁 Upload Image", 
                  command=self.upload_image, style="Blue.TButton").pack(side="left", padx=5)
        ttk.Button(button_frame, text="📷 Camera Scan", 
                  command=self.start_camera, style="Green.TButton").pack(side="left", padx=5)
        ttk.Button(button_frame, text="🔗 My GitHub", 
                  command=self.open_my_github, style="Blue.TButton").pack(side="left", padx=5)
        
        # Result display
        result_card = ttk.Frame(content, style="Card.TFrame", padding=20)
        result_card.pack(fill="both", expand=True)
        
        ttk.Label(result_card, text="SCAN RESULT", style="CardTitle.TLabel").pack(anchor="w", pady=(0, 10))
        
        # Image label
        self.img_display = ttk.Label(result_card, background="#ffffff")
        self.img_display.pack(pady=10)
        
        # Result text frame (for clickable links)
        result_frame = ttk.Frame(result_card, style="Card.TFrame")
        result_frame.pack(fill="x", pady=(10, 15))
        
        # Use Text widget for better link handling
        self.result_label = tk.Text(result_frame, height=3, width=60, background="#ffffff", 
                                     foreground="#667085", font=("Segoe UI", 10), relief="flat",
                                     wrap="word", state="disabled")
        self.result_label.pack(fill="x", padx=5)
        self.scanned_url = None  # Store scanned URL for clicking
        
        # Configure tag for clickable link
        self.result_label.tag_config("link", foreground="#2563eb", underline=True)
        self.result_label.tag_bind("link", "<Button-1>", self.on_link_click)
        self.result_label.tag_bind("link", "<Enter>", lambda e: self.result_label.config(cursor="hand2"))
        self.result_label.tag_bind("link", "<Leave>", lambda e: self.result_label.config(cursor="arrow"))
        
        # Status
        self.status_label = ttk.Label(content, text="Ready to scan", style="Status.TLabel")
        self.status_label.pack(pady=(10, 0))
    
    def upload_image(self):
        """Upload and scan QR code from image file"""
        file_path = filedialog.askopenfilename(
            title="Choose QR Code Image",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.webp"),
                ("All files", "*.*"),
            ],
        )
        
        if not file_path:
            return
        
        self.status_label.config(text="Processing image...", foreground="#667085")
        self.root.update()
        
        try:
            image = cv2.imread(file_path)
            if image is None:
                self.status_label.config(text="❌ Could not open image", foreground="#b42318")
                self.result_label.config(text="Error loading image", foreground="#b42318")
                return
            
            # Decode QR code
            data, bbox, _ = detector.detectAndDecode(image)
            
            # Display image
            self.display_image(image)
            
            if data:
                self.display_result(data)
                self.status_label.config(text="✓ QR code detected!", foreground="#0f766e")
            else:
                self.result_label.config(text="No QR code found in image", foreground="#b42318")
                self.status_label.config(text="❌ No QR code detected", foreground="#b42318")
        
        except Exception as e:
            self.status_label.config(text=f"Error: {str(e)}", foreground="#b42318")
            self.result_label.config(text=f"Error: {str(e)}", foreground="#b42318")
    
    def display_image(self, image):
        """Display image in result label"""
        try:
            # Convert BGR to RGB
            image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            image_rgb = cv2.resize(image_rgb, (400, 300))
            
            # Convert to PIL Image
            pil_image = Image.fromarray(image_rgb)
            
            # Convert to PhotoImage
            photo = ImageTk.PhotoImage(pil_image)
            
            # Update label
            self.img_display.config(image=photo)
            self.img_display.image = photo
        except:
            pass
    
    def display_result(self, data):
        """Display scanned QR code result with clickable link if URL"""
        self.scanned_url = None
        
        # Clear previous content
        self.result_label.config(state="normal")
        self.result_label.delete(1.0, tk.END)
        
        # Check if data is a URL
        if data.startswith(("http://", "https://", "www.")):
            self.scanned_url = data if data.startswith(("http://", "https://")) else "https://" + data
            
            # Insert clickable link
            self.result_label.insert(tk.END, "✓ ", "normal")
            self.result_label.insert(tk.END, data, "link")
        else:
            # Regular text
            self.result_label.insert(tk.END, f"✓ QR Code: {data}", "normal")
        
        self.result_label.config(state="disabled")
    
    def on_link_click(self, event):
        """Handle link click"""
        if self.scanned_url:
            self.open_url(self.scanned_url)
    
    def open_url(self, url):
        """Open URL in default browser"""
        try:
            webbrowser.open(url)
            self.status_label.config(text=f"✓ Opening: {url}", foreground="#0f766e")
        except Exception as e:
            self.status_label.config(text=f"Error opening URL: {str(e)}", foreground="#b42318")
    
    def open_my_github(self):
        """Open user's GitHub profile"""
        github_url = "https://github.com/jensipethani123-cmyk"
        try:
            webbrowser.open(github_url)
            self.status_label.config(text=f"✓ Opening GitHub profile...", foreground="#0f766e")
        except Exception as e:
            self.status_label.config(text=f"Error opening GitHub: {str(e)}", foreground="#b42318")
    
    def start_camera(self):
        """Start camera scanning"""
        if self.camera_running:
            messagebox.showinfo("Info", "Camera is already running")
            return
        
        self.camera = cv2.VideoCapture(0)
        if not self.camera.isOpened():
            messagebox.showerror("Error", "Could not access camera")
            return
        
        self.camera_running = True
        self.scanning = True
        self.status_label.config(text="📷 Camera running... (Press 'q' to stop scanning)", foreground="#0f766e")
        
        # Run camera in separate thread
        threading.Thread(target=self.camera_scan_loop, daemon=True).start()
    
    def camera_scan_loop(self):
        """Main camera scanning loop"""
        while self.camera_running and self.scanning:
            ret, frame = self.camera.read()
            if not ret:
                break
            
            # Detect QR code
            data, bbox, _ = detector.detectAndDecode(frame)
            
            if data and self.scanning:
                # Draw bounding box
                if bbox is not None:
                    bbox = bbox.astype(int)
                    cv2.polylines(frame, [bbox], True, (0, 255, 0), 2)
                
                # Display result
                self.root.after(0, self.update_camera_result, data, frame)
                self.scanning = False
                break
            
            # Display frame
            self.display_image(frame)
            
            # Check for 'q' key press
            key = cv2.waitKey(1) & 0xFF
            if key == ord('q'):
                self.camera_running = False
                break
        
        self.cleanup_camera()
    
    def update_camera_result(self, data, frame):
        """Update result from camera scan"""
        self.display_result(data)
        self.status_label.config(text="✓ QR code detected!", foreground="#0f766e")
        self.display_image(frame)
    
    def cleanup_camera(self):
        """Clean up camera resources"""
        self.camera_running = False
        if self.camera:
            self.camera.release()
            cv2.destroyAllWindows()
        self.status_label.config(text="Camera closed", foreground="#667085")
    
    def logout(self):
        """Logout current user"""
        self.current_user = None
        self.cleanup_camera()
        self.show_login_screen()
    
    def on_close(self):
        """Handle window close"""
        self.cleanup_camera()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = QRScannerApp(root)
    root.protocol("WM_DELETE_WINDOW", app.on_close)
    root.mainloop()
