"""
便捷的数据初始化脚本
可以直接从backend目录运行
"""
import sys
import os

# 添加项目根目录到路径
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
sys.path.insert(0, project_root)

# 导入数据生成脚本
from database.init_data import main

if __name__ == '__main__':
    main()

