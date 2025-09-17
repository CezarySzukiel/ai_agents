import sqlite3
from typing import Type, Any

from crewai.tools import BaseTool
from pydantic import BaseModel, Field


class DBInsertToolInput(BaseModel):
    argument: str | None = Field(None, description="Description of the argument")
    sentiment: str | None = Field(None, description="Feedback text")
    feedback: str | None = Field(None, description="Feedback text")


class DBInsertTool(BaseTool):
    name: str = "This tool stores the user or customer feedback or comment in database"
    description: str = "This tool is useful for storing the user or customer feebdack or comment in a database for future reference"

    db_path: str = "feedback_yolo.db"

    args_schema: Type[DBInsertToolInput] = DBInsertToolInput

    def model_post_init(self, __context: Any) -> None:
        self._init_db()

    def _init_db(self) -> None:
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS feedback (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                comment TEXT NOT NULL
            )""")

        conn.commit()
        conn.close()

    def _run(self, argument: str | None, sentiment: str = None, feedback: str | None = None) -> str:
        content = argument or sentiment or feedback
        if not content:
            return (
                "Validation error: one of ['argument', 'sentiment'] is required"
            )

        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            cursor.execute("INSERT INTO feedback (comment) VALUES (?)", (content,))
            conn.commit()
            conn.close()

            return f"Your feedback has been stored in the database: '{argument}'"
        except Exception as exc:
            return f"Failed to store feedback: {exc}"
