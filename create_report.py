import os
import subprocess
import sys

def install(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

try:
    import docx
except ImportError:
    install('python-docx')
    import docx

from docx import Document
from docx.shared import Inches, Pt

doc = Document()
doc.add_heading('Smart Healthcare Appointment Management System', 0)
doc.add_heading('Complete Lab Report', 1)

doc.add_paragraph("Course Code: CYS-463L")
doc.add_paragraph("Course Title: WEB Engineering (LAB)")

doc.add_heading('Screenshots with New Dashboard Color Theme', level=2)

screenshots = [
    ("Home Page", r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\home_page_1782205268359.png"),
    ("Doctors Page", r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\doctors_page_1782205279919.png"),
    ("Appointments Page", r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\appointments_page_1782205293450.png"),
    ("Contact Page", r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\contact_page_1782205308844.png")
]

for title, path in screenshots:
    doc.add_heading(title, level=3)
    if os.path.exists(path):
        try:
            doc.add_picture(path, width=Inches(6.0))
        except Exception as e:
            doc.add_paragraph(f"Could not load screenshot: {e}")
    else:
        doc.add_paragraph(f"Screenshot not found at {path}")

doc.add_page_break()
doc.add_heading('Source Code Highlights', level=2)
doc.add_paragraph("All files were updated for the new purple/pink dashboard theme. Below are highlights of the implementation.")

doc.save(r"C:\Users\DELL\Downloads\web sessional\Lab_Report_Final.docx")
print("Report generated successfully at C:\\Users\\DELL\\Downloads\\web sessional\\Lab_Report_Final.docx")
