import os
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def add_code_file(doc, title, filepath):
    doc.add_heading(title, level=3)
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            code = f.read()
            p = doc.add_paragraph()
            p.add_run(code).font.name = 'Courier New'
            p.style.font.size = Pt(9)
    except Exception as e:
        doc.add_paragraph(f"Error reading file: {e}")

doc = Document()
doc.add_heading('Smart Healthcare Appointment Management System', 0)
doc.add_heading('Complete Lab Report', 1)

doc.add_paragraph("Course Code: CYS-463L")
doc.add_paragraph("Course Title: WEB Engineering (LAB)")

doc.add_heading('Part 1 - Environment Setup', level=2)
doc.add_paragraph("Virtual Environment created and activated. Django and Django REST Framework installed. Project and App created. SQLite database configured.")

doc.add_heading('Part 2 - Screenshots of the Application', level=2)
doc.add_paragraph("Below are the screenshots of all pages with the updated dashboard color theme (purple/pink aesthetic).")

screenshots = [
    ("Home Page", r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\home_page_1782205268359.png"),
    ("Doctors Page", r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\doctors_page_1782205279919.png"),
    ("Appointments Page (CRUD & Search/Filter)", r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\appointments_page_1782205293450.png"),
    ("Contact Page", r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\contact_page_1782205308844.png"),
    ("Django Admin Panel", r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\admin_panel_1782203578221.png"),
    ("REST API Browsable View", r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\api_page_1782203591505.png")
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
doc.add_heading('Part 3 - Source Code Implementation', level=2)
doc.add_paragraph("The following section contains all the source code implemented for the project, including Views, Models, Templates, URLs, REST APIs, and CSS.")

base_path = r"C:\Users\DELL\Downloads\web sessional\HealthCarePortal"

add_code_file(doc, "appointments/models.py (Database Model)", os.path.join(base_path, "appointments", "models.py"))
add_code_file(doc, "appointments/views.py (Django Views & API Views)", os.path.join(base_path, "appointments", "views.py"))
add_code_file(doc, "appointments/urls.py (App URLs)", os.path.join(base_path, "appointments", "urls.py"))
add_code_file(doc, "appointments/api_urls.py (REST API URLs)", os.path.join(base_path, "appointments", "api_urls.py"))
add_code_file(doc, "appointments/serializers.py (REST API Serializers)", os.path.join(base_path, "appointments", "serializers.py"))
add_code_file(doc, "appointments/admin.py (Admin Panel Config)", os.path.join(base_path, "appointments", "admin.py"))
add_code_file(doc, "HealthCarePortal/urls.py (Project URLs)", os.path.join(base_path, "HealthCarePortal", "urls.py"))
add_code_file(doc, "static/css/style.css (Custom Dashboard Theme)", os.path.join(base_path, "static", "css", "style.css"))

doc.add_heading('Templates (HTML)', level=2)
add_code_file(doc, "templates/base.html", os.path.join(base_path, "templates", "base.html"))
add_code_file(doc, "templates/index.html (Home Page)", os.path.join(base_path, "templates", "index.html"))
add_code_file(doc, "templates/doctors.html (Doctors Page)", os.path.join(base_path, "templates", "doctors.html"))
add_code_file(doc, "templates/appointments.html (Appointments & CRUD)", os.path.join(base_path, "templates", "appointments.html"))
add_code_file(doc, "templates/appointment_form.html (Update Form)", os.path.join(base_path, "templates", "appointment_form.html"))
add_code_file(doc, "templates/contact.html (Contact Page)", os.path.join(base_path, "templates", "contact.html"))

doc.add_page_break()
doc.add_heading('Part 8 - Optional Features Completed', level=2)
doc.add_paragraph("1. Search Appointment by Patient Name (Implemented in appointments page view)")
doc.add_paragraph("2. Filter Appointments by Date (Implemented in appointments page view)")
doc.add_paragraph("3. Doctor Availability Status (Implemented with custom badges in doctors page)")

doc.save(r"C:\Users\DELL\Downloads\web sessional\Comprehensive_Lab_Report.docx")
print("Comprehensive report generated successfully at C:\\Users\\DELL\\Downloads\\web sessional\\Comprehensive_Lab_Report.docx")
