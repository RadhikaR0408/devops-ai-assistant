from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME: str
    APP_VERSION: str

    AZURE_OPENAI_ENDPOINT: str
    AZURE_OPENAI_API_KEY: str
    AZURE_OPENAI_API_VERSION: str
    AZURE_OPENAI_DEPLOYMENT: str

    CHROMA_DB: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


# Create a singleton settings instance
settings = Settings()