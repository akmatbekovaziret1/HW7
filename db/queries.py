# C-R-U-D: Create, Read, Update, Delete

task_table = """
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT, 
        task TEXT NOT NULL,
        completed INTEGER DEFAULT 0
    )
"""

# Create

insert_task = 'INSERT INTO tasks (task) VALUES (?)'

# Read
select_task = 'SELECT * FROM tasks'

select_tasks_completed = """
    SELECT id, task, completed
    FROM tasks
    WHERE completed = 1
"""

select_tasks_uncompleted = """
    SELECT id, task, completed 
    FROM tasks 
    WHERE completed = 0
"""
# Update

update_task = 'UPDATE tasks SET task = ? WHERE id = ?'

# Delete

delete_task = 'DELETE FROM tasks WHERE id = ?'

delete_completed = "DELETE FROM tasks WHERE completed>0"

