def generate_suggestions(missing_skills):
    if not missing_skills:
        return {
            'message': 'Strong match. Your resume aligns well with the job description.',
            'recommended_skills': [],
        }

    return {
        'message': 'To improve your fit, add or emphasize the missing skills below.',
        'recommended_skills': missing_skills,
    }
