
import re
from skills_database import SKILLS_DATABASE


def extract_skills(text):

    if not text:
        return []

    text = text.lower()
    found_skills = []

    for category, skills in SKILLS_DATABASE.items():

        for skill, aliases in skills.items():

            for alias in aliases:

                pattern = (
                    r"(?<![a-z0-9])"
                    + re.escape(alias.lower())
                    + r"(?![a-z0-9])"
                )

                if re.search(pattern, text):
                    found_skills.append(skill)
                    break

    return sorted(set(found_skills))
