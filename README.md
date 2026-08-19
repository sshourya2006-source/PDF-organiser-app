# 📚 PDF Organiser

A powerful and user-friendly **PDF management application** built with **Python, Streamlit, and pypdf**. PDF Organiser provides an easy interface for managing PDF documents directly from your browser without requiring external cloud services.

## 🚀 Features

* 📎 **Merge PDFs** — Combine multiple PDF files into a single document.
* 🔀 **Reorder Pages** — Change the order of pages easily.
* 🗑️ **Delete Pages** — Remove unwanted pages by creating a custom page sequence.
* 🔄 **Rotate Pages** — Rotate selected pages by 90°, 180°, or 270°.
* ✂️ **Split PDFs** — Split a PDF into individual pages or custom page ranges.
* 📄 **Extract Pages** — Extract specific pages from a PDF into a new document.
* ℹ️ **PDF Information** — View page count, file size, title, author, subject, and creator information.
* 📦 **ZIP Downloads** — Download multiple split PDFs conveniently as a ZIP archive.
* 💻 **Local Processing** — Process documents through the local Streamlit application without requiring a separate backend.

## 🛠️ Technologies Used

* **Python**
* **Streamlit**
* **pypdf**
* **HTML/CSS** through Streamlit's interface
* **ZIP/File handling**

## 📂 Project Structure

```text
pdf_organiser_app/
│
├── app.py
├── requirements.txt
├── README.md
├── run.bat
└── run.sh
```

## ⚙️ Installation

Clone the repository and navigate to the project directory:

```bash
git clone <your-repository-url>
cd pdf_organiser_app
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Run the application:

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🎯 Project Goal

The goal of PDF Organiser is to provide a simple, practical, and efficient tool for everyday PDF management tasks. It is designed as a beginner-friendly Python project while demonstrating real-world concepts such as file handling, PDF manipulation, web application development, and interactive user interfaces.

## 🔮 Future Improvements

* PDF compression
* PDF preview and thumbnails
* Drag-and-drop page reordering
* Password-protected PDF support
* PDF watermarking
* PDF-to-image conversion
* Image-to-PDF conversion
* Dark/light theme controls
* Improved page previews
* Cloud storage integration

## 👨‍💻 Author

**Shourya Sharma**

Built as a Python/Streamlit project to demonstrate practical application development and PDF automation.
