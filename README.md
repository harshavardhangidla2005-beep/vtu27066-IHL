# HankyX AI — Offline AI Agent

A local AI assistant using LM Studio's OpenAI-compatible API.

## Install
python -m pip install -r requirements.txt

## LM Studio
1. Load a local chat/instruct model.
2. Start LM Studio Local Server.
3. Default endpoint: `http://localhost:1234/v1`
4. In the app sidebar, enter the exact model ID shown by LM Studio.

## Test
python test.py

## Terminal
python agent.py

## Web UI
streamlit run app.py

## Flow
User → HankyX AI → LM Studio local API → Local LLM → optional local tool → response

The calculator and time tools execute locally. No cloud API key is required.
