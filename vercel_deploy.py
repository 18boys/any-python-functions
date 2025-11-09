#!/usr/bin/env python3
"""
Vercel-compatible version with automatic pandoc download
"""

import pypandoc
import os
import sys

def ensure_pandoc():
    """确保 pandoc 可用，自动下载如果需要"""
    try:
        # 尝试获取版本
        version = pypandoc.get_pandoc_version()
        print(f"✓ Pandoc 版本: {version}")
        return True
    except:
        # 如果 pandoc 不存在，尝试下载
        try:
            print("正在下载 pandoc...")
            pypandoc.download_pandoc()
            print("✓ Pandoc 下载完成")
            return True
        except Exception as e:
            print(f"✗ 下载失败: {e}")
            return False

if __name__ == '__main__':
    # 预下载 pandoc
    if not ensure_pandoc():
        sys.exit(1)
    
    print("环境准备完成！")
