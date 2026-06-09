# 🤖 Local Modular AI Agent with LangGraph & Streamlit

A production-ready, ultra-lightweight local AI Agent built with **LangGraph**, **Streamlit**, and **Ollama**. This agent uses a local `llama3.2:1b` model and is equipped with custom tools (like a real-time system clock utility) to execute a dynamic ReAct (Reasoning + Acting) loop completely on your local machine.

## 🚀 Features
- **100% Local & Private:** No API keys required, no data leaves your machine.
- **Resource Optimized:** Fine-tuned via system configs to run cleanly on basic hardware (uses < 1.5 GB RAM).
- **State-of-the-Art Architecture:** Built using the modern LangGraph prebuilt framework for robust state management.

---

## 🛠️ Step-by-Step Setup Instruction

### 1. Install and Configure Ollama
First, download and install Ollama from [ollama.com](https://ollama.com).

Pull the optimized mini-model:
```bash
ollama pull llama3.2:1b

# Clone the repository
git clone <your-github-repo-url>
cd local-ai-agent

# Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install the Python dependencies
pip install -r requirements.txt

# Clone the repository
git clone <your-github-repo-url>
cd local-ai-agent

# Create a virtual environment
python3 -m venv venv
source venv/bin/activate

# Install the Python dependencies
pip install -r requirements.txt