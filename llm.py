from langchain_groq import ChatGroq

llm = ChatGroq(
    model_name="Llama3-8b-8192",
    temperature=0
)


def question_to_sql(user_question):
    prompt = f"""
You are a SQL expert.

Table:
students(id, name, department, marks)

User question:
{user_question}

Write ONLY the SQL query.
Do not explain anything.
"""

    response = llm.invoke(prompt)
    return response.content.strip()


def sql_result_to_answer(result):
    prompt = f"""
The SQL query result is:
{result}

Explain this result in simple English for a student.
"""

    response = llm.invoke(prompt)
    return response.content.strip()
