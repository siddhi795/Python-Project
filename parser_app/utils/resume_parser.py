import re
import pdfplumber
import docx
import spacy

nlp = spacy.load("en_core_web_sm")

SKILLS_DB = [
    "python", "django", "flask", "java", "c++", "sql", "postgresql",
    "html", "css", "javascript", "react", "node", "aws", "docker",
    "machine learning", "deep learning", "data science"
]

def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            if page.extract_text():
                text += page.extract_text() + "\n"
    return text


def extract_text_from_docx(file_path):
    doc = docx.Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])


def extract_email(text):
    match = re.search(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+", text)
    return match.group(0) if match else None


def extract_phone(text):
    match = re.search(r"\+?\d[\d -]{8,15}\d", text)
    return match.group(0) if match else None


def extract_name(text):
    doc = nlp(text)
    for ent in doc.ents:
        if ent.label_ == "PERSON":
            return ent.text
    return None


def extract_skills(text):
    text_lower = text.lower()
    found_skills = []

    for skill in SKILLS_DB:
        if skill.lower() in text_lower:
            found_skills.append(skill)

    return ", ".join(set(found_skills))


def extract_education(text):
    education_keywords = ["b.tech", "m.tech", "bachelor", "master", "degree", "b.sc", "m.sc", "phd"]
    lines = text.split("\n")

    edu_lines = []
    for line in lines:
        for word in education_keywords:
            if word in line.lower():
                edu_lines.append(line.strip())

    return "\n".join(set(edu_lines))


def extract_experience(text):
    experience_keywords = ["experience", "worked", "company", "intern", "project"]
    lines = text.split("\n")

    exp_lines = []
    for line in lines:
        for word in experience_keywords:
            if word in line.lower():
                exp_lines.append(line.strip())

    return "\n".join(set(exp_lines))


def parse_resume(file_path):
    if file_path.endswith(".pdf"):
        text = extract_text_from_pdf(file_path)
    elif file_path.endswith(".docx"):
        text = extract_text_from_docx(file_path)
    else:
        return None

    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "education": extract_education(text),
        "experience": extract_experience(text),
    }