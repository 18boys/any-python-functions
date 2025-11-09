# Markdown to DOCX Converter

一个纯 Python 的 Markdown 到 Word 文档转换服务，支持 Vercel Serverless 部署。

## 功能特性

- 🚀 **纯 Python 实现** - 无需系统级依赖（不需要 Pandoc）
- ☁️ **Vercel Ready** - 支持 Serverless 部署
- 📝 **完整 Markdown 支持** - 标题、列表、表格、代码块等
- 🔢 **LaTeX 公式** - 支持行内和块级数学公式
- 🔧 **自动格式修正** - 自动修正不规范的公式格式
- 🌐 **Web 界面** - 提供美观的测试页面
- 📡 **RESTful API** - 简单易用的 API 接口

## 项目结构

```
any-python-functions/
├── api/                        # Vercel API 路由
│   ├── __init__.py
│   ├── convert.py             # 转换 API
│   └── health.py              # 健康检查
├── src/                        # 核心代码
│   ├── __init__.py
│   ├── converter/             # 转换器模块
│   │   ├── __init__.py
│   │   ├── formula_fixer.py   # 公式修正
│   │   ├── markdown_processor.py  # Markdown 解析
│   │   └── docx_generator.py      # DOCX 生成
│   └── utils/                 # 工具函数
│       └── __init__.py
├── public/                     # 静态文件
│   └── index.html             # 测试页面
├── tests/                      # 测试
├── requirements.txt            # Python 依赖
├── vercel.json                # Vercel 配置
└── README.md
```

## 快速开始

### 本地开发

#### 1. 克隆项目

```bash
git clone <your-repo-url>
cd any-python-functions
```

#### 2. 安装依赖

```bash
pip install -r requirements.txt
```

#### 3. 本地测试

使用 Vercel CLI 进行本地测试：

```bash
# 安装 Vercel CLI
npm install -g vercel

# 启动本地开发服务器
vercel dev
```

或者使用 Python 直接测试转换功能：

```python
from src.converter import MarkdownToDocxConverter

markdown = "# Hello World\n\nThis is **bold** text."
converter = MarkdownToDocxConverter()
docx_bytes = converter.convert(markdown)

with open('output.docx', 'wb') as f:
    f.write(docx_bytes)
```

### Vercel 部署

#### 1. 安装 Vercel CLI

```bash
npm install -g vercel
```

#### 2. 登录 Vercel

```bash
vercel login
```

#### 3. 部署

```bash
vercel --prod
```

部署完成后，你会获得一个 URL，例如：`https://your-project.vercel.app`

## API 使用

### 端点: POST /api/convert

将 Markdown 字符串转换为 DOCX 文档

**请求示例:**

```bash
curl -X POST https://your-project.vercel.app/api/convert \
  -H "Content-Type: application/json" \
  -d '{"markdown": "# Hello World\n\nThis is a **test**"}' \
  --output output.docx
```

**请求体 (JSON):**

```json
{
  "markdown": "# Your Markdown Content\n\nWith **formatting** and $formulas$"
}
```

**响应:**

- 成功: 返回 DOCX 文件（二进制流）
- 失败: 返回 JSON 错误信息

```json
{
  "error": "错误描述"
}
```

### 端点: GET /api/health

检查服务健康状态

**响应:**

```json
{
  "status": "ok",
  "message": "Markdown to DOCX converter is running",
  "version": "2.0.0"
}
```

## 支持的 Markdown 功能

- **标题**: `#` `##` `###`
- **列表**: 有序列表和无序列表
- **文本格式**: **粗体**, *斜体*, `代码`
- **代码块**: ` ```python ... ``` `
- **表格**
- **链接**: `[text](url)`
- **图片**: `![alt](url)`
- **数学公式**:
  - 行内公式: `$E=mc^2$`
  - 块级公式: `$$\nE=mc^2\n$$`

## 公式格式说明

API 会自动修正不规范的公式格式:

- `$ formula $` (有空格) → `$formula$` (无空格)
- `$ \n formula \n $` (跨行) → `$$\nformula\n$$` (块级)

推荐格式:
- 行内公式: `$E=mc^2$` (紧邻 $，无空格)
- 块级公式: `$$\nE=mc^2\n$$` (使用双 $$，换行)

## Python 代码示例

```python
from src.converter import MarkdownToDocxConverter

markdown = """
# 示例文档

这是一个包含公式的文档: $E=mc^2$

块级公式:
$$
\\frac{-b \\pm \\sqrt{b^2-4ac}}{2a}
$$
"""

converter = MarkdownToDocxConverter()
docx_bytes = converter.convert(markdown)

with open('output.docx', 'wb') as f:
    f.write(docx_bytes)
print("转换成功!")
```

## Web 界面

访问部署的 URL（或本地 http://localhost:3000）可以使用 Web 界面:

1. 在文本框中输入或粘贴 Markdown 内容
2. 点击"转换为 DOCX"按钮
3. 自动下载生成的 Word 文档

## 架构说明

### 核心模块

- **formula_fixer.py**: 自动修正 LaTeX 公式格式
- **markdown_processor.py**: 解析 Markdown 为结构化数据
- **docx_generator.py**: 使用 python-docx 生成 Word 文档

### API 层

- **convert.py**: 转换接口，接收 Markdown，返回 DOCX
- **health.py**: 健康检查接口

### 优势

1. **无系统依赖**: 纯 Python 实现，不需要安装 Pandoc
2. **Serverless 友好**: 适合 Vercel、AWS Lambda 等部署
3. **模块化设计**: 易于测试和维护
4. **可扩展**: 易于添加新的 Markdown 特性

## 开发指南

### 添加新的 Markdown 功能

1. 在 `markdown_processor.py` 中添加解析逻辑
2. 在 `docx_generator.py` 中添加渲染逻辑
3. 更新测试用例

### 运行测试

```bash
# 安装测试依赖
pip install pytest

# 运行测试
pytest tests/
```

## 故障排除

### 依赖安装失败

确保使用 Python 3.7 或更高版本：

```bash
python --version
pip install --upgrade pip
pip install -r requirements.txt
```

### Vercel 部署失败

1. 检查 `vercel.json` 配置是否正确
2. 确保 `requirements.txt` 中的依赖版本兼容
3. 查看 Vercel 部署日志排查错误

### 公式渲染问题

生成的 Word 文档中，公式显示为斜体文本（Cambria Math 字体）。如需更高级的公式渲染，可以考虑：

1. 使用 MathType 或其他公式编辑器
2. 集成专门的数学公式库
3. 在 Word 中手动转换为公式对象

## 性能优化

- 单次转换通常在 1-2 秒内完成
- Vercel 函数内存设置为 1024MB，超时时间 10 秒
- 建议单个 Markdown 文件不超过 10MB

## 许可证

MIT License

## 致谢

基于原始脚本 `fix_formulas.py` 和 `md2docx_enhanced.py` 重构而成。
