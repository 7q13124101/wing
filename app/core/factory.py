from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI
from .config import settings

def get_llm():
    """Hàm lấy model LLM dựa trên cấu hình"""
    if settings.MODEL_PROVIDER == "ollama":
        return ChatOllama(
            model=settings.MAIN_MODEL,
            base_url=settings.OLLAMA_BASE_URL,
            temperature=0
        )
    elif settings.MODEL_PROVIDER == "vllm":
        return ChatOpenAI(
            model=settings.VLLM_MODEL_NAME,
            openai_api_base=settings.VLLM_BASE_URL,
            openai_api_key="EMPTY", # vLLM thường không cần key
            temperature=0
        )
    elif settings.MODEL_PROVIDER == "gemini":
        return ChatGoogleGenerativeAI(
            model="gemini-1.5-pro",
            google_api_key=settings.GOOGLE_API_KEY
        )

def get_embeddings():
    """Hàm lấy model Embedding"""
    # Vì bạn đang dùng BGE-M3 trên Ollama
    return OllamaEmbeddings(
        model=settings.EMBEDDING_MODEL,
        base_url=settings.OLLAMA_BASE_URL
    )