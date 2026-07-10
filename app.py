import streamlit as st
import subprocess

st.set_page_config(
    page_title="MST Visualizer",
    page_icon="🌳",
    layout="wide"
)

st.title("🌳 Minimum Spanning Tree Visualizer")
st.write("This application demonstrates Kruskal's and Prim's algorithms.")

col1, col2 = st.columns(2)

with col1:
    st.metric("Vertices", "7")

with col2:
    st.metric("Edges", "11")

st.divider()

if st.button("🚀 Run Algorithm"):
    result = subprocess.run(
        ["python", "experiment3.py"],
        capture_output=True,
        text=True
    )

    st.success("Execution Completed!")

    st.code(result.stdout, language="text")