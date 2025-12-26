import streamlit as st
from llm import question_to_sql, sql_result_to_answer
from db import run_query

st.set_page_config(page_title="Chat with Student DB")
st.title("🎓 Chat with Student Database (GenAI)")

st.write("Ask questions like:")
st.write("- Show all students")
st.write("- Data Science students ke marks batao")
st.write("- Highest marks kisne liye")

user_question = st.text_input("Ask your question")

if st.button("Ask"):
    if user_question:
        st.write("🔹 User Question:")
        st.write(user_question)

        sql_query = question_to_sql(user_question)
        st.write("🔹 Generated SQL:")
        st.code(sql_query)

        result = run_query(sql_query)
        st.write("🔹 SQL Result:")
        st.write(result)

        answer = sql_result_to_answer(result)
        st.write("🔹 Final Answer:")
        st.success(answer)
