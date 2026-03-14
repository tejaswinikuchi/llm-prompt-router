import re

def classify_intent(message: str):

    text = message.lower()

    code_keywords = ["python", "bug", "function", "code", "program", "fix", "error"]
    data_keywords = ["average", "data", "dataset", "pivot", "statistics"]
    writing_keywords = ["sentence", "paragraph", "rewrite", "writing", "grammar"]
    career_keywords = ["career", "job", "interview", "resume", "cover letter"]

    for word in code_keywords:
        if word in text:
            return {"intent": "code", "confidence": 0.9}

    for word in data_keywords:
        if word in text:
            return {"intent": "data", "confidence": 0.9}

    for word in writing_keywords:
        if word in text:
            return {"intent": "writing", "confidence": 0.9}

    for word in career_keywords:
        if word in text:
            return {"intent": "career", "confidence": 0.9}

    return {"intent": "unclear", "confidence": 0.5}