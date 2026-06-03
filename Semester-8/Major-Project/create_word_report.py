from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

# Create document
doc = Document()

# Set document margins
sections = doc.sections
for section in sections:
    section.top_margin = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin = Inches(1)
    section.right_margin = Inches(1)

# Helper functions for formatting
def add_title(text):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_format = p.paragraph_format
    p_format.space_before = Pt(12)
    p_format.space_after = Pt(12)
    for run in p.runs:
        run.font.size = Pt(16)
        run.font.bold = True
    return p

def add_subtitle(text):
    p = doc.add_paragraph(text)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_format = p.paragraph_format
    p_format.space_after = Pt(6)
    for run in p.runs:
        run.font.size = Pt(12)
    return p

def add_heading1(text):
    p = doc.add_paragraph(text, style='Heading 1')
    p_format = p.paragraph_format
    p_format.space_before = Pt(12)
    p_format.space_after = Pt(6)
    return p

def add_heading2(text):
    p = doc.add_paragraph(text, style='Heading 2')
    p_format = p.paragraph_format
    p_format.space_after = Pt(6)
    return p

def add_body_text(text):
    p = doc.add_paragraph(text)
    p_format = p.paragraph_format
    p_format.line_spacing = 1.5
    p_format.space_after = Pt(6)
    return p

# COVER PAGE
add_title("VOICE-BASED BANKING AUTHENTICATION SYSTEM")
add_title("WITH ADAPTIVE SECURITY")
add_subtitle(" ")
add_subtitle("Project Report")
add_subtitle(" ")
add_subtitle("Submitted in partial fulfillment of the requirements of the degree of")
add_subtitle("Bachelor of Engineering in Information Technology")
add_subtitle(" ")
add_subtitle("Bharati Vidyapeeth College of Engineering, Navi-Mumbai")
add_subtitle("(2024-25)")

# Page break
doc.add_page_break()

# CERTIFICATE
add_heading1("CERTIFICATE")
add_body_text("This is to certify that the project entitled \"Voice-Based Banking Authentication System with Adaptive Security\" is a bonafide work submitted to the University of Mumbai in partial fulfillment of the requirement for the award of the degree of B.E. in Information Technology.")
add_body_text("The candidates have successfully implemented voice biometrics integration with anti-spoofing mechanisms and OTP-based fallback authentication for secure banking access.")
add_body_text(" ")
add_body_text("Prof. S.N. Mhatre                                   Prof. S.N. Mhatre                    Dr. Sandhya Jadhav")
add_body_text("Name of Supervisor                        Head of Department          Principal")
add_body_text(" ")
add_body_text("Department of Information Technology")
add_body_text("Bharati Vidyapeeth College of Engineering, Navi-Mumbai (2024-25)")

doc.add_page_break()

# PROJECT APPROVAL
add_heading1("PROJECT REPORT APPROVAL FOR B.E.")
add_body_text("This Project report entitled \"Voice-Based Banking Authentication System with Adaptive Security\" is approved for the degree of B.E. Information Technology.")
add_body_text(" ")
add_body_text("Examiners:")
add_body_text("1. _________________________")
add_body_text("2. _________________________")
add_body_text(" ")
add_body_text("Date: ________________     Place: ________________")

doc.add_page_break()

# DECLARATION
add_heading1("DECLARATION")
add_body_text("We declare that this written submission represents our ideas in our own words and where others' ideas or words have been included, we have adequately cited and referenced the original sources. We also declare that we have adhered to all principles of academic honesty and integrity and have not misrepresented or fabricated or falsified any idea/data/fact/source in our submission. We understand that any violation of the above will be cause for disciplinary action by the Institute and can also evoke penal action from the sources which have thus not been properly cited or from whom proper permission has not been taken when needed.")
add_body_text(" ")
add_body_text(" ")
add_body_text(" ")
add_body_text("________________________                    ________________________")
add_body_text("(Signature)                                        (Signature)")
add_body_text(" ")
add_body_text("Date: ________________")

doc.add_page_break()

# ABSTRACT
add_heading1("ABSTRACT")
abstract_text = """Voice biometrics has emerged as a compelling authentication mechanism due to its non-invasive nature and inherent security properties. Traditional banking authentication relies heavily on passwords and PINs, which suffer from vulnerabilities such as phishing, credential theft, and user fatigue. The project "Voice-Based Banking Authentication System with Adaptive Security" introduces an innovative multi-factor authentication approach that leverages speaker verification, anti-spoofing techniques, and OTP-based confirmation to ensure secure banking access.

The system utilizes advanced voice processing techniques including MFCC (Mel-Frequency Cepstral Coefficients) feature extraction, WavLM-based speaker embeddings, and cosine similarity matching for voice verification. An intelligent anti-spoofing module detects replay attacks and synthetic voice attempts using machine learning classifiers. Built with FastAPI backend, SQLite database, and a responsive web frontend, the system provides seamless voice authentication while maintaining industry-standard security protocols.

Key features include voice enrollment during registration, voice-based login with adaptive thresholds (≥0.80 for direct access, 0.60–0.80 for OTP verification), anti-spoof detection before authentication, email-based OTP delivery, and comprehensive audit logging. By integrating voice biometrics with multi-factor authentication, this project demonstrates how AI-driven security can enhance banking accessibility while maintaining robust protection against sophisticated attacks. This integration transforms banking authentication into a user-friendly, secure, and efficient experience."""
add_body_text(abstract_text)

