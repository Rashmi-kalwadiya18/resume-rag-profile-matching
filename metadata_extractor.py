
import re

skills_list = [
    "python","java","sql","machine learning",
    "spring boot","aws","docker","kubernetes",
    "pandas","tensorflow","react"
]

def extract_metadata(text):

    metadata = {}

    metadata["name"] = text.split("\n")[0]

    found_skills = []
    for skill in skills_list:
        if skill.lower() in text.lower():
            found_skills.append(skill)

    metadata["skills"] = found_skills

    exp = re.findall(r'(\d+)\+?\s+years', text.lower())
    metadata["experience_years"] = max([int(e) for e in exp]) if exp else 0

    edu_match = re.search(r'(b\.tech|m\.tech|bachelor|master)', text.lower())
    metadata["education"] = edu_match.group(0) if edu_match else "unknown"

    return metadata
