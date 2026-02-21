from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    redis_url: str
    database_url: str
    moomoo_trd_env: str = "SIMULATE"

    model_config = SettingsConfigDict(extra="ignore")


settings = Settings()
