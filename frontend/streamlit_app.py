import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")


def show_error(response):
    try:
        st.error(response.json()["detail"])
    except (ValueError, KeyError):
        st.error("Something went wrong. Check the server terminal.")


st.title("Chat With Your Study Notes")

file = st.file_uploader("Upload your notes", type="pdf")

if file and st.button("Process PDF"):
    with st.spinner("Reading your notes..."):
        response = requests.post(
            f"{API_URL}/upload",
            files={"file": (file.name, file.getvalue(), "application/pdf")},
            timeout=600,
        )
    if response.ok:
        st.success("Your notes are ready.")
    else:
        show_error(response)

if file:
    question = st.text_input("Ask a question")

    if st.button("Ask") and question:
        response = requests.get(
            f"{API_URL}/ask",
            params={"document": file.name, "question": question},
            timeout=120,
        )
        if response.ok:
            st.write(response.json()["answer"])
        else:
            show_error(response)

    if st.button("Generate quiz"):
        response = requests.get(
            f"{API_URL}/quiz", params={"document": file.name}, timeout=120
        )
        if response.ok:
            st.session_state["quiz"] = response.json()["questions"]
        else:
            show_error(response)

    for number, item in enumerate(st.session_state.get("quiz", []), start=1):
        choice = st.radio(
            f"{number}. {item['question']}", item["options"], index=None
        )
        if choice == item["answer"]:
            st.success(f"Correct (page {item['page']})")
        elif choice:
            st.error(f"Answer: {item['answer']} (page {item['page']})")