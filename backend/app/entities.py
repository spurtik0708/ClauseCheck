import re
ALIASES={
 "Commercial Banks":["commercial bank","commercial banks"],
 "Small Finance Banks":["small finance bank","small finance banks","sfb"],
 "Payments Banks":["payments bank","payments banks","payment bank"],
 "Local Area Banks":["local area bank","local area banks","lab"],
 "Regional Rural Banks":["regional rural bank","regional rural banks","rrb","gramin bank"],
 "Urban Co-operative Banks":["urban co-operative bank","urban cooperative bank","urban co-operative banks","ucb"],
 "Rural Co-operative Banks":["rural co-operative bank","rural cooperative bank","rural co-operative banks"],
 "All India Financial Institutions":["all india financial institution","all india financial institutions","aifi"],
 "Non-Banking Financial Companies":["non-banking financial company","non-banking financial companies","nbfc"],
 "Asset Reconstruction Companies":["asset reconstruction company","asset reconstruction companies","arc"],
}
def detect_entity(q):
    s=q.lower()
    hits=[(len(a),e) for e,aliases in ALIASES.items() for a in aliases
          if re.search(r"\b"+re.escape(a)+r"\b",s)]
    return max(hits)[1] if hits else None
