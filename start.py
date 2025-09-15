#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
机票价格查询工具启动脚本
快速启动Amadeus API航班搜索
"""

import os
import sys


def check_api_keys():
    """检查API密钥是否设置"""
    api_key = os.getenv('AMADEUS_API_KEY')
    api_secret = os.getenv('AMADEUS_API_SECRET')
    
    if not api_key or not api_secret:
        print("⚠️  未检测到Amadeus API密钥")
        print("\n请先设置API密钥:")
        print("1. 访问 https://developers.amadeus.com")
        print("2. 注册免费账户并获取API密钥")
        print("3. 设置环境变量:")
        print("   export AMADEUS_API_KEY='your_api_key'")
        print("   export AMADEUS_API_SECRET='your_api_secret'")
        print("\n或查看详细设置指南: API_SETUP.md")
        return False
    
    return True


def main():
    """主函数"""
    print("✈️  机票价格查询工具")
    print("=" * 40)
    
    # 检查API密钥
    if not check_api_keys():
        choice = input("\n是否继续使用演示数据？(y/n): ").strip().lower()
        if choice != 'y':
            print("请先设置API密钥后重新运行")
            return
    
    # 导入并运行主程序
    try:
        from working_amadeus_api import main as run_search
        run_search()
    except ImportError as e:
        print(f"❌ 导入错误: {e}")
        print("请确保 working_amadeus_api.py 文件存在")
    except Exception as e:
        print(f"❌ 运行错误: {e}")


if __name__ == "__main__":
    main()
