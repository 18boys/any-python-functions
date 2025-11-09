# 完整解决方案

## 问题
Vercel 不能运行 pandoc（系统可执行文件）

## 解决方案

### 方案 1: Vercel 部署（纯 Python）
```bash
# 1. 复制文件
cp requirements-virtualenv.txt requirements.txt

# 2. 安装依赖
pip install -r requirements.txt

# 3. 回退到 python-docx 版本
# (需要修改 src/converter/docx_generator.py)

# 4. 部署
vercel deploy
```

### 方案 2: 本地开发（完整功能）
```bash
# 1. 复制文件
cp requirements-local.txt requirements.txt

# 2. 安装依赖
pip install -r requirements.txt

# 3. 保持当前 pypandoc 版本

# 4. 运行
python3 dev_server.py
```

### 方案 3: 其他平台
```bash
# 平台: Heroku, Railway, DigitalOcean
# 使用 requirements-local.txt
# 支持完整 pandoc 功能
```

## 当前状态
- 当前使用 pypandoc (完整功能)
- 服务器运行在 http://localhost:5001
- 适合本地开发

## 快速切换命令
```bash
# 切换到 Vercel 兼容
cp requirements-virtualenv.txt requirements.txt
pip install -r requirements.txt

# 切换到完整功能
cp requirements-local.txt requirements.txt
pip install -r requirements.txt
```
