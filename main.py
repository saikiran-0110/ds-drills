import sqlite3
from contextlib import closing

from fastapi import FastAPI, HTTPException

app = FastAPI()
DB_PATH = "jobs.db"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/companies")
def list_companies() -> list[dict[str, object]]:
    with closing(get_connection()) as conn:
        rows = conn.execute("SELECT id, name, city FROM companies").fetchall()
    return [dict(row) for row in rows]


@app.get("/companies/{company_id}")
def get_company(company_id: int) -> dict[str, object]:
    with closing(get_connection()) as conn:
        row = conn.execute(
            "SELECT id, name, city FROM companies WHERE id = ?", (company_id,)
        ).fetchone()
    if row is None:
        raise HTTPException(status_code=404, detail="Company not found")
    return dict(row)