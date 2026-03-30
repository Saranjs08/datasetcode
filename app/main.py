from fastapi import FastAPI
from app.services import fetch_jobs, process_job
from app.storage import save_to_csv, load_csv_jobs
from app.recommender import filter_jobs

app = FastAPI()


def get_all_jobs(query):
    api_jobs = fetch_jobs(query)
    processed_api_jobs = [process_job(j) for j in api_jobs]

    csv_jobs = load_csv_jobs()

    return processed_api_jobs + csv_jobs


# 🔹 API 1: Fetch + Save
@app.get("/linkedin-jobs")
def get_linkedin_jobs(query: str = "data scientist"):
    raw_jobs = fetch_jobs(query)

    if not raw_jobs:
        return {
            "error": "No jobs returned",
            "hint": "Check Adzuna API key"
        }

    processed = [process_job(j) for j in raw_jobs]

    save_to_csv(processed)

    return {
        "count": len(processed),
        "message": "CSV created successfully",
        "jobs": processed
    }


# 🔹 API 2: Recommend Jobs
@app.get("/recommend-jobs")
def recommend_jobs(skills: str, query: str = "developer"):
    user_skills = [s.strip().lower() for s in skills.split(",")]

    all_jobs = get_all_jobs(query)

    if not all_jobs:
        return {"error": "No jobs found"}

    matched_jobs = filter_jobs(all_jobs, user_skills)

    if not matched_jobs:
        return {
            "message": "No matching jobs found",
            "tip": "Try adding more skills"
        }

    return {
        "total_jobs_checked": len(all_jobs),
        "matched_jobs": len(matched_jobs),
        "results": matched_jobs
    }