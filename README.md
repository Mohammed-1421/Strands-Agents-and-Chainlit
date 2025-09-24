# Strands Agents + Chainlit Learning Repo

This project teaches you how to combine the **Strands Agents SDK** with a **Chainlit** chat UI so that an AI assistant can read and edit files you provide. The repository is production-ready for deployment on Render, while remaining simple enough for hands-on learning.

---

## 1. Run the project locally

1. **Clone and enter the project.**
   ```bash
   git clone https://github.com/Mohammed-1421/Strands-Agents-and-Chainlit.git
   cd strands-agents-and-chainlit
   ```
2. **Create and activate a virtual environment.**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```
3. **Install the dependencies.**
   ```bash
   pip install -U pip
   pip install -r requirements.txt
   ```
4. **Configure environment variables.**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and set:
   - `OPENAI_API_KEY`: your OpenAI key (required).
   - `OPENAI_MODEL`: defaults to `gpt-4o-mini`, override if needed.
   - `TEMPERATURE`: defaults to `0.2`, increase for more creative outputs.
5. **Start the Chainlit interface.**
   ```bash
   chainlit run app/chainlit_app.py --watch
   ```
   - Open the local URL that Chainlit prints (usually `http://localhost:8000`).
   - Upload files or start chatting immediately. Sample files live under `./data`.

**Optional CLI mode**
```bash
python app/cli.py "Summarize ./data/sample.md in 3 bullets."
```

---

## 2. What you will learn from this codebase

- **Agent creation with Strands.** `app/agent.py` shows how to initialise an agent with the OpenAI provider, set a focused system prompt, and register built-in file tools.
- **File-augmented conversations.** `app/chainlit_app.py` demonstrates how to capture uploads, persist them under `./data/uploads`, and prompt the agent to read them before responding.
- **Synchronous agent reuse.** We store the agent in `cl.user_session` so each user conversation keeps context across turns.
- **Command-line automation.** `app/cli.py` offers a minimal script to run the same agent without the UI—handy for scripting or server-side jobs.
- **Environment-driven configuration.** `app/config.py` loads runtime settings with `python-dotenv`, making the project friendly for both development and production deployments.

The repository structure keeps the focus on learning:
```
app/
  agent.py         # Strands agent setup
  chainlit_app.py  # Chainlit event handlers and upload workflow
  cli.py           # Simple CLI entry point
  config.py        # Environment variable handling
data/
  sample.md and docs/ # Starter files you can query
```

## 3. Continue exploring

- Modify `SYSTEM_PROMPT` in `app/agent.py` to specialise the assistant.
- Add new tools from the Strands SDK (e.g., web search or code execution) and register them in `create_agent()`.
- Extend the Chainlit UI with custom components—check uploaded file previews or add buttons for common tasks.

---

## 4. Official documentation and learning resources

- **Strands Agents SDK:** https://docs.strands.tools
- **Strands built-in tools reference:** https://docs.strands.tools/tool-reference
- **Chainlit Documentation:** https://docs.chainlit.io
- **Render Deployment Guides:** https://docs.render.com/deploy-python

Use these references to go deeper into each technology as you iterate on this project.
