from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "Neo Blog AI"
    APP_ENV: str = "developement"

    GEMINI_API_KEY: str = "GEMINI_API_KEY"

    DATABASE_URL: str = "sqlite:///./autoblog.db"
    TIMEZONE: str = "Asia/Kolkata"

    model_config = SettingsConfigDict(
        env_file = ".env",
        case_sensitive = True
    )

settings = Settings()
