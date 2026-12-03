
import csv
import re
from pathlib import Path


def extract_skills(text):
    """
    Identify technical skills from cleaned resume text.
    """

    dataset_path = Path(__file__).parent / "data" / "skill_dictionary.csv"

    extracted_skills = []

    with open(dataset_path, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)

        for row in reader:
            skill = row["skill"].strip()

            pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9+])"

            if re.search(pattern, text, re.IGNORECASE):
                extracted_skills.append(skill)

    return extracted_skills
