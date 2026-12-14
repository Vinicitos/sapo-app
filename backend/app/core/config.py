from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    maturity_only: bool = True
    cookie_secure: bool = False
    database_url: str = "mariadb+pymysql://sapo:sapo_local@localhost:3306/sapo?charset=utf8mb4"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
