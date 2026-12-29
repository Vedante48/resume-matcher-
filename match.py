import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

SKILLS = ["python", "java", "sql", "machine learning", "deep learning",
          "opencv", "scikit-learn", "pandas", "numpy", "tensorflow",
          "pytorch", "nlp", "computer vision", "git", "github"]

def read(name):
    with open(name, encoding="utf-8", errors="ignore") as f:
        return f.read().lower()

def find_skills(text):
    return {s for s in SKILLS
            if re.search(rf"(?<!\w){re.escape(s)}(?!\w)", text)}

resume, job = read("resume.txt"), read("job.txt")
tfidf = TfidfVectorizer(stop_words="english").fit_transform([resume, job])
score = cosine_similarity(tfidf[0], tfidf[1])[0][0] * 100

have, need = find_skills(resume), find_skills(job)
if "github" in have:
    have.add("git")

print(f"Text similarity: {score:.1f}%")
print("Matching skills:", ", ".join(sorted(have & need)) or "none")
print("Missing skills:", ", ".join(sorted(need - have)) or "none")