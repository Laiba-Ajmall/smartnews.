import re

POSITIVE = {
    'good','great','excellent','win','wins','won','success','successful','growth','improve',
    'improved','boost','gain','gains','record','positive','happy','celebrate','best','hope',
    'peace','recovery','benefit','progress','award','breakthrough','strong','rise','surge',
    'support','safe','love','achieve','achievement','victory','agree','deal','launch'}
NEGATIVE = {
    'bad','worst','crisis','death','dead','killed','kill','attack','war','loss','lose','lost',
    'fail','failure','crash','fall','drop','decline','fear','threat','violence','injured',
    'disaster','flood','fire','arrest','scandal','corruption','poor','weak','negative','ban',
    'protest','conflict','collapse','shortage','recession','cut','cuts','warn','risk','strike'}
NEGATIONS = {'not', 'no', 'never', 'without', 'hardly', 'none'}


def analyze_sentiment(text):
    """Returns (label, score). Fully local, no external API."""
    words = re.findall(r"[a-z']+", text.lower())
    score = 0
    for i, w in enumerate(words):
        val = 1 if w in POSITIVE else -1 if w in NEGATIVE else 0
        if val and i > 0 and words[i - 1] in NEGATIONS:
            val = -val
        score += val
    normalized = score / max(len(words), 1)
    if normalized > 0.01:
        label = 'Positive'
    elif normalized < -0.01:
        label = 'Negative'
    else:
        label = 'Neutral'
    return label, round(normalized, 4)