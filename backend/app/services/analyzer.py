import re
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from ..utils.text_cleaner import clean_text

MODEL_NAME = 'all-MiniLM-L6-v2'
MODEL = SentenceTransformer(MODEL_NAME)

# Expanded skill list for better extraction
COMMON_SKILLS = [
    # Programming Languages
    'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'php', 'ruby', 'go', 'rust', 'kotlin', 'swift',
    # Web Technologies
    'html', 'css', 'react', 'angular', 'vue', 'node', 'express', 'django', 'flask', 'spring', 'laravel',
    # Databases
    'sql', 'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch',
    # Cloud & DevOps
    'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'jenkins', 'terraform', 'ansible',
    # Tools & Frameworks
    'git', 'linux', 'agile', 'scrum', 'rest', 'api', 'graphql', 'microservices',
    # Data Science & AI
    'machine learning', 'deep learning', 'tensorflow', 'pytorch', 'pandas', 'numpy', 'scikit-learn',
    # Other
    'leadership', 'communication', 'problem solving'
]


def get_embedding(text):
    cleaned = clean_text(text)
    if not cleaned or len(cleaned.strip()) < 10:
        return None
    return MODEL.encode(cleaned, convert_to_numpy=True)


def semantic_similarity(resume_text, job_text):
    resume_vec = get_embedding(resume_text)
    job_vec = get_embedding(job_text)

    if resume_vec is None or job_vec is None:
        return 0.0

    similarity = float(cosine_similarity([resume_vec], [job_vec])[0][0])
    return max(0.0, min(1.0, similarity))


def map_similarity_to_score(similarity):
    if similarity > 0.85:
        return round(90 + ((similarity - 0.85) / 0.15) * 10, 2)
    if similarity > 0.70:
        return round(75 + ((similarity - 0.70) / 0.15) * 15, 2)
    if similarity > 0.50:
        return round(60 + ((similarity - 0.50) / 0.20) * 15, 2)
    if similarity > 0.30:
        return round(40 + ((similarity - 0.30) / 0.20) * 20, 2)
    return round(20 + (similarity / 0.30) * 20, 2)


def extract_skills(text):
    if not text:
        return []
    normalized = clean_text(text).lower()
    skills = []
    for skill in COMMON_SKILLS:
        # Use word boundaries for better matching
        if re.search(r'\b' + re.escape(skill) + r'\b', normalized):
            skills.append(skill)
    return sorted(set(skills))


def analyze_resume(resume_text, job_text):
    if not resume_text or not job_text:
        return {
            'match_score': 0,
            'matched_skills': [],
            'missing_skills': [],
            'suggestions': {
                'message': 'Insufficient text provided for analysis.',
                'recommended_skills': []
            }
        }

    # Calculate semantic similarity score
    similarity = semantic_similarity(resume_text, job_text)
    match_score = map_similarity_to_score(similarity)

    # Extract and compare skills
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_text)
    matched_skills = sorted(set(resume_skills) & set(job_skills))
    missing_skills = sorted(set(job_skills) - set(resume_skills))

    # Generate suggestions
    if not missing_skills:
        suggestions = {
            'message': 'Strong match! Your resume aligns well with the job requirements.',
            'recommended_skills': []
        }
    else:
        suggestions = {
            'message': f'Consider adding these {len(missing_skills)} skills to improve your match.',
            'recommended_skills': missing_skills
        }

    return {
        'match_score': match_score,
        'matched_skills': matched_skills,
        'missing_skills': missing_skills,
        'suggestions': suggestions,
    }