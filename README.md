# Blog Pipeline — Multi-Agent AI Blog Generator

A multi-agent AI pipeline built with **LangChain** + **Groq** + **Tavily** that automatically searches the web, summarizes findings, and writes a complete blog post — all from a single topic input.

---

## How It Works (Big Picture)

```
You type a topic
      │
      ▼
┌─────────────────┐
│  Search Agent   │  ← searches the web with Tavily
│  (search_agent) │    returns raw text from 5 sources
└────────┬────────┘
         │  raw search results
         ▼
┌─────────────────┐
│  Summary Agent  │  ← Groq LLM (temp 0.3 — factual)
│ (summary_agent) │    extracts key facts & themes
└────────┬────────┘
         │  structured summary
         ▼
┌─────────────────┐
│   Blog Writer   │  ← Groq LLM (temp 0.7 — creative)
│  (blog_writer)  │    writes full blog post in Markdown
└────────┬────────┘
         │
         ▼
  Saved to output/
```

Each agent has ONE job. The output of each agent becomes the input of the next. This is called a **sequential multi-agent pipeline**.

---

## Folder Structure

```
blog_pipeline/
│
├── .env.example          ← copy this to .env and add your API keys
├── .gitignore            ← prevents secrets and junk from being committed
├── requirements.txt      ← all Python packages needed
├── main.py               ← START HERE — run this to generate a blog post
│
├── agents/               ← each agent is its own file
│   ├── __init__.py
│   ├── search_agent.py       ← Agent 1: web search with Tavily
│   ├── summary_agent.py      ← Agent 2: summarize with Groq LLM
│   └── blog_writer_agent.py  ← Agent 3: write blog post with Groq LLM
│
├── pipeline/             ← connects all agents in sequence
│   ├── __init__.py
│   └── blog_pipeline.py      ← orchestrates agents 1 → 2 → 3
│
├── config/               ← all settings in one place
│   ├── __init__.py
│   └── settings.py           ← API keys, model name, temperatures
│
├── prompts/              ← all LLM prompts in one place
│   ├── __init__.py
│   ├── summary_prompt.py     ← system + human messages for summarizer
│   └── blog_prompt.py        ← system + human messages for blog writer
│
├── utils/                ← helper tools
│   ├── __init__.py
│   └── file_helper.py        ← saves blog posts to output/ folder
│
└── output/               ← generated blog posts are saved here
    └── .gitkeep
```

---

## File-by-File Explanation

### `main.py`
The entry point. Run this with `python main.py`. It asks for a topic, calls `blog_pipeline()`, prints the result, and saves it to `output/`.

### `config/settings.py`
Loads API keys from `.env` and defines shared constants like model name and temperatures. All agents import from here — change the model once and it updates everywhere.

### `prompts/summary_prompt.py`
A `ChatPromptTemplate` that defines the role and instructions for the summarizer agent. Has a `system` message (role) and a `human` message (the actual task with variables `{topic}` and `{search_results}`).

### `prompts/blog_prompt.py`
Same structure as the summary prompt but designed for creative blog writing. Instructs the LLM on blog structure, tone, and length.

### `agents/search_agent.py`
Uses Tavily's `TavilySearchResults` tool. Calls `.invoke(topic)` which hits the Tavily API and returns a list of `{"url": ..., "content": ...}` dicts. Joins them into one text string.

### `agents/summary_agent.py`
Builds a LangChain LCEL chain: `summary_prompt | ChatGroq | StrOutputParser()`. The pipe `|` operator passes data left to right. Invokes it with the topic and raw search results.

### `agents/blog_writer_agent.py`
Same LCEL pattern as summary agent but uses `blog_prompt` and a higher temperature. Receives the summary and returns a complete Markdown blog post.

### `pipeline/blog_pipeline.py`
Imports and calls the three agents in order. Returns a dictionary with all intermediate results. This separation means you can add a 4th agent (e.g. SEO optimizer) by just adding one line here.

### `utils/file_helper.py`
Two functions: `save_blog()` saves just the blog post. `save_full_report()` saves everything — search results, summary, and blog post — in one Markdown file for debugging.

---

## Setup & Installation

### Step 1 — Get API Keys

