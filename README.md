# Resume–Job Matcher

Compares a resume with a job description and shows matching and missing skills.

## Tools
Python, scikit-learn (TF-IDF + cosine similarity)

## How to run
1. Run `python -m pip install scikit-learn`
2. Add `resume.txt` and `job.txt` next to `match.py`
3. Run `python match.py`

## Limitations
Skills come from a fixed list, and the similarity score only measures shared words.
