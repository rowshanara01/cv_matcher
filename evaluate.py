"""মডেল সত্যিই ভালো কি না মাপার উপায়: আমরা জানি কোন CV-র জন্য কোন চাকরি সঠিক,
সেটা মডেলের র‍্যাঙ্কিংয়ের সাথে মেলাই। (ML প্রজেক্টে evaluation ছাড়া দাবি অর্থহীন)"""
import json
from matcher import match

jobs = json.load(open("data/jobs.json", encoding="utf-8"))
# CV ফাইল -> গ্রহণযোগ্য সঠিক চাকরি
truth = {"data/cv_fullstack.txt": {"Full Stack Developer"},
         "data/cv_ml.txt": {"Machine Learning Engineer"},
         "data/cv_wordpress.txt": {"WordPress Developer"}}

for mode in ["tfidf"]:        # sentence-transformers ইনস্টল থাকলে ["tfidf", "embed"] দাও
    top1, rr = 0, []
    for path, ok in truth.items():
        ranked = [r["title"] for r in match(open(path, encoding="utf-8").read(), jobs, mode)]
        rank = min(ranked.index(t) for t in ok) + 1
        top1 += rank == 1
        rr.append(1 / rank)
        print(f"[{mode}] {path:26s} সঠিক চাকরির র‍্যাঙ্ক = {rank}  (শীর্ষ: {ranked[0]})")
    print(f"[{mode}] Top-1 accuracy = {top1}/{len(truth)}   MRR = {sum(rr)/len(rr):.2f}")
