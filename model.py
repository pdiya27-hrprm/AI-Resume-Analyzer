"""Local candidate self-review: lexical comparison, not hiring prediction."""
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = ["Python", "Java", "JavaScript", "SQL", "MySQL", "HTML", "CSS", "Git", "GitHub",
          "Pandas", "NumPy", "Scikit-learn", "Machine Learning", "NLP", "Streamlit", "Flask",
          "FastAPI", "Docker", "Linux", "REST API", "Data Analysis", "TensorFlow",
          "PyTorch", "Excel", "Power BI", "React", "Statistics", "Communication"]

def skill_names(text):
    return {skill for skill in SKILLS if re.search(
        r"(?<![\w-])" + re.escape(skill) + r"(?![\w-])", text, re.IGNORECASE
    )}

def analyze(resume, description):
    if not resume.strip() or not description.strip():
        raise ValueError("Both resume and job description are required.")
    try:
        matrix = TfidfVectorizer(stop_words="english", ngram_range=(1, 2)).fit_transform([resume, description])
    except ValueError as exc:
        raise ValueError("Please enter meaningful text in both fields.") from exc
    similarity = float(cosine_similarity(matrix[0:1], matrix[1:2])[0, 0])
    target, current = skill_names(description), skill_names(resume)
    return {"similarity": similarity, "matched": sorted(target & current),
            "missing": sorted(target - current), "job_skills": sorted(target)}

if __name__ == "__main__":
    print(analyze("Python SQL Git", "Looking for Python, SQL and Docker"))
