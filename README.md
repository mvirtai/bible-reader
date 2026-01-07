# Bible Reader - Oppimisprojekti

Raamatun tekstien analyysiohjelma PostgreSQL-tietokannalla ja terminaalipohjaisella käyttöliittymällä.

## Ominaisuudet

- 📖 Bible API -integraatio (bible.helloao.org)
- 🗄️ PostgreSQL-tietokannan tallennustietokanta
- 🔍 Tekstihaku ja -analyysit
- 📊 Tilastot ja visualisoinnit
- 🎨 Kaunis terminal UI (rich)

## Teknologiat

- Python 3.12+
- FastAPI
- SQLAlchemy (async)
- PostgreSQL
- Rich (terminal UI)
- httpx (async HTTP)

## Asennus

1. Kloonaa repo
2. Asenna riippuvuudet:
```bash
pip install -e .
```

3. Asenna dev-riippuvuudet:
```bash
pip install -e ".[dev]"
```

4. Kopioi `.env.example` -> `.env` ja täytä tiedot

5. Asenna PostgreSQL ja luo tietokanta

## Käyttö

```bash
python -m app.main
```

## Kehitys

### Code formatting
```bash
black .
ruff check .
```

### Type checking
```bash
mypy app/
```

### Testit
```bash
pytest
```

## Projektirakenne

```
bible-reader/
├── app/
│   ├── main.py           # Pääohjelma
│   ├── config.py         # Konfiguraatio
│   ├── api/              # Bible API client
│   ├── database/         # ORM mallit ja repository
│   ├── analytics/        # Tekstianalyysit
│   └── ui/               # Terminal UI
├── tests/                # Testit
└── pyproject.toml        # Projektin konfiguraatio
```

## Oppimisprojekti

Tämä on oppimisprojekti, jossa harjoitellaan:
- Asynkronista ohjelmointia
- ORM-käyttöä (SQLAlchemy)
- API-integraatiota
- Tietokantasuunnittelua
- Clean code -periaatteita
- Testaamista

## Lisenssi

MIT
