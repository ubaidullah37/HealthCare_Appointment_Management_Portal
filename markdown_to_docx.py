import os
import re
from docx import Document
from docx.shared import Inches, Pt

def main():
    doc = Document()
    md_path = r"C:\Users\DELL\.gemini\antigravity-ide\brain\9bee5e07-9140-4753-8db2-c9da03ad787b\walkthrough.md"
    
    with open(md_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Split content by markdown code blocks
    parts = re.split(r'(```.*?```)', content, flags=re.DOTALL)
    
    for part in parts:
        if part.startswith('```'):
            # Handle Code Block
            lines = part.strip().split('\n')
            code = '\n'.join(lines[1:-1])
            p = doc.add_paragraph()
            run = p.add_run(code)
            run.font.name = 'Courier New'
            p.style.font.size = Pt(9)
        else:
            # Handle normal text, headings, and images
            lines = part.split('\n')
            for line in lines:
                line = line.strip()
                if not line:
                    continue
                
                # Headings
                if line.startswith('#'):
                    level = len(line) - len(line.lstrip('#'))
                    text = line.lstrip('#').strip()
                    # docx levels: 0 (Title), 1-9 (Headings)
                    doc_level = min(level, 4)
                    doc.add_heading(text, level=doc_level)
                
                # Images: ![Alt text](path)
                elif line.startswith('![') and '](' in line:
                    match = re.search(r'!\[(.*?)\]\((.*?)\)', line)
                    if match:
                        alt = match.group(1)
                        path = match.group(2)
                        
                        doc.add_paragraph(f"Screenshot: {alt}")
                        if os.path.exists(path):
                            try:
                                doc.add_picture(path, width=Inches(6.0))
                            except Exception as e:
                                doc.add_paragraph(f"Error loading image: {e}")
                        else:
                            doc.add_paragraph(f"[Image not found: {path}]")
                
                # Normal paragraph
                else:
                    doc.add_paragraph(line)
                    
            # Inject Name and Reg No right after the intro part
            if "BSCYS 6(N)" in part:
                doc.add_paragraph("Name: Muhammad Ubaidullah")
                doc.add_paragraph("Registration No: uw-23-cy-bs-025")

    output_path = r"C:\Users\DELL\Downloads\web sessional\Muhammad Ubaidullah, uw-23-cy-bs-025.docx"
    doc.save(output_path)
    print(f"Report successfully generated at: {output_path}")

if __name__ == '__main__':
    main()
