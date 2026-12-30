# AI Resume Analyzer and Job Matching System
A local candidate self-review tool that compares pasted resume text against a job description using TF-IDF and cosine similarity. It is not an ATS or an automated employment decision tool.

## Run
Follow the parent START_HERE.md and run python -m streamlit run app.py. Or run python model.py for the console example.

## Features
Paste resume and job text, load fictional examples, see lexical similarity and compare keywords against a built-in skill vocabulary. No file upload or external AI API is necessary.

## Understand the code
- model.py: skill_names finds known skills with case-insensitive regular expressions. analyze vectorizes the two texts, computes cosine similarity and compares skill sets.
- app.py: two text inputs, buttons, similarity percentage and matched/missing keywords.
- samples/: a fictional resume and job description.
- test_model.py: overlap, identical inputs and empty input tests.

Cosine similarity measures the angle between vectors (1 means identical direction, 0 means no shared feature direction). The percentage is a text similarity, not a hiring probability. The vocabulary does not consider context, experience quality, synonyms, or every relevant skill.

## Try yourself
Load the samples, compare them, then add a job-described keyword to your practice resume text and observe the score. On an actual resume, only add skills you genuinely possess. Run python -m unittest -v test_model.

## Interview questions
Q: What is NLP? A: Computing methods for processing and understanding human language.
Q: Why use cosine similarity? A: It measures text-vector similarity rather than directly comparing text lengths.
Q: Does this train a predictive model? A: No. It fits a TF-IDF vocabulary on the two supplied documents for lexical comparison.
Q: How could you improve it? A: Expand skill vocabulary, test synonyms and benchmark similarity on labeled practice pairs.

## Resume wording after completion
Developed a Streamlit candidate self-review tool using TF-IDF, cosine similarity and skill keyword comparison to highlight overlap between resume and job-description text.
