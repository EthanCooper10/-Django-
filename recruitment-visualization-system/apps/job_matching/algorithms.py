from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

def calculate_similarity(user_skills, job_skills):
    """
    Calculate the cosine similarity between user skills and job skills.

    Parameters:
    user_skills (list): A list of skills possessed by the user.
    job_skills (list): A list of skills required for the job.

    Returns:
    float: Cosine similarity score between user skills and job skills.
    """
    all_skills = list(set(user_skills) | set(job_skills))
    user_vector = np.array([1 if skill in user_skills else 0 for skill in all_skills])
    job_vector = np.array([1 if skill in job_skills else 0 for skill in all_skills])
    
    if np.linalg.norm(user_vector) == 0 or np.linalg.norm(job_vector) == 0:
        return 0.0
    
    return cosine_similarity([user_vector], [job_vector])[0][0]

def match_jobs(user_profile, job_list):
    """
    Match jobs to a user profile based on skills.

    Parameters:
    user_profile (dict): A dictionary containing user information including skills.
    job_list (list): A list of dictionaries, each representing a job with required skills.

    Returns:
    list: A list of tuples containing job and similarity score, sorted by score.
    """
    user_skills = user_profile.get('skills', [])
    job_matches = []

    for job in job_list:
        job_skills = job.get('required_skills', [])
        similarity_score = calculate_similarity(user_skills, job_skills)
        job_matches.append((job, similarity_score))

    return sorted(job_matches, key=lambda x: x[1], reverse=True)