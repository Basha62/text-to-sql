import os
import sqlite3

from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("GEMINI_API_KEY is missing. Add it to the .env file.")

client = genai.Client(api_key=api_key)
DB_NAME = "sales.db"


def get_schema():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    schema = {}
    for (table_name,) in cursor.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
    ):
        columns = cursor.execute(f"PRAGMA table_info({table_name})").fetchall()
        schema[table_name] = [
            {
                "name": col[1],
                "type": col[2],
                "notnull": bool(col[3]),
                "primary_key": bool(col[5]),
            }
            for col in columns
        ]

    conn.close()
    return schema


def generate_sql(question: str) -> str:
    schema = get_schema()

    prompt = f"""
You are a SQL generator for SQLite.
Database schema:
{schema}

User question: {question}

Return ONLY a valid SQLite SQL query. No markdown, no explanation, no code fences.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
        )
        return response.text.strip()
    except Exception as exc:
        raise RuntimeError(f"Gemini API request failed: {exc}") from exc


def run_query(sql: str):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    rows = cursor.execute(sql).fetchall()
    conn.close()
    return rows


if __name__ == "SELECT * FROM customers WHERE city = 'Hyderabad';":
    question = "Show total sales by customer"
    sql = generate_sql(question)
    print("Generated SQL:")
    print(sql)
    print("\nResults:")
    for row in run_query(sql):
        print(row)
