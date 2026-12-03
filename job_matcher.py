
import csv
from pathlib import Path


def match_jobs(resume_skills):
    dataset_path = Path(__file__).parent / "data" / "job_roles.csv"

    results = []

    resume_skills = {skill.strip().casefold() for skill in resume_skills}

    with open(dataset_path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            role = row["role"].strip()

            required_skills = [
                skill.strip()
                for skill in row["required_skills"].split(";")
                if skill.strip()
            ]

            matched_skills = [
                skill for skill in required_skills
                if skill.casefold() in resume_skills
            ]

            missing_skills = [
                skill for skill in required_skills
                if skill.casefold() not in resume_skills
            ]

            if required_skills:
                percentage = (
                    len(matched_skills) / len(required_skills)
                ) * 100
            else:
                percentage = 0

            results.append({
                "role": role,
                "match_percentage": round(percentage, 2),
                "matched_skills": matched_skills,
                "missing_skills": missing_skills
            })

    results.sort(
        key=lambda item: item["match_percentage"],
        reverse=True
    )

    return results
