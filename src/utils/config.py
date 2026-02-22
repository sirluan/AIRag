'''
    配置文件
'''

import yaml
from path_tool import get_abs_path

def load_config(filename: str) -> dict:
    with open(filename, 'r', encoding='utf-8') as f:
        return yaml.load(f, Loader=yaml.FullLoader)

rag_config = load_config(get_abs_path('config\\rag.yml'))
prompt_config = load_config(get_abs_path('config\\prompts.yml'))
chroma_config = load_config(get_abs_path('config\\chroma.yml'))