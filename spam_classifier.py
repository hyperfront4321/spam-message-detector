import json, math, re
from collections import Counter
TOKEN_RE = re.compile(r"[a-z0-9']+")
def tokenize(text):
    return TOKEN_RE.findall((text or "").lower())
def train(messages, labels):
    classes=sorted(set(labels)); docs=Counter(labels)
    counts={c:Counter() for c in classes}; totals=Counter(); vocab=set()
    for msg,label in zip(messages,labels):
        toks=tokenize(msg); counts[label].update(toks); totals[label]+=len(toks); vocab.update(toks)
    return {"classes":classes,"doc_counts":dict(docs),"token_counts":{c:dict(counts[c]) for c in classes},
            "total_tokens":dict(totals),"vocabulary":sorted(vocab),"total_docs":len(labels)}
def predict_one(model,message):
    toks=tokenize(message); v=max(len(model["vocabulary"]),1); scores={}
    for c in model["classes"]:
        prior=model["doc_counts"].get(c,0)/max(model["total_docs"],1)
        score=math.log(max(prior,1e-12)); denom=model["total_tokens"].get(c,0)+v
        counts=model["token_counts"].get(c,{})
        for t in toks: score+=math.log((counts.get(t,0)+1)/denom)
        scores[c]=score
    return max(scores,key=scores.get)
def load_model(path="spam_model.json"):
    with open(path,encoding="utf-8") as f: return json.load(f)
