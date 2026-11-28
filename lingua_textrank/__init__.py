import math
import re

SENTENCE = re.compile(r"(?<=[.!?])\s+")
WORD = re.compile(r"[a-z]+")


def split_sentences(text: str) -> list[str]:
    return [part.strip() for part in SENTENCE.split(text.strip()) if part.strip()]


def rank_sentences(text: str, top_k: int = 3, iterations: int = 12) -> list[str]:
    """Return the highest-ranked sentences in original document order."""
    sentences = split_sentences(text)
    if not sentences or top_k <= 0:
        return []
    if len(sentences) <= top_k:
        return sentences
    sets = [set(WORD.findall(sentence.lower())) for sentence in sentences]
    size = len(sentences)
    similarity = [[0.0] * size for _ in range(size)]
    for i in range(size):
        for j in range(i + 1, size):
            overlap = len(sets[i] & sets[j])
            denominator = math.log(max(len(sets[i]), 2)) + math.log(max(len(sets[j]), 2))
            score = overlap / denominator if denominator else 0.0
            similarity[i][j] = similarity[j][i] = score
    scores = [1.0] * size
    for _ in range(iterations):
        new_scores = []
        for i in range(size):
            total = sum(similarity[i])
            value = sum(similarity[i][j] / total * scores[j] for j in range(size)) if total else 0.0
            new_scores.append(0.15 + 0.85 * value)
        scores = new_scores
    chosen = sorted(range(size), key=lambda index: (-scores[index], index))[:top_k]
    return [sentences[index] for index in sorted(chosen)]


def summarize(text: str, top_k: int = 3) -> str:
    """Summarize a text by concatenating its top-ranked sentences."""
    return " ".join(rank_sentences(text, top_k=top_k))
