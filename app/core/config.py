from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
   upload_dir: str = "uploads"
   max_upload_mb: int = 50

   secret_key : str
   algorithm: str = "HS256"
   
   database_url : str
   access_token_expire_minutes: int = 30
   model_config = SettingsConfigDict( env_file=".env" , extra="ignore")


settings = Settings()