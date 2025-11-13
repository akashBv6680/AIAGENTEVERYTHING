import streamlit as st
import os
from typing import List

# --- Agent List (from your chart) ---
agents = [
    {"name": "CrewAI", "category": "CRM", "task": "Lead Management Automation"},
    {"name": "AutoGPT", "category": "Research", "task": "Automated Market Reports"},
    {"name": "SuperAGI", "category": "GitHub", "task": "Code Execution Agents"},
    {"name": "LangChain Agents", "category": "APIs", "task": "Multi-Tool Task Automation"},
    {"name": "CamelAI", "category": "Slack", "task": "Conversational Assistants"},
    {"name": "OpenDevin", "category": "IDE", "task": "Self-Coding Developer Bots"},
    {"name": "AgentGPT", "category": "Google", "task": "Web Data Extraction"},
    {"name": "ChatDev", "category": "Git", "task": "Collaborative Code Building"},
    {"name": "MetaGPT", "category": "Jira", "task": "Project Planning Automation"},
    {"name": "SmolAgents", "category": "APIs", "task": "Lightweight Workflow Agents"},
    {"name": "Aomni", "category": "Browser", "task": "Web Research & Summarization"},
    {"name": "Voyager", "category": "Minecraft", "task": "Autonomous Game Agents"},
    {"name": "AutoGen", "category": "LLMs", "task": "Multi-Agent Collaboration"},
    {"name": "AI Legion", "category": "Tasks", "task": "Distributed Problem Solving"},
    {"name": "Langroid", "category": "Data Pipelines", "task": "Intelligent Retrieval Agents"},
    {"name": "OpenAgents", "category": "Tools", "task": "Real-World Task Automation"},
    {"name": "EZB Agents", "category": "Code Sandbox", "task": "AI Code Execution"},
    {"name": "MindOS", "category": "Chat", "task": "Cognitive Multi-Agent Systems"},
    {"name": "Agenta", "category": "LLMs", "task": "Deployable Custom Agents"},
    {"name": "BerriAI", "category": "Databases", "task": "Query & Analytics Bots"},
    {"name": "RelevanceAI Agents", "category": "Notion", "task": "Knowledge Workflows"},
    {"name": "Lindy AI", "category": "Gmail", "task": "Inbox Scheduling & Replies"},
    {"name": "Vocode AI", "category": "Voice", "task": "Real-Time Voice Assistants"},
    {"name": "Fixie.AI", "category": "SaaS", "task": "Custom Enterprise Agents"},
    {"name": "Zapier AI Actions", "category": "GPT-4o", "task": "Workflow Trigger Agents"},
]

st.set_page_config(page_title="AI Agents for Everything", layout="wide")
st.title("AI Agents for Everything")

# Sidebar Navigation
selected_agent = st.sidebar.selectbox(
    "Pick an agent to explore",
    [agent["name"] for agent in agents]
)

# Display Agent Detail
agent_info = next(a for a in agents if a["name"] == selected_agent)
st.header(selected_agent)
st.write(f"**Category:** {agent_info['category']}")
st.write(f"**Task:** {agent_info['task']}")

st.markdown("---")
st.subheader("Agent Overview and Demo")

# Gemini API Demo (if possible)
GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY", None)
if GEMINI_API_KEY and (agent_info['category'] in ["LLMs", "Chat", "Tasks", "Voice", "APIs"]):
    st.info("This agent supports a Gemini API-powered demo!")
    prompt = st.text_area("Try a demo prompt:")
    if st.button("Run with Gemini API"):
        import google.generativeai as genai
        genai.configure(api_key=GEMINI_API_KEY)
        model = genai.GenerativeModel('gemini-2.5-flash')
        if prompt:
            response = model.generate_content(prompt)
            st.markdown(f"**Response:** {response.text}")
else:
    st.warning("No live demo available. Please check the agent's official repo/documentation.")


