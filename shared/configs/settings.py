from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Auth
    secret_key: str = "change-me-in-production"
    access_token_expire_minutes: int = 60

    # AWS
    aws_region: str = "us-east-1"
    s3_bucket: str = "rag-s3-bucket-prod"

    # LLM
    llm_provider: str = "openai"  # openai | ollama
    openai_api_key: str = ""
    openai_model: str = "gpt-3.5-turbo"
    ollama_base_url: str = "http://ollama:11434"
    ollama_model: str = "mistral"

    # Embedding
    embedding_model: str = "all-MiniLM-L6-v2"
    faiss_index_path: str = "/data/faiss.index"
    faiss_meta_path: str = "/data/faiss_meta.pkl"

    # Services
    embedding_service_url: str = "http://embedding-service:8004"
    llm_service_url: str = "http://llm-orchestration-service:8005"

    class Config:
        env_file = ".env"

settings = Settings()
