from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Research Agent"
    app_version: str = "0.1.0"
    app_description: str = "A research agent system"

    redis_url: str = "redis://localhost:6379/0"
    celery_brokeer_url: str | None = None
    celery_result_backend: str | None = None

    cors_allow_origins: list[str] = ["*"]
    cors_allow_credentials: bool = True
    cors_allow_methods: list[str] = ["*"]
    cors_allow_headers: list[str] = ["*"]

    database_url: str = "sqlite:///./rag.db"
    database_echo: bool = False

    document_upload_dir: str = "uploads"

    mistral_api_key: str | None = None
    mistral_ocr_model: str = "mistral-ocr-2512"

    openrouter_api_key: str | None = None
    openrouter_base_url: str = "https://api.openrouter.ai/v1"
    openrouter_keypoint_model: str = "gpt-4.1-mini"

    chroma_db_path: str = "chroma_db"
    chroma_db_collection_name: str = "document_pages"

    model_config = SettingsConfigDict(env_file=".env")

    @property
    def celery_broker(self) -> str:
        return self.celery_brokeer_url or self.redis_url

    @property
    def celery_backend(self) -> str:
        return self.celery_result_backend or self.redis_url


settings = Settings()
