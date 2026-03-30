import re

def clean_text(text):
    if not text:
        return ""
    text = text.lower()
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def extract_skills(description):
    skills_list = [
        "python", "sql", "aws", "docker", "excel",
        "java", "machine learning", "deep learning",
        "tensorflow", "pandas", "numpy"
    ]

    return [s for s in skills_list if s in description.lower()]