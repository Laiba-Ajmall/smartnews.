import re
from collections import Counter

STOP = {'the','a','an','is','are','was','were','of','to','in','on','and','or','for','with',
        'that','this','it','as','by','at','from','be','has','have','had','but','its'}


def generate_summary(text, max_sentences=2):
    """Mock extractive summary: word frequency se top sentences chunta hai."""
    text = (text or "").strip()
    sentences = [s for s in re.split(r'(?<=[.!?])\s+', text) if s]
    if len(sentences) <= max_sentences:
        return "[Auto-summary] " + text
    freq = Counter(w for w in re.findall(r"[a-z']+", text.lower()) if w not in STOP)
    scored = [(sum(freq[w] for w in re.findall(r"[a-z']+", s.lower())) / (len(s.split()) or 1), i, s)
              for i, s in enumerate(sentences)]
    top = sorted(sorted(scored, reverse=True)[:max_sentences], key=lambda x: x[1])
    return "[Auto-summary] " + " ".join(s for _, _, s in top)