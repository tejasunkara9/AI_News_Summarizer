import streamlit as st

st.title("AI News Summarizer")

st.write("Welcome to AI News Summarizer!")

news = st.text_area("Enter your news article here:")

if st.button("Summarize"):
    if news.strip():
        sentences = news.split(".")
        summary = ".".join(sentences[:2]).strip()

        st.subheader("News Summary")
        st.write(summary)

    else:
        st.warning("Please enter a news article.")