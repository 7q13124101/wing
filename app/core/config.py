import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal, Optional

class Settings(BaseSettings):
    PROJECT_NAME: str = "Parrot-Agent"
    
    # Provider: ollama, vllm, gemini
    MODEL_PROVIDER: Literal["ollama", "vllm", "gemini"] = "ollama"
    
    # Cấu hình Ollama
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    MAIN_MODEL: str = "qwen3:8b"
    EMBEDDING_MODEL: str = "bge-m3:latest"

    # Cấu hình vLLM
    VLLM_BASE_URL: str = "http://localhost:8000/v1"
    VLLM_MODEL_NAME: str = "qwen3:8b"

    # API Keys - Thêm các biến này để Pydantic không báo lỗi "Extra inputs"
    # Dùng Optional và gán None để không bắt buộc phải có key nếu dùng Ollama
    OPENAI_API_KEY: Optional[str] = None
    GOOGLE_API_KEY: Optional[str] = None

    # Cấu hình LangSmith (sử dụng tên chuẩn của LangChain)
    LANGCHAIN_TRACING_V2: bool = False
    LANGCHAIN_ENDPOINT: Optional[str] = None
    LANGCHAIN_API_KEY: Optional[str] = None
    LANGCHAIN_PROJECT: Optional[str] = None

    # Cấu hình để Pydantic đọc file .env và cho phép các field phụ nếu cần
    model_config = SettingsConfigDict(
        env_file=".env", 
        extra="ignore"  # Quan trọng: Bỏ qua các biến thừa trong .env không được khai báo ở đây
    )

settings = Settings()

# Đẩy cấu hình trực tiếp vào hệ thống để LangChain tự động nhận diện
os.environ["LANGCHAIN_TRACING_V2"] = str(settings.LANGCHAIN_TRACING_V2).lower()

if settings.LANGCHAIN_ENDPOINT: os.environ["LANGCHAIN_ENDPOINT"] = settings.LANGCHAIN_ENDPOINT
if settings.LANGCHAIN_API_KEY: os.environ["LANGCHAIN_API_KEY"] = settings.LANGCHAIN_API_KEY
if settings.LANGCHAIN_PROJECT: os.environ["LANGCHAIN_PROJECT"] = settings.LANGCHAIN_PROJECT