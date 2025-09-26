from pydantic import BaseSettings, AnyUrl
from typing import Optional

class Settings(BaseSettings):
    LD_SDK_KEY: str
    LD_FLAG_KEY: str = "new-homepage"
    LD_RELAY_PROXY_BASE_URI: Optional[AnyUrl] = None
    LD_STREAMING: bool = True
    LD_EVENTS: bool = True
    LD_STARTUP_INIT_WAIT_SECS: float = 0.5
    APP_DEBUG_REASONS: bool = False

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
