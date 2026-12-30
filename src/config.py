from functools import lru_cache
from pathlib import Path
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

ROOT_DIR = Path(__file__).parent.parent  # Adjust the path as needed

class Settings(BaseModel):
    #OpenAI 
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY")
    #Pinecone
    PINECONE_API_KEY: str = os.getenv("PINECONE_API_KEY")
    PINECONE_CLOUD: str = os.getenv("PINECONE_CLOUD")
    PINECONE_INDEX_NAME: str = os.getenv("PINECONE_INDEX_NAME")
    PINECONE_NAMESPACE: str = os.getenv("PINECONE_NAMESPACE")
    PINECONE_REGION: str = os.getenv("PINECONE_REGION")

    #tavily 
    TAVILY_API_KEY: str = os.getenv("TAVILY_API_KEY")

    #SELF RAG
    top_k: int = int(os.getenv("TOP_K", "5"))
    max_support_retries: int = int(os.getenv("MAX_SUPPORT_RETRIES", "2"))
    max_retrieval_rewrites: int = int(os.getenv("MAX_RETRIEVAL_REWRITES", "2"))
    max_web_rewrites: int = int(os.getenv("MAX_WEB_REWRITES", "2"))
    database_path: str = os.getenv("DATABASE_PATH", "data/audit.db")
    
    @property
    def database_file_path(self) -> Path:
        p = Path(self.database_path)
        return p if p.is_absolute() else ROOT_DIR / p

@lru_cache()
def get_settings() -> Settings:
    """
    Get the application settings.

    Returns:
        Settings: The application settings.
    """
    return Settings()
