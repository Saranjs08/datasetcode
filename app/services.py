import requests
from app.config import APP_ID, APP_KEY, BASE_URL
from app.utils import clean_text, extract_skills


def fetch_jobs(query):
    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "what": query,
        "results_per_page": 20
    }

    response = requests.get(BASE_URL, params=params)

    print("STATUS:", response.status_code)

    if response.status_code != 200:
        print("ERROR:", response.text)
        return []

    data = response.json()
    return data.get("results", [])


def process_job(job):
    description = clean_text(job.get("description") or "")

    return {
        "title": job.get("title") or "N/A",
        "company": job.get("company", {}).get("display_name", "N/A"),
        "location": job.get("location", {}).get("display_name", "N/A"),
        "description": description,
        "skills": extract_skills(description),
        "apply_link": job.get("redirect_url") or "N/A"
    }