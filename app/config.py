import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    pinecone_api_key: str | None = os.getenv("PINECONE_API_KEY")
    pinecone_env: str | None = os.getenv("PINECONE_ENV")
    pinecone_index: str = os.getenv("PINECONE_INDEX", "rag-customer-analytics")
    mlflow_tracking_uri: str | None = os.getenv("MLFLOW_TRACKING_URI")
    hf_api_token: str | None = os.getenv("HF_API_TOKEN")
    embedding_model: str = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
    generator_model: str = os.getenv("GENERATOR_MODEL", "distilgpt2")
    rag_top_k: int = int(os.getenv("RAG_TOP_K", "3"))


settings = Settings()
