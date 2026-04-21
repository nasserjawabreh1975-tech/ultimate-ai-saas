from core.db import query

def init():
    query("""
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT,
        input TEXT,
        output TEXT,
        status TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)

def create(user, txt):
    r = query(
        "INSERT INTO tasks(user,input,status) VALUES (?,?,?)",
        (user, txt, "pending_review")
    )
    return r.lastrowid

def get(task_id):
    r = query(
        "SELECT id,user,input,output,status FROM tasks WHERE id=?",
        (task_id,)
    ).fetchone()

    if not r:
        return {"error":"not found"}

    return {
        "id": r[0],
        "user": r[1],
        "input": r[2],
        "output": r[3],
        "status": r[4]
    }

def list_pending():
    r = query(
        "SELECT id,user,input FROM tasks WHERE status='pending_review'"
    ).fetchall()

    return [{"id":x[0],"user":x[1],"input":x[2]} for x in r]

def approve(task_id, output):
    query(
        "UPDATE tasks SET output=?, status='approved' WHERE id=?",
        (output, task_id)
    )

def reject(task_id):
    query(
        "UPDATE tasks SET status='rejected' WHERE id=?",
        (task_id,)
    )
