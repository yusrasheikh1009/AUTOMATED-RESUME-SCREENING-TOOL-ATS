def get_missing_skills(job_description, resume_text):

    job_words = set(job_description.lower().split())

    resume_words = set(resume_text.lower().split())

    missing = list(job_words - resume_words)

    filtered = []

    ignore_words = [
        "looking", "for", "with", "skills",
        "required", "experience", "years",
        "responsibilities", "and", "the",
        "developer", "engineer"
    ]

    for word in missing:

        if len(word) > 2 and word not in ignore_words:
            filtered.append(word)

    return filtered[:10]