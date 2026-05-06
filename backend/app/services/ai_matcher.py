import re
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from ..utils.text_cleaner import clean_text
from .scoring import map_similarity_to_score
from .suggestions import generate_suggestions

MODEL_NAME = 'all-MiniLM-L6-v2'
MODEL = SentenceTransformer(MODEL_NAME)

COMMON_SKILLS = [
    'python', 'django', 'rest', 'api', 'sql',
    'html', 'css', 'javascript', 'mysql',
    'aws', 'docker', 'kubernetes',
    'git', 'linux', 'agile', 'react', 'node', 'aws'
]


def get_embedding(text):
    cleaned = clean_text(text)
    if not cleaned:
        return None

    return MODEL.encode(cleaned, convert_to_numpy=True)


def semantic_similarity(resume_text, job_text):
    if not resume_text or not job_text:
        return 0.0

    resume_vec = get_embedding(resume_text)
    job_vec = get_embedding(job_text)

    if resume_vec is None or job_vec is None:
        return 0.0

    similarity = float(cosine_similarity([resume_vec], [job_vec])[0][0])
    return min(max(similarity, -1.0), 1.0)


def calculate_match_score(resume_text, job_text):
    similarity = semantic_similarity(resume_text, job_text)
    return map_similarity_to_score(similarity)


def extract_skills(text):
    normalized = clean_text(text)
    skills = []
    for skill in COMMON_SKILLS:
        if re.search(rf'\b{re.escape(skill)}\b', normalized):
            skills.append(skill)
    return sorted(set(skills))


def compare_skills(resume_text, job_text):
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)
    matched = [skill for skill in resume_skills if skill in job_skills]
    missing = [skill for skill in job_skills if skill not in resume_skills]
    return sorted(set(matched)), sorted(set(missing))


def analyze_resume(resume_text, job_text):
    match_score = calculate_match_score(resume_text, job_text)
    matched_skills, missing_skills = compare_skills(resume_text, job_text)
    suggestions = generate_suggestions(missing_skills)

    return {
        'match_score': match_score,
        'matched_skills': matched_skills,
        'missing_skills': missing_skills,
        'suggestions': suggestions,
    }
