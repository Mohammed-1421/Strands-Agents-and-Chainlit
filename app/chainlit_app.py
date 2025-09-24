import os
import shutil
import chainlit as cl
from anyio.to_thread import run_sync
from agent import create_agent

UPLOAD_DIR = os.path.join("data", "uploads")
os.makedirs(UPLOAD_DIR, exist_ok=True)

def _save_uploaded(path_on_disk: str, original_name: str) -> str:
    """
    Copy Chainlit's temp-uploaded file to our project at ./data/uploads/<name>
    and return the relative path we want the agent to use.
    """
    safe_name = os.path.basename(original_name)
    dest = os.path.join(UPLOAD_DIR, safe_name)
    shutil.copy2(path_on_disk, dest)
    return dest  # e.g., 'data/uploads/my.pdf'

@cl.on_chat_start
async def on_start():
    # Ask user to upload OR just start chatting. Either path works.
    await cl.Message(
        content=(
            "Upload a file (any type) or start chatting.\n\n"
            "Examples:\n"
            "• Read `./data/sample.md` and summarize in 3 bullets.\n"
            "• Show lines 1–25 of `./data/docs/overview.md`.\n"
            "• After uploading, say: `Read ./data/uploads/<your-file>`\n"
            "• Replace `foo` with `bar` in an uploaded file, then show the first 10 lines.\n"
        )
    ).send()

@cl.on_message
async def on_message(msg: cl.Message):
    """
    - If the user attached a file (drag & drop), save it under ./data/uploads and
      prepend a small hint so the LLM knows which path to read.
    - Otherwise, forward the user's message to the agent as-is.
    """
    agent = cl.user_session.get("agent")
    if agent is None:
        agent = create_agent()
        cl.user_session.set("agent", agent)

    # Handle spontaneous file uploads (drag & drop / attach button)
    # Docs: msg.elements[].path, .mime, .name are available. 
    # https://docs.chainlit.io/advanced-features/multi-modal
    uploaded_hints = []
    if msg.elements:
        for elem in msg.elements:
            if getattr(elem, "path", None):
                saved_path = _save_uploaded(elem.path, elem.name)
                uploaded_hints.append(f"- Saved **{elem.name}** to `./{saved_path}`")

    # If any files were uploaded this turn, prepend a hint for the model.
    if uploaded_hints:
        hint = (
            "Uploaded files this turn:\n"
            + "\n".join(uploaded_hints)
            + "\n\nYou can now read them with the built-in tools, e.g.: "
            "“Read `./data/uploads/<file>` and do what the user want.”\n\n"
        )
        print(hint)
        user_content = hint + msg.content
    else:
        user_content = msg.content

    # Run the (sync) Strands agent off the main loop
    result = await run_sync(agent, user_content)
    await cl.Message(content=str(result)).send()
