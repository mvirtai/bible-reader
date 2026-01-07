"""
SQLAlchemy ORM-mallit.

Tähän tulee tietokantamallit:
- Translation: käännös (id, name, language, abbreviation)
- Book: kirja (id, name, translation_id, order_number)
- Chapter: luku (id, book_id, chapter_number, text_content)
- Verse: jae (id, chapter_id, verse_number, text)
- WordOccurrence: sanaesiintymä (word, verse_id, position)
- Analysis: tallennetut analyysit (type, params, results, timestamp)

Muista:
- Foreign key constraints
- Indeksit (word, verse_number, etc.)
- Relationships (relationship())
- __repr__ metodit debuggausta varten
"""

# TODO: Toteuta SQLAlchemy Base ja mallit

