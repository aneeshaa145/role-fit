from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re

def clean_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z ]', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def calculate_match_score(resume_text, job_text):
    resume_text = clean_text(resume_text)
    job_text = clean_text(job_text)

    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform([resume_text, job_text])

    score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]

    return round(float(score) * 100, 2)

COMMON_SKILLS = [
    "python", "django", "flask", "react", "javascript",
    "html", "css", "sql", "mysql", "api", "rest",
    "machine learning", "git", "docker"
]

def get_missing_skills(resume_skills, job_text):
    job_text = job_text.lower()

    return [
        skill for skill in COMMON_SKILLS
        if skill in job_text and skill not in resume_skills
    ]
def extract_skills(text):
    text = text.lower()
    return [skill for skill in COMMON_SKILLS if skill in text]

def generate_suggestions(missing_skills):
    if not missing_skills:
        return {
            "message": "Strong match. Your resume aligns well with the job description.",
            "recommended_skills": []
        }

    return {
        "message": "Improve your profile by adding the missing skills below.",
        "recommended_skills": missing_skills
    }

def analyze_resume(resume_text, job_text):
    # Step 1: Match score using TF-IDF
    score = calculate_match_score(resume_text, job_text)

    # Step 2: Extract skills from both texts
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)

    # Step 3: Find matched + missing skills
    matched_skills = list(set(resume_skills) & set(job_skills))
    missing_skills = get_missing_skills(resume_skills, job_text)

    # Step 4: Generate suggestions
    suggestions = generate_suggestions(missing_skills)

    # Step 5: Return structured response
    return {
        "match_score": score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions
    }