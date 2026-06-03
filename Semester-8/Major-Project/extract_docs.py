from docx import Document
import sys

# Extract from Deesha's report
try:
    doc = Document('Deesha\'s Report.docx')
    print("=== DEESHA'S REPORT STRUCTURE ===\n")
    for para in doc.paragraphs:
        if para.text.strip():
            print(para.text)
except Exception as e:
    print(f"Error reading Deesha's Report: {e}")
