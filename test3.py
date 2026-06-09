import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext, ttk
from PIL import Image, ImageTk, ImageEnhance
import pytesseract
import cv2
import numpy as np
import os
from threading import Thread
from pdf2image import convert_from_path
import fitz  # PyMuPDF

class ImageToTextConverter:
    def __init__(self, root):
        self.root = root
        self.root.title("Enhanced Image/PDF to Text Converter")
        self.root.geometry("1000x800")
        self.root.configure(bg='#2b2b2b')
        style = ttk.Style()
        style.theme_use('clam')

        self.image_path = None
        self.original_image = None
        self.preprocessed_image = None
        self.pdf_pages = None  # Store pages if PDF
        self.setup_ui()

    def setup_ui(self):
        # Title
        title_label = tk.Label(
            self.root,
            text="Enhanced Image/PDF to Text Converter",
            font=("Arial", 24, "bold"),
            bg='#2b2b2b',
            fg='white'
        )
        title_label.pack(pady=20)

        main_frame = tk.Frame(self.root, bg='#2b2b2b')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        # Left panel
        left_panel = tk.Frame(main_frame, bg='#3c3c3c', relief=tk.RAISED, bd=2)
        left_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        preview_label = tk.Label(
            left_panel,
            text="Image/PDF Preview",
            font=("Arial", 12, "bold"),
            bg='#3c3c3c',
            fg='white'
        )
        preview_label.pack(pady=10)

        self.image_label = tk.Label(
            left_panel,
            text="No image/PDF selected",
            bg='#4a4a4a',
            fg='#888888',
            width=40,
            height=15
        )
        self.image_label.pack(padx=10, pady=(0, 10), fill=tk.BOTH, expand=True)

        # Preprocessing options
        preprocess_frame = tk.LabelFrame(
            left_panel,
            text="Preprocessing Options",
            font=("Arial", 10, "bold"),
            bg='#3c3c3c',
            fg='white',
            bd=2
        )
        preprocess_frame.pack(padx=10, pady=5, fill=tk.X)

        self.enhance_contrast = tk.BooleanVar(value=True)
        self.enhance_sharpness = tk.BooleanVar(value=True)
        self.denoise = tk.BooleanVar(value=True)
        self.threshold = tk.BooleanVar(value=True)
        self.deskew = tk.BooleanVar(value=True)

        tk.Checkbutton(preprocess_frame, text="Enhance Contrast", variable=self.enhance_contrast,
                      bg='#3c3c3c', fg='white', selectcolor='#2b2b2b').pack(anchor='w')
        tk.Checkbutton(preprocess_frame, text="Enhance Sharpness", variable=self.enhance_sharpness,
                      bg='#3c3c3c', fg='white', selectcolor='#2b2b2b').pack(anchor='w')
        tk.Checkbutton(preprocess_frame, text="Denoise", variable=self.denoise,
                      bg='#3c3c3c', fg='white', selectcolor='#2b2b2b').pack(anchor='w')
        tk.Checkbutton(preprocess_frame, text="Binary Threshold", variable=self.threshold,
                      bg='#3c3c3c', fg='white', selectcolor='#2b2b2b').pack(anchor='w')
        tk.Checkbutton(preprocess_frame, text="Deskew", variable=self.deskew,
                      bg='#3c3c3c', fg='white', selectcolor='#2b2b2b').pack(anchor='w')

        # OCR config
        ocr_frame = tk.LabelFrame(
            left_panel,
            text="OCR Configuration",
            font=("Arial", 10, "bold"),
            bg='#3c3c3c',
            fg='white',
            bd=2
        )
        ocr_frame.pack(padx=10, pady=5, fill=tk.X)

        tk.Label(ocr_frame, text="Language:", bg='#3c3c3c', fg='white').pack(anchor='w')
        self.language_var = tk.StringVar(value='eng')
        language_combo = ttk.Combobox(ocr_frame, textvariable=self.language_var, 
                                     values=['eng', 'eng+fra', 'eng+deu', 'eng+spa'], width=15)
        language_combo.pack(anchor='w', pady=(0, 5))

        tk.Label(ocr_frame, text="Page Segmentation Mode:", bg='#3c3c3c', fg='white').pack(anchor='w')
        self.psm_var = tk.StringVar(value='6')
        psm_combo = ttk.Combobox(ocr_frame, textvariable=self.psm_var, width=15,
                                values=['3', '4', '6', '7', '8', '11', '12', '13'])
        psm_combo.pack(anchor='w', pady=(0, 5))

        # Right panel
        right_panel = tk.Frame(main_frame, bg='#3c3c3c', relief=tk.RAISED, bd=2)
        right_panel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        output_label = tk.Label(
            right_panel,
            text="Extracted Text",
            font=("Arial", 12, "bold"),
            bg='#3c3c3c',
            fg='white'
        )
        output_label.pack(pady=10)

        self.text_output = scrolledtext.ScrolledText(
            right_panel,
            wrap=tk.WORD,
            width=45,
            height=25,
            font=("Consolas", 11),
            bg='#1e1e1e',
            fg='white',
            insertbackground='white'
        )
        self.text_output.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        self.confidence_var = tk.StringVar(value="Confidence: N/A")
        confidence_label = tk.Label(
            right_panel,
            textvariable=self.confidence_var,
            font=("Arial", 10),
            bg='#3c3c3c',
            fg='#888888'
        )
        confidence_label.pack(pady=(0, 10))

        # Button panel
        button_panel = tk.Frame(self.root, bg='#2b2b2b')
        button_panel.pack(pady=20)

        self.select_btn = tk.Button(
            button_panel,
            text="📁 Select File",
            command=self.select_file,
            font=("Arial", 12),
            bg='#4CAF50',
            fg='white',
            padx=20,
            pady=10
        )
        self.select_btn.pack(side=tk.LEFT, padx=5)

        self.preview_btn = tk.Button(
            button_panel,
            text="👁️ Preview Processing",
            command=self.preview_preprocessing,
            font=("Arial", 12),
            bg='#9C27B0',
            fg='white',
            padx=20,
            pady=10,
            state=tk.DISABLED
        )
        self.preview_btn.pack(side=tk.LEFT, padx=5)

        self.convert_btn = tk.Button(
            button_panel,
            text="🔄 Convert to Text",
            command=self.convert_to_text,
            font=("Arial", 12),
            bg='#2196F3',
            fg='white',
            padx=20,
            pady=10,
            state=tk.DISABLED
        )
        self.convert_btn.pack(side=tk.LEFT, padx=5)

        self.save_btn = tk.Button(
            button_panel,
            text="💾 Save Text",
            command=self.save_text,
            font=("Arial", 12),
            bg='#FF9800',
            fg='white',
            padx=20,
            pady=10,
            state=tk.DISABLED
        )
        self.save_btn.pack(side=tk.LEFT, padx=5)

        self.clear_btn = tk.Button(
            button_panel,
            text="🗑️ Clear All",
            command=self.clear_all,
            font=("Arial", 12),
            bg='#f44336',
            fg='white',
            padx=20,
            pady=10
        )
        self.clear_btn.pack(side=tk.LEFT, padx=5)

        # Status bar + progress
        self.status_var = tk.StringVar()
        self.status_var.set("Ready")
        self.status_bar = tk.Label(
            self.root,
            textvariable=self.status_var,
            bg='#1e1e1e',
            fg='white',
            anchor=tk.W,
            padx=10,
            pady=5
        )
        self.status_bar.pack(side=tk.BOTTOM, fill=tk.X)

        self.progress = ttk.Progressbar(self.root, mode='indeterminate')

    def select_file(self):
        file_types = [
            ("Image/PDF files", "*.png *.jpg *.jpeg *.bmp *.tiff *.webp *.pdf"),
            ("All files", "*.*")
        ]
        self.image_path = filedialog.askopenfilename(title="Select Image or PDF", filetypes=file_types)
        self.pdf_pages = None

        if self.image_path:
            if self.image_path.lower().endswith(".pdf"):
                self.handle_pdf(self.image_path)
            else:
                self.original_image = Image.open(self.image_path)
                self.display_image(self.original_image)
                self.convert_btn.config(state=tk.NORMAL)
                self.preview_btn.config(state=tk.NORMAL)
                self.status_var.set(f"Image loaded: {os.path.basename(self.image_path)}")

    def handle_pdf(self, pdf_path):
        try:
            # Try extracting text directly
            doc = fitz.open(pdf_path)
            text_content = ""
            for page in doc:
                text_content += page.get_text()
            doc.close()

            if text_content.strip():
                self.text_output.delete(1.0, tk.END)
                self.text_output.insert(1.0, text_content)
                self.confidence_var.set("Confidence: 100% (direct text)")
                self.save_btn.config(state=tk.NORMAL)
                self.status_var.set("PDF text extracted successfully!")
            else:
                # Scanned PDF → convert pages to images
                pages = convert_from_path(pdf_path, dpi=300)
                if pages:
                    self.original_image = pages[0]
                    self.display_image(self.original_image)
                    self.pdf_pages = pages
                    self.convert_btn.config(state=tk.NORMAL)
                    self.preview_btn.config(state=tk.NORMAL)
                    self.status_var.set(f"Scanned PDF detected: {len(pages)} pages (preview: page 1)")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to process PDF: {str(e)}")

    def preprocess_image(self, image):
        img_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        gray = cv2.cvtColor(img_cv, cv2.COLOR_BGR2GRAY)
        if self.denoise.get():
            gray = cv2.fastNlMeansDenoising(gray)
        if self.deskew.get():
            gray = self.deskew_image(gray)
        if self.threshold.get():
            _, gray = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
        processed_pil = Image.fromarray(gray)
        if self.enhance_contrast.get():
            processed_pil = ImageEnhance.Contrast(processed_pil).enhance(1.5)
        if self.enhance_sharpness.get():
            processed_pil = ImageEnhance.Sharpness(processed_pil).enhance(2.0)
        return processed_pil

    def deskew_image(self, image):
        coords = np.column_stack(np.where(image > 0))
        if len(coords) == 0:
            return image
        angle = cv2.minAreaRect(coords)[-1]
        if angle < -45:
            angle = -(90 + angle)
        else:
            angle = -angle
        if abs(angle) > 0.5:
            (h, w) = image.shape[:2]
            M = cv2.getRotationMatrix2D((w // 2, h // 2), angle, 1.0)
            return cv2.warpAffine(image, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        return image

    def preview_preprocessing(self):
        if not self.original_image:
            return
        try:
            self.preprocessed_image = self.preprocess_image(self.original_image)
            self.display_image(self.preprocessed_image)
            self.status_var.set("Showing preprocessed image preview")
        except Exception as e:
            messagebox.showerror("Error", f"Preprocessing failed: {str(e)}")

    def display_image(self, img):
        try:
            img_copy = img.copy()
            img_copy.thumbnail((400, 300), Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(img_copy)
            self.image_label.config(image=photo, text="")
            self.image_label.image = photo
        except Exception as e:
            messagebox.showerror("Error", f"Failed to display image: {str(e)}")

    def convert_to_text(self):
        if not self.image_path:
            messagebox.showwarning("Warning", "Please select a file first!")
            return
        self.progress.pack(side=tk.BOTTOM, fill=tk.X, before=self.status_bar)
        self.progress.start(10)
        self.status_var.set("Converting to text...")
        self.convert_btn.config(state=tk.DISABLED)
        thread = Thread(target=self.perform_ocr)
        thread.start()

    def perform_ocr(self):
        try:
            if self.pdf_pages:  # Multi-page scanned PDF
                text_all = []
                confidences_all = []
                for page in self.pdf_pages:
                    image = self.preprocess_image(page)
                    config = f'--oem 3 --psm {self.psm_var.get()} -l {self.language_var.get()}'
                    data = pytesseract.image_to_data(image, config=config, output_type=pytesseract.Output.DICT)
                    text_all.append(self.reconstruct_text(data))
                    confidences = [int(c) for c in data['conf'] if int(c) > 0]
                    if confidences:
                        confidences_all.extend(confidences)
                final_text = "\n\n".join(text_all)
                avg_confidence = sum(confidences_all) / len(confidences_all) if confidences_all else 0
            else:
                image = self.preprocessed_image if self.preprocessed_image else self.preprocess_image(self.original_image)
                config = f'--oem 3 --psm {self.psm_var.get()} -l {self.language_var.get()}'
                data = pytesseract.image_to_data(image, config=config, output_type=pytesseract.Output.DICT)
                final_text = self.reconstruct_text(data)
                confidences = [int(c) for c in data['conf'] if int(c) > 0]
                avg_confidence = sum(confidences) / len(confidences) if confidences else 0
            self.root.after(0, self.update_text_output, final_text, avg_confidence)
        except Exception as e:
            self.root.after(0, self.show_error, str(e))

    def reconstruct_text(self, data):
        lines = {}
        for i in range(len(data['text'])):
            if int(data['conf'][i]) > 30:
                text = data['text'][i].strip()
                if text:
                    line_num = data['line_num'][i]
                    if line_num not in lines:
                        lines[line_num] = []
                    lines[line_num].append((data['left'][i], text))
        result_lines = []
        for line_num in sorted(lines.keys()):
            words = sorted(lines[line_num], key=lambda x: x[0])
            line_text = ' '.join([w[1] for w in words])
            result_lines.append(line_text)
        return '\n'.join(result_lines)

    def update_text_output(self, text, confidence):
        self.text_output.delete(1.0, tk.END)
        self.text_output.insert(1.0, text)
        self.confidence_var.set(f"Confidence: {confidence:.1f}%")
        self.progress.stop()
        self.progress.pack_forget()
        self.status_var.set("Conversion complete!")
        self.convert_btn.config(state=tk.NORMAL)
        self.save_btn.config(state=tk.NORMAL)

    def show_error(self, msg):
        self.progress.stop()
        self.progress.pack_forget()
        self.status_var.set("Conversion failed!")
        self.convert_btn.config(state=tk.NORMAL)
        messagebox.showerror("Error", f"OCR failed: {msg}")

    def save_text(self):
        text = self.text_output.get(1.0, tk.END).strip()
        if not text:
            messagebox.showwarning("Warning", "No text to save!")
            return
        file_path = filedialog.asksaveasfilename(defaultextension=".txt", filetypes=[("Text files", "*.txt")])
        if file_path:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(text)
            self.status_var.set(f"Text saved: {os.path.basename(file_path)}")
            messagebox.showinfo("Success", "Text saved successfully!")

    def clear_all(self):
        self.image_path = None
        self.original_image = None
        self.preprocessed_image = None
        self.pdf_pages = None
        self.image_label.config(image='', text="No image/PDF selected")
        self.text_output.delete(1.0, tk.END)
        self.convert_btn.config(state=tk.DISABLED)
        self.preview_btn.config(state=tk.DISABLED)
        self.save_btn.config(state=tk.DISABLED)
        self.confidence_var.set("Confidence: N/A")
        self.status_var.set("Ready")

def main():
    try:
        pytesseract.get_tesseract_version()
    except Exception:
        root = tk.Tk()
        root.withdraw()
        messagebox.showerror("Error", "Tesseract is not installed or not in PATH.")
        return
    root = tk.Tk()
    app = ImageToTextConverter(root)
    root.mainloop()

if __name__ == "__main__":
    main()
