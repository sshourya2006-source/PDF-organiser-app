# PDF Organiser App

A fully working local PDF organiser built with Python, Streamlit, and pypdf.

## Features

- Merge multiple PDF files
- Reorder pages
- Delete pages by omitting them from the new order
- Rotate selected pages
- Split every page into individual PDFs
- Split PDFs into custom page ranges
- Extract selected pages
- View page count, file size, and common PDF metadata
- Download generated PDFs or ZIP archives

## Run on Windows

1. Install Python 3.10+.
2. Open Command Prompt in this folder.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Start the app:

```bash
streamlit run app.py
```

5. Open the local address shown by Streamlit (normally http://localhost:8501).

## Notes

The application processes files in the Streamlit session and does not require a separate database or cloud API.
