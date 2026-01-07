"""
Bible API Client.

Tähän tulee:
- AsyncClient (httpx) Bible API:n käyttöön
- Metodit:
  - get_available_translations()
  - get_books(translation: str)
  - get_chapter(translation: str, book: str, chapter: int)
- Error handling (NetworkError, APIError, NotFoundError)
- Response caching (yksinkertainen dict tai functools.lru_cache)
- Pydantic-mallit vastausten validointiin
"""

# TODO: Toteuta BibleAPIClient-luokka

