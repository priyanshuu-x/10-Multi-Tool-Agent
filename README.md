# 🤖 Multi-Tool Agent

A simple AI agent built with **LangChain** and **Ollama** that can use multiple tools to solve user queries. The agent automatically decides which tool(s) to call and combines their results into a final answer.

## 📸 Demo

<p align="center">
  <img src="image/output.png" alt="Demo" width="800">
</p>

## 🚀 Features

- Multi-Tool Agent
- Calculator Tool
- Weather Tool (Mock)
- Word Counter Tool
- LangChain Agents
- Ollama (Llama 3.2)
- Interactive CLI

## 🛠️ Tech Stack

- Python
- LangChain
- Ollama
- Llama 3.2

## 📂 Project Structure

```text
09-Multi-Tool-Agent/
├── image/
│   └── output.png
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation

```bash
git clone https://github.com/yourusername/09-Multi-Tool-Agent.git
cd 09-Multi-Tool-Agent

pip install -r requirements.txt
ollama pull llama3.2

python main.py
```

## ⭐ Example

```text
You: What is 20 * 3, and what's the weather in Mumbai?

Final Answer:
20 × 3 = 60.
The weather in Mumbai is 29°C and humid.
```

---
Give the repository a ⭐ if you found it useful.