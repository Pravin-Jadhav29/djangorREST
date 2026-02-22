import PyPDF2
import re
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def extract_text_from_pdf(file):
    text = ""
    try:
        reader = PyPDF2.PdfReader(file)
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text.lower()
    except Exception:
        pass
    return text


def calculate_match_score(resume_text, job_description):
    if not resume_text or not job_description:
        return 0.0

    cv = CountVectorizer().fit_transform([resume_text, job_description])
    similarity = cosine_similarity(cv)[0][1]
    return round(similarity * 100, 2)


def find_missing_skills(resume_text, job_description):
    job_words = set(re.findall(r'\b\w+\b', job_description.lower()))
    resume_words = set(re.findall(r'\b\w+\b', resume_text.lower()))

    missing = job_words - resume_words
    filtered = [word for word in missing if len(word) > 3]

    return list(filtered)[:10]