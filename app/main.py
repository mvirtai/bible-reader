"""
Bible Reader - Pääohjelma.

Tähän tulee:
- Terminal UI:n käynnistys
- Asynkroninen main-funktio
- Command-line argumentit (argparse tai typer)
- Logging setup
- Graceful shutdown

Esimerkki rakenteesta:
async def main():
    # 1. Lataa konfiguraatio
    # 2. Alusta tietokanta
    # 3. Käynnistä UI
    # 4. Käsittele käyttäjän valinnat
    pass
"""


def main() -> None:
    """Käynnistää sovelluksen."""
    print("🔷 Bible Reader - Oppimisprojekti")
    print("📖 Projektirakenteen runko on valmis!")
    print()
    print("Seuraavat askeleet:")
    print("1. Asenna riippuvuudet: pip install -e .")
    print("2. Kopioi .env.example -> .env (tai luo se)")
    print("3. Asenna PostgreSQL")
    print("4. Aloita koodaus app/config.py:stä!")
    print()
    print("Katso lisää: README.md ja .plans/-kansiosta")


if __name__ == "__main__":
    main()
