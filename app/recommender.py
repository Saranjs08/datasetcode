def match_score(user_skills, job_skills):
    if isinstance(job_skills, list):
        job_skills_list = [s.lower() for s in job_skills]
    else:
        job_skills_list = [
            s.strip().lower() for s in job_skills.split(",") if s
        ]

    matched = [s for s in user_skills if s in job_skills_list]
    score = len(matched) / max(len(user_skills), 1)

    return score, matched


def filter_jobs(jobs, user_skills, threshold=0.3):
    results = []

    for job in jobs:
        score, matched = match_score(user_skills, job["skills"])

        if score >= threshold:
            job["match_score"] = round(score, 2)
            job["matched_skills"] = matched
            results.append(job)

    return sorted(results, key=lambda x: x["match_score"], reverse=True)