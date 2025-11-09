# 纯 Python 版本 (适用于 Vercel)

如果不想依赖 Pandoc，可以使用纯 Python 方案。

## 依赖
```
python-docx>=0.8.11
lxml>=4.9.0
```

## 方案
将 `src/converter/docx_generator.py` 改回使用 `python-docx`。

## 优点
- ✅ 适合 Vercel 部署
- ✅ 不需要系统级依赖
- ✅ 纯 Python 实现

## 缺点
- ❌ 对 LaTeX 公式支持较差
- ❌ 某些格式可能不完全兼容
- ❌ 需要手动处理所有格式

## 命令
```bash
# 安装依赖
pip install python-docx lxml

# 使用纯 Python 版本
python3 md2docx_enhanced.py input.md
```
