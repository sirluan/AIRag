from path_tool import get_abs_path
from logger_handler import logger
from config import prompt_config

def load_system_prompt():
    try:
        system_prompt_path = get_abs_path(prompt_config['main_prompt_path'])
    except KeyError as e:
        logger.error(f'[load_system_prompts]在yaml配置文件中没有main_prompt_path')
        raise e

    try:
        return open(system_prompt_path,'r',encoding='utf-8').read()
    except Exception as e:
        logger.error(f'[load_system_prompts]解析出错{str(e)}')
        raise e

def load_rag_prompt():
    try:
        rag_prompt_path = get_abs_path(prompt_config['rag_summarize_prompt_path'])
    except KeyError as e:
        logger.error(f'[load_rag_prompts]在yaml配置文件中没有rag_summarize_prompt_path')
        raise e

    try:
        return open(rag_prompt_path,'r',encoding='utf-8').read()
    except Exception as e:
        logger.error(f'[load_rag_prompts]解析出错{str(e)}')
        raise e

def load_report_prompt():
    try:
        report_prompt_path = get_abs_path(prompt_config['report_prompt_path'])
    except KeyError as e:
        logger.error(f'[load_report_prompts]在yaml配置文件中没有report_prompt_path')
        raise e

    try:
        return open(report_prompt_path,'r',encoding='utf-8').read()
    except Exception as e:
        logger.error(f'[load_report_prompts]解析出错{str(e)}')
        raise e

if __name__ == '__main__':
    print(load_system_prompt())
    print(load_rag_prompt())
    print(load_report_prompt())