**Groq (free):**
1. Go to [console.groq.com](https://console.groq.com)
2. Sign up (free)
3. Click "API Keys" → "Create API Key"
4. Copy the key

**Tavily (free tier):**
1. Go to [tavily.com](https://tavily.com)
2. Sign up (free — 1000 searches/month)
3. Copy your API key from the dashboard

---

### Step 2 — Clone & Install

```bash
# Clone or download the project
cd blog_pipeline

# Create a virtual environment (recommended)
python -m venv venv
source venv/bin/activate        # Mac/Linux
venv\Scripts\activate           # Windows

# Install all dependencies
pip install -r requirements.txt
```

---

### Step 3 — Add Your API Keys

```bash
# Copy the example file
cp .env.example .env
```

Open `.env` and fill in your keys:

```
GROQ_API_KEY=gsk_your_key_here
TAVILY_API_KEY=tvly-your_key_here
```

---

### Step 4 — Run It

```bash
python main.py
```

You will see:

```
=======================================================
   AI Blog Post Generator
   Powered by LangChain + Groq + Tavily
=======================================================

Enter a topic for your blog post: AI agents in 2026

=======================================================
  Blog Pipeline Started
  Topic: 'AI agents in 2026'
=======================================================

[Search Agent] Searching for: 'AI agents in 2026'
[Search Agent] Found 5 results

[Summary Agent] Summarizing search results...
[Summary Agent] Summary complete

[Blog Writer] Writing blog post...
[Blog Writer] Blog post complete

=======================================================
  Pipeline Complete!
=======================================================

=======================================================
  FINAL BLOG POST
=======================================================

# AI Agents Are Transforming How We Work in 2026

...full blog post here...

[File Helper] Blog post saved to: output/ai_agents_in_2026_20260424_1430.md

Save full report (search + summary + blog)? (y/n): y
[File Helper] Full report saved to: output/ai_agents_in_2026_20260424_1430_full_report.md

Done! Your blog post is saved to: output/ai_agents_in_2026_20260424_1430.md
```

---

## Key LangChain Concepts Used

### LCEL — The Pipe Operator `|`
LangChain Expression Language lets you connect components with `|`:

```python
chain = prompt | llm | StrOutputParser()
result = chain.invoke({"topic": "...", "search_results": "..."})
```

Data flows left to right: prompt formats the message → LLM generates a response → parser extracts the plain text string.

### ChatPromptTemplate
Defines reusable, parameterized prompts:

```python
from langchain.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "Tell me about {topic}.")
])
```

Variables like `{topic}` are filled in when you call `.invoke({"topic": "..."})`.

### ChatGroq
Drop-in replacement for `ChatOpenAI`. Uses Groq's ultra-fast inference API:

```python
from langchain_groq import ChatGroq

llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0.7)
```

### StrOutputParser
Extracts the plain text string from the LLM's response object:

```python
from langchain_core.output_parsers import StrOutputParser

parser = StrOutputParser()
# Turns AIMessage(content="Hello") → "Hello"
```

### Temperature
Controls creativity vs accuracy:

| Value | Use case |
|-------|----------|
| `0.0` | Deterministic, always same output |
| `0.3` | Factual extraction (summary agent) |
| `0.7` | Creative writing (blog writer) |
| `1.0+` | Very creative / experimental |

---

## How to Customize

### Change the model
In `config/settings.py`:
```python
LLM_MODEL = "llama-3.3-70b-versatile"   # change this
```

Other Groq models you can try:
- `"llama-3.1-8b-instant"` — faster and lighter
- `"mixtral-8x7b-32768"` — longer context window
- `"gemma2-9b-it"` — Google's Gemma model

### Get more search results
In `config/settings.py`:
```python
SEARCH_RESULTS = 10   # increase from 5 to 10
```

### Change the blog style
Edit `prompts/blog_prompt.py` — change the system message instructions. For example, add: `"Write in the style of a newsletter"` or `"Always include a TL;DR at the top"`.

### Add a 4th agent (e.g. SEO optimizer)
1. Create `agents/seo_agent.py`
2. Create `prompts/seo_prompt.py`
3. In `pipeline/blog_pipeline.py`, add one line after blog_writer:
```python
seo_post = seo_agent(blog_post)
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `GROQ_API_KEY not found` | Check `.env` file exists and has no spaces around `=` |
| `TAVILY_API_KEY not found` | Same — check `.env` file |
| `ModuleNotFoundError` | Run `pip install -r requirements.txt` |
| Empty search results | Try a more specific topic |
| Blog post too short | Edit the length instruction in `prompts/blog_prompt.py` |
| Rate limit error | Groq free tier has limits — wait a few seconds and retry |

---

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `langchain` | latest | Core framework |
| `langchain-groq` | latest | Groq LLM integration |
| `langchain-community` | latest | Tavily search tool |
| `tavily-python` | latest | Web search API client |
| `python-dotenv` | latest | Load `.env` file |

---

## Project Design Principles

**Separation of concerns** — Each file does one thing. Agents don't know about prompts directly, the pipeline doesn't know how agents work internally.

**Easy to extend** — Add a new agent by creating one file and one line in `blog_pipeline.py`.

**Easy to debug** — Every agent prints its status. Save the full report to see every intermediate step.

**Reusable** — Import `blog_pipeline()` into any other Python project in one line.

---

## License

MIT — free to use, modify, and distribute.
#   B l o g - W r i t e r - A g e n t  
 