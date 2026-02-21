from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    database_url: str
    redis_url: str
    jwt_secret: str
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60
    cors_origins: str = "http://localhost:5173"
    moomoo_host: str = "opend"
    moomoo_port: int = 11111
    moomoo_trd_env: str = "SIMULATE"
    moomoo_unlock_pwd: str = ""
    moomoo_acc_id: str = ""

    model_config = SettingsConfigDict(extra="ignore")


settings = Settings()
