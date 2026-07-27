import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from role_data import JOB_ROLES

# Lightweight lexical similarity (no torch/sentence-transformers dependency).
# Fits a fresh TF-IDF vocabulary on each pair of texts and compares them by
# cosine similarity of term weights. This is a keyword/term-overlap signal,
# not true semantic understanding, so scores generally run lower than an
# embedding model would give for paraphrased-but-relevant text. If you keep
# the existing thresholds (0.35 / 0.65 / 0.45 / 0.70 below), expect more
# resumes to land in "Waitlist" or be filtered out than before — worth
# re-tuning those numbers against a few sample resumes after deploying.
def _tfidf_similarity(text_a: str, text_b: str) -> float:
    text_a, text_b = (text_a or "").strip(), (text_b or "").strip()
    if not text_a or not text_b:
        return 0.0
    try:
        vectorizer = TfidfVectorizer(stop_words="english")
        tfidf = vectorizer.fit_transform([text_a, text_b])
    except ValueError:
        # Empty vocabulary after stopword removal (e.g. very short/odd text)
        return 0.0
    return float(cosine_similarity(tfidf[0:1], tfidf[1:2])[0][0])

def get_semantic_score(role_name, resume_text):
    """Original semantic scoring logic, now backed by TF-IDF similarity."""
    role_info = JOB_ROLES[role_name]
    ideal_profile = f"{role_info['description']} Skills: {', '.join(role_info['skills'])} Certs: {', '.join(role_info['certifications'])}"
    return _tfidf_similarity(ideal_profile, resume_text)

def analyze_skill_gap(role_name, resume_text):
    """Original skill gap identifier."""
    role_info = JOB_ROLES[role_name]
    missing = [skill for skill in role_info["skills"] if skill.lower() not in resume_text.lower()]
    return missing[:3]

def get_semantic_score_simple(target_text, candidate_text):
    """Generic helper to compare two strings via TF-IDF cosine similarity."""
    return _tfidf_similarity(target_text, candidate_text)

def predict_company_tier(role_name, resume_text, technical_score):
    """Original tier prediction logic."""
    role_info = JOB_ROLES[role_name]
    tiers = ["Product", "GCC", "Service"]
    tier_scores = {}
    for tier in tiers:
        tier_keywords = " ".join(role_info["tier_weights"][tier])
        match_score = get_semantic_score_simple(tier_keywords, resume_text)
        tier_scores[tier] = match_score
    best_tier = max(tier_scores, key=tier_scores.get)
    # NOTE: recalibrated for TF-IDF's lower score range (was 0.45/0.70)
    if technical_score < 0.20:
        return "Service MNC (Learning Stage)"
    elif technical_score >= 0.32 and best_tier == "Product":
        return "Product MNC (High Compatibility)"
    else:
        return f"{best_tier} Tier (Strong Match)"

def analyze_behavioral_quality(resume_text: str):
    """NEW: Evaluates impact using STAR markers (Action Verbs + Metrics)."""
    action_verbs = ["led", "managed", "developed", "increased", "reduced", "optimized", "spearheaded"]
    found_verbs = [v for v in action_verbs if v in resume_text.lower()]
    action_score = (len(found_verbs) / len(action_verbs)) * 100
    metrics = re.findall(r'\d+%|\$\d+|[0-9]{2,}\s?%', resume_text)
    result_score = 100 if metrics else 0
    total = (action_score * 0.4) + (result_score * 0.6)
    return {"score": round(total, 2), "star_compliant": total >= 50}

def check_integrity(resume_text: str):
    """NEW: Detects keyword stuffing by analyzing vocabulary diversity."""
    words = resume_text.split()
    if not words: return "Invalid"
    diversity = len(set(words)) / len(words)
    return "High Integrity" if diversity > 0.35 else "Flagged (Low Diversity)"