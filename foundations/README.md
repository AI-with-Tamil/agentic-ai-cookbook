# 🏗️ Foundations: Building AI Agents from Scratch

**Part of the [Agentic AI Cookbook](https://github.com/AI-with-Tamil/agentic-ai-cookbook) · [AI Tamil](https://www.youtube.com/@aiwith_tamil) on YouTube**

---

Welcome to **Foundations** — the first series in the Agentic AI Cookbook.

Instead of relying on heavy frameworks like LangChain or CrewAI, we build everything from **first principles** using plain Python and the OpenAI API. This "bare metal" approach means you'll understand *exactly* how AI agents think, remember, and act.

By the end of this series you'll have built:
- A basic LLM chatbot
- A chatbot with **memory**
- A chatbot with **tools** (function calling)
- A chatbot grounded in **knowledge** (RAG)

---

## 📂 Folder Structure

```
foundations/
├── README.md               ← You are here
├── TUTORIAL.md             ← Step-by-step guide for all 4 topics
├── basics/
│   └── llm_call.py         ← Your first LLM call
└── building_blocks/
    ├── memory.py           ← Adding conversation memory
    ├── tool.py             ← Giving the AI tools to use
    └── retrieval.py        ← Grounding the AI with knowledge (RAG)
```

---

## 🚀 Setup

### 1. Prerequisites
- **Python 3.10** or higher
- **Git**
- An **OpenAI API key** → [Get one here](https://platform.openai.com/api-keys)

### 2. Clone the Repository

```bash
git clone https://github.com/AI-with-Tamil/agentic-ai-cookbook.git
cd agentic-ai-cookbook/foundations
```

### 3. Set Up a Virtual Environment

#### 🍎 macOS / 🐧 Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
```

#### 🪟 Windows
```powershell
python -m venv .venv
.venv\Scripts\activate
```

### 4. Install Dependencies

#### Option A — Standard `pip`
```bash
pip install openai python-dotenv
```

#### Option B — Fast `uv` (recommended)
```bash
pip install uv
uv sync
```

### 5. Configure Your API Key

Create a `.env` file in the `foundations/` folder:

```env
OPENAI_API_KEY=sk-your-secret-key-here
```

> ⚠️ The `.env` file is already in `.gitignore` — your key won't be committed.

---

## 📚 The Learning Path

Work through the files **in order**. Each one builds on the previous.

---

### 🐣 Step 1 — The Basics: Your First LLM Call

**File:** [`basics/llm_call.py`](./basics/llm_call.py)

**Concept:** LLMs are stateless functions. You send text → you get text.

```bash
python basics/llm_call.py
```

**What you'll learn:**
- How to make a raw API call to an LLM
- What a system prompt is
- Why the AI can't remember your previous message (yet)

---

### 🧠 Step 2 — Memory: Keeping the Conversation Alive

**File:** [`building_blocks/memory.py`](./building_blocks/memory.py)

**Concept:** Manually manage a `messages` list and send the full conversation history with every request.

```bash
python building_blocks/memory.py
```

**What you'll learn:**
- How the context window works
- Why you must send history with every call
- The token cost trade-off

> 🐛 **Educational Bug:** Line 41 is intentionally commented out. Find it, understand why it matters, then uncomment it!

---

### 🤖 Step 3 — Tools: Giving the AI Hands

**File:** [`building_blocks/tool.py`](./building_blocks/tool.py)

**Concept:** Define Python functions, describe them to the LLM, and let the AI decide when to call them.

```bash
python building_blocks/tool.py
```

**What you'll learn:**
- How function calling (tool use) works
- The agentic loop: call → execute → result → call again
- How the AI reasons about which tool to use

**Tools included:**
| Tool | What it does |
|---|---|
| `get_datetime_info` | Returns the current date and time |
| `get_weather` | Returns mock weather for a city |
| `calculator` | Performs basic math operations |

---

### 📖 Step 4 — Retrieval (RAG): Grounding the AI in Facts

**File:** [`building_blocks/retrieval.py`](./building_blocks/retrieval.py)

**Concept:** Search a local knowledge base for relevant facts and inject them into the prompt before the AI answers.

```bash
python building_blocks/retrieval.py
```

**What you'll learn:**
- What Retrieval-Augmented Generation (RAG) is and why it matters
- How to prevent hallucinations
- How keyword-based retrieval works (and its limitations)

---

## 🧪 Try It Yourself

After running each script, try these experiments:

| Script | Try asking... |
|---|---|
| `llm_call.py` | "What's my name?" after telling it your name |
| `memory.py` | "What's my name?" after telling it your name |
| `tool.py` | "Is it warmer in Tokyo or London?" |
| `retrieval.py` | "What is GRPO?" and then "What is the capital of France?" |

---

## 💡 Concepts at a Glance

| Concept | One-liner |
|---|---|
| **LLM Call** | Text in → Text out. Stateless by nature. |
| **Memory** | Send the full message history with every request. |
| **Tools** | The AI *decides* to call a function; your code *executes* it. |
| **RAG** | Retrieve relevant facts → inject into prompt → grounded answer. |

---

## 📖 Detailed Tutorial

For a deep-dive walkthrough of every concept with code explanations, experiments, and exercises, see **[TUTORIAL.md](./TUTORIAL.md)**.

---

## ❓ FAQ

**Do I need machine learning experience?**  
No. You only need basic Python (functions, loops, dictionaries) and curiosity.

**Is this production-ready?**  
No — and that's intentional. This prioritises educational clarity over production features.

**Can I use a model other than OpenAI?**  
Yes! Any OpenAI-compatible API works:
```python
from openai import OpenAI
client = OpenAI(base_url="http://localhost:11434/v1", api_key="not-needed")  # Ollama
```

---

## 📺 Watch on YouTube

Follow along with the video series on the **[AI Tamil](https://www.youtube.com/@aiwith_tamil)** channel.

If this helped you, give the repo a ⭐ — it helps others find it!