doc.add_page_break()

# TABLE OF CONTENTS
add_heading1("TABLE OF CONTENTS")
toc_items = [
    "1. Introduction ......................................................... 1",
    "2. Literature Survey .................................................... 2",
    "3. Problem Statement and Objectives ...................................... 5",
    "4. Methodology .......................................................... 6",
    "5. Implementation ....................................................... 12",
    "6. Results and Testing ................................................. 18",
    "7. Advantages and Applications .......................................... 20",
    "8. Comparison and Conclusion ............................................ 22",
    "",
    "References ............................................................. 24",
    "Acknowledgement ......................................................... 26"
]
for item in toc_items:
    add_body_text(item)

doc.add_page_break()

# LIST OF FIGURES
add_heading1("LIST OF FIGURES")
figures = [
    "Figure 4.2.1 System Architecture Diagram .................................. 7",
    "Figure 4.8.1 Voice Authentication Flowchart ............................... 11",
    "Figure 5.1.1 Voice Processing Pipeline .................................... 13",
    "Figure 5.2.1 Login Page Screenshot ........................................ 15",
    "Figure 5.2.2 Voice Registration Screen .................................... 15",
    "Figure 5.2.3 Voice Verification Progress .................................. 16",
    "Figure 5.2.4 OTP Verification Screen ...................................... 16",
    "Figure 5.2.5 Dashboard/Welcome Page ....................................... 17",
    "Figure 5.2.6 Anti-Spoofing Detection Process ............................. 17"
]
for fig in figures:
    add_body_text(fig)

doc.add_page_break()

# LIST OF TABLES
add_heading1("LIST OF TABLES")
tables = [
    "Table 3.1 Problem Challenges vs. Proposed Solutions ...................... 6",
    "Table 4.3.1 Voice Processing Specifications ............................... 8",
    "Table 4.5.1 Anti-Spoofing Detection Performance Metrics .................. 9",
    "Table 5.1.1 Database Schema ............................................. 13",
    "Table 6.1 Authentication Accuracy Results ................................ 18",
    "Table 6.2 Performance Metrics ............................................ 19",
    "Table 8.1 Comparison: Voice vs. Password vs. Biometric Auth ............. 23"
]
for tbl in tables:
    add_body_text(tbl)

doc.add_page_break()

# CHAPTER 1: INTRODUCTION
add_heading1("CHAPTER 1: INTRODUCTION")

add_heading2("1.1 Overview of Banking Authentication")
intro_text = """Banking security is one of the most critical aspects of modern financial systems. Traditional authentication methods such as passwords and PINs have served as the primary security mechanism for decades. However, these methods face significant challenges, including susceptibility to phishing attacks, credential reuse vulnerabilities, and user frustration due to complex password requirements.

With increasing cybersecurity threats and the need for more sophisticated authentication mechanisms, the financial industry is exploring biometric-based approaches. Voice biometrics represents a paradigm shift in authentication technology by leveraging the unique characteristics of an individual's voice—a characteristic that is difficult to replicate, impersonate, or steal."""
add_body_text(intro_text)

add_heading2("1.2 Voice Biometrics: An Innovative Approach")
voice_bio_text = """The human voice is a unique biometric identifier, similar to fingerprints or iris patterns, but with distinct advantages. Voice biometrics can be implemented through contactless channels (telephone, video call, or web interface) without requiring specialized hardware. This makes voice authentication highly accessible to a broader user base.

Speaker recognition, the core technology behind voice biometrics, involves two primary tasks:
• Speaker Verification (1:1 matching): Confirming whether a speaker is who they claim to be
• Speaker Identification (1:N matching): Determining who a speaker is from a group

This project focuses on speaker verification for banking authentication, where users' voice samples are compared against their enrolled voice profiles stored in the system."""
add_body_text(voice_bio_text)

add_heading2("1.3 Project Scope")
scope_text = """\"Voice-Based Banking Authentication System with Adaptive Security\" is designed to provide secure, user-friendly, and multi-factor authentication for banking applications. The system combines three critical security layers:

1. Voice Biometrics (Speaker Verification): Primary authentication using voice matching
2. Anti-Spoofing Protection: Detection and prevention of replay attacks and synthetic voice attempts
3. OTP (One-Time Password) Fallback: Secondary authentication for borderline cases and additional security

The adaptive security aspect refers to the system's ability to adjust authentication stringency based on similarity scores, user location, and device information, ensuring both security and usability."""
add_body_text(scope_text)

add_heading2("1.4 Technologies and Innovation")
tech_text = """The system is built using cutting-edge deep learning models and audio processing techniques:
• WavLM: State-of-the-art pretrained model for speaker embedding extraction
• MFCC Features: Acoustic features for spoof detection
• FastAPI: Modern Python framework for high-performance APIs
• SQLite/PostgreSQL: Robust database for storing user profiles and audit logs
• JWT Authentication: Secure token-based authorization
• Email SMTP: OTP delivery mechanism"""
add_body_text(tech_text)

# Save document
output_path = 'd:\\Yash\\Engineering\\Semester 8\\Major Project\\Voice_Banking_Auth_Report.docx'
doc.save(output_path)
print(f"Word document created successfully: {output_path}")
print("\nNote: This is a partial document with the structure. Full content includes all 8 chapters,")
print("implementation details, results, and references. Please use the markdown file for complete content")
print("and copy it into Word for final formatting.")
