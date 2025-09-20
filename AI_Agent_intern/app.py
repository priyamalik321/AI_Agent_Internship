import streamlit as st
from agent import run_agent
from db import init_db, save_report, get_reports

# Initialize database
init_db()

# Page configuration
st.set_page_config(page_title="AI Agent", layout="wide")

st.title(" AI Web Search & Summarizer")
st.write("Enter a query, and the agent will search the web and summarize the results.")

# --- User Input ---
query = st.text_input("Enter your search query:")

if st.button("Run Agent") and query:
    try:
        with st.spinner("Searching and summarizing..."):
            summary, urls = run_agent(query)

        if summary and urls:
            st.subheader(" Summary")
            st.write(summary)

            st.subheader(" Sources")
            for url in urls:
                st.write(f"[{url}]({url})")

            # Save report in DB
            save_report(query, summary, "\n".join(urls))

        else:
            st.warning("Sorry, no useful sources found. Try another query.")

    except Exception as e:
        st.error(f"Oops! Something went wrong: {e}")

# --- Display Previous Reports ---
st.markdown("---")
st.subheader(" Past Reports")

reports_list = get_reports()
if reports_list:
    for report in reports_list[::-1]:  # show latest first
        query_text, summary_text, urls_text, created_at = report
        with st.expander(f"Query: {query_text} (Saved on {created_at})"):
            st.markdown(f"**Summary:**\n{summary_text}")
            st.markdown("**Sources:**")
            
            if urls_text:  # safe handling for None
                for url in urls_text.split("\n"):
                    st.write(f"[{url}]({url})")
            else:
                st.write("No sources saved for this query.")
else:
    st.info("No reports saved yet.")
