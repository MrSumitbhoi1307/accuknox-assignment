# Assignment 2: Written Answers

## Q1: Self-Rating

## Q2: Key Architectural Components of an LLM-Based Chatbot

## Q3: Vector Databases and My 

## Q1. Self-Rating

- **AI – B:** Understand core concepts and have integrated AI APIs into projects like DevFlow AI and Shiv Samarth.
- **LLM – B:** Can use prompts, Gemini API, and basic RAG. I still refer to documentation for complex setups.
- **ML – B:** Understand the basics and have built a Customer Churn Prediction project using Python and XGBoost with guidance.
- **Deep Learning – C:** Understand basic neural network theory but have limited hands-on experience training models from scratch.

## Q2. Key Architectural Components of an LLM-Based Chatbot

**Architecture Diagram:**

```mermaid
flowchart LR
    U[User] --> F[Frontend]
    F --> B[Backend]
    B --> R[Retrieval / RAG]
    R --> L[LLM]
    L --> A[Answer]
```

**Frontend:** Built with React to accept user questions and display responses.

**Backend/API:** Built with Node.js or FastAPI to handle requests and keep API keys hidden.

**LLM:** Generates answers using the prompt and retrieved context.

**Memory:** Saves recent messages so the chatbot can remember the conversation.

**RAG (Retrieval-Augmented Generation):**
- Large PDFs are split into small chunks to manage token limits and improve accuracy.
- Chunks are converted into embeddings (numbers representing meaning).
- When a user asks a question, similarity search finds the top 3–5 matching chunks.
- Those chunks and the question are sent to the LLM to reduce guessing.

**Security:**
- **Prompt Injection:** Separate system instructions from user input, treat PDF text as untrusted, and give the LLM only the permissions it needs.
- **Data Isolation:** Use JWT login and filter by user role so one user cannot access another user's files.
- **API Key Safety:** Keep keys in server-side `.env` files, use HTTPS, and add rate limiting.

**Evaluation:**
- Test with sample Q&A pairs.
- Check whether retrieved chunks match the answer.
- Add thumbs-up/down feedback.

## Q3. Vector Databases and My Choice

**What is a Vector Database?**

A vector database stores text as embeddings (numbers) and finds matches based on meaning instead of exact keywords.

**My Problem:** Building a Q&A chatbot for 500 PDFs, around 1,000 users, with a low budget and role-based access control.

| Database | Cost | Scale | Best For |
|---|---|---|---|
| PostgreSQL + pgvector | Low | Small–Medium | Keeping SQL data and vectors together |
| Chroma | Free (local) | Small | Testing and quick prototypes |
| Qdrant | Free (self-hosted) / Paid (cloud) | High | Fast search with metadata filters |
| Pinecone | Paid (cloud) | Very High | Large applications with zero server management |

**My Choice: PostgreSQL + pgvector**

I would choose PostgreSQL + pgvector because it keeps users, roles, and embeddings in one database. It makes role-based filtering simple using SQL and fits my low-budget requirement.

For millions of documents, I would consider moving to Qdrant or Pinecone.