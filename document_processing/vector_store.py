import os
from dotenv import load_dotenv
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_postgres import PGVector

load_dotenv()

embeddings = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

connection = (
    f"postgresql+psycopg://"
    f"{os.getenv('DATABASE_USERNAME')}:"
    f"{os.getenv('DATABASE_PASSWORD')}@"
    f"{os.getenv('DATABASE_HOST')}:5432/"
    f"{os.getenv('DATABASE_DB')}"
)

vector_store = PGVector(
    embeddings=embeddings,
    collection_name="my_docs",
    connection=connection,
)