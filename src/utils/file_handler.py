import os
import hashlib

from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_core.documents import Document

from logger_handler import logger

def get_file_md5_hex(file_path: str):
    '''
    获取文件的md5加密的十六进制字符串
    :param file_path:
    :return:
    '''
    if not os.path.isfile(file_path):
        logger.error(f'[md5计算]路径{file_path}不是文件')
        return

    if not os.path.exists(file_path):
        logger.error(f'[md5计算]文件{file_path}不存在')
        return

    md5_obj = hashlib.md5()

    chunk_size = 4096   # 4kb分片，避免文件过大爆内存
    try:
        with open(file_path, 'rb') as f:
            while chunk := f.read(chunk_size):
                md5_obj.update(chunk)
            md5_hex = md5_obj.hexdigest()
            return md5_hex
    except Exception as e:
        logger.error(f'[md5计算]计算文件{file_path}出错{str(e)}')

def pdf_loader(file_path: str, passwd=None) -> list[Document]:
    return PyPDFLoader(file_path, passwd).load()

def txt_loader(file_path: str) -> list[Document]:
    return TextLoader(file_path).load()