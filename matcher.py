"""
CV <-> Job Matcher: ML ইঞ্জিন

স্কোর = ৬০% skill coverage (IDF-ওজনসহ) + ৪০% text similarity
  1. Skill coverage : চাকরির দরকারি দক্ষতার কত অংশ CV-তে আছে (বিরল দক্ষতার ওজন বেশি = IDF)
  2. Text similarity: CV ও বিজ্ঞাপনের লেখার মিল (TF-IDF + cosine, ঐচ্ছিক: sentence embeddings)
"""
import re
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# দক্ষতা -> সমার্থক নাম। নিজের ক্ষেত্র অনুযায়ী বাড়াও।
SKILLS = {
    "javascript": ["javascript", "js", "es6"], "typescript": ["typescript", "ts"],
    "react": ["react", "react.js", "reactjs"], "next.js": ["next.js", "nextjs", "next js"],
    "redux": ["redux", "redux toolkit"], "tailwind": ["tailwind", "tailwindcss"],
    "html/css": ["html", "css", "html5", "css3", "sass", "scss"], "vue": ["vue", "vue.js", "vuejs"],
    "node.js": ["node.js", "nodejs", "node"], "express": ["express", "express.js", "expressjs"],
    "php": ["php"], "laravel": ["laravel"], "wordpress": ["wordpress", "elementor"],
    "woocommerce": ["woocommerce"], "python": ["python"], "django": ["django"], "fastapi": ["fastapi"],
    "flask": ["flask"], "sql": ["sql"], "mysql": ["mysql"], "postgresql": ["postgresql", "postgres"],
    "mongodb": ["mongodb", "mongo"], "redis": ["redis"], "rest api": ["rest api", "restful", "rest apis", "api design"],
    "graphql": ["graphql"], "git": ["git", "github", "gitlab"], "docker": ["docker"],
    "kubernetes": ["kubernetes", "k8s"], "aws": ["aws", "amazon web services"], "linux": ["linux"],
    "ci/cd": ["ci/cd", "github actions", "jenkins", "gitlab ci"], "terraform": ["terraform"],
    "testing": ["jest", "unit test", "unit testing", "cypress", "pytest", "testing"],
    "pandas": ["pandas"], "numpy": ["numpy"], "scikit-learn": ["scikit-learn", "sklearn", "scikit learn"],
    "pytorch": ["pytorch"], "tensorflow": ["tensorflow", "keras"], "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning", "neural network", "cnn"], "nlp": ["nlp", "natural language processing", "transformers", "hugging face"],
    "stripe": ["stripe"], "payment gateway": ["sslcommerz", "bkash", "payment gateway", "paypal"],
    "seo": ["seo"], "flutter": ["flutter", "dart"], "figma": ["figma"],
}
# "X জানা থাকলে Y শেখা সহজ" - মিসিং দক্ষতার জন্য পরামর্শ
RELATED = {
    "typescript": "javascript", "next.js": "react", "redux": "react", "laravel": "php", "express": "node.js",
    "postgresql": "sql", "mysql": "sql", "fastapi": "python", "django": "python", "flask": "python",
    "pytorch": "python", "scikit-learn": "python", "pandas": "python", "kubernetes": "docker",
    "ci/cd": "git", "woocommerce": "wordpress", "tailwind": "html/css", "deep learning": "machine learning",
}


def _pattern(alias):
    return re.compile(r"(?<![a-z0-9+#.])" + re.escape(alias) + r"(?![a-z0-9+#])")


_PATTERNS = {s: [_pattern(a) for a in al] for s, al in SKILLS.items()}


def extract_skills(text: str) -> set:
    t = text.lower()
    return {s for s, pats in _PATTERNS.items() if any(p.search(t) for p in pats)}


def _semantic_tfidf(cv, job_texts):
    vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True)
    X = vec.fit_transform([cv] + job_texts)
    sims = cosine_similarity(X[0], X[1:])[0]
    return np.clip(sims / 0.35, 0, 1)       # TF-IDF cosine সাধারণত ছোট (০.১-০.৩), তাই স্কেল করা


_embedder = None


def _semantic_embed(cv, job_texts):
    """বাংলা/ইংরেজি দুটোতেই চলে। প্রথমবার মডেল নামবে (~৪৫০MB)।"""
    global _embedder
    from sentence_transformers import SentenceTransformer
    if _embedder is None:
        _embedder = SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2")
    E = _embedder.encode([cv] + job_texts, normalize_embeddings=True)
    sims = E[1:] @ E[0]
    return np.clip((sims - 0.1) / 0.6, 0, 1)


def match(cv: str, jobs: list, mode: str = "tfidf") -> list:
    """jobs = [{"title":..., "description":...}] -> স্কোর অনুযায়ী সাজানো তালিকা"""
    texts = [f"{j['title']}. {j['description']}" for j in jobs]
    job_skills = [extract_skills(t) for t in texts]
    cv_skills = extract_skills(cv)

    # IDF: যে দক্ষতা কম চাকরিতে দরকার সেটা বিরল, তাই বেশি গুরুত্বপূর্ণ
    n = len(jobs)
    df = {s: sum(s in js for js in job_skills) for s in SKILLS}
    weight = {s: np.log((n + 1) / (df[s] + 1)) + 1.0 for s in SKILLS}

    sem = (_semantic_embed if mode == "embed" else _semantic_tfidf)(cv, texts)

    out = []
    for j, js, sm in zip(jobs, job_skills, sem):
        total = sum(weight[s] for s in js)
        matched = sorted(s for s in js if s in cv_skills)
        missing = sorted(s for s in js if s not in cv_skills)
        cov = (sum(weight[s] for s in matched) / total) if total else 0.0
        score = 100 * (0.6 * cov + 0.4 * float(sm))
        tips = []
        for s in missing:
            base = RELATED.get(s)
            if base and base in cv_skills:
                tips.append(f"তুমি {base} জানো, তাই {s} শেখা তুলনামূলক সহজ হবে। একটা ছোট প্রজেক্টে ব্যবহার করে CV-তে যোগ করো।")
            else:
                tips.append(f"{s} CV-তে নেই। জানা থাকলে প্রজেক্ট বা অভিজ্ঞতার বর্ণনায় স্পষ্ট করে লেখো।")
        out.append({"title": j["title"], "score": round(score, 1), "skill_coverage": round(cov * 100, 1),
                    "text_similarity": round(float(sm) * 100, 1), "matched": matched,
                    "missing": missing, "tips": tips[:4]})
    return sorted(out, key=lambda r: -r["score"])


if __name__ == "__main__":
    import json, sys
    cv = open(sys.argv[1], encoding="utf-8").read()
    jobs = json.load(open("data/jobs.json", encoding="utf-8"))
    for r in match(cv, jobs, sys.argv[2] if len(sys.argv) > 2 else "tfidf"):
        print(f"{r['score']:5.1f}  {r['title']:28s} মিল: {', '.join(r['matched']) or '-'} | নেই: {', '.join(r['missing']) or '-'}")
