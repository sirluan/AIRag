from src.utils.config import rag_config
from langchain_community.chat_models.tongyi import ChatTongyi


model = ChatTongyi(
    model=rag_config['chat_model_name']
)

