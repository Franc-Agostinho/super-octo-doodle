# Local RAG Chatbot – 12-Week Roadmap (Hardware Optimized)

## Machine Specs

- 16GB RAM (15.8 usable)
- Intel i7 @ 2.60GHz
- 6GB VRAM GPU

## Primary Model

- LLaMA 3 8B (quantized) via Ollama
- Fallback Option: Mistral 7B (if faster performance needed)

---

## Week 1 – Local LLM Setup

**Goal:** Run LLaMA 3 locally
- Install Ollama
- Pull llama3 model
- Write Python script to query local model
**Deliverable:** Working local LLM script

## Week 2 – Embeddings Fundamentals

**Goal:** Understand semantic similarity

- Install sentence-transformers
- Use all-MiniLM-L6-v2 model
- Compute cosine similarity manually
**Deliverable:** Script demonstrating similarity matrix

## Week 3 – Build Mini Vector Store

**Goal:** Implement manual semantic search

- Store embeddings in JSON
- Write search(query, top_k=3)
- Rank via cosine similarity
**Deliverable:** Working semantic search engine

## Week 4 – ChromaDB Integration

**Goal:** Replace manual store with persistent DB

- Install chromadb
- Insert 20–50 chunks
- Query top-k with scores
**Deliverable:** Persistent vector DB

## Week 5 – Document Processing

**Goal:** Ingest PDFs

- Install pypdf
- Extract text
- Chunk (500 words, 100 overlap)
- Store in Chroma
**Deliverable:** Indexed real document

## Week 6 – First RAG Pipeline

**Goal:** Retrieval + Generation

- Embed question
- Retrieve top 3 chunks
- Build structured prompt
- Query LLaMA 3
**Deliverable:** CLI-based RAG chatbot

## Week 7 – Streamlit UI

**Goal:** Build product interface

- File upload
- Chat input
- Display answers
**Deliverable:** Minimal working web app

## Week 8 – Show Sources

**Goal:** Professional polish

- Display retrieved chunks
- Show similarity scores
- Add expandable “Sources” section
**Deliverable:** Explainable RAG system

## Week 9 – Retrieval Optimization

**Goal:** Improve quality

- Compare chunk sizes
- Add metadata (page number, doc name)
**Deliverable:** Improved retrieval performance

## Week 10 – Conversation Memory

**Goal:** Multi-turn chat

- Store chat history
- Append last 2 exchanges to prompt
- Control token limits
**Deliverable:** Context-aware chatbot

## Week 11 – Hardware Optimization

**Goal:** Optimize for 16GB RAM + 6GB VRAM

- Benchmark LLaMA 3 vs Mistral
- Adjust top_k (3–5)
- Lower temperature (0.2–0.4)
- Limit max tokens
**Deliverable:** Performance comparison report

## Week 12 – Portfolio Packaging

**Goal:** Make it recruiter-ready

- Clean repo structure
- Add architecture diagram
- Add screenshots
- Write detailed README
- Record demo video
**Deliverable:** Polished GitHub project

---

## Expected Performance (LLaMA 3 8B Quantized)

- 2–5s first token
- 10–25 tokens/sec generation
- Stable RAG performance on your hardware

## Learning Outcomes After 12 Weeks

- Understand embeddings mathematically
- Operate vector databases
- Build RAG system design
- Deploy local LLMs
- Design AI product architecture
