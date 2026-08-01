from model_database_conn import llm_model_conn, embd_model_conn, database_conn
from langchain_core.prompts import PromptTemplate


prompt = PromptTemplate(
    input_variables=["query", "context"],
    template="""
You are a helpful AI assistant.

Answer the user's question ONLY using the provided context.

Rules:
- Never make up information.
- If the answer is not present in the context, say:
  "Sorry, I do not know."
- If the user greets you, greet them back.

Context:
{context}

Question:
{query}

Answer:
"""
)


def chatbot(user_query):

    embd = embd_model_conn()
    conn = database_conn()

    embedding = embd.embed_query(user_query)

    sql = """
    SELECT "content"
    FROM "Rudra"."Resume"
    ORDER BY "embedding" <=> %s::VECTOR
    LIMIT 5
    """

    cur = conn.cursor()
    cur.execute(sql, (embedding,))

    rows = cur.fetchall()

    context = "\n\n".join(row[0] for row in rows)

    model = llm_model_conn()

    prompt_value = prompt.invoke({
        "query": user_query,
        "context": context
    })

    response = model.invoke(prompt_value).content

    cur.close()
    conn.close()

    return response