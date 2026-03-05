import os

from dotenv import load_dotenv
from supabase import Client, create_client

load_dotenv()

_supabase: Client = create_client(
    os.getenv("SUPABASE_URL"),
    os.getenv("SUPABASE_KEY"),
)

TABLE = "tasks"


def add_task(chat_id: str, task: str) -> int:
    """Insert a task and return its id."""
    result = _supabase.table(TABLE).insert({"chat_id": chat_id, "task": task}).execute()
    return result.data[0]["id"]


def get_tasks(chat_id: str) -> list[dict]:
    """Return all pending tasks for this chat, oldest first."""
    result = (
        _supabase.table(TABLE)
        .select("id, task, created_at")
        .eq("chat_id", chat_id)
        .order("created_at")
        .execute()
    )
    return result.data


def delete_task(task_id: int) -> None:
    """Delete a task by its id."""
    _supabase.table(TABLE).delete().eq("id", task_id).execute()
