import os

class Settings:
    """Configurações centrais do projeto."""
    # Definições Padrão
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    BASE_URL = os.getenv("BASE_URL", "https://app.powerbi.com/home")
    
    # Timeouts
    DEFAULT_TIMEOUT_MS = 10000

settings = Settings()
