# RAG 智能客服系统

基于 RAG（Retrieval-Augmented Generation）技术的智能客服问答系统，支持知识库管理和多轮对话功能。

## 📋 项目简介

本项目是一个完整的智能客服解决方案，包含以下核心功能：

- **智能问答**：基于向量检索的 RAG 问答系统，提供准确的客服回答
- **知识库管理**：支持上传 TXT 文件构建和维护知识库
- **多轮对话**：支持会话历史记录，实现上下文关联的连续对话
- **流式输出**：实时显示 AI 回答，提升用户体验
- **向量存储**：使用 Chroma 向量数据库进行高效的语义检索

## 🛠️ 技术栈

- **框架与库**：
  - LangChain：RAG 应用开发框架
  - Streamlit：Web 界面构建
  - Chroma：向量数据库
  
- **AI 模型**：
  - 嵌入模型：阿里云 DashScope text-embedding-v4
  - 聊天模型：阿里云通义千问 qwen3-max
  
- **其他**：
  - Python 3.x
  - hashlib（MD5 去重）

## 📁 项目结构

```
RAG/
├── app_qa.py                  # 智能客服问答 Web 应用
├── app_file_uploader.py       # 知识库文件上传 Web 应用
├── rag.py                     # RAG 服务核心逻辑
├── knowledge_base.py          # 知识库管理服务
├── vector_stores.py           # 向量存储服务
├── file_history_store.py      # 会话历史存储
├── config_data.py             # 配置文件
├── data/                      # 示例知识库数据
│   ├── 尺码推荐.txt
│   ├── 洗涤养护.txt
│   └── 颜色选择.txt
├── chroma_db/                 # Chroma 向量数据库存储
├── chat_history/              # 会话历史记录
├── md5.txt                    # MD5 去重记录
└── requirements.txt           # Python 依赖包
```

## 🚀 快速开始

### 1. 环境要求

- Python 3.8+
- 阿里云 DashScope API Key

### 2. 安装依赖

```bash
pip install -r requirements.txt
```

### 3. 配置 API Key

设置阿里云 DashScope API Key 环境变量：

```bash
# Windows PowerShell
$env:DASHSCOPE_API_KEY="your-api-key-here"

# Linux/Mac
export DASHSCOPE_API_KEY="your-api-key-here"
```

### 4. 启动应用

#### 启动智能客服问答系统

```bash
streamlit run app_qa.py
```

#### 启动知识库上传系统

```bash
streamlit run app_file_uploader.py
```

访问浏览器显示的本地地址（通常为 `http://localhost:8501`）即可使用。

## 📖 使用说明

### 知识库管理

1. 运行 `app_file_uploader.py` 启动知识库上传服务
2. 上传 TXT 格式的知识库文件
3. 系统会自动进行文本分割、向量化并存储到 Chroma 数据库
4. 支持 MD5 去重，避免重复内容

### 智能问答

1. 运行 `app_qa.py` 启动客服问答系统
2. 在聊天界面输入问题
3. 系统会从知识库中检索相关文档，结合大模型生成回答
4. 支持多轮对话，自动维护会话历史

## ⚙️ 配置说明

在 `config_data.py` 中可以调整以下配置：

- **文本分割参数**：
  - `chunk_size`：分割后的文本段最大长度（默认 1000）
  - `chunk_overlap`：文本段之间的重叠数量（默认 100）
  - `separators`：段落划分符号
  
- **检索参数**：
  - `similarity_threshold`：检索返回的匹配文档数量（默认 2）
  
- **模型配置**：
  - `embedding_model_name`：嵌入模型名称
  - `chat_model_name`：聊天模型名称

## 🔧 核心模块说明

- **rag.py**：RAG 服务核心，构建 LangChain 执行链，整合检索和生成
- **knowledge_base.py**：知识库管理，处理文件上传、文本分割、向量化存储
- **vector_stores.py**：向量存储服务，提供检索器接口
- **file_history_store.py**：会话历史存储，基于文件的持久化方案
- **config_data.py**：全局配置文件

## 📝 示例数据

项目 `data/` 目录下提供了示例知识库文件：
- 尺码推荐
- 洗涤养护
- 颜色选择

可用于快速测试系统功能。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 👤 作者

ACSNOVICE

---

**注意**：使用前请确保已配置阿里云 DashScope API Key，否则无法正常使用 AI 模型服务。
