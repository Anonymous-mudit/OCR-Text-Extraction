<div align="center">

# OCR Text Extractor

### OCR-based Desktop Application built with Python

<p align="center">
<img src="https://readme-typing-svg.demolab.com?font=Inter&weight=500&size=22&duration=3500&pause=1000&center=true&vCenter=true&width=700&lines=Image+to+Text+Conversion;PDF+Text+Extraction;OCR+Powered+Desktop+Application" />
</p>

<p>

![Python](https://img.shields.io/badge/Python-3.x-blue?style=flat-square&logo=python)
![Tkinter](https://img.shields.io/badge/Tkinter-GUI-green?style=flat-square)
![OpenCV](https://img.shields.io/badge/OpenCV-Image%20Processing-red?style=flat-square&logo=opencv)
![Tesseract OCR](https://img.shields.io/badge/Tesseract-OCR-orange?style=flat-square)
![PyMuPDF](https://img.shields.io/badge/PyMuPDF-PDF-blueviolet?style=flat-square)

</p>

</div>

---

# Overview

Enhanced Image & PDF to Text Converter is a desktop application developed using Python and Tkinter that extracts text from images and PDF documents using Optical Character Recognition (OCR).

The application includes multiple image preprocessing techniques to improve OCR accuracy and provides an interactive graphical interface for configuring OCR settings, previewing processed images, and saving extracted text.

---

# Features

- Image to Text Conversion
- PDF Text Extraction
- Automatic Detection of Text-based and Scanned PDFs
- Image Preprocessing
- Contrast Enhancement
- Sharpness Enhancement
- Noise Removal
- Binary Thresholding
- Deskew Correction
- OCR Language Selection
- Adjustable Page Segmentation Modes
- Processing Preview
- Confidence Score Display
- Save Extracted Text as TXT
- Responsive Desktop Interface

---

# Technologies Used

| Category | Technology |
|-----------|------------|
| Language | Python |
| GUI | Tkinter |
| OCR | Tesseract OCR |
| Image Processing | OpenCV |
| Image Library | Pillow |
| PDF Processing | PyMuPDF |
| PDF to Image | pdf2image |
| Numerical Computing | NumPy |

---

# OCR Workflow

```text
Image / PDF
      │
      ▼
Image Preprocessing
      │
      ├── Contrast Enhancement
      ├── Sharpness Enhancement
      ├── Denoising
      ├── Thresholding
      └── Deskew Correction
      │
      ▼
Tesseract OCR
      │
      ▼
Text Reconstruction
      │
      ▼
Confidence Calculation
      │
      ▼
Extracted Text Output
```

---

# Installation

Clone the repository

```bash
git clone https://github.com/Anonymous-mudit/image-pdf-text-converter.git
```

Navigate to the project

```bash
cd image-pdf-text-converter
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

---

# Supported File Formats

### Images

- PNG
- JPG
- JPEG
- BMP
- TIFF
- WebP

### Documents

- PDF

---

# OCR Configuration

The application allows users to customize OCR settings including:

- OCR Language
- Page Segmentation Mode (PSM)
- Contrast Enhancement
- Sharpness Enhancement
- Noise Removal
- Binary Thresholding
- Deskew Correction

---

# Project Structure

```text
project/
│
├── app.py
├── requirements.txt
├── uploads/
├── output/
├── assets/
└── README.md
```

---

# Current Capabilities

- OCR for images
- OCR for scanned PDFs
- Direct extraction from text-based PDFs
- Image preprocessing
- OCR confidence calculation
- Multi-page PDF support
- Save extracted text
- GUI-based workflow

---

# Future Improvements

- Batch document processing
- Export to DOCX and PDF
- Multiple OCR engine support
- Dark/Light theme
- Searchable PDF generation
- Table detection
- Handwritten text recognition
- Multi-language interface

---

# Learning Outcomes

This project helped me gain practical experience with:

- Optical Character Recognition
- Image preprocessing techniques
- Desktop application development
- PDF processing
- Threading in Python
- GUI development using Tkinter
- Integrating third-party OCR libraries

---

# Author

**Mudit Bhardwaj**

GitHub: https://github.com/Anonymous-mudit

LinkedIn: https://www.linkedin.com/in/mudit-bhardwaj/ 

---

<div align="center">

If you found this project useful, consider giving it a ⭐

</div>
