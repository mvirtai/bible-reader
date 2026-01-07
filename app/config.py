

# TODO: Toteuta Settings-luokka pydantic-settings:llä

from pydantic import BaseModel
from pathlib import Path


class Settings(BaseModel):
    db_path: str = Path(__file__).parent / "database" / "biblereader.db"
    api_base_url: str = "https://bible.helloao.org/api/"
    default_translation: str = "BSB"

    # http
    request_timeout: int = 10
    max_retries: int = 3

    # cache
    cache_enabled: bool = True
    cache_ttl: int = 60 * 60 * 24 # 24 hours
    cache_max_size: int = 1000

    # logging
    logging_level: str = "INFO"
    logging_file: str = Path(__file__).parent / "logs" / "biblereader.log"
    logging_max_size: int = 10 * 1024 * 1024 # 10MB
    logging_max_files: int = 5



