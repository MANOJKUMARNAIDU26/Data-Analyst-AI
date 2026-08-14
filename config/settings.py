"""Application settings and configuration."""

import os
from typing import Literal
from dotenv import load_dotenv
from pydantic import Field
from pydantic_settings import BaseSettings

load_dotenv()


class Settings(BaseSettings):
    """Application configuration settings."""

    # LLM Configuration
    llm_provider: Literal["gemini", "openai"] = Field(
        default="gemini", env="LLM_PROVIDER"
    )
    google_api_key: str = Field(default="", env="GOOGLE_API_KEY")
    openai_api_key: str = Field(default="", env="OPENAI_API_KEY")
    model_name: str = Field(default="gemini-pro", env="MODEL_NAME")
    
    # Application Settings
    log_level: str = Field(default="INFO", env="LOG_LEVEL")
    max_upload_size_mb: int = Field(default=50, env="MAX_UPLOAD_SIZE_MB")
    max_rows_for_profiling: int = Field(default=10000, env="MAX_ROWS_FOR_PROFILING")
    max_result_rows: int = Field(default=1000, env="MAX_RESULT_ROWS")
    
    # RAG Configuration
    rag_enabled: bool = Field(default=False, env="RAG_ENABLED")
    rag_model: str = Field(default="sentence-transformers/all-MiniLM-L6-v2", env="RAG_MODEL")
    
    class Config:
        env_file = ".env"
        case_sensitive = False


# Global settings instance
settings = Settings()
