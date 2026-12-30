# AI_Customer_support_agent
Built a stateful AI Customer Support Agent using LangGraph, Python, and SQLite checkpointing (SqliteSaver), orchestrating multi-step ticket classification, knowledge retrieval, and response generation with persistent thread tracking.
Engineered a dual Human-in-the-Loop (HITL) safety workflow leveraging LangGraph interrupt() and Command(resume=...) primitives, dynamically pausing execution for human approval or response editing on high-urgency, sensitive (billing/account), or low-confidence (<0.80) tickets.
Implemented structured LLM pipelines and grounded RAG using Groq (gpt-oss-120b) and Pydantic schemas to enforce deterministic classification and draft policy-compliant resolutions backed by a custom category-weighted retriever and interactive CLI.
