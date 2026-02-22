# 📘 Foundations Tutorial: From Zero to AI Agent

**Part of the [Agentic AI Cookbook](https://github.com/AI-with-Tamil/agentic-ai-cookbook) · [AI Tamil](https://www.youtube.com/@aiwith_tamil) on YouTube**

---

This tutorial walks you through every concept in the Foundations series with full code walkthroughs, experiments, and exercises. Work through it alongside the scripts in this folder.

---

## Prerequisites

### What You'll Need
- Python 3.10 or higher
- Basic Python knowledge (functions, loops, dictionaries)
- An OpenAI API key ([Get one here](https://platform.openai.com/api-keys))
- A text editor or IDE (VS Code recommended)

---

## Tutorial 1: Your First LLM Call

**File:** [`basics/llm_call.py`](./basics/llm_call.py)  
**Goal:** Understand how LLMs work at the most basic level.

### The Core Concept

Large Language Models (LLMs) are **stateless functions**:
- You send text → You get text back
- They don't remember previous conversations
- Each call is completely independent

Think of it like a calculator: you input numbers, get a result, but it doesn't remember what you calculated before.

### Running the Code

```bash
python basics/llm_call.py
```

### What's Happening?

Let's break down the code step by step:

```python
# 1. Import and setup
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()   # Loads your API key from the .env file
client = OpenAI()  # Creates the API client
```

```python
# 2. Define the AI's personality
system_prompt = "You are a helpful assistant."
```

The **system prompt** is like giving the AI its job description. It sets the tone and behaviour for the entire conversation.

```python
# 3. The conversation loop
while True:
    user_input = input("\nUser: ")
    
    if user_input.lower() in ["q", "exit", "quit"]:
        break
    
    # 4. Prepare the message
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_input}
    ]
    
    # 5. Call the API
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    
    # 6. Extract and display the response
    ai_response = response.choices[0].message.content
    print(f"\nChatbot: {ai_response}")
```

### Try This!

**Experiment 1: Tamil Language Assistant**
```python
system_prompt = "You are a helpful assistant who responds only in Tamil (தமிழ்)."
# Try asking: "Who is the legendary poet of Tamil Nadu?"
```

**Experiment 2: Ask follow-up questions**
```
User: My name is Murugan
Chatbot: Nice to meet you, Murugan!

User: What's my name?
Chatbot: I don't have that information.
```

❓ **Why doesn't it remember?** Because we're not sending the conversation history — each call is fresh!

---

## Tutorial 2: Adding Memory

**File:** [`building_blocks/memory.py`](./building_blocks/memory.py)  
**Goal:** Make the AI remember previous messages.

### The Problem

Try this with `llm_call.py`:
```
User: My favourite colour is blue
Chatbot: That's a lovely colour!

User: What's my favourite colour?
Chatbot: I don't know your favourite colour.
```

The AI has **no memory** because each request is independent.

### The Solution: Conversation History

```bash
python building_blocks/memory.py
```

### How It Works

```python
# 1. Create a history list (starts empty)
conversation_history = []

# 2. In the loop, append each new message
conversation_history.append({"role": "system", "content": system_prompt})
conversation_history.append({"role": "user", "content": user_input})

# 3. Send the ENTIRE history every time
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=conversation_history  # ← The full conversation every time
)

# 4. Save the AI's response too
ai_message = response.choices[0].message.content
conversation_history.append({"role": "assistant", "content": ai_message})
```

### The Magic

Each API call now includes the full conversation:
```
[System Prompt]
[User Message 1]
[Assistant Response 1]
[User Message 2]
[Assistant Response 2]
[User Message 3]  ← Current message
```

The AI "remembers" because it literally sees the entire conversation each time!

### Try This!

**Experiment 1: Multi-turn conversation**
```
User: I have a dog named Rockey
Chatbot: That's wonderful! Dogs make great companions.

User: What's my dog's name?
Chatbot: Your dog's name is Rockey!
```

**Experiment 2: Context building**
```
User: I'm planning a trip to Japan
Chatbot: Exciting! Japan is beautiful.

User: What should I pack?
Chatbot: For your trip to Japan, I'd recommend...
```

### 🐛 Educational Bug

Look at line 41 in `memory.py`:
```python
# conversation_history.append({"role": "assistant", "content": ai_message})
```

It's commented out! This means the AI's responses aren't being saved to history.

**Exercise:** Uncomment this line and observe how the behaviour changes. This is an intentional bug designed to help you understand what happens when you forget to save the assistant's responses.

### Understanding the Trade-off

**Pros:**
- AI remembers the full conversation
- Can reference previous topics naturally
- More human-like dialogue

**Cons:**
- Each message gets longer (more tokens = more cost)
- Eventually hits token limits
- Slower responses as history grows

**Production Solution:** Implement a sliding window or conversation summarisation.

---

## Tutorial 3: Giving the AI Hands (Tools)

**File:** [`building_blocks/tool.py`](./building_blocks/tool.py)  
**Goal:** Let the AI interact with the real world through function calls.

### The Problem

Try asking the basic chatbot:
```
User: What's the weather in Tokyo?
Chatbot: I don't have access to real-time weather data.
```

LLMs can only **talk**. They can't check weather, do maths, or access databases on their own.

### The Solution: Function Calling

```bash
python building_blocks/tool.py
```

### How It Works

#### Step 1: Define Python Functions

```python
def get_weather(city: str):
    """Mock weather data for educational purposes."""
    weather_data = {
        "tokyo": "Sunny, 25°C",
        "london": "Rainy, 15°C",
        "new york": "Cloudy, 20°C"
    }
    return weather_data.get(city.lower(), "Weather data not available")
```

These are completely normal Python functions. The AI doesn't run them — **your code does**.

#### Step 2: Describe the Tools to the AI

```python
tools_definition = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "Get the current weather for a specific city.",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {
                        "type": "string",
                        "description": "The city name, e.g., Tokyo"
                    }
                },
                "required": ["city"]
            }
        }
    }
]
```

This is like giving the AI an instruction manual for available tools. It tells the AI: "These tools exist — here's what they do and how to call them."

#### Step 3: The Agentic Loop

```python
while True:
    # Call AI with tools available
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        tools=tools_definition  # ← Tell the AI what tools exist
    )
    
    ai_msg = response.choices[0].message
    
    # Check if AI wants to use a tool
    if not ai_msg.tool_calls:
        # No tools needed — AI has the final answer
        print(f"Chatbot: {ai_msg.content}")
        break
    
    # AI wants to use a tool!
    for tool_call in ai_msg.tool_calls:
        name = tool_call.function.name
        args = json.loads(tool_call.function.arguments)
        
        # Execute the right tool
        if name == "get_datetime_info":
            result = str(get_datetime_info())
        elif name == "get_weather":
            result = get_weather(city=args["city"])
        elif name == "calculator":
            result = str(calculator(a=args["a"], b=args["b"], operation=args["operation"]))
        else:
            result = f"Error: Unknown tool '{name}'."
        
        # Send the result back to the AI
        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": result
        })
    
    # Loop back — the AI will now process the tool results
```

### The Flow

```
User: "What's the weather in Tokyo?"
  ↓
AI thinks: "I need to call get_weather with city='tokyo'"
  ↓
Your code executes: get_weather("tokyo") → "Sunny, 25°C"
  ↓
AI receives the result: "Sunny, 25°C"
  ↓
AI responds: "The weather in Tokyo is sunny with a temperature of 25°C"
```

### Try This!

**Experiment 1: Simple tool use**
```
User: What time is it?
[System] Calling 'get_datetime_info' with args: {}...
[Result] {'time': '14:30:45', 'date': '2025-06-10'}
Chatbot: It's currently 2:30:45 PM.
```

**Experiment 2: Multi-tool reasoning**
```
User: Is it warmer in Tokyo or London?

[AI wants to use 2 tool(s)]
[System] Calling 'get_weather' with args: {'city': 'tokyo'}...
[Result] Sunny, 25°C
[System] Calling 'get_weather' with args: {'city': 'london'}...
[Result] Rainy, 15°C

Chatbot: Tokyo is warmer at 25°C compared to London at 15°C.
```

**Experiment 3: Chained query**
```
User: Add 50 to 100, then tell me the time

[System] Calling 'calculator' with args: {'a': 50, 'b': 100, 'operation': 'add'}...
[Result] 150
[System] Calling 'get_datetime_info' with args: {}...
[Result] {'time': '14:35:22', 'date': '2025-06-10'}

Chatbot: 50 + 100 = 150. The current time is 2:35:22 PM.
```

### Key Insight

The AI doesn't execute code. It only:
1. **Decides** which tool to call and with what arguments
2. Waits while **your code** executes the tool
3. Reads the result and **formulates a response**

This separation is fundamental to how safe, controllable AI agents work.

### Adding Your Own Tools

Follow this 3-step pattern:

```python
# Step 1: Define the Python function
def search_database(query: str) -> str:
    # Your implementation here
    return results

# Step 2: Add to tools_definition
{
    "type": "function",
    "function": {
        "name": "search_database",
        "description": "Search the database for information",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "The search query"}
            },
            "required": ["query"]
        }
    }
}

# Step 3: Add to the execution logic
elif name == "search_database":
    result = str(search_database(**args))
```

---

## Tutorial 4: Knowledge Grounding (RAG)

**File:** [`building_blocks/retrieval.py`](./building_blocks/retrieval.py)  
**Goal:** Prevent hallucinations by grounding the AI in real knowledge.

### The Problem

LLMs can "hallucinate" (confidently make up facts):
```
User: What is GRPO in AI?
Chatbot: GRPO stands for General Reinforcement Policy Optimisation...
         (This might be completely made up!)
```

### The Solution: RAG (Retrieval-Augmented Generation)

```bash
python building_blocks/retrieval.py
```

### How It Works

#### Step 1: Create a Knowledge Base

```python
knowledge_base = [
    "Post-training has shifted from DPO towards Group Relative Policy Optimization (GRPO)...",
    "Reinforcement Learning with Verifiable Rewards (RLVR) is now standard...",
    "Recursive Self-Improvement Prompting (RSIP) allows models to generate..."
]
```

This is your source of truth. In production, this would be a vector database like Pinecone or Weaviate.

#### Step 2: Retrieve Relevant Facts

```python
def retrieve_context(query):
    query_words = query.lower().split()
    results = []
    
    for fact in knowledge_base:
        overlap = sum(1 for word in query_words if word in fact.lower())
        if overlap > 0:
            results.append((overlap, fact))
    
    results.sort(key=lambda x: x[0], reverse=True)
    return [r[1] for r in results[:3]]  # Top 3 most relevant facts
```

This is a simple keyword-based search. Production systems use semantic embeddings for much better results.

#### Step 3: Inject Context into the Prompt

```python
facts = retrieve_context(user_query)
context = "\n".join(facts)

system_prompt = (
    "You are an expert Researcher. Answer based ONLY on the provided [CONTEXT].\n"
    "If the answer is not in the [CONTEXT], strictly say: 'I do not have enough information.'\n\n"
    f"[CONTEXT]:\n{context}"
)
```

#### Step 4: Grounded Response

```python
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_query}
    ]
)
```

### The Flow

```
User: "What is GRPO?"
  ↓
Retrieve: ["Post-training has shifted from DPO towards GRPO...", ...]
  ↓
Inject into system prompt as [CONTEXT]
  ↓
AI reads context and answers ONLY based on it
  ↓
Chatbot: "GRPO (Group Relative Policy Optimization) is a technique that
          post-training has shifted towards from DPO for more efficient
          model alignment."
```

### Try This!

**Experiment 1: Knowledge-based query**
```
User: What is RLVR?
Chatbot: RLVR (Reinforcement Learning with Verifiable Rewards) is now
         standard for coding and math, reducing reliance on human
         preference data.
```

**Experiment 2: Out-of-knowledge query**
```
User: What is the capital of France?
Chatbot: I do not have enough information.
```

The AI admits it doesn't know because "France" isn't in the knowledge base — no hallucination!

**Experiment 3: Partial knowledge**
```
User: Tell me about multimodal AI
Chatbot: Based on the context, multimodal post-training now focuses on
         'semantic reorganisation' of image information to significantly
         reduce token consumption.
```

### Understanding RAG

**RAG = Retrieval-Augmented Generation**

1. **Retrieval** — Find relevant information from a knowledge base
2. **Augmentation** — Add that information to the prompt as [CONTEXT]
3. **Generation** — AI generates a response based on the provided context

**Benefits:**
- ✅ Reduces hallucinations significantly
- ✅ Grounds responses in verifiable facts
- ✅ Easy to update — just update your knowledge base
- ✅ Can cite sources

**Limitations:**
- ❌ Retrieval quality matters — bad search = bad answers
- ❌ Context window limits how much you can inject
- ❌ Simple keyword search misses semantic similarity

### Improving RAG (Next Steps)

**Better retrieval with embeddings:**
```python
from openai import OpenAI

def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return response.data[0].embedding

# Store embeddings for each fact
# Use cosine similarity for retrieval
```

**Better grounding:**
```python
system_prompt = (
    "You are an expert Researcher. Follow these rules strictly:\n"
    "1. Answer ONLY using information from [CONTEXT]\n"
    "2. If you use information, cite the specific fact\n"
    "3. If the answer is not in [CONTEXT], say: 'I do not have enough information.'\n"
    "4. Do not make assumptions or infer beyond what's stated\n\n"
    f"[CONTEXT]:\n{context}"
)
```

---

## 🎉 What You've Built

Congratulations! You now understand the four pillars of AI agents:

| # | Concept | What it does |
|---|---|---|
| 1 | **Basic LLM Call** | Send text → get text. The foundation of everything. |
| 2 | **Memory** | Send full conversation history to give the AI context. |
| 3 | **Tools** | Let the AI decide to call your Python functions. |
| 4 | **RAG** | Ground the AI's answers in a knowledge base. |

---

## 🛠️ Build Your Own Agent

Now combine all three building blocks:

```python
# Pseudo-code for a full agent
conversation_history = []  # Memory
tools = [...]              # Tools
knowledge_base = [...]     # RAG

while True:
    user_input = input("User: ")
    
    # 1. Retrieve relevant knowledge
    context = retrieve_context(user_input)
    
    # 2. Add to conversation history
    conversation_history.append({
        "role": "system",
        "content": f"Context: {context}"
    })
    conversation_history.append({
        "role": "user",
        "content": user_input
    })
    
    # 3. Agentic loop with tools
    while True:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=conversation_history,
            tools=tools
        )
        
        if not response.choices[0].message.tool_calls:
            break
        
        # Execute tools and add results to history...
    
    # 4. Save AI response to history
    conversation_history.append(response.choices[0].message)
```

---

## 💡 Project Ideas

**Beginner:**
1. **Personal Assistant** — Add tools for calendar, reminders, notes
2. **Study Buddy** — RAG with your own course notes or lecture slides
3. **Code Helper** — Tools for searching documentation
4. **Tamil Translator** — A specialised agent for translating English idioms into natural-sounding Tamil

**Intermediate:**
1. **Customer Support Bot** — RAG with a company knowledge base
2. **Research Assistant** — Web search tool + summarisation
3. **Tamil Literature Guide** — RAG focused on Thirukkural, providing explanations and context in modern Tamil
4. **Data Analyst** — Tools for querying databases and creating charts

---

## 📚 Further Reading

- [OpenAI Function Calling Docs](https://platform.openai.com/docs/guides/function-calling)
- [OpenAI Embeddings Docs](https://platform.openai.com/docs/guides/embeddings)
- [Ollama — Free local models](https://ollama.ai/)

---

## Conclusion

You now understand how AI agents work from first principles!

**Key Takeaways:**
- LLMs are stateless text functions
- Memory = sending conversation history with every request
- Tools = function calling; the AI decides, your code executes
- RAG = grounding in external knowledge to prevent hallucination

> **The best way to learn is by building. Start small, experiment, and gradually add complexity!**

---

*Part of the [Agentic AI Cookbook](https://github.com/AI-with-Tamil/agentic-ai-cookbook) by [AI Tamil](https://www.youtube.com/@aiwith_tamil)*
