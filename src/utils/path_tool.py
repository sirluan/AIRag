"""
为整个项目提供绝对路径
"""

import os

def get_project_root() -> str:
    """
    获取工程所在根目录
    :return: 字符串根目录
    """
    # 当前文件的绝对路径
    current_file = os.path.abspath(__file__)
    # 文件所在文件夹的绝对路径
    current_dir = os.path.dirname(current_file)
    # 获取工程根目录
    return os.path.dirname(current_dir)

def get_abs_path(relative_path: str) -> str:
    abs_path = get_project_root()
    return os.path.join(abs_path, relative_path)

