"""
Ristikkäisviitteet ja parallellit.

Tähän tulee:
- find_similar_verses(verse: Verse, threshold: float = 0.7) -> list[tuple[Verse, float]]
- calculate_similarity(text1: str, text2: str) -> float
- find_repeated_phrases(min_length: int = 5) -> list[str]
- find_parallel_passages() -> list[list[Verse]]  # esim. synoptiset evankeliumit

Vinkit:
- Jaccard similarity: len(set1 & set2) / len(set1 | set2)
- Cosine similarity: käytä Counter ja matematiikkaa
- Myöhemmin voi kokeilla sklearn:n TfidfVectorizer
"""

# TODO: Toteuta similarity-analyysit

