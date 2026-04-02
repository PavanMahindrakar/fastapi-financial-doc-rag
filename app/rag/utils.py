import re

def extractive_answer(query, context):

    context = context.replace("\n", " ")
    sentences = re.split(r'(?<=[.!?]) +', context)

    query_words = set(query.lower().split())

    scored = []

    for sent in sentences:
        sent_clean = sent.strip()

        if len(sent_clean) < 40:
            continue

        words = set(sent_clean.lower().split())

        score = len(query_words & words)
        score = score / (len(words) + 1)

        scored.append((score, sent_clean))

    scored.sort(reverse=True, key=lambda x: x[0])

    top_sentences = [s[1] for s in scored[:3]]

    top_sentences.sort(key=lambda s: 0 if "primarily" in s.lower() else 1)

    top = top_sentences[:2]

    answer = " ".join(top).strip()

    if answer:
        answer = answer[0].upper() + answer[1:]

    return answer

def clean_answer(text, max_length=300):
    if len(text) <= max_length:
        return text.strip()

    trimmed = text[:max_length]

    last_dot = trimmed.rfind(".")
    if last_dot > 100:  
        return trimmed[:last_dot + 1].strip()

    last_space = trimmed.rfind(" ")
    if last_space != -1:
        return trimmed[:last_space].strip() + "..."

    return trimmed.strip()

def clean_text(text):
    text = text.replace("\n", " ")

    text = re.sub(r"\s+", " ", text)

    return text.strip()