# 🤖 通义千问智能体对话项目

基于Python、LangChain和通义千问的最小可运行智能体对话系统。

## 📋 项目特点

- 🎯 **单文件运行**：main.py包含完整功能
- 🔗 **LangChain集成**：使用LangChain框架
- 🧠 **通义千问支持**：阿里云通义千问大模型
- 💬 **多轮对话**：支持上下文记忆
- 🎨 **美观界面**：Rich库美化终端输出
- ⚙️ **配置灵活**：环境变量配置

## 🚀 快速开始

### 1. 环境准备

确保已安装Python 3.8+：
```bash
python --version
```

### 2. 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 3. 配置API密钥

1. 访问 [阿里云DashScope控制台](https://dashscope.console.aliyun.com/)
2. 注册/登录并申请API Key
3. 编辑 `.env` 文件，替换 `YOUR_API_KEY` 为实际的API密钥：

```env
DASHSCOPE_API_KEY=sk-your-actual-api-key-here
QWEN_MODEL=qwen-turbo
```

### 4. 运行程序

```bash
python main.py
```

## 💡 使用说明

### 基本对话
直接输入文字即可与AI对话：
```
你: 你好，请介绍一下自己
🤖 AI助手: 你好！我是基于通义千问的AI助手...
```

### 特殊命令
- `/clear` - 清空对话历史
- `/help` - 显示帮助信息  
- `/quit` 或 `/exit` - 退出程序

## 📁 项目结构

```
py-project/
├── main.py              # 主程序文件
├── requirements.txt     # Python依赖
├── .env                # 环境变量配置
└── README.md           # 项目说明
```

## 🛠️ 依赖说明

- **langchain**: LangChain核心框架
- **langchain-community**: LangChain社区模型
- **dashscope**: 阿里云通义千问SDK
- **python-dotenv**: 环境变量管理
- **rich**: 终端美化库

## 🔧 配置选项

在 `.env` 文件中可配置：

- `DASHSCOPE_API_KEY`: 通义千问API密钥（必需）
- `QWEN_MODEL`: 模型名称（可选，默认qwen-turbo）

可用模型：
- `qwen-turbo`: 快速模型
- `qwen-plus`: 增强模型  
- `qwen-max`: 最强模型

## 🐛 常见问题

### 1. 导入错误
确保已安装所有依赖：
```bash
pip install -r requirements.txt
```

### 2. API密钥错误
- 检查 `.env` 文件中的API密钥是否正确
- 确认API密钥有效且有余额

### 3. 网络连接问题
- 确保网络连接正常
- 检查防火墙设置

## 📝 开发说明

### 扩展功能
- 修改 `main.py` 中的 `QwenChatAgent` 类
- 添加新的命令处理逻辑
- 自定义系统提示词

### 代码结构
- `QwenChatAgent`: 核心智能体类
- `chat()`: 处理对话逻辑
- `main()`: 主程序循环

## 📄 许可证

本项目仅供学习和研究使用。

## 🤝 贡献

欢迎提交Issue和Pull Request！

---

**注意**：使用本项目需要有效的阿里云通义千问API密钥。请遵守相关服务条款。