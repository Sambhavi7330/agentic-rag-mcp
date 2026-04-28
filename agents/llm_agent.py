from groq import Groq

client = Groq(api_key=os.getenv("GROQ_API_KEY"))  # ⚠️ move this to .env later

class LLMAgent:
    def handle(self, message, router):

        context_list = message.payload["context"]
        context = "\n".join(context_list)
        query = message.payload["query"]

        # =========================
        # ✅ HISTORY (multi-turn)
        # =========================
        history = message.payload.get("history", [])

        history_text = ""
        for h in history[-3:]:
            history_text += f"{h['role']}: {h['content']}\n"

        query_lower = query.lower()
        context_lower = context.lower()

        # =========================
        # ✅ FIX 1 — DOCUMENT TYPE DETECTION
        # =========================
        if any(k in context_lower for k in ["career objective", "technical skills", "education"]):
            if any(q in query_lower for q in ["what is", "represents", "document type"]):
                return {
                    "answer": "This document is a resume.",
                    "sources": context_list
                }

        # =========================
        # ✅ FIX 2 — STRONG PROMPT
        # =========================
        prompt = f"""
You are a document QA assistant.

Conversation history:
{history_text}

First identify the document type (resume, report, etc) if relevant.

Then answer in this format:

- Short Answer:
- Key Points:
- Source Summary:

STRICT RULES:
- Use ONLY provided context
- Do NOT assume
- Be accurate over being verbose

CONTEXT:
{context}

QUESTION:
{query}

ANSWER:
"""

        # =========================
        # ✅ LLM CALL + FALLBACK
        # =========================
        try:
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[{"role": "user", "content": prompt}],
                temperature=0
            )

            answer = response.choices[0].message.content

        except Exception as e:
            fallback = "\n".join(context_list[:3])

            return {
                "answer": f"⚠️ LLM failed. Showing best matched content:\n\n{fallback}",
                "sources": context_list
            }

        return {
            "answer": answer,
            "sources": context_list
        }