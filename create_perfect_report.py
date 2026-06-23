import os
from docx import Document
from docx.shared import Inches, Pt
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
    
    # Part 1: Environment Setup
    doc.add_heading('PART 1: Environment Setup', level=1)
    doc.add_paragraph("Commands executed to create virtual environment, install dependencies, and start the project:", style='Normal')
    code_p = doc.add_paragraph()
    code_p.add_run("python -m venv venv\nvenv\\Scripts\\activate\npip install django djangorestframework\ndjango-admin startproject HealthCarePortal\ncd HealthCarePortal\npython manage.py startapp appointments\npython manage.py runserver").font.name = 'Courier New'
    
    # Part 2: Home Page
    doc.add_heading('PART 2: Home Page Design', level=1)
    doc.add_paragraph("A responsive homepage designed with Bootstrap 5. Highlights include a dynamic hero section and glassmorphism cards.")
    home_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\home_page_1782205268359.png"
    if os.path.exists(home_img): doc.add_picture(home_img, width=Inches(6.0))
        
    doc.add_page_break()
    
    # Part 3: Views & URLs
    doc.add_heading('PART 3: Django Views & URLs', level=1)
    doc.add_paragraph("Key routing and template rendering logic (views.py snippet):")
    code_p = doc.add_paragraph()
    code_p.add_run("def home_view(request):\n    return render(request, 'index.html')\n\ndef doctors_view(request):\n    return render(request, 'doctors.html', {'doctors': DOCTORS})").font.name = 'Courier New'
    
    doc.add_paragraph("Doctors Page Screenshot:")
    doc_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\doctors_page_1782205279919.png"
    if os.path.exists(doc_img): doc.add_picture(doc_img, width=Inches(6.0))

    doc.add_paragraph("Contact Page Screenshot:")
    con_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\contact_page_1782205308844.png"
    if os.path.exists(con_img): doc.add_picture(con_img, width=Inches(6.0))
        
    doc.add_page_break()
    
    # Part 4 & 5: Models & Admin
    doc.add_heading('PART 4 & 5: Database Models & Admin Panel', level=1)
    doc.add_paragraph("Database Model (models.py):")
    code_p = doc.add_paragraph()
    code_p.add_run("class Appointment(models.Model):\n    patient_name = models.CharField(max_length=200)\n    email = models.EmailField()\n    doctor_name = models.CharField(max_length=200)\n    appointment_date = models.DateField()\n    symptoms = models.TextField()").font.name = 'Courier New'
    
    doc.add_paragraph("Migration Commands:")
    code_p = doc.add_paragraph()
    code_p.add_run("python manage.py makemigrations\npython manage.py migrate\npython manage.py createsuperuser").font.name = 'Courier New'
    
    admin_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\admin_panel_1782203578221.png"
    if os.path.exists(admin_img): doc.add_picture(admin_img, width=Inches(6.0))
        
    doc.add_page_break()
    
    # Part 6 & 8: CRUD
    doc.add_heading('PART 6 & 8: CRUD Operations & Optional Features', level=1)
    doc.add_paragraph("Search Appointment by Patient Name, Filter Appointments by Date, and CRUD implementation.")
    appt_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\appointments_page_1782205293450.png"
    if os.path.exists(appt_img): doc.add_picture(appt_img, width=Inches(6.0))
        
    doc.add_page_break()
    
    # Part 7: REST API
    doc.add_heading('PART 7: REST API Development', level=1)
    doc.add_paragraph("REST API Implementation (serializers.py & api_urls.py):")
    code_p = doc.add_paragraph()
    code_p.add_run("class AppointmentSerializer(serializers.ModelSerializer):\n    class Meta:\n        model = Appointment\n        fields = '__all__'\n\nurlpatterns = [\n    path('appointments/', views.api_appointments_list_create),\n    path('appointments/<int:pk>/', views.api_appointment_detail),\n]").font.name = 'Courier New'
    
    api_img = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\api_page_1782203591505.png"
    if os.path.exists(api_img): doc.add_picture(api_img, width=Inches(6.0))

    output_path = r"C:\Users\DELL\Downloads\web sessional\Muhammad Ubaidullah, uw-23-cy-bs-025_Final.docx"
    doc.save(output_path)
    print(f"Report generated: {output_path}")

if __name__ == '__main__':
    main()
