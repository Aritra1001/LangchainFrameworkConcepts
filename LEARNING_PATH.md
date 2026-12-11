# LangChain learning path

A step-by-step plan for learning LangChain v1 (Python) and LangGraph, from a first model call to a finished project.
Every step matches one folder in this repo and links to the official docs at https://docs.langchain.com.

**Your setup:** Python 3.13, `langchain` 1.5, `langgraph` 1.2. Model calls go through Groq (free tier), and you pick the model with `MODEL` in `.env`.

## How to work through each step

1. Read the linked doc pages first. Skim them; don't try to memorise them.
2. Run each lesson file in order: `.venv\Scripts\python.exe <folder>\<file>.py`
3. Change the code and run it again. Most of the learning happens here.
4. Do the **Exercises** at the bottom of each lesson file.
5. Move on when you can tick every box under **Done when**.

Activate the virtual environment once per terminal: `.venv\Scripts\Activate.ps1`. After that, `python file.py` is enough.

---

## Step 0: Setup ✅ (done)

- `00_hello.py`: loads `.env`, builds a model with `init_chat_model`, gets one reply.
- Docs: [Install](https://docs.langchain.com/oss/python/langchain/install) · [Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart)

---

## Step 1: Foundations: models, messages, prompts, tools (`01_foundations/`)

**Goal:** understand the building blocks that every agent uses internally.

| Lesson | File | You learn |
|---|---|---|
| 1.1 | `foundation.py` | `invoke`, `stream`, `batch`, `ainvoke` (you started this one) |
| 1.2 | `02_messages.py` | System, Human and AI messages; chat history; reading the response object |
| 1.3 | `03_prompt_templates.py` | `ChatPromptTemplate`, placeholders, chaining with `\|` |
| 1.4 | `04_structured_output.py` | Getting typed Pydantic objects back instead of text |
| 1.5 | `05_tool_calling.py` | `@tool`, `bind_tools`, and running the tool loop **by hand** |

**Docs:** [Models](https://docs.langchain.com/oss/python/langchain/models) · [Messages](https://docs.langchain.com/oss/python/langchain/messages) · [Structured output](https://docs.langchain.com/oss/python/langchain/structured-output) · [Tools](https://docs.langchain.com/oss/python/langchain/tools)

**Done when:**
- [ ] You can explain the difference between `invoke`, `stream` and `batch`
- [ ] You can keep a multi-turn conversation going by passing a list of messages
- [ ] You can get a Pydantic object back from a model
- [ ] You can explain the four steps of a tool call: the model asks for a tool, you run it, you send back a `ToolMessage`, the model answers

---

## Step 2: Agents (`02_agents/`)

**Goal:** let LangChain run the tool loop you wrote by hand in lesson 1.5.

Planned lessons:
1. `01_first_agent.py`: `create_agent(model, tools, system_prompt)`, then `agent.invoke({"messages": [...]})`
2. `02_agent_streaming.py`: watch the agent think step by step (`stream_mode="updates"` and `"messages"`)
3. `03_agent_memory.py`: short-term memory with `InMemorySaver` and `thread_id`
4. `04_agent_structured_output.py`: `response_format=` to get a typed final answer
5. `05_runtime_context.py`: pass user info to tools with `context_schema` and `ToolRuntime`

**Docs:** [Agents](https://docs.langchain.com/oss/python/langchain/agents) · [Short-term memory](https://docs.langchain.com/oss/python/langchain/short-term-memory) · [Streaming](https://docs.langchain.com/oss/python/langchain/streaming) · [Runtime](https://docs.langchain.com/oss/python/langchain/runtime)

**Done when:**
- [ ] You have built an agent with two or more of your own tools
- [ ] The agent remembers your name across turns in the same thread, and forgets it in a new thread
- [ ] You can stream the agent's tool calls as they happen

---

## Step 3: RAG, chatting with your own documents (`03_rag/`)

**Goal:** give the model knowledge it was never trained on.

Planned lessons:
1. Load documents (text, PDF, web page) into `Document` objects
2. Split them into chunks (`RecursiveCharacterTextSplitter`), and see why chunk size matters
3. Embeddings and a vector store: turn text into vectors and search by meaning
4. Wrap the retriever as a **tool** and give it to an agent (agentic RAG)

> Note: Groq has no embedding models. In this step we add a local embedding model (it runs on your machine, no key needed). We'll install it when we get there.

**Docs:** [Build a knowledge base](https://docs.langchain.com/oss/python/langchain/knowledge-base) · [Chunking](https://docs.langchain.com/oss/python/langchain/chunking) · [Retrieval optimization](https://docs.langchain.com/oss/python/langchain/retrieval-optimization)

**Done when:**
- [ ] The agent answers questions about a document of yours and cites the chunks it used
- [ ] You can explain why the retriever is a tool rather than a fixed step

---

## Step 4: Middleware: controlling the agent (`04_middleware/`)

**Goal:** change what the agent does before and after each model or tool call, without rewriting it.

Planned lessons:
1. Built-in middleware: summarising long chats, call limits, PII redaction
2. Human-in-the-loop: pause before a risky tool runs and ask for approval
3. Custom middleware with `@before_model`, `@after_model`, `@wrap_tool_call`, `@dynamic_prompt`
4. Guardrails: block or rewrite unsafe input and output

**Docs:** [Middleware overview](https://docs.langchain.com/oss/python/langchain/middleware/overview) · [Built-in](https://docs.langchain.com/oss/python/langchain/middleware/built-in) · [Custom](https://docs.langchain.com/oss/python/langchain/middleware/custom) · [Human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop) · [Guardrails](https://docs.langchain.com/oss/python/langchain/guardrails)

**Done when:**
- [ ] The agent stops and waits for your "yes" before running a tool you marked as sensitive
- [ ] You have written one custom middleware, for example one that logs every model call

---

## Step 5: LangGraph: building your own workflows (`05_langgraph/`)

**Goal:** understand the engine underneath `create_agent`, and build flows that a simple agent can't express.

Planned lessons:
1. `StateGraph`: state, nodes and edges; a three-step pipeline
2. Conditional edges: routing and branching
3. Rebuilding an agent loop by hand as a graph
4. Persistence and checkpointers: resume, replay and time travel
5. `interrupt()`: human input in the middle of a graph
6. Common patterns: prompt chaining, routing, parallel work, orchestrator-worker

**Docs:** [Overview](https://docs.langchain.com/oss/python/langgraph/overview) · [Quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart) · [Thinking in the Graph API](https://docs.langchain.com/oss/python/langgraph/thinking-in-graph-api) · [Graph API](https://docs.langchain.com/oss/python/langgraph/graph-api) · [Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents) · [Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) · [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts)

**Done when:**
- [ ] You can draw your graph (`graph.get_graph().draw_mermaid()`) and explain each edge
- [ ] You can explain when to use `create_agent` and when to build a graph yourself

---

## Step 6: The ecosystem (`06_ecosystem/`)

**Goal:** the tools you need to debug, test and grow real applications.

Planned lessons:
1. **LangSmith** tracing: set `LANGSMITH_TRACING=true` in `.env` and inspect every run in the browser
2. **Long-term memory** with a `Store`: remember facts across conversations
3. **MCP**: use tools from Model Context Protocol servers
4. **Multi-agent**: subagents, handoffs and routers
5. **Testing and evals**: unit-testing agents and scoring their answers
6. (Optional) **Deep Agents** and **LangSmith Studio**

**Docs:** [Observability](https://docs.langchain.com/oss/python/langchain/observability) · [Long-term memory](https://docs.langchain.com/oss/python/langchain/long-term-memory) · [MCP](https://docs.langchain.com/oss/python/langchain/mcp/index) · [Multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent/index) · [Testing](https://docs.langchain.com/oss/python/langchain/test/index) · [Deep Agents](https://docs.langchain.com/oss/python/deepagents/overview)

---

## Step 7: Capstone (`07_capstone/`)

**Goal:** build one complete project that uses everything above. Some ideas:

- **Personal docs assistant:** RAG over your notes, memory of past chats, approval before it writes files
- **Research agent:** web search tool, a summary step, structured report output, LangSmith tracing
- **SQL analyst:** asks questions of a SQLite database, with human approval for queries ([SQL agent tutorial](https://docs.langchain.com/oss/python/langchain/sql-agent))

---

## Handy references

- [What's new in LangChain v1](https://docs.langchain.com/oss/python/releases/langchain-v1): read this if you find old tutorials online. Many of them use deprecated APIs such as `AgentExecutor`, `LLMChain` and `initialize_agent`.
- [Common errors](https://docs.langchain.com/oss/python/common-errors)
- [API reference](https://docs.langchain.com/oss/python/reference/overview)

### Import cheat sheet (v1)

```python
from langchain.chat_models import init_chat_model
from langchain.messages import SystemMessage, HumanMessage, AIMessage, ToolMessage
from langchain.tools import tool, ToolRuntime
from langchain.agents import create_agent
from langchain.agents.middleware import before_model, after_model, wrap_tool_call, dynamic_prompt
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.store.memory import InMemoryStore
from langgraph.graph import StateGraph, START, END
```
