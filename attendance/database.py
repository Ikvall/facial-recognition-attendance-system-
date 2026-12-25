import sqlite3


class StudentDatabase:
    def __init__(self, path):
        self.conn = sqlite3.connect(path)
        self.conn.execute('''CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY, full_name TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL DEFAULT '', attendance INTEGER NOT NULL DEFAULT 0)''')
        self.conn.commit()

    def all_students(self):
        return self.conn.execute('SELECT full_name, attendance FROM students ORDER BY full_name').fetchall()

    def exists(self, name):
        return self.conn.execute('SELECT 1 FROM students WHERE full_name=?', (name,)).fetchone() is not None

    def add(self, name):
        self.conn.execute('INSERT INTO students(full_name, password) VALUES (?, ?)', (name, ''))
        self.conn.commit()

    def mark_present(self, name):
        cur = self.conn.execute('UPDATE students SET attendance=1 WHERE full_name=? AND attendance=0', (name,))
        self.conn.commit()
        return cur.rowcount > 0

    def reset(self):
        self.conn.execute('UPDATE students SET attendance=0')
        self.conn.commit()

    def remove(self, name):
        self.conn.execute('DELETE FROM students WHERE full_name=?', (name,))
        self.conn.commit()

    def close(self):
        self.conn.close()
