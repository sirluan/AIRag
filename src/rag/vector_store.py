from langchain_chroma import Chroma
from src.utils.config import chroma_config
from src.model.factory import embeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

class VectorStore:
    def __init__(self):
        self.vector_store = Chroma(
            collection_name=chroma_config["collection_name"],
            embedding_function=embeddings,
            persist_directory=chroma_config["persist_directory"],
        )
        self.spliter = RecursiveCharacterTextSplitter(
            chunk_size=chroma_config["chunk_size"],
            chunk_overlap=chroma_config["chunk_overlap"],
            separators=chroma_config["separators"],
            length_function=len
        )

    def get_retrivever(self):
        return self.vector_store.as_retriever(search_kwargs={'k': chroma_config["k"]})