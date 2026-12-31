import json, math
TIERS={".gov":30,".edu":28,".org":18,".com":12,".io":10}
KNOWN={"nature.com":25,"arxiv.org":22,"wikipedia.org":15}
def score_source(src,current_year=2026):
    if "url" not in src: raise ValueError("url required")
    url=src["url"].lower(); score=0; reasons=[]
    for dom,pts in KNOWN.items():
        if dom in url: score+=pts; reasons.append(f"known source +{pts}")
    for suffix,pts in TIERS.items():
        if suffix in url: score+=pts; reasons.append(f"domain {suffix} +{pts}"); break
    if url.startswith("https://"): score+=5; reasons.append("https +5")
    age=max(0,current_year-src.get("year",current_year))
    recency=round(20*math.exp(-age/5)); score+=recency; reasons.append(f"recency +{recency}")
    if src.get("author"): score+=10; reasons.append("named author +10")
    cites=min(15,src.get("citations",0)//10); score+=cites
    if cites: reasons.append(f"citations +{cites}")
    flags=[]
    if src.get("sponsored"): score-=20; flags.append("sponsored content")
    score=max(0,min(100,score))
    return {"url":src["url"],"score":score,
      "grade":"high" if score>=70 else "medium" if score>=45 else "low",
      "reasons":reasons,"flags":flags,"audit":["heuristic scoring, not a truth verdict"]}
SOURCES=[{"url":"https://arxiv.org/abs/2401.0001","year":2024,"author":"A. Rao","citations":80},
{"url":"http://best-deals.example.com/post","year":2019,"sponsored":True},
{"url":"https://data.gov.in/report","year":2026,"author":"Gov Team","citations":5}]
def run_demo(): return json.dumps([score_source(s) for s in SOURCES],indent=2)
