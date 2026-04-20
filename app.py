import streamlit as st

st.set_page_config(page_title="My Databricks App")

st.title("🚀 Simple Databricks App")

st.write("Hello from Databricks!")

name = st.text_input("Enter your name:")

if name:
    st.success(f"Welcome {name} 👋")

if st.button("Click me"):
    st.write("Button clicked!")