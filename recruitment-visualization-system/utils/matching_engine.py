from apps.job_matching.models import Job, UserProfile

def match_jobs(user_profile):
    """
    Match jobs based on user profile skills and preferences.

    Args:
        user_profile (UserProfile): The user profile containing skills and job preferences.

    Returns:
        list: A list of matched job instances.
    """
    matched_jobs = []
    
    # Get the user's skills
    user_skills = user_profile.skills.all()
    
    # Query jobs that match the user's skills
    for job in Job.objects.all():
        job_skills = job.required_skills.all()
        
        # Check if user skills match job skills
        if user_skills.intersection(job_skills):
            matched_jobs.append(job)
    
    return matched_jobs

def calculate_matching_score(user_profile, job):
    """
    Calculate a matching score between a user profile and a job.

    Args:
        user_profile (UserProfile): The user profile containing skills and preferences.
        job (Job): The job instance to match against.

    Returns:
        float: A score representing the match quality.
    """
    user_skills = set(user_profile.skills.values_list('id', flat=True))
    job_skills = set(job.required_skills.values_list('id', flat=True))
    
    # Calculate the intersection of skills
    matching_skills = user_skills.intersection(job_skills)
    
    # Calculate the score based on the number of matching skills
    score = len(matching_skills) / len(job_skills) if job_skills else 0
    
    return score

def get_top_matches(user_profile, top_n=5):
    """
    Get the top N job matches for a user profile based on matching score.

    Args:
        user_profile (UserProfile): The user profile containing skills and preferences.
        top_n (int): The number of top matches to return.

    Returns:
        list: A list of tuples containing job instances and their matching scores.
    """
    job_scores = []
    
    for job in Job.objects.all():
        score = calculate_matching_score(user_profile, job)
        job_scores.append((job, score))
    
    # Sort jobs by score in descending order and get the top N
    top_matches = sorted(job_scores, key=lambda x: x[1], reverse=True)[:top_n]
    
    return top_matches