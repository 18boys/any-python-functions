# 部署指南 - Markdown to DOCX Converter

## ⚠️ 重要：Vercel 限制

**Vercel 不能运行 pandoc**，因为它是系统可执行文件。

## 方案对比

### 方案 1: Vercel 部署 (纯 Python)
**适用**: Vercel, Netlify, Cloudflare Workers
**依赖**: python-docx

**优点**:
- ✅ 可部署到 Vercel
- ✅ 纯 Python，无系统依赖
- ✅ 简单快捷

**缺点**:
- ❌ 公式支持差
- ❌ 某些格式不完全兼容

### 方案 2: Heroku/Railway 部署 (Pandoc)
**适用**: Heroku, Railway, DigitalOcean, AWS
**依赖**: pandoc + pypandoc

**优点**:
- ✅ 完整 pandoc 支持
- ✅ 公式支持好
- ✅ Word 兼容性高

**缺点**:
- ❌ 需要系统包支持
- ❌ 不能部署到 Vercel

## 快速切换

### 切换到 Vercel 兼容版本
```bash
pip install python-docx lxml
```

### 切换到 Pandoc 版本
```bash
pip install pypandoc
```

## 命令总结

```bash
# 本地开发
python3 dev_server.py

# Vercel 部署
vercel

# Heroku 部署
heroku create && git push heroku main
```
