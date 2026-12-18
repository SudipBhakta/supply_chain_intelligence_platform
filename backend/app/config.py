from pathlib import Path
from pydanticsettings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")

    database_url : str
    redis_url: str
    ollama_url: str
    ollama_model: str
    upload_dir: Path = Path("uploads")

settings = Settings()

