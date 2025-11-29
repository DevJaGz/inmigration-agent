from pathlib import Path
from pydantic_settings import BaseSettings
from pydantic import Field 

# Define the directory paths outside the class to use as defaults
SRC_DIR = Path(__file__).parent.parent
PUBLIC_DIR = SRC_DIR.parent / "public"

class Settings(BaseSettings):
    """
    Project base settings
    """
    APP_NAME: str = Field(default="assistant")
    LOG_FORMAT_API: str = Field(default="%(asctime)s - %(name)s - %(levelname)s - %(message)s")

    # Paths are defined as class attributes using the external defaults
    BASE_DIR: Path = Field(default=SRC_DIR)
    PUBLIC_DIR: Path = Field(default=PUBLIC_DIR)
    

# Instantiate the settings object ONCE for the entire application
CONFIG = Settings()