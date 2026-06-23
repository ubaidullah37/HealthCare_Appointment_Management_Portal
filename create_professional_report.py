import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def main():
    doc = Document()
    
    # Title Page
    title = doc.add_heading('Smart Healthcare Appointment Management System', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    subtitle = doc.add_paragraph('End Semester LAB Sessional (Spring-2026)')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    doc.add_paragraph('\n')
    
    student_info = doc.add_paragraph()
    student_info.add_run('Name: ').bold = True
    student_info.add_run('Muhammad Ubaidullah\n')
    student_info.add_run('Registration No: ').bold = True
    student_info.add_run('uw-23-cy-bs-025\n')
    student_info.add_run('Course Code: ').bold = True
    student_info.add_run('CYS-463L\n')
    student_info.add_run('Course Title: ').bold = True
    student_info.add_run('WEB Engineering (LAB)\n')
    student_info.add_run('Discipline/Semester: ').bold = True
    student_info.add_run('BSCYS 6(N)')
    
    doc.add_page_break()
    
    # Part 1
    doc.add_heading('PART 1: Environment Setup', level=1)
    doc.add_paragraph("A virtual environment was created and activated successfully. Django and Django REST Framework were installed. The project 'HealthCarePortal' and the app 'appointments' were initialized. The SQLite database was configured and the development server is running on port 8000.")
    
    # Part 2
    doc.add_heading('PART 2: Home Page Design', level=1)
    doc.add_paragraph("A responsive homepage was designed using Bootstrap 5 and custom CSS. It includes a modern navigation bar, a hero section with gradient text, interactive 'Services' cards with hover effects, and a footer section. The theme was updated to a vibrant purple and pink color scheme.")
    home_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\home_page_1782205268359.png"
    if os.path.exists(home_img):
        doc.add_picture(home_img, width=Inches(6.0))
        
    doc.add_page_break()
    
    # Part 3
    doc.add_heading('PART 3: Django Views, URLs and Templates', level=1)
    doc.add_paragraph("Views were created in 'views.py' to handle routing for the Home, Doctors, Appointments, and Contact pages. URLs were configured in both the project and app levels. Django Template Engine was used with a 'base.html' layout to render all pages efficiently.")
    
    doc.add_heading('Doctors Page', level=2)
    doc.add_paragraph("Displays all available doctors dynamically passed from the view.")
    doctors_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\doctors_page_1782205279919.png"
    if os.path.exists(doctors_img):
        doc.add_picture(doctors_img, width=Inches(6.0))
        
    doc.add_heading('Contact Page', level=2)
    contact_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\contact_page_1782205308844.png"
    if os.path.exists(contact_img):
        doc.add_picture(contact_img, width=Inches(6.0))
        
    doc.add_page_break()
    
    # Part 4 & 5
    doc.add_heading('PART 4 & 5: Database Models & Admin Panel', level=1)
    doc.add_paragraph("An 'Appointment' model was created with fields for Patient Name, Email, Doctor Name, Date, and Symptoms. Migrations were executed successfully. The model was registered in the Django Admin Panel, and a superuser was created to manage the records.")
    admin_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\admin_panel_1782203578221.png"
    if os.path.exists(admin_img):
        doc.add_picture(admin_img, width=Inches(6.0))
        
    doc.add_page_break()
    
    # Part 6 & 8
    doc.add_heading('PART 6 & 8: CRUD Operations & Optional Features', level=1)
    doc.add_paragraph("Complete CRUD functionality was implemented on the Appointments page. Users can Add, View, Update, and Delete appointments. Success and error messages are displayed using Bootstrap alerts.")
    doc.add_paragraph("Optional Features Implemented:", style='List Bullet')
    doc.add_paragraph("Search Appointment by Patient Name", style='List Bullet')
    doc.add_paragraph("Filter Appointments by Date", style='List Bullet')
    doc.add_paragraph("Doctor Availability Status (Shown on Doctors page)", style='List Bullet')
    
    appt_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\appointments_page_1782205293450.png"
    if os.path.exists(appt_img):
        doc.add_picture(appt_img, width=Inches(6.0))
        
    doc.add_page_break()
    
    # Part 7
    doc.add_heading('PART 7: REST API Development', level=1)
    doc.add_paragraph("Django REST Framework was utilized to create API endpoints for the Appointment module. A ModelSerializer was built to return JSON responses. The endpoints support GET, POST, PUT, and DELETE HTTP methods.")
    api_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\api_page_1782203591505.png"
    if os.path.exists(api_img):
        doc.add_picture(api_img, width=Inches(6.0))
        
    # Save document
    output_path = r"C:\Users\DELL\Downloads\web sessional\Muhammad Ubaidullah, uw-23-cy-bs-025.docx"
    doc.save(output_path)
    print(f"Professional report successfully generated at: {output_path}")

if __name__ == '__main__':
    main()
