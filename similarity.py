"""
similarity.py

Text similarity utilities using scikit-learn.
"""

from __future__ import annotations

from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def calculate_similarity(text1: str, text2: str) -> float:
    """
    Calculate cosine similarity between two texts and return a percentage.

    This function converts both texts into bag-of-words vectors using
    CountVectorizer, then computes cosine similarity between the vectors.

    Args:
        text1: First text input.
        text2: Second text input.

    Returns:
        Similarity as a percentage in the range [0, 100].
    """
    vectorizer = CountVectorizer()
    vectors = vectorizer.fit_transform([text1, text2])
    score = cosine_similarity(vectors[0], vectors[1])[0][0]
    return float(score * 100.0)
